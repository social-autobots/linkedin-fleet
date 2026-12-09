# Taste and craft — what makes a short-form edit actually good

Class: Craft skill — the taste bar every edit must clear. This file is the verdict the v1 test edits were judged against and failed: plain clips, no graphics, no editing, no taste, subject not grounded.
Source: relearn pass 9 Dec 2026 — re-read of skills 01, 02, 08, 26–32, 36, 46, 57, 58, 59, 34, 47, plus the v1 failure notes (see "What v1 got wrong" below). Nothing here is new theory; it is the existing system turned into pass/fail rules.
Owner agents: Alex (short-form — builds to it) + Vera (Checker — owns the QA checklist at the end, and fails drafts that do not pass it). Bella uses it per long-form chapter; Carol uses it per clip.
Date: 9 Dec 2026. Free-only rule stands (8 Dec 2026, Vedant): no paid tiers, paid software, paid courses, or paid API plans. Gemini is NOT used — test with Muse's own model only.

## The one-sentence rule

A good short is not a clip with captions. It is a **designed** video: the subject is grounded in the frame, something visual happens every few seconds, the sound is built, and the first 3 seconds make a stranger stop — or it does not ship.

## What v1 got wrong (the failures this file exists to prevent)

- **Plain clips, no graphics:** talking head + captions only. No title card, no lower third, no diagram, no B-roll, no effect. A clip is not an edit.
- **Subject not grounded:** the speaker drifted in the frame, no consistent eye-line, no safe-zone discipline. The viewer had nothing stable to look at.
- **Crop cut slide text mid-word:** the 9:16 crop cut through on-screen text. Never crop through a word, a face, or a number.
- **Last ~0.17s of video frames lost:** the render ended before the audio. The tail of every export must be checked frame by frame.
- **One caption spanned a cut:** a caption stayed on screen across a cut it did not belong to. Captions follow words, not shots — re-time them at every cut.

## The formula first (skills 26–32, Figma Lego Bricks)

- Every video gets one written line before editing starts: **Topic + Format + Layout** (skill 26). No line, no edit.
- **Format** = how the information is explained (skill 27, 20 formats, effort 1–10). **Layout** = how it is shown (skill 28, 31 layouts, raw → premium). **Hook** = first 2–6 seconds, visual + spoken + text, all three saying the same thing (skill 29).
- **Effort Era (skill 26):** lazy copy/paste formats are oversupplied and underperform. Premium formats + premium layouts win. Cheap format + cheap layout is the crowded corner — do not ship from it. If the cell is crowded, change the layout first: it is the cheapest brick to change and the most visible.
- **Effort Map (skill 26):** 420 format × layout cells. Score the pick before editing: crowded or open, effort 1–10. A premium layout executed sloppily reads worse than a clean raw one — do not pick a layout you cannot execute cleanly.
- The hook is not a fourth brick bolted on at the end. It is the first 2–6 seconds of the same three choices, done well.

## 1. Subject grounding — the person in the frame

