# CHI Internship Journals 1 to 15

Gabriel A. Aguilar, Fall 2026. The signed-off PDFs are in this folder; the text is reproduced below. The journals record 128 hours against the 120 required.

| Journal | Statement of Work area | Hours |
|---|---|---|
| [1](CHI%20Internship%20Journal%201.pdf) | Workstreams E (TouchDesigner-QLab Signal Flow) and D (SAR OSC Communication Library) | 7 |
| [2](CHI%20Internship%20Journal%202.pdf) | Workstreams E (TouchDesigner-QLab Signal Flow) and D (SAR OSC Communication Library) | 8 |
| [3](CHI%20Internship%20Journal%203.pdf) | Workstreams E (TouchDesigner-QLab Signal Flow), C (TouchDesigner Integration Layer) and D (SAR OSC Communication Library), and the Integration and Test Harness | 8 |
| [4](CHI%20Internship%20Journal%204.pdf) | Workstreams F (Semantic Engine Communication) and E (TouchDesigner-QLab Signal Flow) | 6 |
| [5](CHI%20Internship%20Journal%205.pdf) | Workstreams C (TouchDesigner Integration Layer) and D (SAR OSC Communication Library) | 6 |
| [6](CHI%20Internship%20Journal%206.pdf) | Workstream D (SAR OSC Communication Library) | 8 |
| [7](CHI%20Internship%20Journal%207.pdf) | Workstreams B (SAR Sensor Integration Standard) and A (Physical Sensor Integration) | 7 |
| [8](CHI%20Internship%20Journal%208.pdf) | Workstreams A (Physical Sensor Integration) and C (TouchDesigner Integration Layer) | 12 |
| [9](CHI%20Internship%20Journal%209.pdf) | Workstreams C (TouchDesigner Integration Layer) and E (TouchDesigner-QLab Signal Flow), and Documentation and Repository Expectations | 6 |
| [10](CHI%20Internship%20Journal%2010.pdf) | Workstream F (Semantic Engine Communication) | 10 |
| [11](CHI%20Internship%20Journal%2011.pdf) | Workstream F (Semantic Engine Communication) | 9 |
| [12](CHI%20Internship%20Journal%2012.pdf) | Documentation and Repository Expectations, and Workstream B (SAR Sensor Integration Standard) | 7 |
| [13](CHI%20Internship%20Journal%2013.pdf) | Documentation and Repository Expectations | 12 |
| [14](CHI%20Internship%20Journal%2014.pdf) | Integration and Test Harness, and Workstreams E (TouchDesigner-QLab Signal Flow) and D (SAR OSC Communication Library) | 7 |
| [15](CHI%20Internship%20Journal%2015.pdf) | Documentation and Repository Expectations, Final Deliverables, and the Agora Project | 15 |
| | **Total** | **128** |

## CHI Internship Journal 1

*Workstreams E (TouchDesigner-QLab Signal Flow) and D (SAR OSC Communication Library)*

During my first major week of working on the internship, I focused on the communication between QLAB (The pre-existing format for controlling the Virtual Puppet Theatrical Production in the CHI-Verse) and TouchDesigner (the now-standardized video server and media control integration that I contributed to the project). I configured QLAB to transmit OSC messages that controlled switcher states within TouchDesigner, which controlled which video was being displayed in a window. Once that worked, I confirmed that both paths worked independently in opposite directions and created a Python callback that received debug information from both programs. The debug information was shown both in QLab and in TouchDesigner, but TouchDesigner was easier to read, so I mostly monitored from there. I didn't love the viewport in either program, which will lead me into future work building a bespoke theatrical media controller and monitor called Aquila. This initial week of experimentation taught me a lot about pre-existing methods of communication between devices and software and also pointed out some pretty glaring weaknesses when it came to the usability of the software.

Hours: 7

## CHI Internship Journal 2

*Workstreams E (TouchDesigner-QLab Signal Flow) and D (SAR OSC Communication Library)*

Once both directions worked on their own, I spent the rest of that session getting QLab and TouchDesigner to talk to each other without me in the middle. I wrote a Python callback on TouchDesigner's OSC In DAT so that every clip index QLab sent was answered with an acknowledgment; one GO now switched the clip and renamed a QLab Memo cue to something like "TD got clip 0." The hardest part was not the network but getting correctly indented Python into the callbacks DAT, which I finally solved by writing the whole function from a single line in the Textport. After that I sent TouchDesigner's video output back into a QLab Camera cue over NDI (a protocol for sending video over an ordinary network), so a single GO now travels a full loop: a command out, a clip change, a picture back, and an acknowledgment, all on one Ethernet cable.

