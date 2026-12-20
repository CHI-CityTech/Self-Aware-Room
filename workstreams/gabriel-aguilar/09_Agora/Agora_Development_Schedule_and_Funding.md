# Agora — Development Schedule and Funding

Dec 10, 2026 · @Gabriel

Agora can reach a version 1.0 launch in about 18 months, from January 2027 to June 2028. That needs roughly $0.6M to $1.0M for a small funded team, or $80K to $150K for a lean path built on CHI and student labor. People are almost the entire cost: cloud services for pilot classes cost a few hundred dollars a semester. The critical path is privacy and institutional approval (FERPA review and IRB), not code. The working prototype already covers most of the MVP loop, so the schedule starts from a demo, not a blank page.

All dollar figures are estimates for planning, not quotes. Service prices are as published in late 2026 and change often.

## Schedule and milestones

Four phases, each ending in a gate that must pass before the next phase spends money. Spring and fall semesters set the pace: pilots must start when classes start.

| Phase | Dates | Build | Milestone | Gate to pass |
| --- | --- | --- | --- | --- |
| 0. Foundation | Jan – Feb 2027 | Production Supabase, LiveKit live video and screen share, Deepgram captions, accounts and roster, data-retention rules, Expo development build | Two real devices per student run a full class over the internet, not the dev relay | Security review passed; FERPA data map approved by City Tech IT; IRB protocol submitted |
| 1. Alpha pilot | Mar – Jun 2027 | Professor dashboard, Tricky Concepts, group work, accessibility audit (WCAG 2.2 AA), reconnection and low-bandwidth hardening | One City Tech / CHI course of 20–35 students runs Agora for 6+ weeks | 80%+ of sessions run without a show-stopping failure; students rate it above their usual tool; IRB approval for outcome research |
| 2. Beta | Jul – Dec 2027 | LMS integration (LTI 1.3 for Canvas, Brightspace, Blackboard), Lecture Studio uploads, AI authoring and study features, App Store and Play Store releases, Transcript Runner A/B study | Fall 2027: 3–5 courses across 2+ CUNY campuses, including one fully in-person course using projector mode | Retention and comprehension data collected; first paying or grant-funded institution committed |
| 3. Spatial and launch | Jan – Jun 2028 | SAR layer: OSC/timecode output so the Self-Aware Room, TouchDesigner or QLab follow the lecture; BBS mediation-pathway logging; multi-tenant billing | Spring 2028: one blended-space classroom pilot; Agora 1.0 public launch; BBS paper submitted | Two or more institutions on contract or pilot agreements |

The phases overlap slightly: the next phase's design work starts during the previous phase's pilot.

## Estimated funding

The funded plan assumes a small team: Gabriel as product lead and creative director, two full-stack engineers, a part-time designer and education researcher, and part-time legal and accessibility help. NYC contractor rates are assumed.

| Phase | People | Cloud and tools | Research, legal, accessibility | Hardware and space | Phase total |
| --- | --- | --- | --- | --- | --- |
| 0. Foundation (2 mo) | $40K – $70K | $1K | $5K – $10K | $2K (test phones) | $48K – $83K |
| 1. Alpha (4 mo) | $110K – $170K | $2K | $15K – $25K | — | $127K – $197K |
| 2. Beta (6 mo) | $200K – $320K | $5K – $10K | $25K – $45K | $3K | $233K – $378K |
| 3. Spatial and launch (6 mo) | $180K – $280K | $10K – $20K | $15K – $30K | $15K – $40K (projectors, sensors, room fit-out) | $220K – $370K |
| **Total, 18 months** |  |  |  |  | **$628K – $1.03M** |

### Why cloud costs stay small

One course of 30 students meeting twice a week for 75 minutes over 15 weeks uses about 67,500 video participant-minutes a semester.

