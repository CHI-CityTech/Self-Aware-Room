# Aquila: Total Document

Nov 12, 2026 · @Gabriel

## What Aquila is

Aquila is one local desktop application for the whole creative process: captions, drawing, notes, signal routing, body tracking, projection mapping and blocking are built today, and media, lighting, sound, scripts and editing are planned. It is version 0.1, owned by Gabriel A. Aguilar and sold as a product, not leased.

The idea behind it is *Gesamtkunstwerk*, the total work of art. Theatre, film, installation and live performance already work as one piece, but their tools live in different programs, formats and subscriptions. Aquila is one system on one machine, so a cue fired in one tool can move the captions, the lights and the sound together.

It is made for directors, stage managers, technicians and designers working through rehearsals, performances and deadlines. Aquila stands on its own. OpenWebTools, Gabriel's open source sibling (AGPL-3.0), may receive lighter versions of Aquila tools later, built from that project and never the other way round.

## Principles and non-negotiables

Eight rules govern every decision, and every tool must serve them.

1. **Local and private.** Aquila never opens a web browser and never needs an account. The only internet use is setup and the one-time download of a model. No telemetry, analytics, remote fonts, CDN scripts or cloud services. Anything that would send data off the machine must be off by default, clearly labelled and approved by Gabriel first.
2. **No network port unless the user turns it on.** The network server is off by default. OSC over UDP is on by default because show control needs it.
3. **Only tools that work.** Nothing ships untested; every feature is tested end to end before it is called done.
4. **Professional control.** Every tool is operable by keyboard, MIDI and OSC, and can run a show without a mouse.
5. **Style.** Red and black, #CC0000 on black, from `app/core/tokens.css`. Tool names follow the pattern Aquila.Tool.
6. **Writing.** In anything Gabriel or users read (docs, interface text, commit messages, messages to Gabriel) there are no em dashes. Use colons, semicolons, commas or new sentences, and plain words such as "on this computer".
7. **Words.** Aquila is never described as a browser, web page or website. Chromium inside Electron is an implementation detail, like Adobe's CEP and UXP panels.
8. **Owned, not rented.** Aquila is sold once. There is no subscription holding files hostage.

## Status at a glance

Seven tools are built and tested in the repo; two more are specified; eight are named in the build order only. Tools are named Aquila.Caption, Aquila.Sketch and so on.

| Tool | Status | What it does | Still to try on real gear |
| --- | --- | --- | --- |
| Caption | Built | Live captions from a script or on-device speech to text, teleprompter, MIDI and OSC control, output to any display or network screen | None noted |
| Sketch | Built | Storyboards and pre-drafting to scale with pen pressure, layers, frames and onion skin, live on any display | None noted |
| Notes | Built | Plain Markdown notes with links, backlinks, tags, search and daily notes that point at show material | None noted |
| ControlHub | Built | Routes OSC, MIDI, Art-Net, sACN, timecode and serial between every tool and outside gear, with one show clock | MIDI device, Art-Net or sACN into a desk, MTC and LTC from real gear, an Arduino over USB |
| MediaPipe | Built | Body, hand and face tracking from a camera or video, sent to ControlHub and out as OSC | Tested live on the laptop camera on October 2, 2026; none open |
| Map | Built | Projection mapping and video walls: corner pin, mesh warp, masks, edge blending, test patterns, network displays | Real projectors, two displays at once, a second device, video sync by eye, several 4K videos |
| Blocking | Built | Stage plan with actors and spike marks moment by moment, playback, tracking sheet, show clock follow | A real ground plan and Sketch drawing, an output on a second display, a tablet as a network screen, MTC or LTC from a desk |
| Paperwork | Planned | Show documents with a fixed shape, plus PDF viewing and editing | Not built |
| Cue | Planned | QLab-shaped cue-list media player; last in the order because it is the largest build | Not built |
| SensorLab, LightLab, SceneBuilder, Review, AudioSpace, Edit, ScriptSync, EditLogic | Planned | Named in the build order; no spec written yet | Not built |
| Clock, Frame, Shader, Scan | Candidate | Ideas Gabriel has not scheduled | Not built |

