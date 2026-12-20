# Gabriel A. Aguilar: SAR Systems Integration Internship (Fall 2026)

This folder is the complete record of my Fall 2026 internship with the Center for Holistic Integration, supervised by Dr. David B. Smith. It holds the documents, tests, assets and code the internship produced. The final package summarizes the work; the other folders hold the material it references.

Branch: `gabriel`, for review. Nothing here is canonical until reviewers promote it, following the repository's experiment and documentation conventions.

## Contents

| Folder | What is in it |
| --- | --- |
| [00_Final_Package](00_Final_Package) | The final internship package as a PDF (with the attached reports) and as Markdown, with every figure |
| [01_Statement_of_Work](01_Statement_of_Work) | The Statement of Work the internship was measured against |
| [02_Journals](02_Journals) | Internship Journals 1 to 15 as PDFs, with the full text and hours (128 recorded, 120 required) |
| [03_Integration_Tests](03_Integration_Tests) | SAR Integration Tests 01 to 04 (QLab and TouchDesigner over OSC and NDI), Word and PDF; Markdown copies are V02.01 to V02.04 in system/video |
| [04_OSC_Command_Ruleset](04_OSC_Command_Ruleset) | SAR OSC Command Ruleset v1.0 and an address validator |
| [05_TouchDesigner](05_TouchDesigner) | Notes on the room's TouchDesigner patches, the relative-path fix and OSCQuery research |
| [06_Semantic_Engine](06_Semantic_Engine) | How captions and transcripts reach the Semantic Engine |
| [07_Xenoculture](07_Xenoculture) | Xenoculture, a multi-agent simulation of how meaning forms: report, essays, figures |
| [08_Aquila](08_Aquila) | Aquila, the operator and production environment: design record, media tests, screenshots |
| [09_Agora](09_Agora) | Agora, the hybrid classroom: full source, research, brand prompts, schedule, screenshots |
| [10_CHI_Style_Guide](10_CHI_Style_Guide) | CHI documentation style guide and visual identity directions, with four concept websites |
| [11_Related_Culmination](11_Related_Culmination) | Test 05 and Report 06, written for my culmination and included for the parts SAR can reuse |
| [12_Summer_Fellowship](12_Summer_Fellowship) | Links to the summer fellowship report and patches already in this repository |

## Workstream record

**Owner.** Gabriel A. Aguilar (systems integration intern). Supervisor: Dr. David B. Smith.

**Done.** A tested QLab and TouchDesigner control loop (Tests 01 to 04); the SAR OSC Command Ruleset v1.0; Aquila v0.1; Agora milestone M0; Xenoculture research; the CHI documentation style guide and visual identity directions; fifteen journals and the final package.

**Open tasks.**
1. Review and adopt the OSC Command Ruleset; rename `/sar/media/clip/index` to `/sar/video/td/clipswitch/select/0` in the existing patches.
2. Run the Test 05 reliability suite on the QLab and TouchDesigner loop (cable pull, restarts, heartbeats, latency, long runs).
3. Write the SAR Sensor Integration Standard (Workstream B) and test it with the CET team's ESP32 and BME680 node.
4. Send real messages between TouchDesigner and the Semantic Engine on the ruleset's semantic addresses.
5. Fix the window2 display warning in PuppetMoving and document URCHIN_GAA, Scary Circle and Failed_Item_Display.

**Dependencies.** The Semantic Engine team for the live link; the CET sensor teams for the sensor standard; paid services (LiveKit, a speech-to-text provider, Supabase) for Agora's next milestone.

**Risks.** Every integration test passed once, on one pair of machines; no reliability data exists yet. Only the clip-select path of the ruleset has been tested.

**Handoff notes.** QLab ignores incoming OSC until View is checked before Edit in OSC Access. TouchDesigner projects must use relative media paths.

## A note on Aquila

Aquila's source code is private because it is a product in development. Its design record, test results and screenshots are here; access to the code is available on request.

## Acknowledgments

I used Claude (Anthropic) as an assistant for setup, debugging, code, analysis and documentation throughout the internship, including organizing this folder. The work, the decisions and the hours are mine.
