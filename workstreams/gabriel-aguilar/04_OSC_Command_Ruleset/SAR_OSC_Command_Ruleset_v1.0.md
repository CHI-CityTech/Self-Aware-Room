# SAR OSC Command Ruleset, Version 1.0

Gabriel A. Aguilar, Center for Holistic Integration, Self-Aware Room. December 2026. Status: proposed for review.

This replaces the draft OSC library (v0.1). It builds on the Statement of Work's namespace sketch and follows the [SAR General Computational Pipeline Specification](../../../docs/computational/D01.01_SAR_General_Computational_Pipeline_Spec_V1.1_2026-07-27.md) and the [Environmental Streaming Profile](../../../docs/computational/D01.02.06_SAR_Environmental_Streaming_Profile_V1_2026-11-09.md).

Almost everything in the Self-Aware Room passes messages: the QLab loop, Aquila, the projection patches, the sensor nodes and the Semantic Engine. If each one invents its own addresses, none of them can be reused, and no one can tell from a message alone where it is going or what it will change. The ruleset fixes that. Every SAR address is a set of **flags** that route the message to exactly one value, followed by an **index** that picks the slot, and the message's argument is what that value becomes. Reading an address left to right narrows it the way a stage manager narrows a call: which department, which board, which channel, what to do, and which one.

**Address grammar**

```
/sar/<system>/<software>/<process>/<action>/<index>   <arguments>

/sar/video/td/clipswitch/select/0   2
  system   video        the SAR system the value belongs to
  software td           the program that owns the value
  process  clipswitch   the component inside that program
  action   select       what to do, from a closed list
  index    0            which slot; 0 = the first or only one
  argument 2            the value to apply (clip 2)
```


### 1 The flags

**System** is the first flag and matches the SAR computational pipeline, so an address also says which layer it belongs to. Observations, interpretations and actions never share a system, which keeps the pipeline's rule that a sensor reports, the Semantic Engine interprets, and only an authorized layer acts (SAR General Computational Pipeline Specification, Section 3).

**Table 1.** *System flags.*

| System | Carries | Pipeline layer and BBS domain |
|---|---|---|
| sensor | Raw and locally normalized observations from nodes and cameras | L0 to L2; physical |
| semantic | Transcripts in; states, classifications and confidence out | L3 to L4A; conceptual |
| show | Cues, show state and operator commands | L4B to L5A; policy and orchestration |
| video | Projection, playback, mapping and video routing | L5B output; virtual onto physical |
| audio | Playback, levels and routing | L5B output |
| light | Fixtures, DMX, Art-Net and sACN | L5B output |
| sys | Heartbeats, health, faults, modes, overrides and logging | O1 and cross-cutting control |

**Software** names the program that owns the value, from a registry: td (TouchDesigner), qlab, aquila, engine (the Semantic Engine), esp32 (sensor nodes), unreal, agora and eos. The reserved word any reaches every program in that system. **Process** names the component inside it in lowercase words joined by underscores, such as clipswitch, mapper, caption, transcript or env01. A new program or process joins by being added to the library with its entries, never by being used first.


### 2 Actions and arguments

**Table 2.** *The closed action set.*

| Action | Meaning | Arguments |
|---|---|---|
| set | Write a value | One value (int, float or string) in the declared type and range |
| select | Choose one option | One int: the option number |
| go, stop, pause | Run, halt or hold | None, or 1 |
| toggle | Turn on or off | One int: 1 on, 0 off |
| reset | Return to the declared default | None |
| get | Ask for the current value | None; the owner answers with report |
| report | Publish an observation or current value | Value, then a timestamp in seconds; semantic reports add a confidence from 0 to 1 |
| ack | Confirm a command was applied | The value actually applied |
| heartbeat | Prove the sender is alive | One int counter, once a second |
| fault | Report an error | One int code and a short string |

The **index** is the last segment and is always a whole number from 0, or the reserved word all for stop, reset and toggle. It points at one value: clip slot, cue number, DMX channel, projector, or the measurement on a sensor. Where a process has only one value, the index is 0.


### 3 Rules