- **Face centred, never cropped:** the speaker's face stays in frame for the whole video. The 9:16 crop must keep the full face + headroom. If the source is landscape, reframe with a speaker-tracked crop (autoclip does this, skill 61) — never a blind centre crop.
- **Eye-line:** the speaker looks at the lens (or consistently at the same off-camera point if the format is an interview). A wandering eye-line reads as reading notes, not talking to the viewer.
- **Safe zones:** text starts at y240 or lower on 1080×1920 (below Instagram's top bar, skill 46). Graphics sit **above the head**, never over it. Captions sit in the bottom third, never over the face. Nothing important in the bottom ~15% (platform UI) or the top ~12%.
- **Never cut text mid-word, mid-number, or mid-face:** if a crop, a cut, or a zoom would slice a word, a number, or a face, reframe the shot or move the text. This is the v1 failure that must never repeat.
- **One framing per beat, changed on purpose:** a punch-in on a key line is a choice. A drift is a mistake. If the frame moves, it moves because the script said so.
- **B-roll covers cuts, it does not hide them:** cut to B-roll where the picture adds meaning (skill 57). A cut with no reason reads as a glitch.

## 2. Hook — the first 2–6 seconds (skills 01, 29, 36)

- **Three channels, one message:** visual hook + spoken hook + text hook all say the same thing in the first 2–6 seconds. If they disagree, the viewer scrolls. Run the **Sound Off Test** (skill 09): play the first 5 seconds on mute — can a stranger tell what the video is about? Turn sound on — does the first spoken line say the same thing as the text? If not, rewrite.
- **Triple Hook (skill 01):** Context (what this is) → Pull/Mirror (the viewer's own life, shown visually) → Whiplash (the opposite of what they expected). All three inside the first 3 seconds on short-form.
- **Four S's test (skill 08):** Subject stated, Stakes felt, Simple words, Superclear structure. Fail one, rewrite the hook.
- **No greeting, no preamble, no "stop scrolling":** the first line is the topic, not the channel (skill 12). "Here's how X works" beats "Welcome back" every time.
- **Hook Test (skill 36, prompt 02):** would a stranger who has never heard of you stop for this first line? If not, write five stronger versions and pick one.

## 3. Structure — the video after the hook (skills 02, 08, 36)

- **Kallaway structure (skill 08, supersedes 02):** Hook (1–2 sentences) → Lock-in Zone (2–4 sentences, one of six moves: tease proof, tease transformation, clarify contrast, magic box, objection handling, double down) → Body 1 (3–5 sentences, at least one contrarian take) → Rehook 1 (1 sentence) → Body 2 (second, different insight — the double hit) → Rehook 2 → optional Body 3 → CTA as a value ramp (skill 08).
- **Rehook every ~20–25 seconds:** attention resets on a rehook. A video with no rehook before a drop-off is a video that loses the viewer there.
- **One idea, one promise per video (skills 06, 08):** if you cannot state the top goal in one sentence, the script is not ready. Cut any body block that does not serve it.
- **Hook Retain Reward (skill 36):** hook = why they start, retain = keep a question open (lists, steps, stories), reward = fully answer what the hook promised. A hook that promises something the video never delivers is a broken promise — run the Reward Check (prompt 04) on every draft.
- **Too Boring Pass (skill 36, prompt 05):** last pass before export — delete every line that is not hooking, retaining, or rewarding. Show what survives.

## 4. Captions — word by word, readable on a phone

- **Word-by-word highlight:** captions highlight the word being spoken, in time with the voice (whisperX word timestamps, skill 61). Line-by-line captions are the fallback, not the standard.
- **Readable size and contrast:** white bold text with a black outline or a solid backing box, large enough to read on a phone held at arm's length. If you have to squint in the phone preview, it is too small.
- **Position:** bottom third, never over the face, never under platform UI. Text hook at the top two-thirds in the first seconds (skill 29), captions at the bottom after that.
- **Captions follow words, not shots:** re-time every caption at every cut. A caption must never span a cut it does not belong to (v1 failure). A caption must never outlive the word it captions by more than a beat.
- **Key words in brand colour:** one accent colour, used only for the words that carry the idea ("champion", "map", "90 days" in the skill 57 dry-run). Everything else stays white. Two accent colours is one too many.
- **Never crop a caption:** if the 9:16 crop would cut a caption line, reframe or re-time it. Captions are part of the picture, not an overlay you can ignore.
- **Silent-viewing test:** watch the whole draft on mute. If the idea does not land without sound, the captions failed.

## 5. Motion — the edit must move (skills 34, 47, 59)

- **Pattern interrupt every 3–5 seconds:** a new shot, a punch-in, a graphic, a B-roll cut, a text pop — something changes on screen every 3–5 seconds (skill 43: aim for a new shot every 2–3 seconds). A static talking head for 10 seconds is a podcast, not a short.
- **Zoom punch:** a hard punch-in on the subject on a key word, with a quick settle (skill 47, effect 2). Use it on the line that matters, not on every line.
- **Whip pan:** a 0.3-second sideways whip with motion blur between shots (skill 47, effect 1). One per video at most unless the format is built on it.
- **Speed ramp on the beat:** slow down at the moment that matters, snap back to full speed (skill 47, effect 20). Cuts land on beats and on words — find tempo/onsets with librosa first (skill 57), then place cuts.
- **Motion principles (skill 34), every animation:** bigger moves take longer (not proportionally); fast out, long settle; small overshoot then settle back; parts arrive 2–4 frames apart (stagger); long moves travel on an arc; exits ~40% faster than entrances; it lands, then holds still so you can read it. Everything moving at the same speed, in straight lines, landing on the same frame is the AI-made tell — fix the stagger first.
- **One effect per moment, not a showcase (skill 47):** an effect earns its place only if it lands the line being said. Pick from the 40 effects in skill 47 (whip pan, zoom punch, typewriter, split screen, sticker pop, highlight swipe, screen shake, lower third, Ken Burns, speed ramp…) — one per beat, never all of them.
- **Motion graphics only where they explain or emphasise (skill 57):** a diagram that shows the idea (Manim/Motion Canvas), a title that names it, a number that counts up (skill 47, effect 13). A graphic that decorates is a graphic to cut.
- **Storyboard before animating (skill 57, step 4):** motion graphics planned as reviewable static frames; Vedant accepts, revises, or rejects each frame before anything is animated. Animating first and fixing later wastes the most time.

## 6. Sound design — voice first, music ducked, effects sparse (skill 58)

- **Chain, in order, every time:** denoise first → separate only if needed → generate music/SFX only where needed → mix with voice clear above music → normalise loudness last (skill 58).
- **Voice clear above everything:** denoise every voiceover first (noisereduce on this VM; DeepFilterNet when installed). If the voice is muddy, no music or SFX will save the video.
- **Music ducked −12 dB under voice (skill 58):** one music bed, low, never competing. If you notice the music, it is too loud.
- **Whoosh on transitions, sparingly:** one soft whoosh on a rehook or a big cut. A whoosh on every cut is noise, not design.
- **Beat-synced cuts:** cuts land on the beat (librosa tempo/onsets, skill 57 step 9) and on word boundaries. A cut half a beat off feels wrong even when the viewer cannot say why.
- **Silence is a cue:** 0.5 seconds of silence before a key line hits harder than any effect (skill 57 dry-run).
- **Loudness:** normalise to −14 LUFS, peaks below −1 dBTP (skill 58). Check with pyloudnorm, not by ear alone.
- **Licences:** MMAudio and AudioCraft weights are CC-BY-NC (non-commercial) — flag for commercial use. Prefer permissive-licence tools for anything commercial. Keep a source link for every music track and SFX file.

## 7. Colour and contrast

- **One consistent look per video:** exposure and white balance matched across every shot. A cut that jumps in brightness reads as a mistake.
- **Contrast that survives a phone screen:** captions and text must read in bright daylight on a phone. White bold + black outline is the default because it survives. A thin light-grey font on a bright background fails.
- **One style per video (skill 59):** AnimeGANv3 look, or a VHS/retro ffmpeg grade, or clean — pick one. Two styles in one video looks like two videos stitched together. If the style hides the idea, cut the style.
- **Colour as meaning, not decoration:** the brand accent colour marks key words and key nodes only. Everything else stays neutral.

## 8. Title cards, lower thirds, and on-screen text

- **Title card in the first 3 seconds:** the video's promise as on-screen text, readable in 2 seconds (skill 29: a text hook too long to read in 2 seconds is too long). It says the same thing as the spoken hook.
- **Lower third on first introduction:** name + @handle on a coloured bar that wipes in (skill 47, effect 16), then out. Once per video, not on every shot.
- **On-screen text per point:** each body block gets its visual — a number, a label, a diagram — on screen at the moment it is said. A point with no visual is a point the viewer forgets.
- **Text never over the face, never under platform UI:** same safe-zone rules as captions (section 1). Text starts at y240 or lower on 1080×1920.
- **Numbers on screen:** every number the script claims appears as on-screen text, so a muted viewer still gets it (skill 03: bullseye proof needs a checkable source; link it in the caption).

## 9. The Effort Era check — is this worth making?

- **FBD filter (skill 09):** is this video First, Better, or Different? Name which one in one line. If none, do not make it.
- **TAS filter (skill 09):** does it serve the Target Authority Statement — the exact person, problem, outcome? If most viewers would be outside the TAS, reframe or kill it.
- **Outlier test (skill 09/42):** is the idea an outlier (5×+) from a 10k–250k account, or an original idea with a named reason it will work? Note the source.
- **Remix rule (skill 09, Lego Brick Deconstruction):** if remaking a winner, keep what works, improve everything else across the six bricks (topic, angle, substance, format, hook, visual layout). If nothing is improved, do not post it.
- **No AI-slop tells (skill 38, applied to video):** default font, purple-cyan gradient, 4-card grid, perfect symmetry, generic everything. The fix is the same as for carousels: reference a real style, exact fonts, exact colours — never describe "modern and clean" and accept the median.

## 10. Export — the file must be right, not just the edit

- **Spec per platform (SKILL.md):** 1080×1920, 9:16, 30fps, H.264 + AAC for Reels/TikTok/Shorts; captions burned in.
- **Check the tail:** watch the last 2 seconds frame by frame. The render must end after the audio ends, never before (v1 lost the last ~0.17s).
- **Check the head:** the first frame is the hook frame. No black frames, no fade-in from nothing, no 0.5s of silence before the first word.
- **One file per platform from the same master cut:** reframe, never re-edit the master.
- **Watch the draft once through on a phone-sized preview** before Vedant sees it (SKILL.md). Fix audio sync before showing it to anyone.

## QA checklist — Vera owns this, pass/fail, before Vedant sees a draft

Fail = fix before showing. A draft that fails 1, 3, 5, or 9 does not ship, no exceptions.

1. [ ] **Hook in 3 seconds** — visual + spoken + text, all three aligned, Sound Off Test passed. (FAIL = no ship)
2. [ ] **One idea lands** — say it in one sentence. If you cannot, the video is not ready.
3. [ ] **Subject grounded** — face centred and never cropped, eye-line steady, safe zones respected, no text over the face, no word/number/face cut mid-way. (FAIL = no ship)
4. [ ] **Captions** — word-by-word, readable on a phone, bottom third, re-timed at every cut, key words in one brand colour, silent-viewing test passed.
5. [ ] **Not a plain clip** — at least one title card, one lower third or diagram, and a pattern interrupt every 3–5 seconds. Graphics, motion, and sound are present, not just cuts. (FAIL = no ship)
6. [ ] **Motion** — zoom punch / whip pan / speed ramp used on purpose, motion principles (stagger, overshoot, arc, hold) followed, no same-frame landings.
7. [ ] **Sound** — voice clear above music, music ducked −12 dB, SFX sparse, one whoosh at most per rehook, silence used before a key line, loudness −14 LUFS.
8. [ ] **Cuts on beats/words** — no dead air, no caption spanning a cut, no lost frames at the tail, no black frames at the head.
9. [ ] **Formula on the Effort Map** — Topic + Format + Layout written on one line, cell checked (crowded/open, effort scored), FBD named. (FAIL = no ship if crowded + low-effort with no layout change)
10. [ ] **No AI-slop tells** — no default font, no purple-cyan gradient, no 4-card grid, no perfect symmetry, no generic stock look.
11. [ ] **Export spec matches** — 1080×1920, 9:16, 30fps, H.264 + AAC, captions burned in, tail and head checked frame by frame.
12. [ ] **Licences checked** — music/B-roll/SFX source links kept, non-commercial-only material flagged, no unlicensed track.
13. [ ] **CTA present and aligned** — one clear next step, keyword CTA (skill 32) if used: one keyword, one reward, on screen + spoken, matching the video topic.
14. [ ] **Reward delivered** — the hook's promise is fully answered by the end (skill 36 prompt 04). A half-answer is a fail.

**Fix the weakest item first. Do not ship a draft that fails 1, 3, 5, or 9.**

## How it works per platform

- Instagram / TikTok / Shorts (Alex, 9:16): the full checklist, every video. Hook in 3s, captions on, pattern interrupt every 3–5s.
- YouTube long (Bella, 16:9): the checklist per chapter — each chapter gets its own hook, grounding, and interrupts. Title card becomes the chapter card.
- LinkedIn (Tyler): same rules, slower pace; premium means clean and credible — a tidy diagram, a readable screen share, a well-lit face. Effects-heavy layouts read as off-platform.
- X (Steve): hook + one body block + CTA, under 60s. Same grounding and caption rules.
- Clips (Carol): every clip passes the checklist on its own, with a fresh hook and fresh title card. Never clip a middle body block with no hook.

## Checks before using

- This file does not replace skills 01, 02, 08, 26–32, 36, 57, 58, 59 — it is the pass/fail layer on top of them. Read those first when a rule needs its reasoning.
- If a rule here conflicts with a source skill, the source skill wins — note the conflict in the file and tell Vedant.
- The v1 failures listed at the top are the regression tests: every future edit is checked against them by name.

## 11. Persuasion — making a perspective shift land

Class: Writing skill — the persuasion layer for Vedant's mission. Owner agents: Wren (Writer — writes to it) → Alex (short-form) → Vera (Checker — fails any draft whose hook is a tip list, not a shift).
Date: 9 Dec 2026. Sources: skills 01, 05, 36, 53, 56 only. No copywriting repo from skill 67 is used here — 67 catalogues video-editing tools (captions, clippers, B-roll), not persuasion frameworks, so nothing from it is cited as a copywriting source. Nothing in this section is copied from anywhere; the worked lines below were written for this skill, in the frameworks' voice.

### The mission this section serves (Vedant, 9 Dec 2026 — do not restate it as a topic list)

The content is DEEPER than salary/money tips: how money is moving, how economies are moving, how thought works, psychology, people, understanding — the underlying principles. The mission: **change how the viewer VIEWS everything — perspective, but in a new way.** The topics are never stated plainly. They are implied through the reframe. If a hook announces the topic ("today: how economies work"), it has already failed — the viewer files it as a lesson and scrolls.

### The reframe line — one line that flips the view

The reframe line is the Whiplash (skill 01) made into the whole video's spine: Context + Mirror in the first breath, then the reversal. Shape: **"The way you see X is backwards — [the reversal, stated flatly]."** The reversal must be true and provable (skill 01 check) — a false reversal kills trust. Write five variants per idea (skill 01), pick the strongest, then run the Hook Test (skill 36, prompt 02): would a stranger stop for this line?

Worked examples (written for this skill, not copied — each implies its topic, none announces it):

1. Money movement — "The way you see money is backwards. You think you earn it. It moves before you do."
2. Economies — "Everyone thinks the economy is companies. It is what a few people believe next."
3. Thought — "You think you think your own thoughts. Most of them arrived before you did."
4. People / psychology — "Everyone thinks people change their minds with facts. They change when the story they are inside stops working."

Each one follows the same build: a mirror the viewer recognises as their own belief (skill 01, Pull/Mirror), then the opposite of what they expected (skill 01, Whiplash; skill 53, counter-intuitive claim, stated flatly). The body then proves the reversal with one specific, checkable detail — a number, a name, a moment (skill 53, proof must be specific; skill 56, one concrete detail or the story underperforms).

### The four moves, and what each one does for a perspective shift

- **"Everyone thinks X" opening (skill 56 + skill 53).** Skill 56's POV template — "Most [audience] believe X. I think that's wrong" — and skill 53's counter-intuitive claim are the same move in two forms: name the belief the viewer already holds, then contradict it flatly. For a perspective shift this is not a gimmick, it is the mechanism: the viewer's current view has to be named before it can be flipped. If the opening names no belief, there is nothing to shift. Use School B (skill 56) for thesis/POV posts, School A (a moment/admission/quote) when the shift arrives through a story.
- **Curiosity gap (skill 05 + skill 53).** Skill 05: the hook's only job is to earn the "see more" click — say what you found, hold back the how/why/number until after the cut. Skill 53: result first, how withheld. For a perspective shift, what is withheld is the *new way of seeing*, never the topic. Wrong use: hiding a tip ("3 things I do…"). Right use: the reversal is stated, the proof is withheld — the viewer stays to see whether the backwards claim holds up.
- **Authority anchor (skill 05 + skill 56).** Skill 05: lead with time, money, or volume, and use the exact number — specific beats vague. Skill 56: numbers belong in line 2–3, as proof after a human opening; for Vedant, authority is exact numbers from his own work, never borrowed authority. For a perspective shift the anchor is not "trust me, I'm an expert" — it is one exact, checkable fact that makes the reversal impossible to dismiss. A reversal with no anchor is an opinion; a reversal with one exact number is a claim the viewer has to reckon with.
- **Payoff contract (skill 05 + skill 36).** Skill 05: the hook is a promise, the body must keep it — if it says nine, deliver nine usable things. Skill 36: the reward must fully answer what the hook promised; prompt 04 (Reward Check) asks exactly what is missing, and a half-answer is a fail. For a perspective shift the contract is stricter than for a tip list: the payoff is not "here are the tips" but the reframe itself, delivered — the viewer must leave seeing X differently, or the hook lied. Run prompt 04 on every draft: does the ending fully deliver the new view the first line promised?

### The rule — hook = shift, never a tip list

1. **The hook must be a perspective shift, not a tip list.** If the first line could introduce a list ("5 ways to…", "3 habits for…", "how to save more"), rewrite it as a reversal. A tip list promises information; a shift promises a new view. Only the second is this channel.
2. **The topic is implied, never announced.** No "today we're talking about the economy", no "this is about psychology". The viewer should realise what the video was about only after the reframe lands. If the topic is named in the first line, the reframe has nowhere to go.
3. **The payoff must deliver the reframe the hook promised (skill 36, Reward Check).** The ending restates the new view in one line and shows the one piece of proof that makes it stick. A hook that promises a flipped view and ends with generic advice is a broken promise — Vera fails it (QA checklist item 14, skill 64).

Slippery Slide (skill 05) carries the shift through the body: every sentence exists to get the next one read, one idea per sentence, delete any line the viewer could skip without missing anything. Read-Aloud Test (skill 05) last: read the reframe out loud — if you would never say it to someone on a call, it is not your voice, rewrite it.

### Before / after — worked example (same idea, two versions)

- **Before — tip-list hook:** "5 money tips to save more every month." This announces the topic, promises information, and could have been written by anyone (skill 53 check: if the first line could be written by anyone, it is not a hook). The viewer files it as advice and scrolls.
- **After — perspective-shift hook:** "The way you see money is backwards. You think you earn it. It moves before you do." Same underlying idea (money), no topic announced, a belief named and flipped in three short lines, and the proof still owed — which is the curiosity gap (skill 05) doing its job. The body then shows one movement of money the viewer never noticed, and the ending restates the new view in one line.

### Titles and captions — the shift, compressed

- **Title = the reframe in under 8 words (skill 56: carousel slide 1 hook <8 words, applied to video titles).** The title is the reversal, not the topic. Examples: "Money moves before you do" (5 words). "You don't think your thoughts" (5 words). "People don't change with facts" (5 words). If the title needs a ninth word, it is explaining, not reframing — cut it.
- **Caption = the shift in one line + the question it leaves open.** Line 1 restates the new view in plain words ("Money isn't earned, it moves."). Line 2 is an open question the viewer has to answer for themselves ("What moved it today?") — questions convert better as closers than openers (skill 56), and an open question is what Retain means here: the question stays open in their head after the video ends (skill 36, prompt 03). No tip list in the caption, no announcement of the topic, no CTA that restates the lesson. One shift, one question.

### Checks before using

- Does the first line name a belief and flip it? If it lists tips, rewrite.
- Is the topic implied, never announced? If the first line says what the video is "about", rewrite.
- Does the ending deliver the exact reframe the hook promised (skill 36, prompt 04)? If it half-answers, say what is missing and fix it.
- Is the reversal true and provable, with one exact number or concrete detail (skill 01, skill 05, skill 53)? If not, drop the reversal — a false one kills trust.
- Title under 8 words? Caption one shift + one open question? Read the reframe aloud (skill 05) — if you trip, rewrite.
