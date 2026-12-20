# Agora — ChatGPT Asset Prompt Library

Dec 9, 2026 · @Gabriel

This library holds 70+ copy-ready image prompts for every Agora asset. Each follows the "Learning comes together" brand guide: violet-led palette, sunrise arches, amphitheater bands, speech bubbles and warm, inclusive illustration.

## How to use

1. Open a new ChatGPT chat and attach the brand guide image.
2. Paste the **master style block** below as your first message. Wait for ChatGPT to confirm it before you send anything else.
3. Send one prompt per message, top to bottom within a section. Logos come first because later prompts refer to them.
4. Download each result at full size and save it with the filename given under its prompt.
5. When a section is done, bring the files back here (see the last section).

Tips for ChatGPT image generation:

- Start a new chat per section so earlier images don't pull later ones off-model. Re-paste the master block each time.
- Ask for edits in the same thread ("keep everything, make the violet deeper") rather than re-rolling from scratch.
- Image models only follow hex codes approximately. Expect to correct colours later. Logos and icons get redrawn as clean vectors either way.
- Keep words in images short. Long text comes out garbled, so UI mockups use 1–4 word labels only.
- Ask for "transparent background" on logos, icons, shapes and characters. If it gives you a flat background instead, ask for "pure white #FFFFFF background, no shadow" so the background is easy to remove.

### Master style block (paste first, every chat)

```text
You are generating brand assets for AGORA, an interactive dual-device classroom platform. Tagline: "Learning comes together." Sub-line: "The interactive classroom." Follow this brand guide exactly for every image in this chat.

PALETTE (60% neutral / 30% violet / 10% accents):
- Agora Violet #7024B3 (primary)
- Dialogue Pink #F72585
- Sunrise Gold #FFB703
- Warm Orange #FF7900
- Connection Teal #00B8B0
- Sky Blue #0096EB
- Growth Green #42B84B
- Neutrals: Ink #231936, Canvas #FAF7F2 (warm off-white), White #FFFFFF
Use dark Ink text on light accent fills; white text on deep violet.

TYPE: headlines in a rounded, heavy geometric sans like Nunito Sans ExtraBold/Black; UI text in a clean neutral sans like Inter.

SHAPE LANGUAGE: sunrise arches with short rounded rays (energy, progress); amphitheater bands, curved stacked rainbow stripes (community, layers); rounded speech bubbles (dialogue); soft circles (people, presence); pill shapes (actions, choices); an 8-point grid with 24/16/8 px corner radii. Everything is rounded and friendly. No sharp corners.

MOTIFS: a lavender Greek stoa/colonnade with round arches (the ancient agora), sunrise, steps of an amphitheater, small leafy plants.

ILLUSTRATION STYLE: warm, modern, flat-to-soft-shaded editorial illustration. Clean outlines in deep ink-violet, gentle gradients, rosy cheeks, expressive friendly faces. A diverse cast of students and educators with varied skin tones, hair textures, body types, ages and abilities (including headphones, hijab, glasses, wheelchair users and hearing aids where natural). People collaborate with laptops and phones together.

MOOD: warm, curious, clear, welcoming, calm. Brand line: "Designing for engagement rather than demanding attention."

AVOID: corporate stock-photo look, cold blues, neon, dark moody lighting, sharp angular shapes, cluttered compositions, surveillance or webcam-monitoring imagery, copyrighted characters, real brand logos, any text except what I specify.

Reply "Ready" and wait for my first asset request.
```

### File naming

Use `agora-<group>-<name>-v<N>.png`, for example `agora-logo-primary-v1.png` or `agora-icon-chat-v2.png`. Keep every round. Picking from versions is easier than recreating one.

## 1. Logo system

Generate the primary badge first. Then attach your favourite result to each later logo prompt so every variant matches it. Treat these outputs as concept art: the final logo gets rebuilt as a clean vector (SVG).

### 1.1 Primary badge (the emblem alone)

Square 1024×1024 · `agora-logo-badge-v1.png`

```plain
Create the AGORA logo emblem on a transparent background, centered, flat vector style, no text. A circular badge whose outer ring is a thick rounded stroke with a smooth gradient from Agora Violet #7024B3 at the top left through Dialogue Pink #F72585 to Warm Orange #FF7900. At the bottom right the ring flows into a small rounded speech-bubble tail, so the whole badge reads as a speech bubble. Inside, top: a half sunrise in Sunrise Gold #FFB703 with 7 short rounded rays fanning upward. In front of the sune: a lavender-violet Greek colonnade with 4 to 5 simple rounded columns and a flat roof. In front of the columns: three simple friendly people icons (round heads, rounded shoulders) in violet, pink and teal, side by side. Below them: three curved amphitheater bands stacked like a smile, in Dialogue Pink, Warm Orange and Connection Teal #00B8B0. Bold, simple geometry that reads clearly at 32px. Even line weights, rounded ends, no gradients except the ring, no shadows.
```

### 1.2 Wordmark

Wide 1536×1024 · `agora-logo-wordmark-v1.png`