- **Video:** [LiveKit Cloud](https://livekit.com/pricing.md)'s Ship plan ($50/month per [apicostcalc](https://apicostcalc.com/livekit.html)) includes 150,000 WebRTC minutes, then $0.0005 a minute. A single pilot course fits inside it. Bandwidth and recording are billed separately. Early-stage startups can apply for LiveKit's startup program ([LiveKit docs](https://docs.livekit.io/cloud/pricing/)).
- **Captions:** Deepgram Nova-3 streaming lists $0.0077 a minute ([Developers Digest](https://www.developersdigest.tech/models/speech/deepgram)). 30 sessions of 75 minutes is about $17 a semester per course.
- **Database and realtime:** [Supabase Pro](https://makerkit.dev/blog/saas/supabase-pricing) is $25 a month plus compute and usage, with Auth, Storage and Realtime bundled.
- **Hosting and AI:** Vercel Pro and LLM calls for authoring and study tools, roughly $50 to $300 a month at pilot scale (estimate).

At 50 courses, infrastructure is still likely under $3K a month, so the business model depends on per-course or per-institution licensing covering people, not servers.

### Lean path ($80K – $150K)

Gabriel leads, CHI students contribute through internships and course projects, the Self-Aware Room supplies the spatial hardware, and the pilots run within City Tech. This path is slower: plan 24 to 30 months instead of 18, with the LMS and app-store work delayed.

## Constraints

| Area | Constraint | Effect on the plan |
| --- | --- | --- |
| Privacy and law | FERPA covers student records; COPPA and state student-privacy laws apply if K-12 is ever in scope; recording and transcription need consent; the EU AI Act treats AI used in education as high-risk | Higher education only at launch. Signed data agreements before any pilot. Data minimization and retention limits built in. Consent per feature, as in the current join flow |
| Institutions | IRB approval for outcome research; IT security reviews; LMS integration needed for adoption; procurement moves at semester pace | Start approvals in Phase 0. Pilots must start with a semester or wait months |
| Technical | Live video quality on weak networks; phones in background tabs drop connections; Expo Go cannot run LiveKit's native modules, so a development build is needed; captions lag 300–800 ms | Low-bandwidth mode and audio-only fallback. Phone stays useful without a live connection. Record the Expo decision in STACK-AND-RISKS |
| Accessibility | WCAG 2.2 AA required by most universities; captions must be accurate enough for accommodation use | Accessibility audit in Phase 1. Human-corrected captions for recorded lectures |
| Students | Not everyone has two devices or data plans; phones distract | Laptop-only and phone-only both fully supported. Phone screens stay purposeful |
| Team and time | Gabriel graduates December 2026 and works in production; the team is small; four agent roles do not replace human reviewers for security and accessibility | Fund at least one senior engineer. Keep the human escalation rules in CLAUDE.md |
| Budget | Grant timing is slow (months from submission to award) | Bridge Phase 0–1 with CHI resources and small grants; apply for SBIR in parallel |
| Ethics | No surveillance or engagement scoring, which some buyers expect | Sell aggregate, voluntary comprehension data as the alternative. Make the principle part of the brand |

## Technology now and in 1–2 years

Build on what is reliable today, and design the interfaces so each layer can be swapped as the technology moves. The "by 2028" column is a judgment about direction, not a forecast with sources.

| Layer | Today (late 2026) | Likely by 2028 | How the plan hedges |
| --- | --- | --- | --- |
| Real-time video | WebRTC is mature; managed SFUs like LiveKit are cheap and well funded | Media over QUIC and better mobile networks lower latency; more AI agents join calls as participants | Video sits behind one adapter; the session engine never depends on the video vendor |
| Speech to text | Streaming cloud STT is accurate and costs under 1¢ a minute | On-device transcription in the browser (WebGPU) becomes practical, improving privacy and cost | Caption pipeline accepts any source; plan an on-device option for privacy-sensitive classes |
| AI | LLMs can draft quizzes, summaries and cue suggestions from a transcript; quality needs human review | Real-time multimodal models can follow a live lecture and assist the professor as it happens; smaller models run on laptops and phones | AI is advisory only, with human approval, so better models slot in without changing the trust model |
| Phones and apps | Expo SDK 58 / React Native; web apps cover most needs | Progressive web apps gain more device features; fewer things require store apps | Keep the phone web companion equal to the native app |
| Spatial and SAR | Projection mapping, TouchDesigner and OSC are proven in performance; classrooms rarely use them | Cheaper short-throw and laser projectors, room sensing and mixed-reality headsets and glasses reach education pilots | The SAR layer listens to Agora's cue stream over OSC, so any room or headset can subscribe later |
| Regulation | FERPA, state AI-in-education guidance, EU AI Act obligations phasing in | Stricter rules on AI in grading and on monitoring students | Agora's no-surveillance design is ahead of this trend rather than exposed to it |

The main risk of building now is lock-in to a vendor or model that is overtaken. The main risk of waiting is that the meeting-tool incumbents add more classroom features first. Agora's response is to ship the integrated experience now, on swappable parts.

## Funding sources

| Source | Amount | Timing | Fit |
| --- | --- | --- | --- |
| [ED/IES SBIR](https://ies.ed.gov/funding/research/programs/small-business-innovation-research-sbir?ProgID=20) | Phase I $250K for 9 months; Phase II $1M for 2 years | Annual solicitation | Strongest fit: it funds education-technology prototypes and their evaluation |
| [NSF SBIR/STTR](https://entrepreneur.nyu.edu/blog/2026/06/02/nsf-just-relaunched-its-sbir-sttr-programs-heres-what-nyu-researchers-need-to-know/) | Phase I up to $305K; Phase II up to $1.25M; Fast-Track up to $1.56M | Next deadlines March 4 and July 7, 2027 | Good fit; STTR suits a CUNY/CHI research partnership. Requires forming a company |
| NSF I-Corps (via a regional hub) | Training plus small grants | Rolling cohorts | Customer discovery before SBIR; strengthens the proposal |
| CUNY and CHI | Internship hours, space, Self-Aware Room hardware, faculty advisors | Now | Funds the lean path and the pilots |
| LiveKit startup program and cloud credits (AWS, Google, Vercel) | One year of LiveKit's Scale plan plus credits | Apply in Phase 0 | Covers nearly all infrastructure for the first year |
| Edtech accelerators and angel investors | $50K – $500K | After alpha data | Only once there is pilot evidence; dilutes ownership |

A realistic sequence: CHI resources and cloud credits for Phases 0–1, an ED/IES or NSF SBIR Phase I submitted in spring 2027 to fund Phase 2, then a Phase II or institutional licenses to fund Phase 3.

## Sources

- [LiveKit Cloud plans](https://livekit.com/pricing.md) · [LiveKit pricing docs (startup program)](https://docs.livekit.io/cloud/pricing/) · [apicostcalc: LiveKit reference pricing](https://apicostcalc.com/livekit.html)
- [Developers Digest: Deepgram rates](https://www.developersdigest.tech/models/speech/deepgram)
- [MakerKit: Supabase pricing 2026](https://makerkit.dev/blog/saas/supabase-pricing)
- [ED/IES SBIR program](https://ies.ed.gov/funding/research/programs/small-business-innovation-research-sbir?ProgID=20)
- [NYU Entrepreneurial Institute: NSF SBIR/STTR relaunch](https://entrepreneur.nyu.edu/blog/2026/06/02/nsf-just-relaunched-its-sbir-sttr-programs-heres-what-nyu-researchers-need-to-know/)
