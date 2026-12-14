# sar_apps

This package is reserved for runnable SAR entry points.

Planned examples:

- deterministic CLI scenario runner
- intake test-case runner
- replay and evaluation runner

## Keyboard text-sensor PoC (Issue #16)

`keyboard_poc.py` moves a typed signal L0 -> L1..L5B -> console and records O1 logs and Data.

```bash
cd src
python -m sar_apps.keyboard_poc --mode key     # 1. single keystroke per observation
python -m sar_apps.keyboard_poc --mode word    # 2. bundle until space (ASCII 32)
python -m sar_apps.keyboard_poc --mode line    # 3. bundle until Return
python -m sar_apps.keyboard_poc --mode word --script "hello self aware room"   # non-interactive
python -m sar_apps.keyboard_poc --verify       # every observation passed all stages + has its contract
```

Outputs: `runtime/logs/keyboard_poc_o1.jsonl` (O1, grouped by session_id/run_id/trace_id) and
`runtime/data/keyboard_poc_observations.jsonl` (observation + D01.02 contract wrapper + stage lineage).
The console echo is resolved by walking dispatch provenance back to the source observation.

Assumptions: no text modality profile exists yet (marked provisional); `trace_id` is stamped by a
run-scoped O1 wrapper because sar_core stages L3+ do not propagate `trace_id`.

## Multi-property sensor ingress prototype (Issue #35)

`multi_property_ingress_prototype.py` maps BME680 environmental frames to SAR objects for review:
one acquisition Observation per frame plus one measurement Observation per measured property, each
on its own stream, then runs them through L1. Device facts come from a registry record, not code.

```bash
# from the repository root (Python 3.10+)
PYTHONPATH=src python3 -m sar_apps.multi_property_ingress_prototype --out runtime/data
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Prototype only, not SAR policy. Findings and open decisions:
`docs/research/Kibria/SAR_Issue_35_BME680_Contract_Validation/`.
