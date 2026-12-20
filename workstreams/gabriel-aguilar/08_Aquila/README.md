# Aquila: An Operator's View of the Room

Aquila's source code is private (github.com/UbiquitousGabriel/Aquila) because it is a product in development; access on request. This folder holds its design record, media engine test results and screenshots.

- [Aquila_Total_Document.md](Aquila_Total_Document.md)
- [Aquila_Media_Engine_Options_and_Test_Results.md](Aquila_Media_Engine_Options_and_Test_Results.md)
- [screenshots](screenshots)


## 6. Aquila: An Operator's View of the Room

Aquila is a local desktop application, offline by default, that shows and steers what the room's media systems are doing. It also includes production tools; the monitoring and signal-routing tools are the part that belongs to this internship, as the start of the integration and test harness the Statement of Work describes.

The repository history dates the first build to September 30 through October 2, 2026 (16 commits, about 20,000 lines of JavaScript). It is built in Electron with no frameworks or build step, every tool talks through one event bus, and nothing opens to the network unless the operator turns it on. The screenshots below were taken from version 0.1 running from the repository for this package.

![Figure 1](../00_Final_Package/figures/aq_home.jpg)

*Figure 1. Aquila Home: the tool launcher, display outputs, optional network screens (off by default) and OSC control on UDP port 8000.*

![Figure 2](../00_Final_Package/figures/aq_controlhub.jpg)

*Figure 2. Aquila.ControlHub, the part of Aquila that serves the test harness: connections with activity lights, routes, and a live monitor. The monitor shows test messages in the ruleset's form (/sar/video/td/clipswitch/select/0) arriving over UDP.*

**Table 1.** *Aquila tools as of version 0.1.*

| Tool | What it does | Status |
|---|---|---|
| Caption | Live captions from a script or on-device speech to text, teleprompter, MIDI and OSC control, output to any display or network screen. | Built |
| ControlHub | Routes OSC, MIDI, Art-Net, sACN, MTC and LTC timecode and serial devices between every tool and outside gear, with one show clock, a live monitor and a command line. | Built; real MIDI, DMX and timecode gear not yet tested |
| MediaPipe | Body, hand and face tracking from a camera, sent to ControlHub and out as OSC. | Built; tested live on a laptop camera, October 2 |
| Map | Projection mapping and video walls: corner pin, mesh warp, masks, edge blending, test patterns, network displays. | Built; real projectors not yet tested |
| Sketch, Notes | Storyboards and scaled drafting; linked Markdown show notes. | Built |
| Blocking | Stage plan with actors and spike marks, playback and show-clock follow. | Described as built in the November 12 design document; not yet in the repository |
| Cue, Paperwork and others | A QLab-shaped cue player and show paperwork are specified; eight more tools are named only. | Planned |

![Figure 3](../00_Final_Package/figures/aq_caption.jpg) ![Figure 3](../00_Final_Package/figures/aq_map.jpg)

*Figure 3. Left: Aquila.Caption with a script, cue list and live preview. Right: Aquila.Map, the projection mapping tool, with displays, surfaces, masks and media.*

![Figure 4](../00_Final_Package/figures/aq_mediapipe.jpg)

*Figure 4. Aquila.MediaPipe: body, hand and face tracking whose signals (people seen, positions, hands, pinch, smile, head turn) become ControlHub sources, so a camera can act as a SAR sensor.*

I also benchmarked whether Electron could carry show video before committing to it. On my laptop's RTX 5060, every 4K60 clip in H.264, HEVC, VP9 and AV1 showed 418 or 419 of 420 frames with no tearing at about 3% CPU, and H.264 and AV1 seeked to the exact frame. ProRes, HAP and DNxHR do not play, two players drift about a frame a minute (so all video follows one show clock), and audio latency is 50 to 70 ms without ASIO. The decision on record is to stay on Electron and keep video behind one media module, so a native engine can be added later if a show needs professional codecs or genlock.

For SAR, the useful parts are ControlHub as a message monitor and MediaPipe as a camera sensor that speaks OSC. The division-of-authority rule I proposed in Journal 3 is now rule 7 of the ruleset: the show's cue list stays in QLab, and Aquila is the one place that shows the state of everything.