```text
Create the word "Agora" as a logo wordmark on a transparent background. Spell it exactly A-g-o-r-a, capital A, the rest lowercase. Typeface: heavy, rounded geometric sans, similar to Nunito Black, tight but comfortable letter spacing, single-storey friendly letterforms. Each letter is a solid brand colour: "A" Agora Violet #7024B3, "g" Dialogue Pink #F72585, "o" Sunrise Gold #FFB703 blending to Warm Orange #FF7900, "r" Connection Teal #00B8B0, "a" Sky Blue #0096EB. Flat colour, no outline, no shadow, no 3D. Centered with generous empty space around it.
```

### 1.3 Stacked lockup (primary)

Portrait 1024×1536 · `agora-logo-stacked-v1.png`

```text
Using the attached Agora badge and wordmark, create the primary stacked logo lockup on a transparent background: the circular badge centered on top, the multicolour "Agora" wordmark centered below it. The wordmark is about 1.1× the badge's width. The gap between them is about one quarter of the badge height. Keep the colours and shapes identical to the attached images. Flat vector look, no added effects.
```

### 1.4 Horizontal lockup

Wide 1536×1024 · `agora-logo-horizontal-v1.png`

```text
Using the attached Agora badge and wordmark, create a horizontal lockup on a transparent background: the badge on the left, the "Agora" wordmark to its right, vertically centered. The wordmark's cap height is about 60% of the badge height. The gap between them equals the width of the wordmark's letter "o". Keep the colours and shapes identical. Flat vector look.
```

### 1.5 App icon

Square 1024×1024 · `agora-logo-appicon-v1.png`

```text
Create the Agora app icon: a rounded-square tile (iOS-style squircle, corner radius about 22%) filled with Agora Violet #7024B3, with a subtle lighter violet glow toward the top. Centered on it: the attached Agora badge, simplified. Its ring becomes a white rounded speech bubble, and the sunrise, colonnade, three people and amphitheater bands sit inside in full brand colours. About 70% of the tile width, perfectly centered, no text. Flat and crisp, readable at 60px.
```

### 1.6 Monochrome badge (violet)

Square 1024×1024 · `agora-logo-mono-violet-v1.png`

```text
Recreate the attached Agora badge as a single-colour monochrome logo in Agora Violet #7024B3 on a transparent background. Use only solid violet shapes and violet line work, with negative space separating the elements: the speech-bubble ring, sunrise rays, colonnade, three people and amphitheater bands. No gradients, no second colour. It must work for one-colour printing and embossing.
```

### 1.7 Monochrome reversed (white on violet)

Square 1024×1024 · `agora-logo-mono-reversed-v1.png`

```text
Same as the monochrome Agora badge, but in pure white #FFFFFF on a solid Agora Violet #7024B3 square background. Below the badge, add the word "Agora" in white, heavy rounded sans like Nunito Black. Centered, generous margin.
```

### 1.8 Favicon and small-size mark

Square 1024×1024 · `agora-logo-favicon-v1.png`

```text
Create an ultra-simplified version of the Agora badge for use at 16 to 32 pixels, on a transparent background. Keep only three elements: the violet-to-pink speech-bubble ring, a gold half-sun with 3 rays, and three tiny round people heads in violet, pink and teal. Very thick shapes, no fine lines, no colonnade, no amphitheater bands. Flat colour.
```

### 1.9 Clear-space and misuse sheet (for the brand book)

Wide 1536×1024 · `agora-logo-usage-v1.png`

```text
Create a clean brand-guideline sheet on Canvas #FAF7F2. Left half: the attached stacked Agora logo with a thin dashed lavender frame around it and four small violet letter "A" markers at the corners, showing the clear space equals the height of the wordmark's "A". Right half: a 2×3 grid of small "don't" examples, each with a small pink ✕ badge: the logo stretched, rotated, recoloured in grey, on a busy photo, with a drop shadow, and with the badge separated from the wordmark. Short labels under each, 1–3 words. Minimal and airy.
```

## 2. Icon set

The icons copy the guide's style: rounded 2px-style violet outlines, with one small accent fill where it helps meaning. Generate them in sheets of nine so the style stays consistent, then ask for single icons only to fix stragglers.

### 2.1 Icon style sheet template

Square 1024×1024 · `agora-icons-sheet-<N>-v1.png`

```text
Create a 3×3 grid of 9 UI icons on a pure white #FFFFFF background, evenly spaced, no labels, no text. Style for every icon: a 24px-grid line icon drawn with a uniform rounded stroke in Agora Violet #7024B3, round caps and joins, soft rounded corners, friendly and simple, plus at most one small solid accent fill in one brand colour (Dialogue Pink #F72585, Sunrise Gold #FFB703, Connection Teal #00B8B0 or Sky Blue #0096EB). The same stroke weight, size and optical balance across all 9. No shadows, no gradients, no 3D. The icons, left to right, top to bottom: [PASTE 9 ICONS FROM THE LIST BELOW]
```

### 2.2 Single icon fix

Square 1024×1024 · `agora-icon-<name>-v1.png`

```text
Redraw only this one icon to match the attached Agora icon sheet exactly (same stroke weight, violet colour, rounded style, single accent fill): [ICON DESCRIPTION]. Transparent background, centered, no text.
```

