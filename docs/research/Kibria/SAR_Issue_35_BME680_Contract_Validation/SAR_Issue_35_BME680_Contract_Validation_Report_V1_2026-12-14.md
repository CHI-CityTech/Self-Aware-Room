# SAR Issue 35: BME680 Contract Validation Report

Author: Jabber Bin Kibria
Date: 2026-12-14
Status: For review. This is a prototype to test the proposals, not a final SAR rule.
Issue: [#35](https://github.com/CHI-CityTech/Self-Aware-Room/issues/35)
Related: [#22](https://github.com/CHI-CityTech/Self-Aware-Room/issues/22) (IDs), [#23](https://github.com/CHI-CityTech/Self-Aware-Room/issues/23) (object model), [#26](https://github.com/CHI-CityTech/Self-Aware-Room/issues/26) (environmental profile), [#31](https://github.com/CHI-CityTech/Self-Aware-Room/issues/31) (streams and Observations), [#33](https://github.com/CHI-CityTech/Self-Aware-Room/issues/33) (importing sar_core)

## 1. What this is about

The team has two proposals for how sensor data should be organized:

- **#22** says how to name things: every physical sensor gets a permanent ID, and every kind of reading it produces gets its own stream ID.
- **#23** says what a data record looks like: the shared `DataObject` / `Observation` classes.

Issue 35 asks: do these still work for a sensor that gives **four readings at once**? The BME680 node sends temperature, humidity, pressure and gas in one message every time something changes.

## 2. What I used

- **Real data:** 11 messages recorded from the sensor node on 2026-11-11. The node rebooted once in the middle of the recording, which turned out to be useful.
- **The team's shared code:** `sar_core` (the `Observation`, `Provenance`, `TimeContext` and `EdgeObservationFrame` classes, and the L1 stage). No new data classes were made.
- **A registry file:** a small JSON file that says which sensor is which and what each reading means (stream ID, unit). It holds example values, not official IDs.

| File | What it is |
|---|---|
| `src/sar_apps/multi_property_ingress_prototype.py` | the prototype code |
| `tests/test_multi_property_ingress_prototype.py` | 28 tests, all passing |
| `tests/fixtures/bme680/recorded_frames_2026-11-11.jsonl` | the real recorded messages |
| `tests/fixtures/bme680/registry_example.json` | the example registry |
| `field_disposition_crosswalk.csv` (this folder) | table of 47 fields and where each one belongs |

## 3. The choice: one message becomes five records

The ESP32 still sends **one** JSON message per reading. Nothing on the sensor side changed. When the message arrives at the computer, the prototype turns it into five records:

```
one message from the ESP32
   │
   ├── 1 acquisition record: the whole reading, kept as it arrived
   │
   ├── temperature record   25.1 Cel
   ├── humidity record      43.2 %
   ├── pressure record      1008.0 hPa
   └── gas record           87374 Ohm
```

- Each of the four measurement records has its **own stream ID**, as #22 asks.
- Each one **points back** to the acquisition record, so the four readings can always be grouped back together.
- All five share the **same timestamp**.

**Why:** each reading can be used on its own (for example, just temperature), and we still know which readings were taken together. If the gas reading is bad (the gas heater wasn't ready), only the gas record is marked invalid; the other three stay good.

**Other options I considered:**

| Option | Why I did not pick it |
|---|---|
| Keep it as one record with four numbers | Readings can't be used separately, and one bad value spoils the whole record. Doesn't match #22's one ID per reading. |
| Make the ESP32 send four separate messages | Needs a firmware change and four times as many messages, and the "taken together" link gets lost. |
| Four records without the acquisition record | No single place to keep the facts about the whole reading (event type, session, settings). |

## 4. Answers to the four questions in #35

**1. One record or four?**
Both, in a way: one acquisition record for the full reading, plus four measurement records (section 3).

**2. How do the IDs connect?**

| ID | Example | What it identifies | Where it comes from |
|---|---|---|---|
| sensor ID (`sensor_uid`) | `sar-sensor-3fb0045c-...` | the physical BME680 board | registry |
| node ID (`source_node_id`) | `esp32_env_01` | the ESP32 | sent by the ESP32 |
| device source ID | `bme680_01` | the sensor, as the ESP32 names it | sent by the ESP32 |
| stream ID (one per reading) | `bme680_01.temperature` | one kind of reading from one sensor | registry |
| reading ID | `esp32_env_01:52a16a34:0` | one message: node + boot session + message number | built when the message arrives |
| record ID (`object_id`) | a random UUID | one record | generated |

**3. What must the ESP32 send, and what can be looked up?**

- **The ESP32 must send:** the four values, the gas heater flag, the event type, its IDs, the message number, the boot session ID and the delay time.
- **Looked up from the registry:** the sensor ID, the stream IDs, units, sensor model, profile, and settings like thresholds and intervals.
- **Added on the computer:** record IDs, timestamps, quality marks and the links between records.

The full list is in `field_disposition_crosswalk.csv`.

**4. Can readings be used separately but stay linked?**
Yes. The tests show a bad gas reading doesn't affect the other three, that the readings can be regrouped after the L1 stage, and that the same kind of reading can be compared between two sensors.

## 5. Results

- 11 messages became 55 records (11 acquisition + 44 measurement), and all 55 passed the team's L1 stage.
- Every record ID and every reading ID is unique, even across the reboot.
- 28 tests pass.

## 6. Problems found in the team's current code (`sar_core`)

| # | Problem | Why it matters for the BME680 |
|---|---|---|
| F1 | The frame class requires audio fields (`encoding`, `sample_rate_hz`, `channel_count`) for every sensor. | Fake values have to be filled in for a non-audio sensor. |
| F2 | When the message has no ID, the code builds one from node + message number. The message number restarts at 0 after a reboot. | Message IDs repeat after every reboot. The prototype adds the boot session ID to fix this. |
| F3 | The L1 stage works out the capture time from the wrong clock (processing time instead of arrival time). | Replayed data gets wrong times. The prototype sets the time itself when the message arrives. |
| F4 | Values inside the payload can overwrite the message's own fields. | A badly named payload field could silently change the sensor type. |
| F5 | Record IDs use UUID version 4, but the design document D02.01 asks for version 7. | Not a problem for this test, just doesn't match the document. |

Each of these has a test that shows the current behavior.

## 7. Where the #22 ID proposal doesn't fit yet

1. **It fits well overall:** one sensor ID with four stream IDs is exactly #22's example of a module that measures several things.
2. **Main mismatch:** the shared contract (D01.02) allows one `source_id` per message, and #22 wants one stream ID per kind of reading. A BME680 message has four kinds of reading, so the message can only carry a device-level ID. The stream IDs are assigned on the computer from the registry.
3. **Replacing the board:** #22 gives a replaced sensor new IDs, but the ESP32 keeps sending the same name. The registry would need to know which board was installed at which time.
4. **Reboots:** the ESP32 already sends a random boot session ID. This is the "restart-safe" ID #22 said it would decide later.
5. **Calibration** is kept out of the IDs, as #22 says.

## 8. Where the #23 object model doesn't fit yet

1. **It mostly works:** the existing classes were enough, with no new class needed for the BME680.
2. **No field for the record's role:** there is nowhere to say "this is the full reading" vs "this is one measurement", so the prototype writes it inside the payload for now.
3. **No version field:** nothing records which version of the profile or data format a record follows.
4. **Quality values aren't standard:** `quality_status` is free text with no agreed list of values.
5. **Error handling:** the prototype refuses messages it can't use at all (unknown sensor, missing required field) and marks problems in messages it can partly use. This is offered as one way to handle errors.

## 9. Suggestions for the environmental profile (#26)

1. Make the boot session ID required.
2. Send fixed settings (thresholds, intervals, sensor model) only in the first message after startup, not in every message.
3. Decide on a standard way to write units.

## 10. For the #31 decision table (BME680 only)

| Thing | BME680 example | Its ID |
|---|---|---|
| Physical device | the BME680 board | sensor ID |
| Kind of reading | temperature, humidity, pressure, gas | observed property |
| Stream | `bme680_01.temperature` and three others | stream ID |
| Record | 1 acquisition + 4 measurements per message | record ID |
| Calibration / profile | none yet / D01.02.06 | registry |

This covers only the BME680. #31 also needs other sensors (BNO055, microphones, keyboard).

## 11. Decisions needed from the team

1. Is "one message becomes five records" acceptable, or should the ESP32 send four separate messages?
2. Can one message carry several streams under one device ID?
3. Should the record's role (full reading vs measurement) be a proper field in the object model?
4. Should the boot session ID become part of the message ID, and be required?
5. Should the shared code be fixed for F1 (audio fields) and F3 (capture time)?
6. What standard should be used for units and quality values?
7. Where will the sensor registry live, and who looks after it?

## 12. Limitations

- Only one sensor and 11 recorded messages. The "gas heater not ready" case isn't in the recording, so it was tested with an edited copy of a real message.
- The registry is a JSON file, not a real registry system.
- The later stages (L2 to L5) are still placeholders, so passing them doesn't prove much.

## 13. How to run it

From the repository root, with Python 3.10 or newer (the Mac's built-in Python 3.9 can't run `sar_core`):

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m sar_apps.multi_property_ingress_prototype --out runtime/data
```

The first runs the 28 tests. The second prints each reading and saves the records to `runtime/data/issue35_l1_observations.jsonl`, which git ignores.
