# Agora: The Learning Side of the Room

- [source](source): the full Agora repository at milestone M0 (run instructions in [source/README.md](source/README.md))
- [Agora_Asset_Prompt_Library.md](Agora_Asset_Prompt_Library.md)
- [Agora_Precedent_Research.md](Agora_Precedent_Research.md)
- [Agora_Development_Schedule_and_Funding.md](Agora_Development_Schedule_and_Funding.md)
- [screenshots](screenshots), taken from the app's own end-to-end classroom test


## 9. Agora: The Learning Side of the Room

Dr. Smith asked me to build Agora as part of the Self-Aware Room's learning capabilities. It is a hybrid classroom built on one idea, *Learning comes together*: students in the room, on a laptop and on a phone share the same lecture, and the instructor cues moments the way a stage manager cues a show. It is Balanced Blended Space applied to a classroom, and in effect a Blended Reality Performance System for teaching. Every precedent I studied builds one surface (a video grid, a polling app, a lecture player); Agora builds the space those surfaces live in. The screenshots in this section were taken from the first version running from its repository, during its own end-to-end classroom test with three simulated students.

![Figure 1](../00_Final_Package/figures/ag_2_prof_holding.jpg)

*Figure 1. The director console. The recorded lecture holds at a quiz cue and waits for the instructor's GO, the same cue gate a stage manager uses. Results, class pulse, roster and chat sit to the right.*

![Figure 2](../00_Final_Package/figures/ag_3_phone_quiz.jpg) ![Figure 2](../00_Final_Package/figures/ag_5_phone_results.jpg) ![Figure 2](../00_Final_Package/figures/ag_8_phone_break.jpg)

*Figure 2. The phone companion: a quiz sent by the instructor's GO, the revealed results, and a personal break timer. Students who pair a phone answer there; a laptop-only student answers on screen.*

![Figure 3](../00_Final_Package/figures/ag_1_desktop_recorded.jpg)

*Figure 3. The desktop classroom: the lecture with synchronized captions, reactions, replay, bookmarks and chat.*

![Figure 4](../00_Final_Package/figures/ag_5b_projector_results.jpg)

*Figure 4. Projector mode for an in-person class: large captions, the join code and the live results. In a Self-Aware Room this is the flat first step toward a projection-mapped classroom that follows the same cue list.*

![Figure 5](../00_Final_Package/figures/ag_9_study_workspace.jpg) ![Figure 5](../00_Final_Package/figures/ag_10_studio_rehearsal.jpg)

*Figure 5. Left: the study workspace, with the synced transcript, highlights, vocabulary and a knowledge map. Right: Lecture Studio, a timeline for the lecture, its activities and cues, with a rehearsal of both devices.*

**Table 1.** *Agora deliverables.*

| Deliverable | What it is |
|---|---|
| Working first version (M0) | Monorepo with an orchestration engine, director console, desktop classroom, phone companion (web and native), and a local relay so it runs with no accounts. The defining loop works and is tested end to end. Engine tests, 36 database permission tests and continuous integration are in place. |
| Classroom features | Questions with upvotes and a queue, raised hands, polls, reactions, comprehension signals, quizzes, breaks, presence states that never score a student, a study workspace, a projector mode and Transcript Runner, an optional, unscored game that runs along the live transcript. |
| Brand system and asset library | The *Learning comes together* brand guide turned into more than 70 copy-ready image prompts (logo system, a 54-icon set, shape language, illustrations, 27 portrait and 9 abstract avatars, presence states, mockups), each with a file-naming rule and a path to a clean production file. |
| Precedent research | Comparison against video classrooms, audience-response tools, lecture capture and caption and study tools, with the risks and what to borrow. |
| Schedule and funding | Four gated phases from January 2027 to June 2028, ending in a spatial phase where the lecture timeline outputs OSC and timecode so SAR, TouchDesigner or QLab follow the class; estimated at $628K to $1.03M over 18 months with a funded team, or $80K to $150K on a lean path. |

**Status.** Live video, live captions from a speech service and accounts wait on paid services (LiveKit, a speech-to-text provider, Supabase), so the current version runs on recorded lectures and a local relay. Agora connects back to SAR in two places: its captions come from the same language layer as Aquila, and its presence states follow the rule that a student who turns their camera off is never flagged as disengaged. When its timeline speaks OSC, it will speak the ruleset in Section 5.
