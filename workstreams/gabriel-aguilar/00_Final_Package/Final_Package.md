# SAR Systems Integration Practicum: Final Internship Package

*What I built, where it stands, what is still open, and what the next student should do*

**Gabriel A. Aguilar**, Center for Holistic Integration (CHI), Self-Aware Room (SAR); CUNY New York City College of Technology, Brooklyn, NY. Faculty Supervisor: Dr. David B. Smith. Fall 2026.

December 20, 2026

**Abstract.** This package is the final record of my Fall 2026 internship with the Center for Holistic Integration. The Statement of Work asked me to help the Self-Aware Room move from one-off connections toward shared, documented infrastructure, and to finish with a single package describing the work completed, its status, its limitations and the next steps. That is what this document is. The strongest result is a tested, documented control loop between QLab and TouchDesigner: four integration tests that take a single GO from a cue, to a clip change, to a picture returned over NDI, to an acknowledgment, all on one Ethernet cable. Around that loop I wrote the SAR OSC Command Ruleset, a six-part address grammar in which flags route every message to exactly one value and a final index selects the slot; built Aquila, a local operator and production environment with captions, signal routing, body tracking and projection mapping; researched how the Semantic Engine should receive language; ran Xenoculture, a simulation of how meaning forms in a system nobody has defined for it; and, at Dr. Smith's request, built the first working version of Agora, a hybrid classroom that applies Balanced Blended Space to teaching. Screenshots of each piece are in the body. My journals record 128 hours against the 120 required, and my real time in the lab was well beyond that. The sensor integration standard and the live Semantic Engine link are the least developed parts of my work, and I say so plainly in Sections 2 and 12.

**Keywords:** Self-Aware Room, Systems Integration, OSC, TouchDesigner, QLab, NDI, Show Control, Aquila, Agora, Balanced Blended Space, Xenoculture, Technical Documentation

The typeset version with the attached reports is [Aguilar_CHI_Internship_Final_Package.pdf](Aguilar_CHI_Internship_Final_Package.pdf).

## 1. Introduction

The Self-Aware Room is meant to sense the people inside it and answer them in real time. Before it can do that, its parts have to be able to talk to each other: sensors to TouchDesigner, TouchDesigner to the Semantic Engine, and everything to the show-control systems that run a performance. The Statement of Work framed it as a practicum in systems integration, with a second emphasis on standardization, so that devices built by different students could join the room as modules instead of as isolated prototypes (Statement of Work, Sections 1 and 3).

Before the internship, during the summer CHI fellowship (July 15 to August 13, 2026), where I set up the room's first TouchDesigner media server, KantanMapper projection mapping and OSC messaging, and documented them in *The Self-Aware Room: A Technical Report and Reproducible Reference*. That fellowship is separate from this internship and its hours are not counted here. Its patches were extended during the internship (Section 4).

The internship produced three kinds of work. The first is infrastructure that SAR can use now: the QLab and TouchDesigner loop and its four reports. The second is tooling that serves SAR and the Center's other projects: Aquila and Agora. The third is research and standards the next student needs before they connect anything: the SAR OSC Command Ruleset, the Semantic Engine notes, Xenoculture and the documentation standard. Section 2 maps all of it against the Statement of Work.

**Table 1.** *Package at a glance.*

| Item | Detail |
|---|---|
| Intern | Gabriel A. Aguilar, BTech in Emerging Media Technologies, CUNY New York City College of Technology |
| Supervisor | Dr. David B. Smith, Department of Entertainment Technology |
| Organization and project | Center for Holistic Integration (CHI); Self-Aware Room (SAR) |
| Term | Fall 2026 |
| Hours | 128 recorded in fifteen journals, against 120 required (Section 13, Appendix A) |
| Main repository | github.com/CHI-CityTech/Self-Aware-Room (Tests 01 to 04 as V02.01 to V02.04 in system/video/) |
| Other repositories | github.com/UbiquitousGabriel/Aquila and github.com/UbiquitousGabriel/Agora (private; access on request) |


## 2. Work Completed, Mapped to the Statement of Work

The Statement of Work lists six workstreams, a test harness and a documentation standard, and states that not every category is required (Section 14). Table 2 gives the status of each. *Delivered* means it exists, was tested and is documented. *Partial* means real work exists but is not finished or not tested on hardware. *Not reached* means I planned or researched it but did not build it.

**Table 2.** *Workstreams against delivered work.*

