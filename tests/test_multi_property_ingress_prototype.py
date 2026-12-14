"""Issue #35 tests: BME680 readings through the candidate SAR object and identity contracts.

Run from the repository root (Python 3.10+, standard library only):

    PYTHONPATH=src python3 -m unittest discover -s tests -v

Two kinds of tests live here:

- PROTOTYPE tests check the representation proposed for review in
  docs/research/Kibria/SAR_Issue_35_BME680_Contract_Validation/.
- FINDING tests pin down current sar_core behavior that the prototype exposed.
  They describe what the shared code does today, so they will start failing if
  that behavior is changed on purpose. Update them together with that change.

Fixtures: tests/fixtures/bme680/recorded_frames_2026-11-11.jsonl holds 11 frames
recorded from real hardware (ESP32 + BME680, firmware 1.2.0), including a node
reboot between frame 3 and frame 5. Edge cases are built in the tests by editing
a copy of a real frame, and are labelled as synthetic.
"""

from __future__ import annotations

import copy
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import unittest
import uuid

from sar_apps.multi_property_ingress_prototype import (
    IngressError,
    SensorRegistration,
    StreamMapping,
    ingest_frame,
    load_registry,
    read_frames,
    run_through_l1,
)
from sar_core.contracts import EdgeObservationFrame, Observation, observation_from_edge_frame
from sar_core.contracts.identity import generate_object_id
from sar_core.contracts.timing import TimeContext
from sar_core.stages import L1AcquisitionStage
from sar_core.contracts.stages import StageStatus

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "bme680"
FRAMES = FIXTURES / "recorded_frames_2026-11-11.jsonl"
REGISTRY = FIXTURES / "registry_example.json"
PROPERTIES = {"air_temperature", "relative_humidity", "barometric_pressure", "voc_gas_resistance"}


def real_frames() -> list[dict]:
    return read_frames(FRAMES)


def synthetic(frame: dict, **changes) -> dict:
    """Copy of a real frame with edits, for edge cases the recording does not contain."""
    out = copy.deepcopy(frame)
    payload_changes = changes.pop("payload", {})
    out.update(changes)
    out["payload"].update(payload_changes)
    return out


class PrototypeOnRecordedFrames(unittest.TestCase):
    """The recorded hardware frames mapped with the prototype representation."""

    @classmethod
    def setUpClass(cls):
        cls.registry = load_registry(REGISTRY)
        cls.results = [ingest_frame(f, cls.registry) for f in real_frames()]

    def test_every_frame_maps_without_issues(self):
        self.assertEqual(len(self.results), 11)
        for r in self.results:
            self.assertEqual(r.issues, [], r.acquisition_frame_id)

    def test_one_acquisition_and_one_measurement_per_property(self):
        for r in self.results:
            self.assertEqual(r.acquisition.payload["observation_role"], "acquisition")
            self.assertEqual({m.payload["observed_property"] for m in r.measurements}, PROPERTIES)

    def test_each_property_is_its_own_stream(self):
        reg = self.registry[("esp32_env_01", "bme680_01")]
        expected = {s.observed_property: s.source_id for s in reg.streams}
        for r in self.results:
            for m in r.measurements:
                self.assertEqual(m.source_id, expected[m.payload["observed_property"]])
                self.assertNotEqual(m.source_id, r.acquisition.source_id)

    def test_measurements_link_back_to_their_acquisition(self):
        for r in self.results:
            for m in r.measurements:
                self.assertEqual(m.provenance.parent_object_ids, [r.acquisition.object_id])
                self.assertEqual(m.provenance.source_native_id, r.acquisition_frame_id)
                self.assertEqual(m.payload["acquisition_frame_id"], r.acquisition_frame_id)

    def test_values_and_units_come_from_the_wire_frame_and_registry(self):
        units = {"air_temperature": "Cel", "relative_humidity": "%", "barometric_pressure": "hPa",
                 "voc_gas_resistance": "Ohm"}
        keys = {"air_temperature": "temperature_c", "relative_humidity": "relative_humidity_pct",
                "barometric_pressure": "pressure_hpa", "voc_gas_resistance": "gas_resistance_ohm"}
        for frame, r in zip(real_frames(), self.results):
            for m in r.measurements:
                prop = m.payload["observed_property"]
                self.assertEqual(m.payload["unit"], units[prop])
                self.assertEqual(m.payload["value"], frame["payload"][keys[prop]])

    def test_all_object_ids_are_distinct(self):
        ids = [r.acquisition.object_id for r in self.results]
        ids += [m.object_id for r in self.results for m in r.measurements]
        self.assertEqual(len(ids), 55)
        self.assertEqual(len(set(ids)), 55)

    def test_frame_ids_stay_unique_across_the_recorded_reboot(self):
        sessions = {f["source_session_id"] for f in real_frames()}
        self.assertEqual(len(sessions), 2, "fixture should contain a node reboot")
        frame_ids = [r.acquisition_frame_id for r in self.results]
        self.assertEqual(len(frame_ids), len(set(frame_ids)))

    def test_shared_capture_and_receipt_time_within_an_acquisition(self):
        for frame, r in zip(real_frames(), self.results):
            receipt = datetime.fromisoformat(frame["receipt_time"])
            expected_capture = receipt - timedelta(milliseconds=frame["source_latency_ms"])
            for obj in [r.acquisition, *r.measurements]:
                self.assertEqual(obj.time_context.receipt_time, receipt)
                self.assertEqual(obj.time_context.source_capture_time, expected_capture)
                self.assertTrue(obj.payload["capture_time_origin"].startswith("estimated:"))

    def test_sensor_uid_is_resolved_from_the_registry_not_the_wire(self):
        for frame, r in zip(real_frames(), self.results):
            self.assertNotIn("sensor_uid", frame)
            self.assertNotIn("sensor_uid", frame["payload"])
            for obj in [r.acquisition, *r.measurements]:
                self.assertEqual(obj.payload["sensor_uid"], "sar-sensor-3fb0045c-d18d-4ef9-8835-b91e8cd87446")


