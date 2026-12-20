# Aquila media engine: options and test results

Sep 30, 2026 · @Gabriel

**Decided September 30, 2026:** option 1. Aquila stays on Electron. Files it cannot play (ProRes, HAP, DNxHR and others) get a plain message that the format is not supported; no converter and no FFmpeg for now. Revisit only if this becomes a real problem.

## The decision

Recommendation: **keep Electron as the engine for MediaPipe and the next tools, and put all video behind one media engine module with a single show clock**, so a native engine can replace it later without touching the tools. On your PC, Aquila's current engine played every common codec up to 4K60 almost frame-perfectly on the RTX 5060, seeked to the exact frame, and used about 3% CPU.

The three options:

1. **Electron alone.** What Aquila is today. Works now for H.264, HEVC, VP9 and AV1; no ProRes, HAP, DNxHR, genlock or ASIO.
2. **Electron UI plus a native media engine** (a separate C++ or Rust program Aquila starts and controls). Adds the pro codecs, one clock for every output, ASIO and exclusive-mode audio. Months of work; FFmpeg's LGPL licence needs your approval.
3. **A fully native app.** Rewrite everything (Caption, Sketch, Notes, Home) in Qt or Rust. Most control, by far the most work; not recommended.

Option 1 now with a clean seam for option 2 later gets MediaPipe started this week, and the decision about a native engine moves to when Cue needs ProRes, HAP or ASIO.

## Results on your PC

On the RTX 5060 the current engine showed 418 or 419 of 420 frames on every 4K60 clip, with no torn frames and the picture never more than 2 ms behind. The Radeon 780M, which Aquila uses by default, showed 413 to 414 of 420 and fell behind by up to 31 ms on 10-bit HEVC.

Computer: AquilaPC, Ryzen 7 260, 15 GB, internal 1920 x 1200 display at 165 Hz, Windows 11 (build 26200), Aquila 0.1.0 on Electron 44.5.1 (Chromium 152). Each clip carries its frame number in the picture; the bench reads it back from every frame shown. Runs of September 30, 2026, after fixing a bench bug that cut files over 8 MB short.

| Test | RTX 5060 | Radeon 780M (default) |
| --- | --- | --- |
| Formats that play | H.264, HEVC 8 and 10-bit, VP9, AV1, all hardware decoded | Same |
| Formats that do not play | ProRes, HAP, HAP Q, DNxHR | Same |
| H.264 1080p60, frames shown | 478 / 480 | 477 / 480 |
| H.264 4K60 | 418 / 420 | 414 / 420 |
| HEVC 4K60 | 419 / 420 | 413 / 420 |
| HEVC 10-bit 4K30 | 209 / 210 | 201 / 210, 7 dropped, uneven timing |
| VP9 4K60 | 419 / 420 | 413 / 420 |
| AV1 4K60 | 419 / 420 | 414 / 420 |
| Torn frames, any clip | 0 | 0 |
| CPU while playing 4K60 | 3% of one core | 2.5% |
| Memory while playing | about 1.1 GB, all processes | about 1.1 to 1.5 GB |
| Seek to an exact frame, H.264 and AV1 | 25 / 25, median 30 to 74 ms | 25 / 25, median 24 to 129 ms, worst 506 ms |
| Seek to an exact frame, HEVC | 23 / 25 (lands on the next keyframe) | 23 / 25 |
| Scrubbing, 4K | 15 to 21 frames a second | 9 to 11 |
| Raw 4K60 decode speed (WebCodecs, hardware) | 478 to 744 fps | 236 to 276 fps |
| Decoded 4K frames into a GPU texture | 399 fps (about 6 streams at 60) | 127 fps (about 2 streams) |
| Two players on one screen, 60 s | stayed within 2 frames; drifted 1.25 frames | within 2 frames; drifted 0.85 frames |
| GPU compute (WebGPU) | 1,344 GFLOPS | 308 GFLOPS |
| Audio output latency (shared Windows audio) | 52 to 72 ms | Same |
| Built-in camera | 10 fps in room light (asked for 30) | Same |
| Start to engine ready | 0.3 s | 0.3 s; Home shown at 0.75 s |
| Memory at rest | 0.87 GB | 0.86 GB |