This matters beyond the Self-Aware Room. The Virtual Puppet production in the Blended Shadow Puppet Theatre already runs on QLab, so this loop is how its operator can cue TouchDesigner's projections and see them land without leaving QLab.

I wrote all four experiments up as SAR Integration Tests 01 to 04 and added them to the Self-Aware-Room repository. For the OSC library, my main takeaway is that QLab only understands its own commands, so anything we send under /sar/qlab/ will have to be translated into QLab's /cue/ addresses first. I also learned that a fresh QLab workspace ignores incoming OSC without any warning until View is enabled before Edit, which needs to be written into our setup standard so nobody else loses an afternoon to it.

Hours: 8

## CHI Internship Journal 3

*Workstreams E (TouchDesigner-QLab Signal Flow), C (TouchDesigner Integration Layer) and D (SAR OSC Communication Library), and the Integration and Test Harness*

Coming out of the QLab and TouchDesigner tests, I started designing Aquila, the bespoke theatrical media controller and monitor I mentioned in my first journal. Aquila answers a problem the whole Center shares: the Self-Aware Room, the Blended Shadow Puppet Theatre and the larger Blended Reality Performance System all need an operator who can see and steer what the media systems are doing, and right now that means reading raw OSC In DAT logs. I designed Aquila as a local, offline desktop application that shows the /sar/ messages coming in and going out, the current media state in TouchDesigner, and every acknowledgment, with manual control and operator override built in. That makes it the monitoring half of the integration and test harness the Scope of Work describes, since a team could watch its own device's messages arrive before full-room integration. I am building it in Electron for now, although I doubt Electron can handle media performance, so frame-accurate playback and syncing multiple outputs are the things I need to test before I settle on a media architecture. That question came up in our meetings too, because the answer decides whether Aquila is a tool for the whole room or for one laptop. It also pushed me to think about the division of authority the Scope of Work asks for. If Aquila, QLab and TouchDesigner can all fire cues, the room needs a clear rule about which one is in charge, and my current view is that the show's cue list stays in QLab while Aquila becomes the one place that shows the state of everything.

Hours: 8

## CHI Internship Journal 4

*Workstreams F (Semantic Engine Communication) and E (TouchDesigner-QLab Signal Flow)*

This week I worked on the language side of Aquila. Before CHI, I built a closed captioning system at The Public Theater, and Aquila's caption tool grows out of that: it turns live speech into text an audience can read. In the Self-Aware Room that same text is also the raw material for the Semantic Engine. Sunima's engine already listens through a microphone, transcribes speech locally, and turns certain words into numbers that TouchDesigner uses to pick an image, so Aquila and the engine are two ends of the same pipeline. The way I see it, a transcript is an observation and what the words mean is an interpretation, which is exactly the distinction the Scope of Work asks us to keep. So Aquila should send the text, with a timestamp and a confidence value, and leave the meaning to the Semantic Engine under /sar/semantic/. I also raised this in a CHI conversation, where we talked about whether the same captions could serve an audience, the room and a cue sheet at once. If this works, one language layer could serve accessibility for an audience, room awareness for SAR, and cueing for a performance at the same time. What happens when transcription is wrong or late is the question I keep returning to, because a caption that lags by two seconds is harmless on a screen and a problem when it is used as a cue.

Hours: 6

## CHI Internship Journal 5

*Workstreams C (TouchDesigner Integration Layer) and D (SAR OSC Communication Library)*

For Aquila, QLab or any SAR service to steer TouchDesigner, they need a way to reach its settings from outside without someone hand-wiring every parameter. I researched how this is normally done and found a standard, OSCQuery, which lets an application describe its own controllable parameters so other programs can discover them. TouchDesigner does not have it built in. The community add-on, Manuel Mitasch's td-osc-query-server, only exposes parameters placed on a custom parameter page, which is useful but limited. I also worked out a do-it-yourself version in which a Web Server DAT lists every operator's parameters as JSON, and an OSC In DAT treats the OSC address as the TouchDesigner path, so an address like /project1/noise1/amp with a value of 0.8 would set that exact parameter. I have not yet confirmed that these scripts run in our TouchDesigner build, and I want to test them before I recommend either route. The bigger lesson was that exposing everything is not the goal. A show needs a curated control surface of maybe 20 to 50 named controls with safe ranges. That is the same problem the SAR OSC library is solving for the whole room: agreeing on names, types and ranges before anything gets connected, so the same TouchDesigner component can serve a SAR sensor, a shadow puppet scene or an Aquila cue.