### 2.3 Icon list

Paste these into the template nine at a time.

| Sheet | Icon | What it shows |
| --- | --- | --- |
| 1 – Classroom core | video | a video camera, teal lens dot |
| 1 | chat | two overlapping rounded speech bubbles, pink dots |
| 1 | quiz | a clipboard with a checkmark and lines |
| 1 | captions | a rounded rectangle with "CC" |
| 1 | phone-pairing | a phone beside a laptop, joined by a small gold link |
| 1 | notes | a notepad with a pencil |
| 1 | transcript | a page of lines with a small play triangle |
| 1 | screen-share | a monitor with an upward arrow |
| 1 | whiteboard | an easel board with a squiggle |
| 2 – Participation | ask-question | a speech bubble with a question mark |
| 2 | anonymous-question | a speech bubble with a question mark and a small mask |
| 2 | raise-hand | an open hand with a gold spark |
| 2 | poll | three horizontal bars of different lengths |
| 2 | reactions | a smiling face with a small heart |
| 2 | attendance | a calendar with a check |
| 2 | group-work | three small people inside a circle |
| 2 | reading-response | an open book with a pencil |
| 2 | survey | a list with radio buttons |
| 3 – Comprehension signals | understand | a circle with a checkmark, teal fill |
| 3 | clarify | a lightbulb with a question mark |
| 3 | slow-down | a snail shell spiral, or a gauge pointing low |
| 3 | repeat | two circular arrows |
| 3 | ready | a flag on a short pole |
| 3 | confidence | a three-step meter |
| 3 | bookmark | a ribbon bookmark, gold fill |
| 3 | highlight | a marker pen over a line, gold fill |
| 3 | instant-replay | a circular arrow with "15" |
| 4 – Media and controls | mic-on | a microphone |
| 4 | mic-off | a microphone with a slash |
| 4 | camera-off | a video camera with a slash |
| 4 | play-pause | a play triangle beside pause bars |
| 4 | live | a broadcast dot with two arcs, pink fill |
| 4 | prerecorded | a film frame with a play triangle |
| 4 | volume | a speaker with waves |
| 4 | settings | a rounded gear |
| 4 | accessibility | a person in a circle, arms open |
| 5 – Platform | sync-devices | a laptop and phone with two arrows looping between them |
| 5 | timed-quiz | a stopwatch with a check |
| 5 | gamification | a game controller with a small star |
| 5 | lecture-timeline | a horizontal timeline with three markers |
| 5 | consent-camera | a camera with a small shield and check |
| 5 | hybrid | three people: one at a desk, one on a laptop, one on a phone |
| 5 | projector | a classroom projector beam onto a screen |
| 5 | knowledge-map | three connected nodes |
| 5 | director-mode | a clapperboard with a play triangle |
| 6 – Status and utility | take-a-break | a coffee cup with steam, gold fill |
| 6 | away | a door slightly open |
| 6 | listening | headphones |
| 6 | tech-difficulty | a plug with a small lightning zigzag |
| 6 | privacy | a closed eye inside a shield |
| 6 | notification | a bell |
| 6 | search | a magnifier |
| 6 | resources | a folder with a paperclip |
| 6 | dashboard | four rounded tiles in a grid |

## 3. Shape language

These are the guide's six building blocks, plus patterns built from them. Ask for transparent PNGs, and later use them as decorative layers in the UI and in marketing.

### 3.1 Shape kit sheet

Wide 1536×1024 · `agora-shapes-kit-v1.png`

```text
Create a sheet of the six Agora brand shapes on Canvas #FAF7F2, arranged in a 3×2 grid with generous space, flat vector, no text: (1) a sunrise arch: a gold half-sun with 7 short rounded rays in Sunrise Gold #FFB703 and Warm Orange #FF7900; (2) amphitheater bands: two curved, stacked rounded stripes like a gentle smile, pink-orange on top and teal below; (3) two overlapping rounded speech bubbles, violet and Dialogue Pink; (4) three overlapping soft circles in violet, teal and gold; (5) a long rounded pill in lavender violet; (6) a 4×4 grid of small rounded squares in pale lavender. Even, chunky, friendly geometry.
```

### 3.2 Individual shapes (one per message)

Square 1024×1024, transparent · `agora-shape-<name>-v1.png`

```text
Create a single Agora brand shape, centered, on a transparent background, flat vector, no text, no shadow: [CHOOSE ONE]
- sunrise: a Sunrise Gold #FFB703 half-sun with 7 short rounded rays, a soft orange inner glow
- amphitheater: three concentric curved stripes stacked like stadium steps, Dialogue Pink, Warm Orange, Connection Teal, rounded ends
- bubbles: a large Agora Violet speech bubble overlapped by a smaller Dialogue Pink bubble, tails pointing opposite ways
- presence-circles: three overlapping soft circles in violet, teal and gold, like a Venn of people
- pill: a lavender-to-violet rounded pill, 3:1 proportion
- colonnade: a lavender Greek stoa of 5 round arches on simple columns, soft violet shading
- rays: a burst of 9 short rounded rays in gold, like the sun's rays without the sun
```

