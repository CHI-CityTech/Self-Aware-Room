"""Keyboard "text sensor" PoC: move a typed signal through L0 -> L1..L5B -> console (Issue #16).

What it demonstrates
--------------------
- L0: a keyboard text producer emits D01.02 base edge frames (event-driven producer).
- L1..L5B: each frame runs through the existing sar_core stages (one run_id per observation).
- O1: every stage reports to the log object; records carry session_id, run_id and trace_id.
- Data: each observation is written to a serial JSONL file together with its contract wrapper
  (the edge frame + contract metadata) and the object lineage produced by each stage.
- Output: a console adapter echoes the original text, resolved by walking dispatch provenance
  back to the source observation (no text is smuggled through unapproved packet fields).

Bundling modes (the three Issue #16 use cases)
----------------------------------------------
- key  : every keystroke is one observation
- word : keystrokes are bundled until a space (ASCII 32)
- line : keystrokes are bundled until Return

Usage (run from the src/ directory)
-----------------------------------
    python -m sar_apps.keyboard_poc --mode key           # live keyboard, Ctrl-D or Esc to stop
    python -m sar_apps.keyboard_poc --mode word
    python -m sar_apps.keyboard_poc --mode line
    python -m sar_apps.keyboard_poc --mode word --script "hello self aware room"   # scripted
    python -m sar_apps.keyboard_poc --verify             # check the log + data files
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, is_dataclass
from datetime import datetime
from enum import Enum
import json
from pathlib import Path
import sys
from typing import Any, Iterator

from sar_core.contracts import (
    DataObject,
    EdgeObservationFrame,
    LogLevel,
    LogRecord,
    ObjectType,
    StageStatus,
    observation_from_edge_frame,
)
from sar_core.contracts.identity import generate_object_id, utc_now
from sar_core.observability_sinks import ConsoleLogSink, JsonlFileLogSink
from sar_core.pipeline import PipelineRunResult, SarPipeline
from sar_core.stages import (
    L1AcquisitionStage,
    L2NormalizationStage,
    L3CoherenceStage,
    L4ASemanticStage,
    L4BPolicyStage,
    L5AOrchestrationStage,
    L5BDispatchStage,
    O1ObservabilityComponent,
)

SOURCE_NODE_ID = "keyboard_host_01"
SOURCE_ID = "text_keyboard_01"
REQUIRED_STAGES = [
    "L1_Acquisition",
    "L2_Normalization",
    "L3_Coherence",
    "L4A_Semantic",
    "L4B_Policy",
    "L5A_Orchestration",
    "L5B_Dispatch",
    "OUT_Console",
]
CONTRACT_WRAPPER = {
    "contract": "D01.02 Shared Streaming Contract",
    "contract_version": "V1",
    # ASSUMPTION: no text modality profile exists yet (only D01.02.01 audio).
    "modality_profile": "text (provisional, not yet a D01.02.x profile)",
}


# --------------------------------------------------------------------------- O1 with run context
class RunScopedO1(O1ObservabilityComponent):
    """O1 component that stamps session_id / run_id / trace_id onto every record (D01.04 s.6)."""

    def __init__(self, session_id: str, sinks: list[Any]) -> None:
        super().__init__(sinks=sinks)
        self.session_id = session_id
        self.run_id: str | None = None
        self.trace_id: str | None = None

    def _publish(self, record: LogRecord) -> None:
        record.trace_id = self.trace_id
        record.payload = {"session_id": self.session_id, "run_id": self.run_id, **record.payload}
        super()._publish(record)

    def emit_output(self, stage_name: str, message: str, payload: dict[str, Any]) -> None:
        self._publish(LogRecord(stage_name=stage_name, record_type="output", level=LogLevel.INFO,
                                message=message, payload={"status": StageStatus.OK.value, **payload}))


# --------------------------------------------------------------------------- L0 producer
class KeyboardTextProducer:
    """Event-driven L0 producer: turns keystrokes into D01.02 base edge frames."""

    def __init__(self, mode: str) -> None:
        self.mode = mode
        self.frame_index = 0

    def frames(self, keys: Iterator[str]) -> Iterator[EdgeObservationFrame]:
        buffer: list[str] = []
        first_key_time: datetime | None = None
        for key in keys:
            now = utc_now()
            if self.mode == "key":
                yield self._frame(key, 1, now)
                continue
            boundary = (self.mode == "word" and key == " ") or key in ("\r", "\n")
            if boundary:
                if buffer:
                    yield self._frame("".join(buffer), len(buffer), first_key_time or now)
                buffer, first_key_time = [], None
                continue
            if not buffer:
                first_key_time = now
            buffer.append(key)
        if buffer:  # flush the last partial bundle on end of input
            yield self._frame("".join(buffer), len(buffer), first_key_time or utc_now())

    def _frame(self, text: str, keystrokes: int, capture_time: datetime) -> EdgeObservationFrame:
        frame = EdgeObservationFrame(
            source_node_id=SOURCE_NODE_ID,
            source_id=SOURCE_ID,
            modality="text",
            encoding="utf-8",
            sample_rate_hz=0,  # event-driven source: no clock cadence
            channel_count=1,
            frame_index=self.frame_index,
            payload={"text": text, "keystroke_count": keystrokes, "bundling_mode": self.mode},
            source_capture_time=capture_time,
            source_frame_id=f"{SOURCE_NODE_ID}:{self.frame_index}",
        )
        self.frame_index += 1
        return frame


def read_keys_live() -> Iterator[str]:
    """Yield single keystrokes without waiting for Return. Ctrl-D, Ctrl-C or Esc ends input."""
    if sys.platform == "win32":
        import msvcrt
        while True:
            ch = msvcrt.getwch()
            if ch in ("\x04", "\x1b", "\x03"):
                return
            yield ch
    else:
        import termios
        import tty
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setcbreak(fd)
            while True:
                ch = sys.stdin.read(1)
                if ch in ("", "\x04", "\x1b", "\x03"):
                    return
                yield ch
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)


# --------------------------------------------------------------------------- Data store + output
def _jsonable(value: Any) -> Any:
    if is_dataclass(value):
        return _jsonable(asdict(value))
    if isinstance(value, dict):
        return {k: _jsonable(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_jsonable(v) for v in value]
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, Enum):
        return value.value
    return value


class SerialDataStore:
    """Append-only JSONL 'Data' store for this experiment (stands in for the database)."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def write(self, record: dict[str, Any]) -> None:
        with self.path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(_jsonable(record), ensure_ascii=False) + "\n")