Hours: 6

## CHI Internship Journal 6

*Workstream D (SAR OSC Communication Library)*

This week I worked on turning our one-off OSC addresses into an actual library, because almost everything I am building depends on it. The QLab tests, Aquila, the TouchDesigner projection patches and the Semantic Engine link all pass messages around, and if each one invents its own addresses, none of them can be reused in the Self-Aware Room or the Blended Shadow Puppet Theatre. The first real entry came out of Test 01: /sar/media/clip/index, an integer from 0 to 3 that selects a video clip in TouchDesigner, answered by an acknowledgment that Test 03 sends back to QLab. For each entry I wrote down its type, range, source, destination and acknowledgment behavior, because the Scope of Work asks for exactly that and a name without those details is only a guess. I drafted the other branches as well: /sar/device/ for heartbeats, /sar/sensor/ for raw readings, /sar/semantic/ for Aquila's transcripts and the engine's states, and /sar/qlab/ for acknowledgments. The hardest part was agreeing on the boundaries between branches. In our meetings we kept returning to the same question of whether a value belongs to the device that produces it or the screen that displays it, and my working rule is the producer. What is still undecided is what a receiver should do when a message is missing, stale or out of range. My instinct is to hold the last good value and flag it rather than default to zero, but that has to be tested with a real sensor before it goes into the standard.

Hours: 8

## CHI Internship Journal 7

*Workstreams B (SAR Sensor Integration Standard) and A (Physical Sensor Integration)*

This week I worked on environmental planning for the Self-Aware Room. Every system I work on eventually lands in a physical room: projectors and sensors need mounting points, cables need routes, and the same space has to work for SAR experiments, shadow puppet projection and live performance. The planning covered mounting positions and framing, projector and sensor placement, cable routing and power, and I talked these through with the team, since decisions about the room affect everyone who uses it. The room put constraints on everything. The projector throw distance decides where the projector can sit, the sensors have to see the performance area without sitting in the audience's sightline, and the cables have to run where nobody trips on them during a show. For environmental sensors, such as the ESP32 and BME680 temperature and humidity node the CET team built, I suggested placing them where they read the room's conditions rather than the heat of a projector, and sending their readings to TouchDesigner over the same OSC branch as everything else. What still needs deciding is where the mounting standard lives, so that the next person installs things the same way. I think it belongs in the sensor integration work under Workstream B, next to the naming rules.

Hours: 7

## CHI Internship Journal 8

*Workstreams A (Physical Sensor Integration) and C (TouchDesigner Integration Layer)*

This week I worked on the virtual twin project, the digital Roman Senate in Unreal where I perform Mark Antony's funeral oration live as a MetaHuman. It is also a test of what the Self-Aware Room is for: a room that senses a performer and answers in real time. Body tracking from webcams and face capture are sensors in exactly the Scope of Work's sense, and the Senate itself is a digital twin of a physical stage, the same virtual-to-physical mapping that Unity-BSP explores for CHI and that the Blended Reality Performance System is built around. Working on the scene, I kept asking which parts of it another SAR production could reuse. The webcam body-tracking pathway and the face-capture setup are the strongest candidates, and so is sending performer data into TouchDesigner over OSC, since that would let a live actor drive the same patches a puppet scene uses. I also did a large amount of research on Gaussian splatting and photogrammetry for this project. Photogrammetry builds a 3D model from overlapping photographs, which is how real set pieces and props could be captured for the twin. Gaussian splatting represents a captured scene as a cloud of soft, colored points that can be rendered quickly. I compared the two against the cost of the scene's current real-time lighting, and I worked through whether a splat trained on a fixed audience viewpoint could reduce that cost without losing depth. I also looked at whether a performer could be rendered live as a splat, which the research shows is still largely at the frontier, and I brought these questions into CHI conversations about what a live piece can realistically use. I plan to document the tracking pipeline and the environment capture as separate short technical reports, so that another SAR production can use them without the Unreal scene.