### 3.3 Seamless pattern — light

Square 1024×1024 · `agora-pattern-light-v1.png`

```text
Create a seamless, tileable background pattern on Canvas #FAF7F2 using Agora shapes, sparse and calm: small sunrise arches, amphitheater-band curves, speech bubbles, soft circles and pills, scattered loosely at different rotations in pale tints of violet, pink, gold, teal and sky blue (about 25% opacity). Lots of empty space so text can sit on top. The edges must tile perfectly. No text.
```

### 3.4 Seamless pattern — violet

Square 1024×1024 · `agora-pattern-violet-v1.png`

```text
Same seamless Agora shape pattern, but on a solid Agora Violet #7024B3 ground, with the shapes in slightly lighter violet and a few small gold and pink accents. Subtle, tone-on-tone, perfect tiling, no text.
```

### 3.5 Section dividers and corner flourishes

Wide 1536×1024, transparent · `agora-shape-dividers-v1.png`

```text
Create a set of 4 decorative elements on a transparent background, flat vector, no text: (1) a wide, thin horizontal divider of a small gold sunrise flanked by two tapering amphitheater curves; (2) a corner flourish of three stacked amphitheater bands curving out of a corner in pink, orange and teal; (3) a horizon strip of a half-sun rising behind a rounded violet hill; (4) a row of 5 small lavender arches like a colonnade.
```

### 3.6 Footer horizon band

Wide 1536×1024 · `agora-shape-horizon-band-v1.png`

```text
Create a wide footer band like the bottom of the Agora brand guide: a large rounded violet pill shape across the middle, a gold sunrise with rays peeking over its top center, and layered curved amphitheater stripes in pink, orange, gold and violet sweeping up from the bottom corners. Leave the center of the pill empty for white text. Flat, warm, celebratory, no text.
```

## 4. Illustrations

Illustrations follow the guide's hero style: a warm, diverse cast in soft-shaded editorial illustration, under lavender stoa arches and sunrises. Generate the hero first, then attach it to every later prompt with "match the attached illustration style and character rendering exactly."

One rule for every scene: people use their devices *together*. Nobody looks surveilled, bored or alone at a screen.

### 4.1 Hero — "Learning comes together"

Wide 1536×1024 · `agora-illo-hero-v1.png`

```text
Create the Agora hero illustration. Three university students of different ethnicities sit together on the steps of a lavender Greek-style stoa with round arches. A young woman with long dark wavy hair in a coral sweater smiles at a laptop. A young man with curly hair and round glasses in a violet hoodie holds the laptop and talks excitedly. A young Black woman with headphones in a white tee holds a phone. A big Sunrise Gold sun with rounded rays rises behind the colonnade, with soft green leaves in the foreground corners. Warm, soft-shaded editorial illustration, clean ink-violet outlines, rosy cheeks, Canvas #FAF7F2 sky fading to warm peach. Leave clear space on the left third for a headline. No text.
```

### 4.2 Onboarding scenes (phone-friendly)

Portrait 1024×1536 · `agora-illo-onboard-<name>-v1.png`. Send each line as its own prompt, starting with: *"Match the attached Agora hero style. Portrait, the subject in the upper two-thirds, Canvas #FAF7F2 background with soft violet and gold shape accents, no text."*

```text
welcome: A smiling student waves from inside a rounded speech-bubble-shaped window, with a small lavender colonnade and rising sun behind them.
```

```text
pair-devices: A student holds a phone up to a laptop showing a QR code. A gold sparkle-link joins the two screens and both glow softly.
```

```text
consent-camera: A student calmly looks at a friendly card with three toggle switches (camera, microphone, captions), finger on one toggle, relaxed and in control. A small violet shield with a check floats nearby.
```

```text
join-class: A student walks through a big lavender stoa archway into a bright, sunny space where small rounded speech bubbles float like lanterns.
```

```text
captions-on: A student with a hearing aid reads big, clear caption text on a laptop. The caption band has a soft violet gradient and one word highlighted in gold.
```

```text
all-set: Two students high-five beside a laptop and a phone that both show a teal checkmark, with gold rays bursting behind them.
```

### 4.3 Classroom moments (desktop and marketing)

Wide 1536×1024 · `agora-illo-moment-<name>-v1.png`. Start each with: *"Match the attached Agora hero style, wide composition, no text."*

```text
professor-directs: A warm middle-aged professor with a beard and glasses stands at a laptop and gestures like a director cueing a show. Small colourful cards (quiz, poll, discussion) fly from the laptop toward the phones of three students at the edges.
```

```text
quiz-arrives: A student's phone lights up with a large rounded quiz card in teal and violet as the student leans in, curious. Behind them, a laptop shows a professor mid-lecture.
```

```text
ask-without-interrupting: A shy student types a question on their phone. It floats up as a pink speech bubble into a queue of other bubbles beside the professor, who smiles and nods.
```

```text
same-question: Several students' small speech bubbles merge into one big violet bubble with a "+3" style badge shape (no readable text), showing shared curiosity.
```