def resolve_source_observation(obj: DataObject, index: dict[str, DataObject]) -> DataObject | None:
    """Walk provenance parents back to the earliest observation (lineage check)."""
    seen: set[str] = set()
    frontier = [obj]
    root: DataObject | None = None
    while frontier:
        current = frontier.pop()
        if current.object_id in seen:
            continue
        seen.add(current.object_id)
        if current.object_type == ObjectType.OBSERVATION and current.payload.get("text") is not None:
            root = current
        frontier.extend(index[p] for p in current.provenance.parent_object_ids if p in index)
    return root


# --------------------------------------------------------------------------- runner
def build_pipeline(o1: RunScopedO1) -> SarPipeline:
    return SarPipeline(
        l1=L1AcquisitionStage(raw_store=None, ingest_node_id="ingest_local", telemetry=o1),
        l2=L2NormalizationStage(telemetry=o1),
        l3=L3CoherenceStage(room_entity_id="room_main", telemetry=o1),
        l4a=L4ASemanticStage(telemetry=o1),
        l4b=L4BPolicyStage(telemetry=o1),
        l5a=L5AOrchestrationStage(telemetry=o1),
        l5b=L5BDispatchStage(telemetry=o1),
        o1=o1,
    )


def run(mode: str, keys: Iterator[str], out_dir: Path, verbose: bool) -> None:
    session_id = generate_object_id()
    log_path = out_dir / "logs" / "keyboard_poc_o1.jsonl"
    data_path = out_dir / "data" / "keyboard_poc_observations.jsonl"
    sinks: list[Any] = [JsonlFileLogSink(str(log_path), minimum_level=LogLevel.DEBUG)]
    if verbose:
        sinks.append(ConsoleLogSink(minimum_level=LogLevel.INFO))
    o1 = RunScopedO1(session_id, sinks)
    pipeline = build_pipeline(o1)
    store = SerialDataStore(data_path)
    producer = KeyboardTextProducer(mode)

    print(f"[keyboard_poc] mode={mode} session_id={session_id}")
    count = 0
    for frame in producer.frames(keys):
        o1.run_id, o1.trace_id = generate_object_id(), generate_object_id()
        seed = observation_from_edge_frame(frame)
        seed.trace_id = o1.trace_id
        result: PipelineRunResult = pipeline.run([seed])

        stage_results = {"L1": result.l1, "L2": result.l2, "L3": result.l3, "L4A": result.l4a,
                         "L4B": result.l4b, "L5A": result.l5a, "L5B": result.l5b}
        index: dict[str, DataObject] = {seed.object_id: seed}
        for r in stage_results.values():
            index.update({o.object_id: o for o in r.output_objects})

        # Data: the canonical L1 observation + its contract wrapper + lineage per stage.
        store.write({
            "record_type": "observation_with_contract",
            "session_id": session_id, "run_id": o1.run_id, "trace_id": o1.trace_id,
            "contract_wrapper": {**CONTRACT_WRAPPER, "edge_frame": frame},
            "observation": result.l1.output_objects[0] if result.l1.output_objects else None,
            "stage_lineage": {name: [{"object_type": o.object_type, "object_id": o.object_id,
                                      "parents": o.provenance.parent_object_ids}
                                     for o in r.output_objects]
                              for name, r in stage_results.items()},
            "stage_status": {name: r.status for name, r in stage_results.items()},
        })

        # Output: console echo via dispatch -> provenance -> observation.
        for dispatch in result.l5b.output_objects:
            source = resolve_source_observation(dispatch, index)
            text = source.payload.get("text") if source else None
            print(f"ECHO> {text!r}" if text is not None else "ECHO> <lineage unresolved>")
            o1.emit_output("OUT_Console", "Echoed observation text to console.", {
                "dispatch_object_id": dispatch.object_id,
                "source_observation_id": source.object_id if source else None,
                "lineage_resolved": source is not None,
            })
        count += 1

    print(f"[keyboard_poc] {count} observation(s). log={log_path} data={data_path}")