class PrototypeThroughL1(unittest.TestCase):
    """Acquisition and measurement Observations pass the shared L1 stage unchanged in meaning."""

    @classmethod
    def setUpClass(cls):
        registry = load_registry(REGISTRY)
        cls.results = [ingest_frame(f, registry) for f in real_frames()]
        cls.inputs = [o for r in cls.results for o in [r.acquisition, *r.measurements]]
        cls.l1 = L1AcquisitionStage(ingest_node_id="ingest_test").process(list(cls.inputs))

    def test_l1_accepts_every_observation(self):
        self.assertEqual(self.l1.status, StageStatus.OK)
        self.assertEqual(len(self.l1.output_objects), 55)

    def test_l1_keeps_identity_timing_and_values(self):
        for before, after in zip(self.inputs, self.l1.output_objects):
            self.assertEqual(after.source_id, before.source_id)
            self.assertEqual(after.provenance.parent_object_ids, [before.object_id])
            self.assertEqual(after.provenance.source_native_id, before.provenance.source_native_id)
            self.assertEqual(after.time_context.source_capture_time, before.time_context.source_capture_time)
            self.assertEqual(after.time_context.receipt_time, before.time_context.receipt_time)
            self.assertEqual(after.payload["ingest_node_id"], "ingest_test")
            if before.payload["observation_role"] == "measurement":
                self.assertEqual(after.payload["value"], before.payload["value"])

    def test_measurements_can_be_regrouped_into_their_reading_set_after_l1(self):
        groups: dict[str, set[str]] = {}
        for obj in self.l1.output_objects:
            if obj.payload["observation_role"] == "measurement":
                groups.setdefault(obj.payload["acquisition_frame_id"], set()).add(obj.payload["observed_property"])
        self.assertEqual(len(groups), 11)
        for props in groups.values():
            self.assertEqual(props, PROPERTIES)

    def test_run_through_l1_helper(self):
        self.assertEqual(len(run_through_l1(self.results)), 55)


class PrototypeEdgeCases(unittest.TestCase):
    """Synthetic edits of a real frame for cases the recording does not contain."""

    def setUp(self):
        self.registry = load_registry(REGISTRY)
        self.frame = real_frames()[0]

    def test_unstable_gas_heater_invalidates_only_the_gas_measurement(self):
        r = ingest_frame(synthetic(self.frame, payload={"gas_heater_stable": False}), self.registry)
        quality = {m.payload["observed_property"]: m.quality_status for m in r.measurements}
        self.assertEqual(quality.pop("voc_gas_resistance"), "invalid")
        self.assertEqual(set(quality.values()), {"raw_capture"})

    def test_missing_measurement_is_reported_and_others_still_map(self):
        f = synthetic(self.frame)
        del f["payload"]["pressure_hpa"]
        r = ingest_frame(f, self.registry)
        self.assertEqual(len(r.measurements), 3)
        self.assertTrue(any("pressure_hpa" in i for i in r.issues))

    def test_unregistered_payload_key_is_reported_not_dropped(self):
        r = ingest_frame(synthetic(self.frame, payload={"co2_ppm": 412}), self.registry)
        self.assertTrue(any("co2_ppm" in i for i in r.issues))
        self.assertEqual(r.acquisition.payload["co2_ppm"], 412)
        self.assertEqual(len(r.measurements), 4)

    def test_unregistered_source_is_refused(self):
        with self.assertRaises(IngressError):
            ingest_frame(synthetic(self.frame, source_id="bme680_99"), self.registry)

    def test_missing_base_field_is_refused(self):
        f = synthetic(self.frame)
        del f["frame_index"]
        with self.assertRaises(IngressError):
            ingest_frame(f, self.registry)

    def test_missing_session_falls_back_and_says_so(self):
        f = synthetic(self.frame)
        del f["source_session_id"]
        r = ingest_frame(f, self.registry)
        self.assertEqual(r.acquisition_frame_id, "esp32_env_01:0")
        self.assertTrue(any("restart" in i for i in r.issues))

    def test_same_property_can_be_compared_across_two_devices(self):
        """A second, hypothetical BME680 on another node (synthetic registry entry)."""
        reg1 = self.registry[("esp32_env_01", "bme680_01")]
        reg2 = SensorRegistration(
            sensor_uid=f"sar-sensor-{uuid.uuid4()}", sensor_model=reg1.sensor_model,
            source_node_id="esp32_env_02", local_source_id="bme680_02", modality="environmental",
            profile_doc="D01.02.06", calibration_ref=None, lifecycle_status="proposed",
            streams=tuple(StreamMapping(s.source_id.replace("bme680_01", "bme680_02"), s.observed_property,
                                        s.payload_key, s.unit, s.valid_when) for s in reg1.streams),
        )
        registry = {**self.registry, ("esp32_env_02", "bme680_02"): reg2}
        other = synthetic(self.frame, source_node_id="esp32_env_02", source_id="bme680_02",
                          payload={"temperature_c": 24.0})
        both = [ingest_frame(self.frame, registry), ingest_frame(other, registry)]
        temps = [m for r in both for m in r.measurements if m.payload["observed_property"] == "air_temperature"]
        self.assertEqual(len(temps), 2)
        self.assertEqual({t.payload["unit"] for t in temps}, {"Cel"})
        self.assertEqual(len({t.payload["sensor_uid"] for t in temps}), 2)
        self.assertEqual(len({t.source_id for t in temps}), 2)


