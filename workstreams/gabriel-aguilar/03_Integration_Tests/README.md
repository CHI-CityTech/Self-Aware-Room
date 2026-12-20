# SAR Integration Tests 01 to 04

Word and PDF versions of the four reports are in this folder. The Markdown versions live in the video track as [V02.01](../../../system/video/V02.01_QLab_to_TD_OSC_Clip_Selection.md), [V02.02](../../../system/video/V02.02_TD_to_QLab_OSC_Return_Command.md), [V02.03](../../../system/video/V02.03_Automated_QLab_TD_OSC_Acknowledgment.md) and [V02.04](../../../system/video/V02.04_TD_Output_to_QLab_Camera_Cue_over_NDI.md).

## 3. TouchDesigner and QLab: The Control Loop

The Virtual Puppet production in the Blended Shadow Puppet Theatre already runs on QLab, and SAR's media runs in TouchDesigner, so the two programs needed a reliable way to hand control back and forth. I tested it in four steps, each one adding a single new path, over a direct Ethernet link between a Mac running QLab 5 (192.168.10.10) and a Windows PC running TouchDesigner (192.168.10.20). Wi-Fi stayed on a separate subnet the whole time without interfering.

**Table 1.** *The four integration tests.*

| Test | Path | What it proved | Result |
|---|---|---|---|
| 01 | QLab to TouchDesigner (OSC) | Four Network cues send an integer on /sar/media/clip/index to port 7000; a Switch TOP selects the matching clip. Ten consecutive messages, none lost or out of order. | Pass |
| 02 | TouchDesigner to QLab (OSC) | A Python call from TouchDesigner starts a QLab cue with /cue/ACK/start on port 53000. Showed that QLab ignores OSC until View is enabled before Edit. | Pass |
| 03 | Automatic acknowledgment | A callback on TouchDesigner's OSC In DAT answers every clip index by renaming a QLab Memo cue (/cue/ACK/name, e.g. "TD got clip 0"). No operator in the middle. | Pass |
| 04 | TouchDesigner video into QLab (NDI) | NDI Out TOP publishes TouchDesigner's output; a QLab Camera cue receives it at 1280 by 720 while the OSC handshake keeps working on the same cable. | Pass |

![Figure 1](../00_Final_Package/figures/qlab_patch.jpg)

*Figure 1. QLab Workspace Settings, Network Outputs: the SAR-TD patch sends OSC over UDP to the TouchDesigner PC at 192.168.10.20, port 7000 (Test 01).*

![Figure 2](../00_Final_Package/figures/oscin_log.jpg) ![Figure 2](../00_Final_Package/figures/td_callback.jpg)

*Figure 2. Left: TouchDesigner's OSC In DAT logging consecutive /sar/media/clip/index messages with nothing lost (Test 01). Right: the receiving network, with the callbacks DAT that answers each message (Test 03).*

![Figure 3](../00_Final_Package/figures/qlab_ack.jpg)

*Figure 3. The loop closed: one GO in QLab switches the clip in TouchDesigner, and TouchDesigner renames a Memo cue in QLab to "TD got clip 0" without an operator (Test 03).*

![Figure 4](../00_Final_Package/figures/td_ndi.jpg) ![Figure 4](../00_Final_Package/figures/qlab_ndi.jpg)

*Figure 4. Left: TouchDesigner's NDI Out TOP publishing the selected clip. Right: QLab receiving that output live in a Camera cue while the OSC cues keep working (Test 04).*

Together the four tests make one loop: a GO in QLab changes the picture in TouchDesigner, the picture comes back to QLab, and QLab is told the change landed. The issues I hit along the way are recorded in each report's issues table, including two that belong in any setup standard: QLab's OSC Access needs View checked before Edit or it silently ignores incoming messages, and multi-line Python pasted into a callbacks DAT loses its indentation, which I solved by writing the function from a single Textport command. The full reports are attached as Appendix C and live in the repository as V02.01 to V02.04.

**Limits.** Every test passed once, on one pair of machines, on one day. Latency, cable-pull recovery and long-run reliability were not measured; that is what the planned Test 05 reliability suite is for (Section 12).