```text
group-work: Four diverse students in two places (two on a couch with a laptop, two on phones in a cafe) collaborate on one shared colourful board, joined by soft curved amphitheater-band ribbons.
```

```text
hybrid-classroom: A physical lecture hall with a projector screen showing big captions and a live poll bar chart. Students in seats hold phones, and on the screen edge two remote students appear in rounded video tiles. Lavender arches frame the room.
```

```text
lecture-studio: A professor at a desk with a microphone and ring light arranges colourful clips on a long timeline on a big monitor, like a video editor, with a cozy plant and mug nearby.
```

```text
rehearsal: A professor previews a lecture on a laptop and a phone side by side, both showing the same moment, with a small gold play icon shape above.
```

```text
fidget-runner: A student listens to a lecture on a laptop while idly playing a tiny runner game on their phone, where the ground is made of lines of text. Calm and focused, not distracted.
```

```text
study-later: A student in pajamas at night reviews highlighted transcript passages and bookmarks on a laptop, with a cozy lamp, tea and a soft violet night sky through the window.
```

```text
knowledge-map: Students look up at a large floating constellation of connected soft circles and lines in brand colours, like a map of ideas, under a lavender arch.
```

### 4.4 Empty and system states

Square 1024×1024, transparent · `agora-illo-empty-<name>-v1.png`. Start each with: *"Small spot illustration in the attached Agora style, simple, centered, transparent background, no text."*

```text
no-classes: An empty lavender arch with a small gold sun rising inside it and a welcome mat in front.
```

```text
no-questions: A single calm speech bubble resting on a cushion, with tiny gold sparkles.
```

```text
waiting-room: A cozy bench under a lavender arch, a steaming mug, and a small clock.
```

```text
reconnecting: A phone and a laptop reaching toward each other with a dotted gold line between them, gently smiling.
```

```text
offline: A paper plane resting on a rounded cloud, in soft violet.
```

```text
session-ended: A sun setting behind a colonnade, with three small amphitheater bands glowing.
```

```text
error: A friendly toppled stack of speech bubbles with one pink bubble showing an exclamation shape.
```

```text
success: A teal check mark inside a speech bubble, bursting with gold rays.
```

## 5. Avatars and presence states

Students can swap their camera for an avatar. Each state below must feel neutral or warm, never like a penalty: "Camera off" is a choice, not a warning.

### 5.1 Avatar base set

Square 1024×1024 · `agora-avatar-set-<N>-v1.png`

```text
Create a 3×3 grid of 9 student avatar portraits in the attached Agora illustration style, each head-and-shoulders inside a soft rounded-square tile with a pale brand-tint background (lavender, blush pink, butter gold, mint teal, sky blue, rotating). A diverse set: varied skin tones, hair textures and styles, ages 18 to 60, and some with glasses, a hijab, a hearing aid, headphones, freckles, a beard or a wheelchair-back visible at the shoulder. Friendly neutral expressions, looking slightly toward the viewer. Consistent proportions, line weight and lighting across all 9. No text.
```

Run it 3–4 times with "a different, equally diverse set of 9" for a library of 27–36.

### 5.2 Abstract avatar (no face)

Square 1024×1024 · `agora-avatar-abstract-v1.png`

```text
Create a 3×3 grid of 9 abstract Agora avatars for students who prefer not to show a face: each is a soft rounded-square tile with a simple person silhouette made of a soft circle head over a rounded arch body, in one brand colour on a lighter tint of the same colour (violet, pink, gold, orange, teal, sky blue, green, plus two two-tone mixes). Flat, friendly, no facial features, no text.
```

### 5.3 Presence state badges

Square 1024×1024 · `agora-presence-<state>-v1.png`. Attach one chosen avatar and send each line as its own prompt, starting with: *"Using the attached Agora avatar, show this presence state inside the same rounded tile, same style, no text:"*

```text
taking-a-break: The character holds a steaming mug with eyes softly closed. A small gold sun and a circular timer ring wrap gently around the tile edge.
```

```text
away: The character's chair is empty with a soft cushion, a small lavender door ajar beside it.
```

```text
listening: The character wears headphones with a calm smile, three soft violet sound arcs beside them.
```

```text
tech-difficulties: The character holds an unplugged cable and shrugs good-naturedly. A small dotted gold line is near the plug.
```

```text
requesting-privacy: The character's tile shows only a soft blurred silhouette behind a frosted lavender pane, with a small violet shield-and-check badge in the corner.
```

```text
hand-raised: The character raises a hand with a small gold sparkle, smiling.
```

```text
speaking: The character mid-sentence, with a soft teal ring glowing around the tile.
```

### 5.4 Break-ending reminder

Portrait 1024×1536 · `agora-presence-break-ending-v1.png`

```text
Create a gentle phone-screen illustration in Agora style: the attached avatar stretches and smiles, a sunrise peeking over a lavender arch behind them, and a circular gold progress ring around them almost complete. Calm and inviting, not urgent. Leave space at the bottom for two buttons. No text.
```

## 6. Transcript Runner game assets