| Statement of Work item | What I did | Evidence | Status |
|---|---|---|---|
| E. TouchDesigner-QLab Signal Flow | QLab cues select TouchDesigner clips over OSC; TouchDesigner fires QLab cues back; an automatic acknowledgment closes the loop; TouchDesigner video returns to a QLab Camera cue over NDI. | Section 3; Tests 01 to 04 (Appendix C); repo V02.01 to V02.04; Journals 1, 2 | Delivered |
| D. SAR OSC Communication Library | The SAR OSC Command Ruleset v1.0: a six-part address grammar, a closed set of actions, value, acknowledgment, fault and authority rules, and a starter library. The clip-select path is tested end to end. | Section 5; Journals 2, 5, 6 | Partial (ruleset written; one path tested) |
| C. TouchDesigner Integration Layer | Extended the room's patches; fixed hard-coded media paths in PuppetMoving so it runs from any clone; researched OSCQuery and parameter exposure; inventoried the patches in the repository. | Section 4; Journals 5, 9, 13 | Partial |
| F. Semantic Engine Communication | Defined how captions and transcripts reach the engine (observation with timestamp and confidence, meaning left to the semantic system); Xenoculture research on how meaning forms. | Sections 7, 8; Journals 4, 10, 11 | Partial (design and research; no live link) |
| A. Physical Sensor Integration | Environmental planning for mounting, projector and sensor placement, cable and power; webcam body and face capture tested in a related production context; sensor addressing written into the ruleset. | Journals 7, 8; Section 5; Test 05 | Partial |
| B. SAR Sensor Integration Standard | Not written as a standard. The planning in Journal 7 and the sensor rules in Section 5 are its starting points. | Journal 7; Section 5 | Not reached |
| Integration and Test Harness | Aquila's ControlHub monitors every OSC, MIDI, Art-Net, sACN and timecode message with a live log and command line; the Test 05 reliability suite was planned. | Section 6; Aquila repo; Journals 3, 14 | Partial |
| Documentation and Repository | Four reports in the SAR repository; fifteen journals; this package; a draft CHI documentation style guide for reports, journals, naming and repositories. | Section 10; Appendices A, B, C | Delivered |
| CHI Style Guide (visual identity) | *CHI: Organizational Profile and Visual Identity Directions*: a profile of the Center from its website, GitHub organization and logo folder; five brand directions; twenty full style guides (palette, type, marks, motion, applications); koi and ink hybrids and twenty Night Lab image prompts; four concept websites built from the strongest directions. | Section 10; Figures 21 and 22 | Delivered (for the Center to choose from) |
| Agora (added by Dr. Smith) | Working first version of the hybrid classroom, brand system and 70+ asset prompts, precedent research, schedule and funding plan. | Section 9; Agora repo; Journal 15 | Delivered (M0) |


## 3. TouchDesigner and QLab: The Control Loop

The Virtual Puppet production in the Blended Shadow Puppet Theatre already runs on QLab, and SAR's media runs in TouchDesigner, so the two programs needed a reliable way to hand control back and forth. I tested it in four steps, each one adding a single new path, over a direct Ethernet link between a Mac running QLab 5 (192.168.10.10) and a Windows PC running TouchDesigner (192.168.10.20). Wi-Fi stayed on a separate subnet the whole time without interfering.

**Table 3.** *The four integration tests.*

| Test | Path | What it proved | Result |
|---|---|---|---|
| 01 | QLab to TouchDesigner (OSC) | Four Network cues send an integer on /sar/media/clip/index to port 7000; a Switch TOP selects the matching clip. Ten consecutive messages, none lost or out of order. | Pass |
| 02 | TouchDesigner to QLab (OSC) | A Python call from TouchDesigner starts a QLab cue with /cue/ACK/start on port 53000. Showed that QLab ignores OSC until View is enabled before Edit. | Pass |
| 03 | Automatic acknowledgment | A callback on TouchDesigner's OSC In DAT answers every clip index by renaming a QLab Memo cue (/cue/ACK/name, e.g. "TD got clip 0"). No operator in the middle. | Pass |
| 04 | TouchDesigner video into QLab (NDI) | NDI Out TOP publishes TouchDesigner's output; a QLab Camera cue receives it at 1280 by 720 while the OSC handshake keeps working on the same cable. | Pass |

![Figure 1](figures/qlab_patch.jpg)

*Figure 1. QLab Workspace Settings, Network Outputs: the SAR-TD patch sends OSC over UDP to the TouchDesigner PC at 192.168.10.20, port 7000 (Test 01).*