1. **Shape.** Exactly six segments after the slash, lowercase letters, numbers and underscores only. A receiver checks every address against the pattern below and rejects anything else instead of guessing.
2. **Direction.** Commands (set, select, go, stop, pause, toggle, reset, get) name the program that will change. Reports, acks, heartbeats and faults name the program that is speaking. Either way, the address names whoever owns the value.
3. **Acknowledge everything.** Every command is answered on the same path with the action ack and the value actually applied, within 250 milliseconds, the way Test 03 answered QLab. No ack means the command did not land.
4. **Never guess a value.** A wrong type or an out-of-range value is refused: the receiver holds the last good value and sends a fault. It never silently falls back to zero.
5. **Stale data is flagged, not dropped.** Every streamed report declares its rate. After three missed periods the receiver marks the value stale, keeps the last good one and reports it under sys.
6. **Interpretation is not action.** The semantic system may only report. Turning a semantic state into a cue goes through show, where policy and the operator decide, so the room never acts on a guess it has not been allowed to act on.
7. **Authority in a show.** When /sar/sys/any/mode/set/0 is "show", only qlab and the operator (aquila) may send show and output commands. Rehearsal and test modes open them to other senders.
8. **Translate at the boundary.** QLab only understands its own /cue/ commands, so the program that talks to QLab translates: /sar/show/qlab/cue/go/12 becomes /cue/12/start. Nothing inside SAR ever sends raw /cue/ addresses.
9. **One transport.** UDP on the dedicated show subnet (192.168.10.0/24, no gateway). Default ports: TouchDesigner 7000, QLab 53000 with replies on 53001, Aquila 8000.
10. **Versioned.** Each program reports the ruleset version it follows on /sar/sys/<software>/library/report/0, starting at "1.0".

**Validation pattern**

```
^/sar/(video|audio|light|sensor|semantic|show|sys)/[a-z][a-z0-9_]*/
[a-z][a-z0-9_]*/(set|select|go|stop|pause|toggle|get|report|ack|
heartbeat|fault|reset)/([0-9]+|all)$
```


### 4 Starter library

**Table 3.** *First entries in the SAR OSC library.*

| Address | Arguments | Purpose and status |
|---|---|---|
| /sar/video/td/clipswitch/select/0 | int 0 to 3 | Select the clip on TouchDesigner's switcher. Tested in Tests 01 and 03 under its earlier name, /sar/media/clip/index, which is now retired. |
| /sar/video/td/clipswitch/ack/0 | int | TouchDesigner confirms the clip it switched to (Test 03). |
| /sar/show/qlab/cue/go/<n> | none | Fire QLab cue n; translated to /cue/<n>/start (Test 02). |
| /sar/show/qlab/memo/set/<n> | string | Write the name of QLab cue n; translated to /cue/<n>/name (Test 03). |
| /sar/video/td/ndiout/toggle/0 | int 0 or 1 | Publish TouchDesigner's output over NDI (Test 04 setup). Proposed. |
| /sar/sensor/esp32/env01/report/<i> | float, seconds | Environmental node readings by index: 0 temperature_c, 1 relative_humidity_pct, 2 pressure, 3 gas resistance, following the Environmental Streaming Profile. Proposed. |
| /sar/semantic/engine/transcript/report/0 | string, seconds, confidence | Speech as text from Aquila.Caption or the engine's own transcriber; an observation, not a meaning. Proposed. |
| /sar/semantic/engine/state/report/<i> | string, seconds, confidence | The engine's interpretation in slot i, or "indeterminate". Proposed. |
| /sar/light/aquila/dmx/set/<ch> | int 0 to 255 | Set a DMX channel through Aquila.ControlHub. Proposed. |
| /sar/sys/<software>/main/heartbeat/0 | int counter | One per second from every program; three missed beats mark it gone. Proposed. |
| /sar/sys/any/mode/set/0 | string | show, rehearsal or test (rule 7). Proposed. |

**Status.** The grammar, the rules and the starter library are written down here for the first time, as version 1.0 for the Center to review. Only the clip-select path has been tested end to end, and under its earlier name. The validation pattern was checked against the entries above. Aquila ControlHub's monitor has shown receiving test messages in the new form. Heartbeat timing, the authority rule and the stale-data rule still need a test with a real sensor.