The runner is a calm, optional fidget game whose ground is the live transcript. The guide shows a friendly green runner. Keep it an **original** character, not a copy of Chrome's dinosaur. Ask for sprite sheets on a flat colour background; they get cleaned up and sliced in code.

### 6.1 Runner character concept

Square 1024×1024 · `agora-runner-character-v1.png`

```text
Design an original mascot for Agora's "Transcript Runner" phone game: a small, round, friendly baby-dinosaur-like creature in Growth Green #42B84B with a Sunrise Gold belly, a tiny violet scarf, big kind eyes and stubby legs. Chunky, slightly pixel-inspired but smooth flat vector shapes, readable at 48px. It must not resemble Google Chrome's dinosaur: rounder, cuter, coloured, with a scarf. Show three views (front, side and a running pose) on a pure white #FFFFFF background. No text.
```

### 6.2 Run cycle sprite sheet

Wide 1536×1024 · `agora-runner-sprite-run-v1.png`

```text
Using the attached Agora runner character, create a sprite sheet of a 6-frame side-view run cycle in a single row, each frame in an equal-size square cell, the character the same size and baseline in every frame. Flat colours, clean edges, on a solid #FF00FF magenta background for easy removal. No text, no grid lines.
```

### 6.3 Action poses

Wide 1536×1024 · `agora-runner-sprite-actions-v1.png`

```text
Using the attached Agora runner character, create one row of 6 equal square cells on a solid #FF00FF background: jump (rising), jump (falling), duck, collecting a gold star, a happy celebration, and a gentle stumble (dizzy stars, still smiling). Same scale and baseline. No text.
```

### 6.4 Collectibles and obstacles

Square 1024×1024 · `agora-runner-items-v1.png`

```text
Create a 4×3 grid of small Transcript Runner game items in flat Agora style on a solid #FF00FF background, each centered in an equal cell: a gold star, a violet speech-bubble gem, a pink heart, a teal lightbulb, a sky-blue book, a gold key, a small cactus in Growth Green, a rounded rock, a small lavender column stump, a pink cone, an orange question-mark block, and a green checkpoint flag. Chunky shapes, readable at 32px, no text.
```

### 6.5 Parallax backgrounds by lecture chapter

Wide 1536×1024 · `agora-runner-bg-<chapter>-v1.png`. Send each as its own prompt, starting with: *"Create a horizontally seamless side-scrolling game background in flat Agora style, three clear depth layers (far sky, mid hills/buildings, near ground strip left empty for text), soft and low-contrast so foreground text stays readable, no text:"*

```text
sunrise-plaza: a pale peach sky with a big gold sun, a distant lavender stoa colonnade and soft green hills.
```

```text
library-hills: rolling violet hills with tiny book-shaped houses and floating pages like birds.
```

```text
coastal-amphitheater: a teal sea, a sandy-gold amphitheater carved into a cliff, sky-blue sky with rounded clouds.
```

```text
night-observatory: a deep Agora Violet sky with soft gold stars, a rounded observatory dome, and constellation lines.
```

```text
garden-path: lush green trees with round canopies, pink flowers, a winding path and a warm afternoon light.
```

### 6.6 Comprehension checkpoint card

Portrait 1024×1536 · `agora-runner-checkpoint-v1.png`

```text
Create a game-pause overlay illustration in Agora style for a phone: the runner character sits on a green checkpoint flag, looking up at a big rounded violet speech-bubble card with empty space for a question, and three empty pill-shaped answer slots in teal, gold and pink below it. A soft blurred game background behind. No text.
```

### 6.7 App store and title art

Wide 1536×1024 · `agora-runner-title-v1.png`

```text
Create title art for "Transcript Runner" in Agora style: the runner character mid-leap over a flowing ribbon made of soft grey text lines (illegible, suggestive of a transcript), collecting a gold star, with a sunrise and a lavender colonnade behind. The words "Transcript Runner" in heavy rounded violet type, like Nunito Black, top left. Only those two words.
```

## 7. Product mockups and presentation states

These are mood references and pitch visuals, not the real interface. The real screens get built in code from the brand guide. Keep labels to 1–4 words. Image models garble longer text, and garbled UI text is the main thing that makes mockups look fake.

Start each mockup with: *"Create a polished product UI mockup in the Agora brand (violet-led palette, Canvas #FAF7F2 or deep violet surfaces, rounded 16–24px cards, pill buttons, Nunito-style headings, Inter-style UI text). Crisp, flat, realistic device frame, soft shadow, short readable labels only:"*

### 7.1 Screen mockups

Size is in brackets on each prompt · `agora-mockup-<name>-v1.png`

```text
desktop-classroom (Wide 1536×1024): A laptop showing a live class. Left two-thirds: a warm professor video feed with a slide card titled "The feedback loop" showing three boxes, "Input → Process → Output". A caption band along the bottom with a soft gradient. A green "LIVE" pill top right. Right third: a "Classroom chat" panel with four short messages and round colour avatars. A bottom bar with a play button, "12:34 / 30:00", "Notes", "Transcript" and a teal "Phone paired ✓" pill.
```