![Figure 2](figures/oscin_log.jpg) ![Figure 2](figures/td_callback.jpg)

*Figure 2. Left: TouchDesigner's OSC In DAT logging consecutive /sar/media/clip/index messages with nothing lost (Test 01). Right: the receiving network, with the callbacks DAT that answers each message (Test 03).*

![Figure 3](figures/qlab_ack.jpg)

*Figure 3. The loop closed: one GO in QLab switches the clip in TouchDesigner, and TouchDesigner renames a Memo cue in QLab to "TD got clip 0" without an operator (Test 03).*

![Figure 4](figures/td_ndi.jpg) ![Figure 4](figures/qlab_ndi.jpg)

*Figure 4. Left: TouchDesigner's NDI Out TOP publishing the selected clip. Right: QLab receiving that output live in a Camera cue while the OSC cues keep working (Test 04).*

Together the four tests make one loop: a GO in QLab changes the picture in TouchDesigner, the picture comes back to QLab, and QLab is told the change landed. The issues I hit along the way are recorded in each report's issues table, including two that belong in any setup standard: QLab's OSC Access needs View checked before Edit or it silently ignores incoming messages, and multi-line Python pasted into a callbacks DAT loses its indentation, which I solved by writing the function from a single Textport command. The full reports are attached as Appendix C and live in the repository as V02.01 to V02.04.

**Limits.** Every test passed once, on one pair of machines, on one day. Latency, cable-pull recovery and long-run reliability were not measured; that is what the planned Test 05 reliability suite is for (Section 12).


## 4. TouchDesigner Patches and the Integration Layer

The room's media layer is a set of TouchDesigner patches, kept in the repository under system/video/2026 Summer/02_Patches. I built the first ones during the summer fellowship and kept working in them this fall, because every integration test above lands in one of them. Each figure in this section is one of those patches; the captions say which work was summer work and which was internship work.

![Figure 5](figures/threeway.jpg) ![Figure 5](figures/projout.jpg)

*Figure 5. Left: OSCExperimentThreeWay, a Switch TOP bank in which eight Movie File In sources are selected by an incoming OSC index (summer, the ancestor of Test 01). Right: OSCINtoProjectorOUT, a complete path from an OSC In DAT to a projector output window.*

![Figure 6](figures/kantan.jpg) ![Figure 6](figures/acrylicode.jpg)

*Figure 6. Left: three KantanMapper containers, one per projector, each with its own source and output. Right: Acrylicode, a displacement study in which noise feeds a Displace TOP through a lookup.*

![Figure 7](figures/puppet.jpg)

*Figure 7. PuppetMoving, the layered shadow puppet scene for the Blended Shadow Puppet Theatre. This fall I found its Movie File In TOPs pointing at a folder on my Desktop, so it only worked on my computer; I repointed them to relative paths (../01_Assets/ShadowPuppets/) so it now runs from any clone (Journal 9).*

Two pieces of integration-layer work came out of these patches. The first is the relative-path rule: a projection patch that only runs on the computer that built it is not infrastructure, so every TouchDesigner file now needs paths relative to its own folder (Appendix B). The second is outside control. For Aquila, QLab or any SAR service to steer TouchDesigner without hand-wiring every parameter, I researched OSCQuery, the standard that lets an application describe its own controls. TouchDesigner does not include it, and the community add-on, Manuel Mitasch's td-osc-query-server, only exposes parameters on a custom page. I wrote a do-it-yourself version (a Web Server DAT that lists parameters as JSON, and an OSC In DAT that treats the address as the operator path) but have not yet run it in our build. Exposing every parameter is not the goal; a show needs a curated set of named controls with safe ranges, which the ruleset in Section 5 defines.

**Open items.** A Window COMP in PuppetMoving (window2) points at a display that does not exist, and three patches in the repository (URCHIN_GAA, Scary Circle and Failed_Item_Display) are not yet documented.


## 5. The SAR OSC Command Ruleset

Almost everything in this package passes messages: the QLab loop, Aquila, the projection patches, the sensor nodes and the Semantic Engine. If each one invents its own addresses, none of them can be reused, and no one can tell from a message alone where it is going or what it will change. The ruleset fixes that. Every SAR address is a set of **flags** that route the message to exactly one value, followed by an **index** that picks the slot, and the message's argument is what that value becomes. Reading an address left to right narrows it the way a stage manager narrows a call: which department, which board, which channel, what to do, and which one.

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


### 5.1 The flags

