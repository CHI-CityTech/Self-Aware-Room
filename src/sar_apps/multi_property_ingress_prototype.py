"""Multi-property sensor ingress prototype (Issue #35).

Purpose
-------
Test the candidate SAR object model (Issue #23) and the Issue #22 identity
proposal against a physical device that reports several measured properties in
one reading: the BME680 environmental node (temperature, relative humidity,
pressure, gas resistance).

This is a PROTOTYPE for review. The representation it implements is one option
under test, not an approved SAR policy.

Representation under test ("acquisition + per-property observations")
----------------------------------------------------------------------
One wire frame from the node (D01.02 base fields + D01.02.06 profile fields)
becomes, at the ingest boundary:

1. one *acquisition* Observation that keeps the complete reading set as the
   device reported it (the raw evidence for that measurement cycle), and
2. one *measurement* Observation per measured property, each on its own logical
   stream (its own ``source_id``), with an explicit observed property, value and
   unit.

Every measurement Observation points back to its acquisition (provenance parent
and a shared acquisition frame id), so readings stay individually usable while
the "taken together" relationship is preserved for correlation.

Nothing here is specific to the BME680 in code. The device-specific facts
(which payload keys are measurements, their stream ids, units and validity
rules) come from a registry record, so another multi-property device needs a new
registry entry, not a new Python class.

Usage (from the repository root)
--------------------------------
    PYTHONPATH=src python3 -m sar_apps.multi_property_ingress_prototype
    PYTHONPATH=src python3 -m sar_apps.multi_property_ingress_prototype \\
        --frames tests/fixtures/bme680/recorded_frames_2026-11-11.jsonl \\
        --registry tests/fixtures/bme680/registry_example.json --out runtime/data

Requires Python 3.10+ (sar_core uses dataclass slots).
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, field, is_dataclass
from datetime import datetime, timedelta
from enum import Enum
import json
from pathlib import Path
from typing import Any, Iterable

from sar_core.contracts import EdgeObservationFrame, Observation, observation_from_edge_frame
from sar_core.contracts.identity import Provenance, utc_now
from sar_core.contracts.timing import TimeContext
from sar_core.stages import L1AcquisitionStage

COMPONENT = "multi_property_ingress_prototype"
COMPONENT_VERSION = "0.1.0"

# D01.02 base fields that every L0 frame must carry.
BASE_REQUIRED = ("source_node_id", "source_id", "modality", "frame_index", "payload")

# Fields a receiving computer adds. They are not part of what the node sent.
RECEIVER_ADDED = ("receipt_time", "estimated_capture_time")

# EdgeObservationFrame requires these audio-oriented fields for every modality,
# although D01.02 does not list them as base fields. Same placeholder approach as
# the keyboard PoC (sample_rate_hz=0 for an event-driven source).
EDGE_FRAME_PLACEHOLDERS = {"encoding": "json", "sample_rate_hz": 0, "channel_count": 1}

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_FRAMES = REPO_ROOT / "tests/fixtures/bme680/recorded_frames_2026-11-11.jsonl"
DEFAULT_REGISTRY = REPO_ROOT / "tests/fixtures/bme680/registry_example.json"


class IngressError(ValueError):
    """The frame cannot be mapped at all (for example, an unregistered source)."""


# --------------------------------------------------------------------------- registry
@dataclass(frozen=True)
class StreamMapping:
    """One measured property of a registered sensor, published as its own logical stream."""

    source_id: str
    observed_property: str
    payload_key: str
    unit: str
    valid_when: dict[str, Any] | None = None


@dataclass(frozen=True)
class SensorRegistration:
    """Registry facts for one physical sensing unit (Issue #22 candidate model)."""

    sensor_uid: str
    sensor_model: str
    source_node_id: str
    local_source_id: str
    modality: str
    profile_doc: str | None
    calibration_ref: str | None
    lifecycle_status: str
    streams: tuple[StreamMapping, ...]


def load_registry(path: str | Path) -> dict[tuple[str, str], SensorRegistration]:
    """Load registrations keyed by (source_node_id, local source id sent on the wire)."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    registry: dict[tuple[str, str], SensorRegistration] = {}
    for s in data["sensors"]:
        reg = SensorRegistration(
            sensor_uid=s["sensor_uid"],
            sensor_model=s["sensor_model"],
            source_node_id=s["producer"]["source_node_id"],
            local_source_id=s["producer"]["local_source_id"],
            modality=s["modality"],
            profile_doc=s.get("profile_doc"),
            calibration_ref=s.get("calibration_ref"),
            lifecycle_status=s.get("lifecycle_status", "proposed"),
            streams=tuple(StreamMapping(**m) for m in s["streams"]),
        )
        registry[(reg.source_node_id, reg.local_source_id)] = reg
    return registry


# --------------------------------------------------------------------------- ingress
@dataclass
class AcquisitionResult:
    """Everything produced from one wire frame."""

    acquisition: Observation
    measurements: list[Observation]
    acquisition_frame_id: str
    issues: list[str] = field(default_factory=list)


def acquisition_frame_id(record: dict[str, Any]) -> tuple[str, list[str]]:
    """Restart-safe frame identity: node + boot session + frame index.

    frame_index restarts at 0 when the node reboots, so node + index alone can
    repeat. The node already sends a random per-boot ``source_session_id``.
    """
    node, index = record["source_node_id"], record["frame_index"]
    session = record.get("source_session_id")
    if session:
        return f"{node}:{session}:{index}", []
    return f"{node}:{index}", [
        "no source_session_id: frame id falls back to node:index, which repeats after a node restart"
    ]


def _parse_time(value: Any) -> datetime | None:
    if value is None or isinstance(value, datetime):
        return value
    return datetime.fromisoformat(str(value))


def ingest_frame(
    record: dict[str, Any],
    registry: dict[tuple[str, str], SensorRegistration],
    receipt_time: datetime | None = None,
) -> AcquisitionResult:
    """Map one wire frame to an acquisition Observation plus per-property measurement Observations."""
    wire = {k: v for k, v in record.items() if k not in RECEIVER_ADDED}
    missing = [k for k in BASE_REQUIRED if k not in wire]
    if missing:
        raise IngressError(f"missing D01.02 base field(s): {', '.join(missing)}")

    key = (wire["source_node_id"], wire["source_id"])
    reg = registry.get(key)
    if reg is None:
        raise IngressError(f"unregistered source {key[0]}/{key[1]}: quarantine, do not mint identity")
    if wire["modality"] != reg.modality:
        raise IngressError(f"modality {wire['modality']!r} does not match registry {reg.modality!r}")

    receipt = _parse_time(receipt_time or record.get("receipt_time")) or utc_now()
    frame_id, issues = acquisition_frame_id(wire)

    # Capture time. A node without a synchronized clock sends none, so the
    # adapter backfills it once per frame (D01.02 s5.2: receipt - latency) and
    # records that the value is estimated.
    latency_ms = wire.get("source_latency_ms")
    capture = _parse_time(wire.get("source_capture_time"))
    if capture is not None:
        capture_origin = "source_native"
    elif isinstance(latency_ms, (int, float)):
        capture = receipt - timedelta(milliseconds=float(latency_ms))
        capture_origin = "estimated:receipt_time-minus-source_latency_ms"
    else:
        capture = receipt
        capture_origin = "estimated:receipt_time-default-latency-0"
        issues.append("no source_latency_ms: capture time set to receipt time")

    measurements_in = dict(wire["payload"])
    base_optional = ("source_capture_time", "source_frame_id", "source_latency_ms")
    profile_fields = {k: v for k, v in wire.items() if k not in BASE_REQUIRED + base_optional}

    # 1. acquisition observation, through the shared sar_core edge adapter
    edge_frame = EdgeObservationFrame(
        source_node_id=wire["source_node_id"],
        source_id=wire["source_id"],
        modality=wire["modality"],
        frame_index=wire["frame_index"],
        payload={**measurements_in, "profile_fields": profile_fields},
        source_frame_id=frame_id,
        source_latency_ms=float(latency_ms) if isinstance(latency_ms, (int, float)) else None,
        **EDGE_FRAME_PLACEHOLDERS,
    )
    acquisition = observation_from_edge_frame(edge_frame)
    acquisition.payload.update(
        {
            "observation_role": "acquisition",
            "sensor_uid": reg.sensor_uid,
            "profile_doc": reg.profile_doc,
            "capture_time_origin": capture_origin,
            "adapter_synthesized_fields": sorted(EDGE_FRAME_PLACEHOLDERS),
        }
    )
    acquisition.time_context.source_capture_time = capture
    acquisition.time_context.receipt_time = receipt
    acquisition.provenance.created_by_component = COMPONENT
    acquisition.provenance.component_version = COMPONENT_VERSION

    # 2. one measurement observation per registered stream
    measurements: list[Observation] = []
    mapped_keys: set[str] = set()
    for stream in reg.streams:
        mapped_keys.add(stream.payload_key)
        if stream.valid_when:
            mapped_keys.add(stream.valid_when["payload_key"])
        if stream.payload_key not in measurements_in:
            issues.append(f"missing measurement {stream.payload_key!r} for stream {stream.source_id}")
            continue
        quality, error = "raw_capture", None
        rule = stream.valid_when
        if rule and measurements_in.get(rule["payload_key"]) != rule["equals"]:
            quality = "invalid"
            error = f"{rule['payload_key']} is {measurements_in.get(rule['payload_key'])!r}, expected {rule['equals']!r}"
        measurements.append(
            Observation(
                source_id=stream.source_id,
                quality_status=quality,
                error_status=error,
                payload={
                    "observation_role": "measurement",
                    "observed_property": stream.observed_property,
                    "value": measurements_in[stream.payload_key],
                    "unit": stream.unit,
                    "sensor_uid": reg.sensor_uid,
                    "source_node_id": wire["source_node_id"],
                    "device_source_id": wire["source_id"],
                    "modality": wire["modality"],
                    "profile_doc": reg.profile_doc,
                    "acquisition_frame_id": frame_id,
                    "frame_index": wire["frame_index"],
                    "source_latency_ms": latency_ms,
                    "capture_time_origin": capture_origin,
                },
                provenance=Provenance(
                    parent_object_ids=[acquisition.object_id],
                    source_native_id=frame_id,
                    created_by_component=COMPONENT,
                    component_version=COMPONENT_VERSION,
                ),
                time_context=TimeContext(source_capture_time=capture, receipt_time=receipt),
            )
        )

    unmapped = sorted(set(measurements_in) - mapped_keys)
    if unmapped:
        issues.append(f"payload key(s) not in registry, kept only on the acquisition: {', '.join(unmapped)}")

    return AcquisitionResult(acquisition, measurements, frame_id, issues)


def read_frames(path: str | Path) -> list[dict[str, Any]]:
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def run_through_l1(results: Iterable[AcquisitionResult], ingest_node_id: str = "ingest_local") -> list[Observation]:
    """Pass every acquisition and measurement Observation through the shared L1 stage."""
    objects: list[Observation] = []
    for r in results:
        objects.append(r.acquisition)
        objects.extend(r.measurements)
    out = L1AcquisitionStage(ingest_node_id=ingest_node_id).process(objects)
    return out.output_objects


# --------------------------------------------------------------------------- CLI
def _jsonable(value: Any) -> Any:
    if is_dataclass(value) and not isinstance(value, type):
        return _jsonable(asdict(value))
    if isinstance(value, dict):
        return {str(k): _jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(v) for v in value]
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, Enum):
        return value.value
    return value


def main() -> None:
    ap = argparse.ArgumentParser(description="Issue #35 multi-property ingress prototype.")
    ap.add_argument("--frames", default=str(DEFAULT_FRAMES), help="JSON Lines file of node frames")
    ap.add_argument("--registry", default=str(DEFAULT_REGISTRY), help="registry JSON")
    ap.add_argument("--out", default=None, help="optional folder for the produced objects (JSONL)")
    args = ap.parse_args()

    registry = load_registry(args.registry)
    results = [ingest_frame(rec, registry) for rec in read_frames(args.frames)]
    l1_objects = run_through_l1(results)

    for r in results:
        values = "  ".join(
            f"{m.payload['observed_property']}={m.payload['value']} {m.payload['unit']}"
            + ("" if m.quality_status != "invalid" else " (invalid)")
            for m in r.measurements
        )
        print(f"{r.acquisition_frame_id:28s} {values}")
        for issue in r.issues:
            print(f"  ! {issue}")
    print(f"\n{len(results)} frames -> {sum(1 + len(r.measurements) for r in results)} observations "
          f"-> {len(l1_objects)} L1 observations")

    if args.out:
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        with (out / "issue35_l1_observations.jsonl").open("w", encoding="utf-8") as fh:
            for obj in l1_objects:
                fh.write(json.dumps(_jsonable(obj)) + "\n")
        print(f"wrote {out / 'issue35_l1_observations.jsonl'}")


if __name__ == "__main__":
    main()