```text
phone-quick-check (Portrait 1024×1536): A phone in a deep violet UI, header "Agora", title "Quick check", four rounded answer rows labelled "A. Input", "B. Feedback" (selected, teal, with a check), "C. Interface", "D. Storage", and a big teal pill button "Submit answer".
```

```text
phone-transcript-runner (Portrait 1024×1536): A phone showing the Transcript Runner game: a pale sky, the green runner character mid-run on a ground made of soft text lines, a small cactus ahead, a caption strip reading "outputs influence", and a violet pill button "Tap to jump".
```

```text
lecture-studio (Wide 1536×1024): A desktop editor in dark violet, "Lecture studio" top left, an audio waveform scrubber with a playhead, and a vertical stack of colour-coded timeline blocks: blue "Video 0:00–12:00", violet "Quiz 12:00", blue "Video 12:30–25:00", pink "Discussion 25:00". Feels like a nonlinear video editor.
```

```text
professor-control (Wide 1536×1024): A professor's broadcast-style control panel with a large preview of the classroom and a row of rounded scene buttons below ("Professor", "Slides", "PiP", "Quiz", "Break"), a question queue card on the right with small upvote counts, and an anonymous "Class pulse" card with four coloured bars.
```

```text
professor-dashboard (Wide 1536×1024): A light Canvas dashboard with a left sidebar (Courses, Lectures, Sessions, Results), a greeting header "Good morning", three course cards with colourful arch illustrations, and a "Tricky concepts" card listing three topics with soft bars. No student names or rankings.
```

```text
pairing-screen (Wide 1536×1024): A laptop showing a large rounded QR code card with the heading "Pair your phone", and a phone in front of it scanning, both with a gold link sparkle between them.
```

```text
consent-screen (Portrait 1024×1536): A phone sheet titled "Before you join" with four toggle rows: "Camera", "Microphone", "Captions", "Activity games", each with a one-line grey description line (illegible is fine), and a violet "Join class" pill.
```

```text
projector-mode (Wide 1536×1024): A lecture-hall projector screen showing a big question title, a live poll result with four rounded coloured bars, and large captions along the bottom, with silhouettes of students holding phones in the foreground.
```

```text
student-workspace (Wide 1536×1024): A laptop showing a personal study page: highlighted transcript passages in gold, bookmark chips with timecodes, a vocabulary card, and a small colourful knowledge-map graph in the corner.
```

### 7.2 Presentation-state storyboards

Wide 1536×1024 · `agora-storyboard-<name>-v1.png`. These show the motion team each transition. Start each with: *"Create a 4-panel horizontal storyboard (four equal rounded frames left to right, small gold arrows between them) in the Agora UI style, showing this transition step by step, no text except frame numbers 1–4:"*

```text
share-screen: The professor's full-screen video smoothly shrinks and moves to a rounded picture-in-picture tile in the bottom-right corner as slides grow in to fill the frame. In frame 4 the professor's background is removed so they float over the slide.
```

```text
recorded-to-live: A prerecorded lecture video pauses, gently dims and blurs, the live professor feed rises up from the bottom as a rounded card, then expands to full.
```

```text
question-spotlight: The class view, then a student's pink question bubble lifts out, grows into a large spotlight card centered on screen, then settles beside the professor in side-by-side.
```

```text
quiz-mode: The lecture view, a violet quiz card sweeps in from the right, the video shrinks to a small corner tile, and the phone in the foreground lights up with the same question.
```

```text
class-break: The lecture view fades to a warm sunrise break screen with a large circular countdown ring and a lavender colonnade, and in frame 4 students' tiles turn into calm break avatars.
```

```text
group-split: A grid of student tiles separates into four coloured rounded group rooms (violet, pink, teal, gold), then the four group boards come back together into one shared view.
```

### 7.3 Presentation-state stills (one per state)

Wide 1536×1024 · `agora-state-<name>-v1.png`. Use the screen-mockup opener, then one of: full-screen professor · full-screen presentation · professor picture-in-picture · background-removed professor overlay · student question spotlight · group discussion grid · side-by-side comparison · collaborative whiteboard · interactive demonstration · quiz mode · classroom break · prerecorded lecture mode · low-bandwidth mode (slides and captions only, no video).

## 8. Backgrounds and marketing

These cover in-app backgrounds, professor virtual backgrounds and launch marketing. For anything with a headline, generate a version with **no text** too. That clean copy is the one we use, with the real type set on top in Nunito Sans.

### 8.1 In-app backgrounds

Wide 1536×1024 · `agora-bg-<name>-v1.png`. Start each with: *"Create a soft, low-contrast background in Agora style, nothing in the center 60% so UI sits on top, no text:"*

```text
waiting-room: Canvas #FAF7F2 with a pale lavender colonnade along the bottom edge and a gentle gold sunrise glow from the lower left.
```

```text
break-screen: A warm sunrise gradient from peach to Sunrise Gold, with amphitheater bands curving up from the bottom corners and a few small floating soft circles.
```

```text
stage-dark: Deep Agora Violet #7024B3 fading to Ink #231936 at the edges, with very subtle tone-on-tone arch and circle shapes, for behind video and slides.
```