## Architecture

*Diagram: Tools reach the engine only through window.aquila (architecture · windows, bridge, engine)*

Windows hold the tools and reach the engine only through `window.aquila`. The engine owns files, the network, OSC and every display output. The ControlHub engine runs in a hidden window from startup, so routes keep working with every window closed.

- Vanilla ES2022 modules, with no frameworks, no bundler and no build step. JSDoc on exports.
- Modules talk only through the event bus. State changes only through the immutable reducer store (`<ns>:state:changed` events). Heavy work runs in Workers.
- Every `ipcMain` handler validates its caller. Electron runs with `contextIsolation` on, `nodeIntegration` off, the sandbox where possible, and allow-list permission handlers. Windows load from a custom `aquila://app/` protocol.
- `app/core` holds the shared code (bus, store, `tokens.css`, the MIDI panel, `signals.js`). Each tool lives in `app/tools/<tool>/` with its desktop calls kept in one `desktop.js`, so a lighter port later is easy.
- Folder map: `main/` is the engine, `app/` is everything the windows show, `scripts/` holds the vendor fetch, self-check and shortcuts. Third-party runtimes are fetched at install into `app/vendor/`.

## The built tools

Seven tools are built and each has an automated end-to-end test session. Each one is controllable by keyboard, MIDI and OSC.

### Aquila.Caption

- Live captions from a script, or live speech to text on this computer (Moonshine for English, Whisper for other languages), with a teleprompter.
- MIDI learn, OSC control, full-screen output on any display, and optional network screens for phones, tablets and other computers.
- The speech model downloads once (about 60 to 150 MB), then captions work with no internet.

### Aquila.Sketch