What this says:

- **Run Aquila on the RTX.** It was the difference between near-perfect and occasional dropped frames, and gives 4 times the compute for tracking models. Windows picks the 780M unless Aquila asks.
- **Playback is good enough to build on** for the codecs Chromium knows, at 4K60, with almost no CPU.
- **Separate players drift.** Two players started together moved about 1 frame apart per minute. Aquila needs one show clock that keeps every output in step, whichever engine is chosen.
- **HEVC is not frame-accurate when seeking** near keyframes. H.264 and AV1 are. Cue and Review should prefer H.264 or AV1 for frame-exact work, or use a native engine.
- **Audio latency is too high for show sound** through Chromium (50 to 70 ms; show playback usually aims for about 10 ms or less).

## What the current engine cannot do

Five gaps matter for show work; two of them have a way around inside Electron.

| Gap | Why | Way around inside Electron |
| --- | --- | --- |
| ProRes and DNxHR | Chromium has no decoder for them | None practical; convert to H.264 or HEVC on import, or a native engine |
| HAP (the media-server codec) | Not in Chromium | Possible: HAP is Snappy-compressed GPU texture data (BSD licence); a small decoder could unpack it and upload it as a compressed texture through WebGPU. Needs a prototype |
| One clock for all outputs, genlock | Each video element keeps its own clock; Windows gives no frame lock between displays | Partly: one show clock with small speed corrections keeps players within a frame. True genlock needs a native engine and hardware (as disguise and Pixera use) |
| Pro audio (ASIO, exclusive mode) | Chromium uses shared Windows audio only, 50 to 70 ms | None; needs a native audio engine |
| Frame-exact HEVC seeking | Chromium lands on the next keyframe in some cases | Prefer H.264 or AV1 for cue playback |

Everything else in the original gate list passed on this PC: 4K H.264 and HEVC playback, frame accuracy, seek time, scrubbing, CPU, memory and startup. Multi-display sync and projector output are still untested (see below).

## The options compared

Option 2 is the only one that closes every gap; option 1 closes none of the hard ones but costs nothing now. Effort figures are rough, for one developer working with me.