```text
login-splash: Canvas with large overlapping amphitheater bands in violet, pink, orange and teal sweeping in from the right, and a small sun at the top right.
```

```text
phone-lockscreen (Portrait 1024×1536): Deep violet with a single big gold sunrise behind a lavender arch at the bottom, stars above.
```

### 8.2 Professor virtual backgrounds

Wide 1536×1024 · `agora-vbg-<name>-v1.png`. Start each with: *"Create a calm video-call virtual background in Agora illustration style, slightly blurred like a shallow depth of field, the subject area (center and lower middle) quiet and uncluttered, no text:"*

```text
stoa-study: A sunlit study inside a lavender stoa, bookshelves between arches, plants, a gold sunrise through the far arch.
```

```text
amphitheater-steps: Warm stone amphitheater steps curving away, soft peach sky, distant colonnade.
```

```text
cozy-library: A warm library corner with a round window, violet armchair, lamp and stacked books.
```

```text
modern-studio: A bright minimal studio with Canvas walls, a framed Agora sunrise print, a plant and soft window light.
```

### 8.3 Marketing

```text
launch-poster (Portrait 1024×1536, agora-mkt-poster-v1.png): The Agora hero scene of three diverse students under a lavender stoa with a big sunrise. Top: the headline "Learning comes together." in heavy rounded violet type like Nunito Black. Below it, a lavender pill reading "The interactive classroom". The stacked Agora logo at the bottom. Only those words.
```

```text
social-square (Square 1024×1024, agora-mkt-social-<N>-v1.png): A bold square social post in Agora style: one large illustrated moment (for example, a phone lighting up with a quiz card) on Canvas, a violet rounded headline area at the top with the words "[2–5 WORD HEADLINE]", and a small Agora badge in the bottom right.
```

```text
social-story (Portrait 1024×1536, agora-mkt-story-<N>-v1.png): A vertical story post: a deep violet background, a phone mockup in the center showing a quiz card, gold rays behind it, the headline "[2–5 WORDS]" at the top in white rounded type, and the space at the bottom left empty.
```

```text
feature-trio (Wide 1536×1024, agora-mkt-features-v1.png): Three rounded cards side by side, each with a spot illustration: a laptop and phone in sync (violet), a speech bubble queue (pink), and big captions (teal). Each card has a 2-word title: "Two screens", "Every voice", "Clear captions".
```

```text
web-hero (Wide 1536×1024, agora-mkt-webhero-v1.png): The hero scene shifted to the right half, with the left half calm Canvas for a headline and buttons. A soft amphitheater-band curve along the bottom edge. No text.
```

```text
og-image (Wide 1536×1024, agora-mkt-og-v1.png): A link-preview card with Agora Violet background, the horizontal Agora logo in white on the left, the line "Learning comes together." beneath, and a small hero-style trio of students on the right.
```

```text
pitch-title (Wide 1536×1024, agora-mkt-pitch-title-v1.png): A presentation title-slide background: Canvas, a big gold sunrise rising from behind a lavender colonnade along the bottom, amphitheater bands in the corners, the top-left 50% empty for a title. No text.
```

```text
email-header (Wide 1536×1024, agora-mkt-email-v1.png): A wide, short email banner: the horizon footer band from the brand guide (violet pill, gold sunrise peeking over, curved bands in the corners), with the words "Designing for engagement" in white on the pill.
```

```text
merch-sticker-sheet (Square 1024×1024, agora-mkt-stickers-v1.png): A sheet of 8 die-cut stickers with white borders: the Agora badge, a gold sunrise, a pink speech bubble saying "Ask a question.", a teal pill saying "Ready to join?", a gold pill saying "Take a break.", the runner character, a lavender arch, and the word "Agora" in the multicolour wordmark.
```

## 9. Bringing assets back to Claude

Send each finished section back as a batch, and Claude turns the raster images into production assets. The suggested order is logos, icons, shapes, then everything else.

| You send | Claude produces |
| --- | --- |
| Logo PNGs (your picked version of each) | Clean SVG badge, wordmark, lockups, app icon and favicon set, colour-corrected to the exact hex codes |
| Icon sheets | A consistent SVG icon set on a 24px grid, with one stroke weight and React components |
| Shape kit and patterns | SVG shapes and CSS/SVG patterns for the UI |
| Illustrations and avatars | Background-removed, compressed WebP/PNG at 1× and 2×, named and placed in the asset library |
| Runner sprites | Sliced, transparent sprite sheets with frame data for the game |
| Mockups and storyboards | Reference only: real screens built in code, motion specs written from the storyboards |
| Marketing | Final layouts with real Nunito Sans / Inter type set over the no-text versions |

Before sending, check:

- [ ] One picked version per asset, filename per the naming rule (`agora-<group>-<name>-v<N>.png`)
- [ ] Largest download size available (not a screenshot)
- [ ] Note any colours that drifted from the hex codes, and any characters who changed between images
- [ ] Flag anything you want redone rather than cleaned up

To send: attach the files in this chat with one line per batch, such as *"Logos — picked v2 badge, v1 wordmark, v3 app icon."*
