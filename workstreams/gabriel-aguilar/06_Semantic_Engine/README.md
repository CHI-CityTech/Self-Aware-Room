# Language and the Semantic Engine



## 7. Language and the Semantic Engine

Aquila's caption tool grows out of the closed captioning system I built at The Public Theater, and in SAR the same text is raw material for the Semantic Engine. Sunima's engine already listens through a microphone, transcribes locally and turns certain words into numbers that TouchDesigner uses to choose an image, so the two are ends of one pipeline. The Statement of Work asks us to keep observation and interpretation apart, and a transcript is an observation. So Aquila sends text with a timestamp and a confidence value on /sar/semantic/engine/transcript/report/0, and the engine alone publishes meaning on its state addresses, including the answer "indeterminate" (Section 5.4).

The open question is lateness. A caption two seconds late is harmless on a screen and a problem when it is used as a cue, which is why the ruleset requires a timestamp on every semantic report and keeps the step from meaning to action inside show, where it can be refused.

**Status.** This workstream is design and research. I did not build or test a live message link between TouchDesigner and the Semantic Engine. Section 8 is the research behind it.