|  | 1. Electron alone | 2. Electron UI + native media engine | 3. Fully native app |
| --- | --- | --- | --- |
| What it is | Video in Chromium (video element, WebCodecs, WebGPU) | A separate media program (C++ or Rust) that decodes with FFmpeg into GPU textures and drives outputs; Aquila's tools stay as they are and control it | Every tool rebuilt in Qt (C++) or Rust |
| H.264, HEVC, VP9, AV1 to 4K60 | Yes, measured | Yes | Yes |
| ProRes, DNxHR | No | Yes | Yes |
| HAP | Maybe (prototype needed) | Yes | Yes |
| One clock for all outputs | Software clock, within about a frame | Yes, one render loop for every display | Yes |
| Genlock, framelock | No | Possible with pro GPUs and sync cards | Possible |
| ASIO, low-latency audio | No | Yes | Yes |
| Pictures into Aquila's windows | Native | Shared GPU textures (Electron's sharedTexture module, new and still experimental) or its own full-screen windows | Native |
| Effort | None now; about 1 to 2 weeks for the show clock and media module | About 2 to 4 months for a first show-ready engine, plus installer and signing work | 6 months or more; throws away Caption, Sketch, Notes and Home |
| New licences | None | FFmpeg LGPL 2.1 (dynamic linking; your approval needed); HAP BSD; Steinberg ASIO SDK (GPLv3 or Steinberg's own licence for closed products) | Qt LGPL or a paid Qt licence, or Rust crates (mostly MIT or Apache), plus FFmpeg as in option 2 |
| Risk | Hits a wall at pro codecs and audio | Two programs to build, test and ship | Largest; delays every tool |

A middle path inside option 2: start the native engine as **just audio and pro-codec decode**, feeding frames to Aquila's existing windows, and add its own outputs only if the software clock proves not good enough on projectors.

## Recommended architecture

No tool plays video by itself: Caption, Sketch, MediaPipe, Cue and Map all go through one media module that owns the show clock and the outputs.

*Diagram: Tools talk to one media module, so the engine underneath can change (recommended architecture: tools, media module, two engines)*

Today the module drives Chromium's built-in engine. If Cue or Map later needs ProRes, HAP, ASIO or a hardware-locked output, a native engine plugs in under the same calls (dashed), and no tool changes.

## Your decisions

Tick what you agree with, or comment on any line.

- [ ] **Architecture:** option 1 now, with all video behind one media module and a show clock, so option 2 can slot in later (recommended); or start option 2 now; or option 3.
- [ ] **GPU:** Aquila asks Windows for the high-performance GPU (your RTX) by default. Costs battery on a laptop; the bench already has the switch.
- [ ] **Pro codecs for now:** Aquila converts ProRes and DNxHR to H.264 or HEVC on import (would need FFmpeg, so your licence approval), or simply says the file needs converting.
- [ ] **HAP:** worth a small prototype inside Electron (about a week), or wait for the native engine.
- [ ] **FFmpeg (LGPL 2.1):** approve it for a later native engine or converter, or keep it out.
- [ ] **MediaPipe:** go ahead on Electron with WebGPU (1,344 GFLOPS on the RTX is plenty for pose and hand models).

## Not tested yet

The gate asks for these, and this PC alone cannot show them:

- **Two or more displays in sync, and projectors.** Only the built-in screen was connected, so the sync test ran two windows on one screen. Plug in a second display or a projector and run the bench again: it puts one full-screen player on each display automatically. Then run **Long sync test (10 min)**.
- **Flash test with a camera.** Press **Flash test**, film all screens together with a phone in slow motion, and send me the video; I read the offset between screens from it.
- **Glass-to-glass camera latency.** The built-in camera gave only 10 frames a second in room light, and its timestamps do not include the lens and sensor. A USB or capture-card camera pointed at a flashing screen would measure the real delay.
- **Displays at 60 Hz.** Your screen runs at 165 Hz, which does not divide evenly by 30 or 60 fps, so some frames are held a refresh longer than others. Projectors at 60 Hz avoid this; worth checking on one.

## Sources

- [Enable Chromium HEVC hardware decoding](https://github.com/StaZhu/enable-chromium-hevc-hardware-decoding): HEVC hardware decoding in Chromium and Electron on Windows
- [Electron offscreen rendering](https://www.electronjs.org/docs/latest/tutorial/offscreen-rendering) and [Electron sharedTexture API](https://www.electronjs.org/docs/latest/api/shared-texture): passing GPU textures from a native engine into Aquila's windows
- [electron/electron PR #42001](https://github.com/electron/electron/pull/42001): shared GPU texture offscreen rendering
- [libmpv embedding](https://mpv-player-mpv.mintlify.app/embedding/libmpv): API under ISC, core LGPL when built without GPL parts
- [Vidvox HAP](https://github.com/vidvox/hap): the HAP format and its BSD reference code
- [KVR Audio: Steinberg moves VST 3 SDK to MIT, ASIO now GPLv3](https://www.kvraudio.com/news/steinberg-moves-vst-3-sdk-to-mit-open-source-license-asio-now-gplv3-65179)
- [web.dev: requestVideoFrameCallback](https://web.dev/articles/requestvideoframecallback-rvfc): how the bench reads each frame shown
- [DXGI flip model](https://learn.microsoft.com/en-us/windows/win32/direct3ddxgi/dxgi-flip-model): how a native engine presents frames on Windows
- [Pixera: genlock and framelock](https://help.pixera.one/1214969-synchronize-outputs-genlock-framelock-setup) and [disguise: genlock configuration](https://help.disguise.one/designer/configuration/genlock-configuration): how media servers lock outputs
- Raw results: `media-tests\results` in the Aquila folder (the 02-33 and 02-37 files are the runs in this doc).