Hours: 12

## CHI Internship Journal 9

*Workstreams C (TouchDesigner Integration Layer) and E (TouchDesigner-QLab Signal Flow), and Documentation and Repository Expectations*

I worked on TouchDesigner as the projection engine for the Blended Shadow Puppet Theatre. The SAR repository lists projection as one of the main pieces of infrastructure the two projects share, and my PuppetMoving patch is a small version of that: a layered shadow puppet scene in which a tiger moves across a river background toward a projector window. When I opened it again, its media was not loading. Both Movie File In TOPs were pointing at a folder on my Desktop that no longer existed, so the patch only worked on the computer where it was built. I repointed them to relative paths (../01_Assets/ShadowPuppets/) and saved it, so it now runs for anyone who clones the repository. It is a small fix, but it is exactly what keeps a projection patch from being reusable, and I think relative paths belong in our standard for every TouchDesigner file. One warning is still open: a Window COMP called window2 points at a display that does not exist, which has to be fixed before the scene goes to a projector. Because the Virtual Puppet production already runs on QLab, the clip-switching and acknowledgment loop from my integration tests is how these puppet scenes would be cued in a show. The longer conversation that followed was about calibrating a shadow puppet's projection against the physical screen, which is the same mapping question behind the Roman Senate and Unity-BSP work.

Hours: 6

## CHI Internship Journal 10

*Workstream F (Semantic Engine Communication)*

This week I started Xenoculture, a multi-agent simulation I built to think through the hardest question behind the Semantic Engine: how does a system come to mean something when nobody has told it what things mean? The Self-Aware Room has to interpret a space full of signals it was never given definitions for, and Sunima's engine already follows the rule that it should say indeterminate rather than guess. Xenoculture strips the problem down as far as I could. The agents have no names, bodies or human rules; they are abstract processes tracked only by ID, living in a 64-cell space with an 8-symbol alphabet, and their art is a 12-symbol motif they make, copy and forget. The one rule I held to was that culture is measured, never rewarded, so whatever patterns appear belong to the agents and not to me. That mirrors the Scope of Work's line between observation and interpretation: the simulation records what the agents do, and the analysis comes later. It also connects to CHI's Collaborative AI metaproject and to the multi-agent coordination study the SAR repository lists for its orchestration layer. In CHI conversations the question that came up most was whether a simulated culture could tell us anything about the physical room, and that speculation is what I want to test next.

Hours: 10

## CHI Internship Journal 11

*Workstream F (Semantic Engine Communication)*

This week I ran Xenoculture long enough to learn from it. I ran two worlds, seeds 2 and 7, for 100,000 ticks each, compared them against a census of 30 more, and then let the two meet. Their taste favored regularity, so their music came out as drones that score below random by Western melody standards, and call-and-response never emerged at all. When the worlds met, seed 7 absorbed seed 2, and when I gave seed 7 a body on a physics platform, its art became the way it walked. The lesson I take back to the Semantic Engine is that where a system starts shapes what it can recognize later. The two worlds' origins fixed how open they were and how much they made art, but not everything else about them. A room that learns from one kind of event will read new events through that history, so its interpretations need confidence values and room for I don't know. I also kept needing to see the agents rather than read numbers about them, which is the same reason I am building Aquila to show operators what the room is doing. I brought the seed 2 and seed 7 comparison to a CHI discussion, where we talked about what a shared vocabulary between the simulation and the Semantic Engine would need. The next idea I have not run yet is taste based on surprise and tension rather than regularity, which could help the room notice when something new is happening.

Hours: 9

## CHI Internship Journal 12

*Documentation and Repository Expectations, and Workstream B (SAR Sensor Integration Standard)*

This week I started a style guide for the Center for Holistic Integration, which I expect to take a long time. The Center has many students working across the Self-Aware Room, the Blended Shadow Puppet Theatre, BRPS and the other metaprojects, and each of us documents things differently, which makes it hard for the next person to pick up our work. The Scope of Work asks for documentation that another student can reproduce and extend, and for standards that let separate pieces fit together. A style guide is that idea applied to how we write, name and present things. My starting point is the technical report format I have been using since my first integration test (title block, abstract, keywords, numbered sections, captioned figures), along with conventions I have already run into, such as relative file paths in TouchDesigner projects and agreed OSC names. So far the guide covers report and journal formats, file and folder naming, repository layout, and OSC and channel naming, and I have been testing each rule against the work I have already done. I have been working through it in CHI meetings and expect the Center's leads to review it before it is adopted. I think of it as part of CHIIDS, the Center's integrated digital systems work, because a shared way of documenting is infrastructure too.