**System** is the first flag and matches the SAR computational pipeline, so an address also says which layer it belongs to. Observations, interpretations and actions never share a system, which keeps the pipeline's rule that a sensor reports, the Semantic Engine interprets, and only an authorized layer acts (SAR General Computational Pipeline Specification, Section 3).

**Table 4.** *System flags.*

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


### 5.2 Actions and arguments

**Table 5.** *The closed action set.*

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


### 5.3 Rules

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


### 5.4 Starter library

**Table 6.** *First entries in the SAR OSC library.*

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

**Status.** The grammar, the rules and the starter library are written down here for the first time, as version 1.0 for the Center to review. Only the clip-select path has been tested end to end, and under its earlier name. The validation pattern was checked against the entries above. Figure 9 in Section 6 shows ControlHub's monitor receiving test messages in the new form. Heartbeat timing, the authority rule and the stale-data rule still need a test with a real sensor.


## 6. Aquila: An Operator's View of the Room

Aquila is a local desktop application, offline by default, that shows and steers what the room's media systems are doing. It also includes production tools; the monitoring and signal-routing tools are the part that belongs to this internship, as the start of the integration and test harness the Statement of Work describes.

The repository history dates the first build to September 30 through October 2, 2026 (16 commits, about 20,000 lines of JavaScript). It is built in Electron with no frameworks or build step, every tool talks through one event bus, and nothing opens to the network unless the operator turns it on. The screenshots below were taken from version 0.1 running from the repository for this package.

![Figure 8](figures/aq_home.jpg)

*Figure 8. Aquila Home: the tool launcher, display outputs, optional network screens (off by default) and OSC control on UDP port 8000.*

![Figure 9](figures/aq_controlhub.jpg)

*Figure 9. Aquila.ControlHub, the part of Aquila that serves the test harness: connections with activity lights, routes, and a live monitor. The monitor shows test messages in the ruleset's form (/sar/video/td/clipswitch/select/0) arriving over UDP.*

**Table 7.** *Aquila tools as of version 0.1.*

| Tool | What it does | Status |
|---|---|---|
| Caption | Live captions from a script or on-device speech to text, teleprompter, MIDI and OSC control, output to any display or network screen. | Built |
| ControlHub | Routes OSC, MIDI, Art-Net, sACN, MTC and LTC timecode and serial devices between every tool and outside gear, with one show clock, a live monitor and a command line. | Built; real MIDI, DMX and timecode gear not yet tested |
| MediaPipe | Body, hand and face tracking from a camera, sent to ControlHub and out as OSC. | Built; tested live on a laptop camera, October 2 |
| Map | Projection mapping and video walls: corner pin, mesh warp, masks, edge blending, test patterns, network displays. | Built; real projectors not yet tested |
| Sketch, Notes | Storyboards and scaled drafting; linked Markdown show notes. | Built |
| Blocking | Stage plan with actors and spike marks, playback and show-clock follow. | Described as built in the November 12 design document; not yet in the repository |
| Cue, Paperwork and others | A QLab-shaped cue player and show paperwork are specified; eight more tools are named only. | Planned |

![Figure 10](figures/aq_caption.jpg) ![Figure 10](figures/aq_map.jpg)

*Figure 10. Left: Aquila.Caption with a script, cue list and live preview. Right: Aquila.Map, the projection mapping tool, with displays, surfaces, masks and media.*

![Figure 11](figures/aq_mediapipe.jpg)

*Figure 11. Aquila.MediaPipe: body, hand and face tracking whose signals (people seen, positions, hands, pinch, smile, head turn) become ControlHub sources, so a camera can act as a SAR sensor.*

I also benchmarked whether Electron could carry show video before committing to it. On my laptop's RTX 5060, every 4K60 clip in H.264, HEVC, VP9 and AV1 showed 418 or 419 of 420 frames with no tearing at about 3% CPU, and H.264 and AV1 seeked to the exact frame. ProRes, HAP and DNxHR do not play, two players drift about a frame a minute (so all video follows one show clock), and audio latency is 50 to 70 ms without ASIO. The decision on record is to stay on Electron and keep video behind one media module, so a native engine can be added later if a show needs professional codecs or genlock.

For SAR, the useful parts are ControlHub as a message monitor and MediaPipe as a camera sensor that speaks OSC. The division-of-authority rule I proposed in Journal 3 is now rule 7 of the ruleset: the show's cue list stays in QLab, and Aquila is the one place that shows the state of everything.


## 7. Language and the Semantic Engine