- A drawing surface for storyboards, blocking doodles, set ideas and marking up a photo of the stage. Pen pressure; pencil, ink, marker and eraser; layers; frames with onion skin; a locked background image.
- Pre-drafting: architectural scales (1/8" to 3" = 1'-0") and metric scales (1:10 to 1:200), or a scale set from a drawn line of known length. Line, rectangle, Measure and Area tools show lengths and areas live; a grid shows real units.
- Drawn live on any display. Saved as a folder with `sketch.json`, one PNG per layer and one per frame, plus autosave on this computer.
- Later: editable vector shapes, text labels, snapping to other dimensions, printing to a paper size.

### Aquila.Notes

- Notes are plain Markdown files in one folder (Documents\\Aquila Notes by default), readable by any editor. No database, no lock-in.
- A formatting toolbar covers everything Markdown does, so nobody needs to know Markdown. Wiki links, backlinks, tags, task boxes, pasted images, daily notes, fast search, and renames that update links.
- Links open a Sketch frame or a Caption cue. OSC `/aquila/notes/append` adds a timestamped line to today's note even with Notes closed. Saving never overwrites a change made elsewhere.
- Web links are copied, never opened. Later: a graph view, links to recording timestamps and script pages.

### Aquila.ControlHub

- A signal hub that runs in a hidden engine window from the moment Aquila starts, so routes keep working with every window closed.
- A route takes one source, shapes it (follow a value with scaling, or fire a trigger) and sends it to a destination: an Aquila action, OSC out, MIDI out, a DMX channel or a serial device. Learn, a live monitor, a command line, and one show file of routes per venue (Documents\\Aquila Shows).
- All four connection phases are built: OSC and MIDI, Art-Net and sACN, timecode (MTC, LTC and one show clock, including 29.97 drop frame), and serial and USB.
- Safety keys: All off (Ctrl+Shift+X), Hold all (Ctrl+Shift+P), DMX blackout (Ctrl+Shift+B).
- Not done yet: ArtPoll replies, so consoles that only send to discovered nodes will not see Aquila; sACN priority and merging of several sources. NDI is deferred.

### Aquila.MediaPipe

- Body, hand and face tracking from a camera or a video file, on this computer. It publishes show-ready signals (people, positions, hands up, pinch, smile, head turn) to ControlHub, an OSC stream of every point, and a display output showing the camera, skeleton, a cut-out or a mask.
- The models are not shipped. Aquila downloads them once on request (about 27 MB) and checks them against pinned SHA-256 hashes; the pose full model is not pinned yet.
- Tested live on October 2, 2026 on the RTX 5060 laptop: body tracking at 18 fps and 11 ms a frame; body, both hands and face together at 18 fps and 30 to 40 ms.
- Later: gesture recognition, point smoothing, multiple cameras, a recorded take for rehearsal.

### Aquila.Map

- Projection mapping and video walls on this computer's displays and on other devices over the optional network server.
- Surfaces use a corner pin with true perspective (2 x 2) or a 3 x 3 to 5 x 5 mesh for curved surfaces. Masks, edge blending with gamma, test patterns, pictures, video and live Sketch as sources.
- All video follows one clock: windows stay within 2 frames and a network display within 3 in tests. Setups are saved per venue (Documents\\Aquila Map Setups) and mapped displays keep running with the window closed.
- Video plays without sound for now. Later: audio with Cue, any tool's output as a source, Bezier mask edges, restoring outputs at start.

### Aquila.Blocking

- For directors and stage managers alike: a stage plan (blank stage, a picture with a set scale, or a Sketch drawing), actors, spike marks, and moments that record only who moves, with curved paths.
- Each moment is written in a stage manager's words, and moves play back. Moments can carry timecode and follow ControlHub's show clock, including MTC or LTC from a desk.
- Output to any display and to network screens. Saved as a folder with `blocking.json`, `plan.png` and `tracking.md`; the tracking sheet can go to Notes.
- The plan is drawn with the audience at the bottom, so stage left is on the right of the picture.
- Later: zoom and pan, groups of actors, props as tokens, printing, Notes links to a moment, ScriptSync lines as moment labels.

## Control and connection

Every tool can be driven from a keyboard, MIDI or OSC, and ControlHub connects all of it to everything else. Gabriel's rule is that every app should be able to communicate with any app.

### Ways in and out

- **OSC** over UDP, port 8000 by default (changeable in Home), on by default. Addresses may start with `/aquila` or not. Windows may ask to allow Aquila on Private networks the first time.
- **MIDI** in and out for every tool, with Learn buttons beside each action.
- **Art-Net and sACN** out to lights; receiving from a desk is off until turned on (Art-Net on UDP 6454, sACN on UDP 5568).
- **Timecode**: MTC and LTC in and out, at 24, 25, 29.97 drop frame or 30 frames, as one show clock.
- **Serial and USB**: Arduino, Teensy, ESP32 and relay boards; each printed line becomes a signal.
- **Network screens**: an optional server, off by default, shows Caption, Map and Blocking on other devices at `/`, `/map` and `/blocking`. Turning it off closes every Aquila network port.
- **NDI**: deferred (see decisions).

### Signals

ControlHub names every source as a path: `midi/<channel>/cc/<n>`, `osc/<address>`, `aquila/<tool>/<name>`, `artnet/<universe>/<channel>`, `sacn/<universe>/<channel>`, `tc/seconds` and `serial/<device>/<key>`. A route sends one of these to an Aquila action, OSC, MIDI, a DMX channel or a serial line. Buttons that send 1 on press and 0 on release trigger once.

### OSC address map

All addresses below sit under `/aquila/`. The full list with arguments is section 8 of `SETUP.md`.

| Area | Addresses |
| --- | --- |
| app | `app/home`, `app/open <tool>`, `app/output <display> <tool>`, `app/outputs/close` |
| caption | `start`, `next` or `go`, `prev` or `back`, `first`, `last`, `goto <cue>`, `blank`, `pause`, `clear`, `stop`, `size`, `speed` |
| sketch | `output/show`, `output/hide`, `output/blank`, `frame/next`, `frame/prev`, `frame/goto`, `frame/new`, `frame/duplicate`, `clear`, `undo`, `redo`, `onion`, `brush`, `size`, `color`, `layer/...`, `tool`, `scale`, `dimensions`, `grid`, `fit` |
| notes | `append <text>`, `daily`, `new`, `open`, `search`, `timestamp`, `back`, `forward`, `mode`, `format` |
| mediapipe | `start`, `stop`, `toggle`, `mirror`, `pose`, `hand`, `face`, `output/show`, `output/hide`, `output/mode` |
| map | `output/show`, `output/hide`, `pattern`, `blackout`, `master`, `play`, `pause`, `toggle`, `restart`, `source`, `surface/<display>/<surface>/opacity`, `surface/<display>/<surface>/visible`, `setup/load` |
| blocking | `next`, `prev`, `first`, `last`, `goto <moment>`, `play`, `stop`, `toggle`, `follow`, `output/show`, `output/hide` |
| controlhub | `routes/off`, `routes/on`, `route/<n>`, `pause`, `dmx/blackout`, `tc/start`, `tc/stop`, `tc/toggle`, `tc/goto` |

The last 50 OSC messages appear in Home under OSC, the quickest way to check that messages arrive.

## Decisions on record

The big calls were made between September 30 and October 2, 2026: Aquila stands alone, video stays on Electron, and every tool talks through ControlHub. Newest first.

| Date | Decision | Detail |
| --- | --- | --- |
| Oct 2, 2026 | Map also drives other devices | Video walls and multi-display over the optional network server, controlled like Caption's network screens. |
| Oct 2, 2026 | Blocking scope | For directors and stage managers equally; moments can be pinned to timecode; the plan comes from Sketch or a picture; output on displays and network screens. |
| Oct 1, 2026 | ControlHub replaces ControlSurface | One signal hub so every app can communicate with any app. Its connection phases were built before MediaPipe. |
| Oct 1, 2026 | NDI deferred | It needs a proprietary SDK licence and a compiled add-on, which means a build step. Aquila-to-Aquila video uses WebRTC over the network server. Add NDI only when a show must exchange video with other NDI systems or cameras. |
| Sep 30, 2026 | Electron alone for media | Chosen after the media test bench. Files the engine cannot play (ProRes, HAP, DNxHR) get a plain "this format isn't supported" message, with no converter and no FFmpeg. All video goes through one media module with a show clock, so a native engine could be added later. |
| Sep 30, 2026 | High-performance GPU by default | Shows run plugged in, so Aquila asks for the discrete graphics card. A `gpu.json` file in the data folder overrides it. |
| Sep 30, 2026 | Aquila stands alone | The sync script, transforms and overrides are gone. Every file under `app/` is edited directly. Lighter OpenWebTools versions are made later, from the OpenWebTools project only. |
| Sep 30, 2026 | Sketch pre-drafting and a Notes formatting toolbar | Both added at Gabriel's request: scales, measuring and areas in Sketch; Markdown buttons for people who do not know Markdown in Notes. |
| Sep 2026 | No MuPDF or PyMuPDF in Paperwork | They are AGPL and owned by Artifex, not Gabriel. Paperwork will use pdf.js (Apache-2.0) and pdf-lib (MIT). |

### Media test results on Gabriel's PC

The test bench measured a Ryzen 7 260 laptop with an RTX 5060 and a 165 Hz screen.

- On the RTX, every 4K60 clip (H.264, HEVC, VP9, AV1) showed 418 to 419 of 420 frames with no tearing, at about 3% CPU. The Radeon 780M, Windows' default for Aquila, dropped a few more.
- H.264 and AV1 seek frame-exactly; HEVC sometimes lands on the next keyframe. ProRes, HAP and DNxHR do not play.
- Two players started together drift about a frame a minute, which is why video follows a show clock.
- Audio latency is 50 to 70 ms with no ASIO. Multi-display sync and projectors were untested at the time (one screen only).
- Revisit a native media engine (FFmpeg, LGPL, needing Gabriel's approval) only if professional codecs, ASIO or genlock become a real need.

## Planned tools and build order

Paperwork is next, and Cue comes near the end because it is the largest build. The built order so far was Caption, Sketch, Notes, ControlHub, MediaPipe, Map, Blocking. Gabriel may reorder the rest; the rule is to pick what is most useful and easiest to prove working.

1. Paperwork
2. SensorLab
3. LightLab
4. SceneBuilder
5. Review
6. AudioSpace
7. Edit
8. ScriptSync
9. Cue
10. EditLogic

Only Paperwork and Cue have written specs. The other eight are names in the build order; their scope is still to be defined with Gabriel.

### Aquila.Paperwork

- Structured show documents with a fixed shape: run sheets, cue sheets, rehearsal reports, performance reports, prop lists and preset lists.
- Documents save as Markdown into the Notes folder, so they are searchable and linkable there, and export as clean PDFs to send out.
- A PDF viewer and editor: view, annotate, highlight, fill forms, sign, merge, split and reorder pages. Rewriting existing text inside a PDF is out of scope for now.
- Built on pdf.js (Apache-2.0) and pdf-lib (MIT).
- The boundary: Notes holds free-form thinking, Paperwork holds fixed-shape documents, and ScriptSync holds the script and anything tied to its lines.

### Aquila.Cue

- A QLab-shaped cue-list media player for what the other tools make. Cue types: video, still, audio, fade, wait, group and OSC out.
- Fires by GO button, keyboard, MIDI or OSC, with a standby and GO display suitable for a stage manager.
- Outputs to any display (through Map) and any audio device, and uses a shared media bin of images, video and audio that every tool can pull from. The media bin is built alongside Cue as core infrastructure.
- OSC: `/aquila/cue/go`, `/stop`, `/panic`, `/select <number>` and `/fire <number>`.

### Candidates, not scheduled

Gabriel decides if and when these join the build order.

- **Clock**: show clock, countdowns and stage manager messages on any screen.
- **Frame**: image prep, with crop to projector resolution, basic grading and background removal.
- **Shader**: live GLSL visuals mapped to MIDI and OSC.
- **Scan**: a photogrammetry mesh and point cloud viewer.

## Testing, storage and working on the PC

Nothing counts as done until it passes the automated checks and, for anything involving real gear, Gabriel has tried it himself.

### Testing

- `npm run check` must pass: syntax, the OSC round trip, vendor files present, and the pure modules (routing, timecode, serial, tracking features, Map and Blocking models).
- `tests/e2e.py` runs Home, Caption, Sketch, Notes, ControlHub, MediaPipe, Map and Blocking end to end. It drives Electron under Xvfb from Python Playwright over CDP, sends real OSC over UDP, and uses a separate headless Chromium as a network screen. Every new tool extends it. `AQUILA_E2E_ONLY=session13,session14` runs selected sessions.
- Any change to setup or dependencies is tested with `npm install` in a clean copy of the folder, because a machine that already has the Electron runtime hides install problems.
- The Linux sandbox cannot test live MTC and LTC, real MIDI, serial ports, projectors or second displays. Those are the "still to try on real gear" items in the status table.

### Adding a new tool

1. Build it in `app/tools/<tool>/` following the rules above.
2. Add it to the `TOOLS` map in `main/main.js`.
3. Mark it live in `app/home` and add its tray entry.
4. Wire OSC addresses (`/aquila/<tool>/<action>`), display outputs and MIDI, and document the addresses in `SETUP.md`.
5. Add any new third-party component to `THIRD_PARTY_NOTICES.md`. Permissive licences only (MIT, BSD, Apache-2.0, ISC) unless Gabriel approves otherwise; models need a licence that allows commercial use.
6. Test end to end, then update README, SETUP and CLAUDE.
7. Work on a branch named after the tool and commit locally.

### Where things are stored

| What | Location |
| --- | --- |
| Settings | `%APPDATA%\Aquila\settings.json` |
| Speech models, Caption documents, Sketch autosave | inside `%APPDATA%\Aquila` |
| MediaPipe models | `%APPDATA%\Aquila\models\mediapipe` |
| Saved sketches and blocking | wherever you save them; each is a folder (Blocking's open one is also kept inside `%APPDATA%\Aquila`) |
| Notes | the folder you chose, `Documents\Aquila Notes` by default |
| ControlHub shows | `Documents\Aquila Shows`, one `.aquilashow` file per venue |
| Map setups | `Documents\Aquila Map Setups`, one `.aquilamap` file per venue |

### Working on Gabriel's PC

- The repo is `C:\Users\ubiqu\Documents\GitHub\Aquila`, private on GitHub. Gabriel uses GitHub Desktop and VS Code. Aquila sessions touch only this repo.
- Ask before taking any action on the PC. Keep his existing install (node\_modules and downloaded models); never delete it to rebuild.
- Files go through the device bridge with CRLF line endings for `.bat` and `.ps1`. Commits go on a branch and are pushed with GitHub Desktop; ask before pushing anything public.
- He tests alone first, so give him short, exact steps and say what he should see.

## Roadmap, licensing and open items

Aquila today runs from source and needs Node.js for setup; four steps stand between it and a product people can buy.

1. **v0.1 (now):** runs from source through `Setup Aquila.bat`; Node.js is needed.
2. **Next:** a real installer with electron-builder (NSIS) that bundles the speech runtime so no Node.js is needed, plus an app icon, auto-update from a private channel and Windows code signing.
3. **Then:** bundle the default speech models in the installer so Aquila works fully offline from the first launch.
4. **Before selling:** an EULA reviewed by a lawyer replaces `LICENSE`, the OpenWebTools contributor agreement (CLA) is published, and a macOS build is made and notarized.

### Licensing

- Gabriel holds the copyright in both Aquila and OpenWebTools. Aquila is proprietary (all rights reserved) until he chooses to release a version in OpenWebTools.
- Outside AGPL or GPL code is never copied into either repo. New components must be permissive (MIT, BSD, Apache-2.0, ISC) unless Gabriel approves otherwise, and each is listed in `THIRD_PARTY_NOTICES.md`.

### Open items

- **Real-gear tests** still to run on Gabriel's PC are listed per tool in the status table: MIDI devices, desk output over Art-Net or sACN, MTC and LTC, an Arduino, projectors, a second display and network devices.
- **ControlHub gaps:** ArtPoll replies, and sACN priority and merging of several sources.
- **MediaPipe:** the pose full model's hash is not pinned yet.
- **Map:** video plays without sound until Cue exists.
- **Specs missing** for SensorLab, LightLab, SceneBuilder, Review, AudioSpace, Edit, ScriptSync and EditLogic.
- **Stale text:** the tools paragraph in `PURPOSE.md` still lists MediaPipe, Map and Blocking as planned and does not mention ControlHub, while `README.md` and `CLAUDE.md` show them built.
- **Blocking's branch:** the docs describe Blocking as built and tested, with a test finding recorded on October 29, 2026. I could not check from here whether that branch is merged.

### Sources and limits

This document was compiled on November 12, 2026 from `PURPOSE.md`, `README.md`, `SETUP.md` and `CLAUDE.md` in the Aquila repo as they stand on Gabriel's PC. I did not read the source code, the test results or `THIRD_PARTY_NOTICES.md`, so statements here are only as current as those documents.