class Issue22CandidateChecks(unittest.TestCase):
    """The example registry against the Issue 22 V2 candidate rules."""

    def test_sensor_uid_format(self):
        for reg in load_registry(REGISTRY).values():
            m = re.fullmatch(r"sar-sensor-([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})", reg.sensor_uid)
            self.assertIsNotNone(m, reg.sensor_uid)
            self.assertEqual(uuid.UUID(m.group(1)).version, 4)

    def test_one_sensor_uid_and_one_source_id_per_property(self):
        """UID-03: one inseparable multi-property unit has one Sensor UID and a source ID per property."""
        reg = load_registry(REGISTRY)[("esp32_env_01", "bme680_01")]
        self.assertEqual(len(reg.streams), 4)
        self.assertEqual(len({s.source_id for s in reg.streams}), 4)

    def test_registry_is_example_only(self):
        data = json.loads(REGISTRY.read_text(encoding="utf-8"))
        self.assertTrue(data["example_only"])


class FindingsInCurrentSarCore(unittest.TestCase):
    """Current sar_core behavior exposed by this prototype (see the report, section 6)."""

    def test_F1_edge_frame_requires_audio_fields(self):
        with self.assertRaises(TypeError):
            EdgeObservationFrame(source_node_id="n", source_id="s", modality="environmental",  # type: ignore[call-arg]
                                 frame_index=0, payload={})

    def test_F2_fallback_frame_id_repeats_after_a_node_reboot(self):
        def obs(session_id: str):
            frame = EdgeObservationFrame(source_node_id="esp32_env_01", source_id="bme680_01",
                                         modality="environmental", encoding="json", sample_rate_hz=0,
                                         channel_count=1, frame_index=0, payload={"source_session_id": session_id})
            return observation_from_edge_frame(frame)
        a, b = obs("52a16a34"), obs("ad68a20e")
        self.assertEqual(a.provenance.source_native_id, b.provenance.source_native_id)

    def test_F3_l1_backfills_capture_time_from_processing_time_not_receipt_time(self):
        receipt = datetime(2026, 11, 11, 4, 40, 23, tzinfo=timezone.utc)
        obs = Observation(source_id="s", payload={"source_latency_ms": 369},
                          time_context=TimeContext(receipt_time=receipt))
        out = L1AcquisitionStage().process([obs]).output_objects[0]
        d01_02_expected = receipt - timedelta(milliseconds=369)
        self.assertNotEqual(out.time_context.source_capture_time, d01_02_expected)
        self.assertGreater(out.time_context.source_capture_time, receipt)

    def test_F4_payload_keys_can_override_frame_fields(self):
        frame = EdgeObservationFrame(source_node_id="esp32_env_01", source_id="bme680_01",
                                     modality="environmental", encoding="json", sample_rate_hz=0,
                                     channel_count=1, frame_index=0, payload={"modality": "audio"})
        self.assertEqual(observation_from_edge_frame(frame).payload["modality"], "audio")

    def test_F5_object_ids_are_uuid4_not_uuid7(self):
        self.assertEqual(uuid.UUID(generate_object_id()).version, 4)


if __name__ == "__main__":
    unittest.main()