# --------------------------------------------------------------------------- verification
def verify(out_dir: Path) -> bool:
    log_path = out_dir / "logs" / "keyboard_poc_o1.jsonl"
    data_path = out_dir / "data" / "keyboard_poc_observations.jsonl"
    if not log_path.exists() or not data_path.exists():
        print(f"FAIL: missing {log_path} or {data_path}")
        return False

    stages_by_run: dict[str, set[str]] = {}
    for line in log_path.read_text(encoding="utf-8").splitlines():
        rec = json.loads(line)
        run_id = rec.get("payload", {}).get("run_id")
        if run_id:
            stages_by_run.setdefault(run_id, set()).add(rec["stage_name"])

    ok = True
    data = [json.loads(l) for l in data_path.read_text(encoding="utf-8").splitlines()]
    for rec in data:
        missing = [s for s in REQUIRED_STAGES if s not in stages_by_run.get(rec["run_id"], set())]
        wrapper = rec.get("contract_wrapper", {})
        frame = wrapper.get("edge_frame", {})
        base_ok = all(k in frame for k in ("source_node_id", "source_id", "modality", "frame_index", "payload"))
        obs = rec.get("observation") or {}
        obs_ok = bool(obs.get("object_id")) and bool(obs.get("time_context", {}).get("receipt_time"))
        text = frame.get("payload", {}).get("text")
        status = "PASS" if not missing and base_ok and obs_ok else "FAIL"
        ok &= status == "PASS"
        print(f"{status} run={rec['run_id'][:8]} text={text!r} "
              f"stages={len(REQUIRED_STAGES) - len(missing)}/{len(REQUIRED_STAGES)}"
              f"{' missing=' + ','.join(missing) if missing else ''} "
              f"contract={'ok' if base_ok else 'BAD'} observation={'ok' if obs_ok else 'BAD'}")
    print(f"{'ALL PASS' if ok and data else 'FAILURES FOUND'}: {len(data)} observation record(s) checked")
    return ok and bool(data)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["key", "word", "line"], default="key")
    parser.add_argument("--script", help="feed this text instead of the live keyboard ('\\n' = Return)")
    parser.add_argument("--out-dir", default="runtime", type=Path)
    parser.add_argument("--verbose", action="store_true", help="also print O1 records to the console")
    parser.add_argument("--verify", action="store_true", help="verify log + data files and exit")
    args = parser.parse_args()

    if args.verify:
        sys.exit(0 if verify(args.out_dir) else 1)
    if args.script is not None:
        keys = iter(args.script.replace("\\n", "\n"))
    else:
        print("[keyboard_poc] start typing; Ctrl-D or Esc to stop")
        keys = read_keys_live()
    run(args.mode, keys, args.out_dir, args.verbose)


if __name__ == "__main__":
    main()