Hours: 7

## CHI Internship Journal 13

*Documentation and Repository Expectations*

I gathered every document I have made for CHI and converted it all into one technical report format, the same one I am building the style guide around. That meant the summer daily logs, the TouchDesigner license notes, the KantanMapper settings, the OSC link test, all four integration tests, my first journal, the hours log, the internal CHI report, the TouchDesigner curriculum, an inventory of the 23 TouchDesigner patches in the repository, and the Xenoculture write-ups. The result is a single compiled record of 279 pages with a contents page and part dividers, so anyone continuing the Self-Aware Room, the shadow puppet projection or the Semantic Engine work can find what I did without digging through my Drive. In the computation team meeting, Dr. Smith noted that an issue Sunima and I worked on in July was nearly finished but had never been documented, which is exactly the gap this record is meant to close. Doing this also showed me where the record still has gaps: Technical Report 07 is missing, three patches (URCHIN_GAA, Scary Circle and Failed_Item_Display) are not described anywhere, and my hours sheet does not yet record every session. The conversion took longer than I expected, mostly because older files needed to be reformatted by hand, so I fixed the most visible gaps first. The lesson is that documentation is much easier to keep up as I go than to rebuild at the end.

Hours: 12

## CHI Internship Journal 14

*Integration and Test Harness, and Workstreams E (TouchDesigner-QLab Signal Flow) and D (SAR OSC Communication Library)*

This week I worked on testing whether the systems I have built hold up, not just whether they work once, because a puppet show, a SAR experiment and a live performance all fail in front of people when they fail. The plan from Test 04 was a Test 05 reliability suite: pulling the cable, restarting each program, adding heartbeat messages, measuring latency from GO to the picture changing, and checking that a cue goes through every time across 10,000 repetitions. I have not finished running the full suite, so for now the useful findings are about what the test has to measure. A cable pull tells us whether the system recovers, but the latency number tells us whether it can be trusted during a show. Aquila is meant to be the window into these tests, showing each message, heartbeat and acknowledgment as it arrives, so a CET team could plug in a sensor and see whether it follows the SAR OSC library before full-room integration. I raised this in a CHI meeting, where the question was how to test the Semantic Engine and TouchDesigner without real sensors in the room. My working answer is simulated inputs that replay recorded messages, which would let the whole pipeline be tested on a desk. What the results will mean for running a real show is the part I can only answer after the full suite runs.

Hours: 7

## CHI Internship Journal 15

*Documentation and Repository Expectations, Final Deliverables, and the Agora Project*

For my last journal I split my time between finishing my documentation and building the visual system for Agora. On the documentation side, I turned the compiled record into the final package the Scope of Work asks for: what I built, where it stands, what is still broken, and what the next student should do. I talked through with Dr. Smith which pieces counted as finished, and I was honest about the gaps. The sensor standard is the least developed part of my work, and that is where I would start next.

Dr. Smith asked me to build Agora, the learning side of the Self-Aware Room. It is a hybrid learning platform for blended learning spaces, built around one idea, "Learning comes together": students in the room, on a laptop and on a phone all share the same lecture, which is the Balanced Blended Space idea applied to a classroom. This week I turned its brand guide into a working asset library of more than 70 image prompts, covering the logo system, a 54-icon set, the shape language, illustrations, avatars and presence states, a calm fidget game called Transcript Runner that runs along the live transcript, product mockups and marketing. Every prompt has a file-naming rule and a plan for turning the generated image into a clean SVG or production file, so the library works as a pipeline instead of a pile of pictures.

Agora is also where a lot of my other CHI work comes together. Its captions and transcript tools come from the same language layer as Aquila, and its presence states follow the rule I kept running into in the Self-Aware Room: a student who turns their camera off is making a choice, not setting off an alarm, so no state should ever read like a penalty. Looking back, nothing I worked on this semester stayed in one box. If I were handing this to the next student, I would tell them to write things down the same day, to agree on names before connecting anything, and to test failures on purpose instead of waiting for them in front of an audience.

Hours: 15