Aquila's caption tool grows out of the closed captioning system I built at The Public Theater, and in SAR the same text is raw material for the Semantic Engine. Sunima's engine already listens through a microphone, transcribes locally and turns certain words into numbers that TouchDesigner uses to choose an image, so the two are ends of one pipeline. The Statement of Work asks us to keep observation and interpretation apart, and a transcript is an observation. So Aquila sends text with a timestamp and a confidence value on /sar/semantic/engine/transcript/report/0, and the engine alone publishes meaning on its state addresses, including the answer "indeterminate" (Section 5.4).

The open question is lateness. A caption two seconds late is harmless on a screen and a problem when it is used as a cue, which is why the ruleset requires a timestamp on every semantic report and keeps the step from meaning to action inside show, where it can be refused.

**Status.** This workstream is design and research. I did not build or test a live message link between TouchDesigner and the Semantic Engine. Section 8 is the research behind it.


## 8. Xenoculture: How Meaning Forms

The Semantic Engine has to interpret a room full of signals that nobody defined for it. Xenoculture models how meaning forms in a system that was never told what anything means. It is a multi-agent simulation of computational processes with no bodies, names or human drives. They live on a 64-cell substrate wired as a small world, hold energy, replicate, exchange symbols from an 8-symbol alphabet over channels with limited bandwidth, and carry a 12-symbol motif they make, copy and forget. Holding noise in memory costs energy. Culture is measured and never rewarded, so whatever patterns appear belong to the agents, not to me. That is the same line the Statement of Work draws between observation and interpretation: the simulation records what the agents do, and the analysis comes later.


### 8.1 What emerged

In the first 8,000-tick run, three culture-like things appeared without being asked for: a self-defined identity boundary, signals that marked the sender's own action, and motif traditions passed sideways between unrelated processes, about 20,000 distinct motifs in all. Signals never came to refer to the environment. A second seed failed to keep its signals meaningful, which was the first sign that where a world starts matters.


### 8.2 Two origins

To test that, I ran two worlds with identical rules and different origins, seeds 2 and 7, for 100,000 ticks each (labelled a billion world-years). They diverged on 20 of 25 measures after correction, 19 with large effects, and became opposites. Seed 2 grew open and quiet: high intake, low art drive and many small kinds. Seed 7 grew closed and expressive: it let in less, made five times as much art, kept stronger dialects and produced 5.1 times as many distinct motifs. The rhythm of history did not differ: both had similar numbers of eras, no extinctions and similar inequality. An 8-seed ensemble showed both worlds are normal on their own, but their gap is larger than 96% of seed pairs. The intake gap was fixed in the first 10,000 ticks and never closed.

![Figure 12](figures/xeno_bloom.jpg)

*Figure 12. Each world's full history as a bloom: the centre is tick 0 and the edge tick 100,000; angle is the substrate cell, colour the dominant kind, and the outer band the dominant motifs. Same rules, different origin.*

![Figure 13](figures/xeno_delta.jpg)

*Figure 13. Where the two worlds differ and when: the effect size for each measure across the whole run, and by early, middle and late thirds. Blue is higher in seed 2, orange higher in seed 7.*

![Figure 14](figures/xeno_strips.jpg)

*Figure 14. History strips: eras, cultural traditions and the token each world used for feeding. Seed 2 kept one feeding word for the whole run; seed 7 changed its word six times.*


### 8.3 The mirror

I then played each world's own art back into it and compared that with no broadcast, a scrambled copy and art from an unrelated world. In both worlds, only their own art pulled their culture back toward its past and made it more regular. Neither world preferred its own art over a scrambled copy, and every other response depended on the world. Later runs gave the worlds richer media. Given songs, seed 7 invented refrains from almost nothing and sang in small ensembles, but call and response never emerged in either world. Given tiny films, seed 7 settled on flickering colour fields, and every video run held fewer processes than its control.

![Figure 15](figures/xeno_mirror.jpg)

*Figure 15. The mirror experiment in both worlds: the effect of each broadcast relative to control. Dots are individual replicates.*


### 8.4 What it means for the Semantic Engine

Three findings carry over directly to how the room should interpret what it senses.

- **Origins shape recognition.** A system that learns from one kind of event reads new events through that history. The room's interpretations therefore need a confidence value and a real way to say *I don't know*, which the ruleset now requires.
- **Meaning is hard to sustain.** In both worlds the link between signal and action peaked early and then faded. A semantic vocabulary for the room should be expected to drift and should be checked against what the room actually does.
- **A system notices its own reflection.** Played its own output, a world moved back toward its past. A room that hears its own captions or sees its own projections may do the same, so feedback paths in SAR should be logged and watched.

