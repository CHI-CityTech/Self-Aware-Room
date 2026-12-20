# Agora — Precedent Research

Dec 10, 2026 · @Gabriel

Agora has no direct competitor. The products below each own one piece: a video room, a poll, an interactive video, a transcript or a party game. None of them designs the whole learning space. Agora's uniqueness is that it designs that space as one composed environment: the physical room, every screen in it, and an AI layer, all run from one cue-driven timeline. Read through CHI's Balanced Blended Space framework and the Self-Aware Room, Agora is a blended learning space, not another tool. The sections after the next one show why each precedent stops short of that.

## What makes Agora unique

Agora is a designed blended space for learning. The room, the shared screens, each student's two devices and an AI layer are composed together and cued as one experience. Every precedent builds a single surface. Agora builds the space those surfaces live in.

### A Balanced Blended Space for learning

CHI's [Balanced Blended Space](https://sites.google.com/view/balancedblendedspace/home) (BBS) framework describes how communication moves between physical, virtual and conceptual realities. It rests on two symmetries: space, (physical ⇔ virtual) ⇔ conceptual, and intelligence, cognitive ⇔ computational. A blended space becomes balanced when its spatial and intelligent forces carry symmetrical weight. CHI's [Blended Reality Performance System](https://sites.google.com/view/balancedblendedspace/blended-reality-performance-system) (BRPS) applies BBS to live performance, with AI as "a collaborator rather than a tool".

Agora is BBS applied to the classroom, and in effect a BRPS for teaching. Each existing platform is weighted to one corner of the BBS Quad. Agora is designed to balance all four.

| BBS element | Where precedents sit | How Agora balances it |
| --- | --- | --- |
| Physical space | Ignored by video rooms. Polling tools treat the room as a backdrop. | The room is a designed surface: projector mode now, a responsive projection-mapped room (SAR) next. In-room and remote students share one structure. |
| Virtual space | Over-weighted: the video grid or the slide deck is the whole class. | Laptop stage, phone controller and director console each have a defined role, synced by one session state. |
| Conceptual space | Left implicit, or scattered across LMS pages afterwards. | The lecture timeline, transcript, vocabulary, knowledge map and classroom memory make the course's ideas an explicit, navigable space. |
| Cognitive intelligence (humans) | Professors present and students react; engagement is scored. | The professor directs. Students act through signals, questions and answers, which stay voluntary and anonymous where they should. |
| Computational intelligence (AI) | Analytics or a bolted-on chatbot. | AI collaborates in authoring, live direction, captions and study (see below), with the human always holding the cue. |

BBS also asks for a formal language for mediation pathways, the route information takes from source to destination. Agora's cue model is already one: every event has a source (professor, student, AI, timeline), a pathway (relay or database), and destinations (phone, laptop, projector, room). Agora could become a teaching testbed for CHI's Syntax project.

The BRPS principles map onto Agora almost one to one: real-time synchronization, cross-reality interaction, audience interaction through apps and voting, and seamless transitions between physical and virtual.

### SAR: the Self-Aware Room as a classroom

In Spatial Augmented Reality, the user's physical environment is augmented with images projected directly into it, rather than through a headset ([Raskar & Low](https://www.comp.nus.edu.sg/~lowkl/publications/raskar_afrigraph2001.pdf)). Agora's projector mode is the first, flat step. The natural next step comes straight from Gabriel's Self-Aware Room work: projection-mapped walls, desks and whiteboards that respond to the same cue list.

- A quiz cue could wash the room in the activity's colour while phones light up.
- Poll results could grow on the wall as students vote.
- A break cue could change the room's lighting and projected surfaces.
- Agora's timeline could output OSC, so TouchDesigner, QLab or lighting desks follow the lecture.

No classroom platform treats the room as an output. This is Agora's most defensible idea, and it uses Gabriel's existing skills in projection mapping and show control.

### AI as stage manager, not surveillance

AI fits Agora as a stage manager and study partner, never as a watcher. Every use stays disclosed, optional and grounded in course material.

| AI role | What it does | Guardrail |
| --- | --- | --- |
| Authoring assistant | Suggests cue points, quiz questions, vocabulary and chapters from the transcript and slides | The professor approves every cue |
| Live director's assistant | Groups similar questions and flags where anonymous signals show confusion, so the professor can choose to replay or explain | Uses aggregated signals only, never individual monitoring |
| Caption and transcript engine | Live captions, speaker labels, corrections against the prepared script | Transcription is disclosed and opt-in |
| Study companion | Summaries, flashcards and practice questions, each linked to a timestamp in the lecture | Cites its source moment and states its limits |
| Classroom memory | Carries unanswered questions into the next session | Questions stay anonymous if asked that way |
| Spatial layer | Matches room visuals to the lecture's content, like the Self-Aware Room's semantic engine | Purely expressive; reads no student data |

### Why the integration is the product

Each precedent could add one Agora feature. None can copy the composition without rebuilding from the ground up:

1. **One timeline drives everything.** A single cue fires the phone's screen, the laptop's scene, the projected room and the AI's next suggestion together.
2. **Every surface has a role.** Room, shared screen, private phone and director's console are designed as parts of one space, not separate apps.
3. **Remote, hybrid and in-person share one model.** Blended-space design applies whether the room is physical, virtual or both.
4. **Privacy is built into the architecture.** Anonymous aggregation and no attention tracking are part of the data model, not a setting.

In short, Agora is to a lecture what a show-control system is to a theater: the layer that makes every element of the space act together.

## Video classrooms

The closest rivals have already moved past the plain meeting tool, but each one stays a single-screen video room with learning tools added on.

| Product | What it does | Where Agora goes further |
| --- | --- | --- |
| Zoom, Microsoft Teams, Google Meet | General meeting tools: video, screen share, chat, breakout rooms, recording. | They were built for meetings, not teaching. There is no lecture timeline, no second-screen role and no cued activities. |
| [Class](https://class.com/) | Built on top of Zoom and Teams. Adds attendance, quizzes, grading and one-on-one help, and serves 10M+ users at 1,500+ organizations ([360Learning](https://360learning.com/partner-marketplace/class/)). | Class inherits the meeting tool's single grid. It also measures engagement per learner, which Agora deliberately avoids. |
| [Engageli](https://www.engageli.com/products-services/virtual-classroom) | Purpose-built virtual classroom: collaborative tables, polls, whiteboards, AI tutor and quizzes, asynchronous Playback Rooms, engagement analytics. | Closest competitor. Its tables model is strong for group work, but its analytics are framed as "making engagement measurable". It has no phone controller, no prerecorded-plus-live direction and no projector mode. |
| [Minerva Forum](https://www.minervaproject.com/platform) | Proprietary platform for small, fully active seminars, with polls, breakouts, collaborative workbooks and outcome tracking. | Its pedagogy is excellent, but it is designed for small seminars, not lectures. It also uses per-student participation metrics. |

The gap these tools leave: all of them treat the laptop as the only screen, and all of them measure students more than they direct the experience.

## Audience response and synced-lesson tools

These tools already put students' own devices to work, but always as an answer pad, never as a second screen that changes with the lecture.

| Product | What it does | Where Agora goes further |
| --- | --- | --- |
| [Nearpod](https://www.tc.columbia.edu/digitalfuturesinstitute/learning--technology/instructional-guides--resources-1/self-paced-learning-guides/interactive-lesson-ideas-using-nearpod/) and [Pear Deck](https://www.schoollibraryjournal.com/story/using-pear-deck-and-nearpod-for-individual-and-collaborative-learning-tech-tidbits) | The teacher shares a code and the slide lesson syncs to every student device. | Slides only, with one device per student and no live video. A [Capterra reviewer](https://capterra.com/p/122875/Nearpod/reviews/) notes it is hard to see all students' work at once. |
| [Poll Everywhere](https://www.polleverywhere.com/use-cases/best-polling-tools-conferences-and-events), [Slido](https://www.questionpro.com/blog/best-live-polling-tools/), [Mentimeter](https://g2.com/categories/audience-response/free) | Polls, word clouds, quizzes, and Q&A with anonymous questions and upvotes, joined with a code. | Strong at single interactions, but they sit beside the lecture instead of inside it. They have no timeline, captions or presence. |
| [Top Hat](https://www.fau.edu/canvas/additional-tools/tophat) | Response system on students' phones: slides, polls, quizzes, attendance. Students pay about $24 a semester ([FAU](https://www.fau.edu/canvas/additional-tools/tophat/index.php)). | Its value is graded attendance and points, and app reviews complain about lost attendance points when it fails. Agora's phone role is participation, not compliance. |
| [Kahoot!](https://blog.polleverywhere.com/slido-alternatives) | Game-show quizzes with timers, music and leaderboards. | Its fun comes from competition and leaderboards. Agora keeps games optional, private and unscored. |

Agora borrows the code-to-join, upvoting and anonymous Q&A these tools proved. It adds what none of them do: the phone's screen changes on its own as the lecture moves.

## Interactive video and lecture capture

These tools proved that questions can be tied to timestamps in a video. They treat the result as homework, not as a live performance.

| Product | What it does | Where Agora goes further |
| --- | --- | --- |
| [PlayPosit / WeVideo Interactive](https://tlc.sols.asu.edu/technology/teaching-wevideo) | Questions, polls, discussions and pauses embedded at points in a video, assigned through Canvas. A live mode lets learners answer from phones ([WeVideo](https://wevideo.com/highered)). WeVideo bought PlayPosit in 2023 ([CU Boulder](https://oit.colorado.edu/playposit)). | The video sets the pace. There is no live professor who can hold, skip or repeat a cue, and no switching between recorded and live. |
| Edpuzzle | Self-paced video with embedded questions. | Self-paced only. |
| [Panopto](https://www.buffalo.edu/ubit/service-guides/teaching-technology/teaching-services-for-faculty/panopto/overview.html) | Lecture capture with automatic captions, search across spoken and on-screen words, in-video quizzes. | Excellent archive, but recording happens after the fact. Agora's lecture history is built during class, and student bookmarks and questions are tied to the same timeline. |

Agora's Lecture Studio uses the same timestamped-question idea, but runs it as a live cue list. The professor can override any cue, and both devices react to each one.

## Precedents outside education

Agora's two biggest ideas come from entertainment and live production, not from edtech.

- **[QLab](https://en.wikipedia.org/wiki/QLab) (Figure 53, 2006).** Show-control software for theater: designers build a list of sound, video and lighting cues, and an operator runs the show by pressing GO. Agora's director console uses the same model. The professor's cue list fires activities across every phone and screen. Agora's addition is an audience that answers back, which theater cues never have.
- **[Jackbox Games](https://builtin.com/articles/jackbox-games-design-party-pack).** Everyone's phone is a controller and a shared screen shows the game. Jackbox's engineers point out that this lets the game send private instructions to each player. Agora brings that model to the classroom: a projector or laptop as the shared screen, and the phone as a private, changing controller. Jackbox is entertainment only and has no captions, transcript or record.
- **Broadcast tools (OBS, StreamYard, mmhmm).** Scene switching, picture-in-picture and lower thirds. Agora's preset presentation states borrow this vocabulary, but with the scene change tied to a teaching moment.

This is where Gabriel's own background in show calling and video production is an advantage. Edtech companies rarely design from the stage manager's chair.

## Captions, study tools and fidget research

- **Captions and transcripts.** Panopto, Otter and the meeting tools all produce transcripts, usually as an accessibility feature added afterwards. Agora treats captions as a designed visual layer and as the backbone of the study archive. That transcript also forms the ground of Transcript Runner.
- **Study tools (Quizlet, Anki, Notion).** These are separate apps where students rebuild material by hand. Agora's study workspace fills itself from the lecture: highlights, bookmarks and vocabulary each link back to a moment in class.
- **Fidgeting and doodling evidence is mixed.** A 2013 study found fidgeting predicted retention independently of attention ([Farley et al.](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2013.00619/full)). Two later experiments found doodling neither reduced mind-wandering nor improved recall, while note-taking did best ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11295400)). Reviews find fidget toys often distract users and classmates ([Edutopia](https://www.edutopia.org/article/do-fidgets-help-students-focus)).

Transcript Runner should therefore be run as an experiment, not sold as a benefit. Its design already leans toward the evidence: the game is made of the lecture's words, collects vocabulary, and gives way to activities. Its defining bet is that the fidget can double as note-taking. The A/B study in Agora's research plan should test exactly that.

## Capability comparison

Agora is the only product in this set that covers every row. Each rival is strong in one or two.

| Capability | Zoom / Teams | Class | Engageli | Nearpod | Poll Everywhere / Slido | PlayPosit | Panopto | Jackbox | Agora |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Live video | Yes | Yes | Yes | No | No | No | Webcast | No | Planned (LiveKit) |
| Phone as a second screen that changes with the lecture | No | No | No | Partly | Answer pad | Answer pad | No | Yes | Yes |
| Cued timeline the professor directs live | No | No | No | Slide pacing | No | Fixed video | No | Fixed game | Yes |
| Prerecorded and live in one session | No | No | Playback Rooms | No | No | Partly | No | No | Yes |
| Projector mode for in-person classes | No | No | No | Yes | Yes | No | No | Yes | Yes |
| Designed captions and a searchable transcript | Basic | Basic | Basic | No | No | No | Yes | No | Yes |
| Anonymous signals, aggregate only | No | No | No | No | Partly | No | No | No | Yes |
| Per-student engagement scoring | Some | Yes | Yes | Reports | Response history | Yes | Analytics | No | Deliberately no |
| Study workspace linked to class moments | No | No | Partly | No | No | No | Partly | No | Yes |
| Optional fidget game | No | No | Gamified | No | No | No | No | Yes | Yes |

"Partly" and "Some" are judgments from the sources cited in the sections above, not vendor claims.

## How Agora goes further

Agora's edge comes from four design moves. None of them is a single feature a rival could copy in a sprint.

1. **The class is a show, and the professor is the director.** QLab's cue list and GO button, applied to teaching. Interactive video tools fix the pace in the video; Agora fixes it in the professor's hands. The professor can hold, skip, repeat or improvise any cue, live or recorded.
2. **Two screens with two jobs.** Jackbox showed that a phone works best as a private controller beside a shared screen. Agora applies that to the laptop and projector, and stays fully usable with one device. Rivals either ignore the phone or reduce it to an answer pad.
3. **One architecture for remote, hybrid and in-person classes.** The same session state drives laptops, phones and the room projector. Rivals are either online-first (Engageli, Class) or room-first (Top Hat, Poll Everywhere).
4. **Engagement by design, not by surveillance.** Engageli, Class and Minerva market per-student engagement measurement. Agora's signals are anonymous and hidden below 3 senders, presence states are never scored, and cameras never switch themselves on. Institutions and students increasingly push back on monitoring, so this is a selling point, not only an ethical stance.

### Risks

- **Incumbents can bolt on features.** Zoom and Teams marketplaces already host Class and Slido. Agora's defense is the integrated directed experience, plus LMS integration so it is not an island.
- **Professors' authoring time.** Minerva notes that good active learning is time-consuming and risky for faculty ([Minerva](https://minervaproject.com/insights/3-ways-to-make-active-learning-work)). The Studio needs templates, reusable lectures and AI-assisted cue suggestions.
- **Phone distraction.** Using phones in class invites the distraction that schools try to ban. The design answer is that the phone's screen is always relevant, and games give way to activities.
- **Unproven gamification.** Evidence on fidgeting is mixed, so Transcript Runner must earn its place through testing.

### What to borrow

- Engageli's table-based group work, for Agora's collaborative learning features.
- Slido's Q&A moderation and upvoting, which Agora already mirrors.
- Panopto's search across speech and on-screen text, for the study workspace.
- Top Hat's and Poll Everywhere's LMS grade sync, for course adoption.

## Sources

- [Engageli: Virtual classroom platform](https://www.engageli.com/products-services/virtual-classroom)
- [Class (class.com)](https://class.com/) · [Class on 360Learning](https://360learning.com/partner-marketplace/class/)
- [Minerva Project: Platform](https://www.minervaproject.com/platform) · [3 ways to make active learning work](https://minervaproject.com/insights/3-ways-to-make-active-learning-work)
- [Columbia TC: Nearpod lesson ideas](https://www.tc.columbia.edu/digitalfuturesinstitute/learning--technology/instructional-guides--resources-1/self-paced-learning-guides/interactive-lesson-ideas-using-nearpod/)
- [School Library Journal: Pear Deck and Nearpod](https://www.schoollibraryjournal.com/story/using-pear-deck-and-nearpod-for-individual-and-collaborative-learning-tech-tidbits)
- [Poll Everywhere: Best polling tools 2026](https://www.polleverywhere.com/use-cases/best-polling-tools-conferences-and-events)
- [FAU: Top Hat](https://www.fau.edu/canvas/additional-tools/tophat/index.php)
- [ASU: Teaching with WeVideo (PlayPosit)](https://tlc.sols.asu.edu/technology/teaching-wevideo) · [CU Boulder: PlayPosit is now WeVideo](https://oit.colorado.edu/playposit)
- [University at Buffalo: Panopto features](https://www.buffalo.edu/ubit/service-guides/teaching-technology/teaching-services-for-faculty/panopto/overview.html)
- [QLab (Wikipedia)](https://en.wikipedia.org/wiki/QLab)
- [Built In: Jackbox design principles](https://builtin.com/articles/jackbox-games-design-party-pack)
- [Farley, Risko & Kingstone (2013), Frontiers in Psychology](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2013.00619/full)
- [Doodling experiments (2024), PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11295400)
- [Edutopia: Do fidgets help students focus?](https://www.edutopia.org/article/do-fidgets-help-students-focus)

* [CHI: Balanced Blended Space](https://sites.google.com/view/balancedblendedspace/home) · [Theory](https://sites.google.com/view/balancedblendedspace/theory) · [Blended Reality Performance System](https://sites.google.com/view/balancedblendedspace/blended-reality-performance-system) · [Collaborating with AI](https://sites.google.com/view/balancedblendedspace/theory/collaborating-with-ai)
* [Raskar & Low: Interacting with Spatially Augmented Reality](https://www.comp.nus.edu.sg/~lowkl/publications/raskar_afrigraph2001.pdf)