**Limits.** Two long runs are one contrast, block means are still autocorrelated, and "world-years" are a label with no physical meaning. The next experiment I have not run is a taste for surprise and tension instead of regularity, which could help a room notice when something new is happening.


## 9. Agora: The Learning Side of the Room

Dr. Smith asked me to build Agora as part of the Self-Aware Room's learning capabilities. It is a hybrid classroom built on one idea, *Learning comes together*: students in the room, on a laptop and on a phone share the same lecture, and the instructor cues moments the way a stage manager cues a show. It is Balanced Blended Space applied to a classroom, and in effect a Blended Reality Performance System for teaching. Every precedent I studied builds one surface (a video grid, a polling app, a lecture player); Agora builds the space those surfaces live in. The screenshots in this section were taken from the first version running from its repository, during its own end-to-end classroom test with three simulated students.

![Figure 16](figures/ag_2_prof_holding.jpg)

*Figure 16. The director console. The recorded lecture holds at a quiz cue and waits for the instructor's GO, the same cue gate a stage manager uses. Results, class pulse, roster and chat sit to the right.*

![Figure 17](figures/ag_3_phone_quiz.jpg) ![Figure 17](figures/ag_5_phone_results.jpg) ![Figure 17](figures/ag_8_phone_break.jpg)

*Figure 17. The phone companion: a quiz sent by the instructor's GO, the revealed results, and a personal break timer. Students who pair a phone answer there; a laptop-only student answers on screen.*

![Figure 18](figures/ag_1_desktop_recorded.jpg)

*Figure 18. The desktop classroom: the lecture with synchronized captions, reactions, replay, bookmarks and chat.*

![Figure 19](figures/ag_5b_projector_results.jpg)

*Figure 19. Projector mode for an in-person class: large captions, the join code and the live results. In a Self-Aware Room this is the flat first step toward a projection-mapped classroom that follows the same cue list.*

![Figure 20](figures/ag_9_study_workspace.jpg) ![Figure 20](figures/ag_10_studio_rehearsal.jpg)

*Figure 20. Left: the study workspace, with the synced transcript, highlights, vocabulary and a knowledge map. Right: Lecture Studio, a timeline for the lecture, its activities and cues, with a rehearsal of both devices.*

**Table 8.** *Agora deliverables.*

| Deliverable | What it is |
|---|---|
| Working first version (M0) | Monorepo with an orchestration engine, director console, desktop classroom, phone companion (web and native), and a local relay so it runs with no accounts. The defining loop works and is tested end to end. Engine tests, 36 database permission tests and continuous integration are in place. |
| Classroom features | Questions with upvotes and a queue, raised hands, polls, reactions, comprehension signals, quizzes, breaks, presence states that never score a student, a study workspace, a projector mode and Transcript Runner, an optional, unscored game that runs along the live transcript. |
| Brand system and asset library | The *Learning comes together* brand guide turned into more than 70 copy-ready image prompts (logo system, a 54-icon set, shape language, illustrations, 27 portrait and 9 abstract avatars, presence states, mockups), each with a file-naming rule and a path to a clean production file. |
| Precedent research | Comparison against video classrooms, audience-response tools, lecture capture and caption and study tools, with the risks and what to borrow. |
| Schedule and funding | Four gated phases from January 2027 to June 2028, ending in a spatial phase where the lecture timeline outputs OSC and timecode so SAR, TouchDesigner or QLab follow the class; estimated at $628K to $1.03M over 18 months with a funded team, or $80K to $150K on a lean path. |

**Status.** Live video, live captions from a speech service and accounts wait on paid services (LiveKit, a speech-to-text provider, Supabase), so the current version runs on recorded lectures and a local relay. Agora connects back to SAR in two places: its captions come from the same language layer as Aquila, and its presence states follow the rule that a student who turns their camera off is never flagged as disengaged. When its timeline speaks OSC, it will speak the ruleset in Section 5.


## 10. Documentation and Standards

The Statement of Work treats documentation as an essential responsibility. Everything I wrote for SAR uses one technical report format (series line, title block, abstract, keywords, numbered sections, captioned figures, an issues table, acknowledgments with AI disclosure, references), and four of those reports now live in the SAR repository.

In Journal 12 I started a style guide for how the Center writes, names and presents its work, and it grew into two pieces. The first is the documentation side, written down for this package as a v0.1 draft (Appendix B): report and journal formats, file and folder naming, relative paths in TouchDesigner projects and repository layout, with OSC naming now set by Section 5.

The second is the visual side, *CHI: Organizational Profile and Visual Identity Directions*. I started from what the Center already is: its website, its GitHub organization (the metaprojects and their repositories), its tools and the logos in its shared folder. From that I wrote an organizational profile and named the tension in the Center's own name: *holistic* asks for warmth and wholeness, *integration* asks for systems and precision. Five brand directions answer that tension differently, from Recursive Minimal to Lantern and Shadow. I then wrote twenty full style guides, each with a palette, type pairing, mark, pattern, motion rule and applications, followed by a family of koi and ink hybrids (the yin-yang of two koi, in black and white, moving water and lab versions) and twenty Night Lab image prompts. Four of the directions became concept websites, using text from the current CHI site so the Center can judge them as real pages.

![Figure 21](figures/chi_marks.jpg)

*Figure 21. Marks and lockups from four directions: Living Current (koi), Lantern and Shadow, Ink and Breath, and Data Garden (fractal yin-yang). These are proposals for the Center to choose from, not an adopted identity.*

![Figure 22](figures/chi_mockups.jpg)

*Figure 22. The four concept websites, each built from one brand direction. Text comes from the current CHI site.*


## 11. Related Work Outside the Internship Scope

The Statement of Work asks that culmination work not be counted automatically as internship work (Sections 2 and 15). Integration Test 05 and Technical Report 06 were written for my culmination, *Transposition of the Stage; The Digitization of Live Theater*, in which I perform Mark Antony's funeral oration live as a MetaHuman in a reconstructed Roman Senate. I include them in Appendix C because two pieces are general enough for SAR: driving a performer from two ordinary webcams at once (face through Live Link Hub, body through MediaPipe4U) at about 70 frames per second, and a measured method for fitting a heavy real-time scene into an 8 GB laptop GPU (non-transient GPU memory from 7,286 MB to 5,412 MB). The creative and production decisions in them remain culmination work.


## 12. Status, Known Issues and Limitations

The Statement of Work's assessment criteria include accurate identification of limitations and failures. This is the consolidated list.

**Table 9.** *Open issues across the internship.*

| Issue | Detail | Where |
|---|---|---|
| No reliability data | Tests 01 to 04 passed once each. Latency, cable pulls, program restarts, heartbeats and 10,000-repetition runs were planned for Test 05 and not run. | Section 3; Journal 14 |
| No sensor integration standard | Mounting, power and communications standards (Workstream B) were planned only. | Journal 7 |
| No live Semantic Engine link | Message design exists; nothing was sent to or received from the engine in a test. | Sections 7, 8 |
| Ruleset needs adoption and testing | Version 1.0 is written and its pattern checked, but only the clip-select path is tested end to end, under its earlier name. Heartbeat, authority and stale-data rules are untested. | Section 5 |
| OSCQuery scripts untested | The Web Server DAT and OSC In DAT approach was written but not run in our TouchDesigner build. | Section 4 |
| window2 display warning | A Window COMP in PuppetMoving points at a display that does not exist; must be fixed before it goes to a projector. | Section 4 |
| Undescribed patches | URCHIN_GAA, Scary Circle and Failed_Item_Display are in the repository without documentation. | Section 4 |
| Aquila on real gear | ControlHub with real MIDI, Art-Net, sACN and timecode, and Map with real projectors, are untested; Blocking is not yet pushed to the repository. | Section 6 |
| Agora services | Live video, live captions and accounts wait on paid services; a full WCAG audit is still needed. | Section 9 |


## 13. Hours

**Table 10.** *Hours by journal.*

| Journal | Statement of Work area | Hours |
|---|---|---|
| 1 | Workstreams E (TouchDesigner-QLab Signal Flow) and D (SAR OSC Communication Library) | 7 |
| 2 | Workstreams E (TouchDesigner-QLab Signal Flow) and D (SAR OSC Communication Library) | 8 |
| 3 | Workstreams E (TouchDesigner-QLab Signal Flow), C (TouchDesigner Integration Layer) and D (SAR OSC Communication Library), and the Integration and Test Harness | 8 |
| 4 | Workstreams F (Semantic Engine Communication) and E (TouchDesigner-QLab Signal Flow) | 6 |
| 5 | Workstreams C (TouchDesigner Integration Layer) and D (SAR OSC Communication Library) | 6 |
| 6 | Workstream D (SAR OSC Communication Library) | 8 |
| 7 | Workstreams B (SAR Sensor Integration Standard) and A (Physical Sensor Integration) | 7 |
| 8 | Workstreams A (Physical Sensor Integration) and C (TouchDesigner Integration Layer) | 12 |
| 9 | Workstreams C (TouchDesigner Integration Layer) and E (TouchDesigner-QLab Signal Flow), and Documentation and Repository Expectations | 6 |
| 10 | Workstream F (Semantic Engine Communication) | 10 |
| 11 | Workstream F (Semantic Engine Communication) | 9 |
| 12 | Documentation and Repository Expectations, and Workstream B (SAR Sensor Integration Standard) | 7 |
| 13 | Documentation and Repository Expectations | 12 |
| 14 | Integration and Test Harness, and Workstreams E (TouchDesigner-QLab Signal Flow) and D (SAR OSC Communication Library) | 7 |
| 15 | Documentation and Repository Expectations, Final Deliverables, and the Agora Project | 15 |
|  | **Total** (120 required) | **128** |

The fifteen journals record 128 hours, and they are a conservative count. My total time in the lab this semester was far higher than 120 hours. Much of it served more than one body of work at once, because the Statement of Work itself expects the internship, my Independent Study and my culmination to share knowledge and infrastructure (Section 2). Where a session was mainly Independent Study or culmination work, I left it out of the journals rather than claim it twice. The full journals, each ending with its hours, are Appendix A.


## 14. Recommended Next Steps

In order of priority:

1. Review and adopt the SAR OSC Command Ruleset, rename the clip-select path in the existing patches, and hold every new device and patch to it.
2. Run the Test 05 reliability suite on the QLab and TouchDesigner loop: cable pull, program restarts, heartbeats, GO-to-picture latency, and a long repetition run.
3. Write the SAR Sensor Integration Standard (Workstream B), starting from Journal 7 and the sensor rules in Section 5, and test it with the CET team's ESP32 and BME680 node.
4. Send real messages between TouchDesigner and the Semantic Engine on the semantic addresses in Section 5.4, with simulated inputs that replay recorded messages so the pipeline can be tested on a desk.
5. Use Aquila's ControlHub as the monitor in the test harness so a team can watch its own device's messages arrive before full-room integration.
6. Take Agora to its first real backend (Phase 0) and connect its lecture timeline to the room over OSC.


## Acknowledgments

Thank you to Dr. David B. Smith for supervising the internship and for asking me to build Agora; to Sunima, whose Semantic Engine work shaped Sections 7 and 8; and to the CET students and CHI collaborators whose devices and conversations are behind every standard drafted here. In keeping with the disclosure in my technical reports, I used Claude (Anthropic) as an assistant for setup, debugging, code, analysis and documentation throughout the internship, including compiling this package. The work, the decisions and the hours are mine.


## References

Aguilar, G. A. (2026). *SAR Integration Tests 01 to 04* [Technical reports]. Center for Holistic Integration, Self-Aware-Room repository, system/video/V02.01 to V02.04.

Aguilar, G. A. (2026). *The Self-Aware Room: A technical report and reproducible reference for a responsive, projection-mapped environment in TouchDesigner* [Technical report]. CHI Fellowship.

Aguilar, G. A. (2026). *Seed divergence in xenoculture: A two-world comparison* [Technical report].

Aguilar, G. A. (2026). *Aquila* (Version 0.1) [Computer software]. github.com/UbiquitousGabriel/Aquila.

Aguilar, G. A. (2026). *Agora* (Milestone M0) [Computer software]. github.com/UbiquitousGabriel/Agora.

Center for Holistic Integration. (2026). *SAR general computational pipeline specification* (Version 1.1) and *SAR environmental streaming profile* (Version 1). Self-Aware-Room repository, docs/computational.

Center for Holistic Integration. (2026). *Statement of Work: SAR Systems Integration Practicum* [Final draft]. CUNY New York City College of Technology.

Figure 53. (n.d.). *QLab 5 documentation*. https://qlab.app/docs/v5/

Derivative. (n.d.). *TouchDesigner documentation*. https://docs.derivative.ca/


## Appendices

The journals are in [../02_Journals](../02_Journals), the documentation style guide in [../10_CHI_Style_Guide](../10_CHI_Style_Guide), and the attached reports in [../03_Integration_Tests](../03_Integration_Tests) and [../11_Related_Culmination](../11_Related_Culmination).
