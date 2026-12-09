# Taste Standards: the pass/fail bar every @runbyved edit must clear

Class: Standards skill: the bar, not the method. Skill 64 defines taste and craft, skill 66 defines the pipeline, skill 68 defines the creator models. This file turns those into numbers a checker can test without arguing about taste. If a rule here conflicts with a source skill, the source skill wins, note the conflict here, and tell Vedant.
Owner agents: Vera (Checker, owns this file and enforces it on every edit) → Alex (short-form), Bella (long-form), Carol (clips) build to it. Wren writes to it.
Date: 9 Dec 2026. Free-only rule stands (8 Dec 2026, Vedant). No em dashes in any writing, ever.

## §1 The bar in one paragraph

A @runbyved edit ships only when a stranger who has never heard of Vedant stops in the first 3 seconds because one belief they hold was just named and flipped, watches the next 30 to 60 seconds because every 3 to 5 seconds something new happens on screen that proves the flip, and leaves seeing one thing differently, able to say the new view in one sentence. The edit is a designed video, not a clip with captions: a title card that is the reframe, a takeaway card that is the shareable unit, word by word captions with one accent colour, a grounded subject, sound built with the voice on top, and a formula line (Topic plus Format plus Layout) that sits in an open, higher effort cell of the Effort Map. If any of that is missing, it is a draft, not a video.

## §2 Pass/fail checklist: 20 checks, objectively testable

Run on the final export, on a phone-sized preview, sound on and sound off. FAIL means fix before Vedant sees it. NO-SHIP means the draft does not ship at all until it passes, no exceptions.

1. [ ] **Hook in 3 seconds, three channels aligned (NO-SHIP).** Visual hook plus spoken hook plus text hook all say the same thing in the first 3 seconds. Test: play the first 5 seconds on mute. A stranger must be able to say what the video is about. Turn sound on. The first spoken line must say the same thing as the text. Job 1 v2 PASS. Job 2 v2 PASS.
2. [ ] **Hook is a perspective shift, not a tip list (NO-SHIP).** The first line names a belief the viewer holds and flips it. If the first line could introduce a list ("5 ways to", "3 habits for", "how to save more"), it fails. Job 1 v2 PASS ("IT WASN'T THE AUDIENCE"). Job 2 v2 FAIL: title is an honest testimonial frame ("WHY THEY LOVE KACHAVA"), no belief named, no flip. Recorded honestly in its README as footage with no reframe. It fails this bar, which is why it is a test edit, not a @runbyved reel.
3. [ ] **Title card under 8 words, readable in 2 seconds.** The title is the reframe, not the topic. Count the words. Time a stranger reading it. Over 8 words or over 2 seconds is a fail. Job 1 v2 PASS (4 words). Job 2 v2 PASS (4 words).
4. [ ] **Takeaway card at the end.** One final card, one sentence, the whole idea in the viewer's words. This is the shareable unit (Jack Gordon model, skill 68). No takeaway card is a fail. Job 1 v2 FAIL: ends on the ARBITRAGE pop, no final card. Job 2 v2 FAIL: ends on the last speaker, no final card.
5. [ ] **Subject grounded, face never cropped, headroom kept (NO-SHIP).** Face centred and fully in frame for the whole video. Top of the hair never touches the frame edge. No word, number, or face cut mid-way by any crop, cut, or zoom. Job 1 v2 PASS. Job 2 v2 FAIL: the 26.12s reframe cut jumps framing mid-sentence, and at 36.4s the speaker's hair touches the frame edge with no headroom left.
6. [ ] **Source sharpness: no soft upscale.** Source footage must be at least 1080 wide, or the layout must be designed so softness never shows (proof visual carries the frame, face is not the whole picture). A 480p source upscaled to 1080 and shown full screen is a fail. Job 1 v2 FAIL: 854x480 source upscaled to 1080 wide, soft throughout, especially the speaker windows. Job 2 v2 PASS (3840 wide source).
7. [ ] **No blurred-background filler.** The background behind a fitted frame must be a designed set, a real location, or a graphic that carries meaning. A blurred copy of the same frame used as filler is a fail. Job 1 v2 FAIL: dark blurred copy of the white slide behind the fitted frame, admitted as filler in its README. Job 2 v2 PASS (full screen crops, no filler background).
8. [ ] **Pattern interrupt every 3 to 5 seconds (NO-SHIP).** Measure the gaps between visible changes (new shot, punch-in, graphic, B-roll cut, text pop, title, lower third). The longest gap anywhere in the video must be 5 seconds or less. Job 1 v2 FAIL: first interrupt after the title is the cutaway at 21.6s, next pop at 32.2s, gaps of about 10 seconds. Job 2 v2 FAIL: longest gap about 7 seconds (9.9s to 16.9s segment runs on one lower third only). Closer, still over the bar.
9. [ ] **No caption spans a cut.** Every caption event must start and end inside one shot. Check by script against the cut list, count must be 0. Job 1 v2 FAIL (agent test, 9 Dec 2026): the shipped captions.ass has 3 line-level events spanning the cuts at 21.6s, 26.2s, and 32.2s, and the word-level file the render used was not shipped, so the earlier PASS cannot be reproduced from the shipped artifacts. Fix: ship the actual word-level caption file used in the render and re-run the span check on it. Job 2 v2 PASS (0 events crossing a cut, checked by the build script).
10. [ ] **Captions word by word, keyword highlighted, one accent colour.** Word-level timings, highlight follows the spoken word. One accent colour only, used on the words that carry the idea. Two accent colours is a fail. Job 1 v2 PASS (143 words, yellow #FFD60A). Job 2 v2 PASS (130 words, same yellow).
11. [ ] **Cuts land on beats and word boundaries.** No dead air, no cut half a beat off, no cut mid-word. Job 1 v2 PASS. Job 2 v2 PASS.
12. [ ] **Sound: voice clear, music ducked, loudness in range.** Voice clearly above music, music ducked at least 12 dB under voice, integrated loudness minus 14 LUFS plus or minus 1, true peak at or below minus 1 dBTP. Measure with a meter, not by ear. Job 1 v2 PASS (minus 14.55 LUFS, minus 1.99 dBTP). Job 2 v2 FAIL: minus 15.62 LUFS, 1.6 dB under target. Peak safety is the right call, the number still misses the bar, fix by rebalancing the mix, not by raising the limiter.
13. [ ] **No visible jump cut or framing jump mid-sentence.** A reframe inside one spoken sentence must read as a deliberate punch-in (matched framing, matched eyeline, motivated by the word). A jump the source did not have is a fail. Job 1 v2 PASS. Job 2 v2 FAIL: the 26.12s cut jumps from a medium shot to a tighter one mid-sentence. It was the least bad option against a face cut in half, and it still fails.
14. [ ] **Head check: first frame is the hook frame.** No black frames, no fade-in from nothing, no silence before the first word. Job 1 v2 PASS. Job 2 v2 PASS.
15. [ ] **Tail check: last 2 seconds watched frame by frame.** Render must end after the audio ends, never before. Last frame must show the speaker or the takeaway card, never an empty room. Job 1 v2 PASS. Job 2 v2 PASS.
16. [ ] **One idea lands in one sentence.** After watching once, a stranger can state the video's one idea in a single sentence. If they cannot, the video is not ready. Job 1 v2 PASS ("the video did it, not the audience"). Job 2 v2 FAIL: eight testimonials, no single idea. Acceptable only as a test edit.
17. [ ] **Formula line written, cell checked (NO-SHIP).** One line, Topic plus Format plus Layout, scored on the Effort Map (skill 26): crowded or open, effort 1 to 10. A crowded plus low effort cell with no layout change is a fail. Job 1 v2 PASS (Breakdown plus Split Screen / Full Screen Hybrid). Job 2 v2 PASS (Case Study plus Full Screen / Hybrid).
18. [ ] **No AI-slop tells.** No default font, no purple-cyan gradient, no 4-card grid, no perfect symmetry, no AI-face visuals, no generic stock look. Job 1 v2 PASS. Job 2 v2 PASS.
19. [ ] **CTA present and aligned.** One clear next step, on screen and spoken, matching the video topic. A one-word comment gate ("READ", "books", "loot") counts only if the thing traded for it exists. No CTA is a fail, even when the reason is honest. Job 1 v2 FAIL: no CTA. Job 2 v2 FAIL: no CTA, by design, no lead magnet exists. Recorded honestly in its README. Still a fail against this bar.
20. [ ] **Reward delivered.** The ending fully answers what the hook promised (skill 36, Reward Check). A half-answer is a fail. Job 1 v2 PASS (payoff line plus ARBITRAGE pop). Job 2 v2 PASS (final line delivers the promised customer reasons).

**Scorecard.** 20 checks. Job 1 v2 fails 6 (4, 6, 7, 8, 9, 19). Job 2 v2 fails 8 (2, 4, 5, 8, 12, 13, 16, 19). 11 of the 20 checks are failed by at least one v2 edit. Neither v2 edit ships under this bar. That is the point of the bar: v2 was "alright, basic good job" (Vedant, 9 Dec), and this file is what basic has to become.

## §3 Hook standards: first 3 seconds, first 6 seconds

The hook is the first 2 to 6 seconds, three channels, one message (skill 29). For @runbyved it has one extra job: it must be the reframe itself, not an announcement of a topic (skill 64 §11). The topic is implied, never announced. If the first line says what the video is "about", rewrite it.

**First 3 seconds.** All three of these must be true by 3.0s:
- The text hook is on screen and readable in 2 seconds (check 3).
- The spoken hook has named a belief and flipped it, in one sentence (check 2).
- The visual hook shows the topic, not just movement. Motion without meaning is a scroll-past (skill 29).

**First 6 seconds.** By 6.0s the viewer must also have:
- The lock-in: one reason to stay, a tease of the proof, a contrast, or an objection handled (Kallaway Lock-in Zone, skill 08).
- A second visual change. If the frame at 6s looks the same as the frame at 0s, the interrupt cadence (check 8) is already broken.

**Three proven patterns, from the creator models (skill 68).** Pick one per video, never stack two.

1. **The parable cold open (Jack Gordon).** Open on a surprising fact or credential, then ask the question it raises. Jack: "This CEO has a PhD in German social theory. If this philosopher is running a war machine, are we cooked?" The fact is the hook, the question is the lock-in. Use for Worldview and Money pillars, when a story from history reframes a present decision.
2. **The one-thesis contrarian claim (Jake Van Clief).** State the thesis flatly in the first line, then prove it with a mapping. Jake: "Agents are most definitely a waste of time." Then the file-tree mapping: every agent maps to a structure the viewer already knows. Use for AI and Money pillars, when the reframe is a mapping onto something familiar.
3. **Open on proof (Angus Sewell).** A real screen, headline, or site is on screen in second one. No setup, no intro, the evidence is the hook. Angus: "How to exploit a police auction" opens on the real auction site. Use for AI and New Concepts pillars, when a real artifact proves the claim faster than any sentence.

**The reframe line shape (skill 64 §11).** When none of the three patterns fits, use this: "The way you see X is backwards. [The reversal, stated flatly.]" Write five variants, pick the strongest, run the Hook Test (skill 36, prompt 02): would a stranger who has never heard of you stop for this line? The reversal must be true and provable with one exact number or concrete detail. A false reversal kills trust.

**Banned hook opens.** No greeting, no preamble, no "stop scrolling", no "welcome back", no "today we are talking about", no tip-list count in the first line.

## §4 Caption, title card, and graphics standards

**Captions.**
- Word by word, timed from word-level transcript timestamps (faster-whisper or whisperX). Line by line is the fallback, not the standard.
- Noto Sans Bold, 56 to 58 pt on 1080x1920, white, black outline. Readable on a phone held at arm's length in bright daylight. If you squint in the phone preview, it is too small.
- Bottom third, never over the face, never under platform UI (bottom 15 percent and top 12 percent are dead zones).
- One accent colour only, yellow #FFD60A, on the words that carry the idea. Everything else white. Two accent colours is a fail (check 10).
- Re-time at every cut. A caption never spans a cut (check 9). A caption never outlives its word by more than a beat.
- Silent-viewing test: watch the whole draft on mute. If the idea does not land without sound, the captions failed.

**Title card.**
- In the first 3 seconds. The reframe in under 8 words (skill 64 §11), readable in 2 seconds (check 3).
- Dark pill, one accent bar, keyword in yellow. Text starts at y240 or lower on 1080x1920. Never over the face.
- Motion: fast out, long settle, hold still so it can be read (skill 34). It lands, then it stops moving. A title that is still sliding when the viewer needs to read it has failed.

**Takeaway card.**
- Final card, one sentence, the whole idea (check 4). Jack Gordon model: huge serif sentence, the shareable unit ("Learn the language of the room you want to enter"). One sentence, no subline, no logo clutter.
- The card is what gets screenshotted. Design it to survive as a still image with no audio and no context.

**Lower thirds.**
- On first introduction only, name plus one credential, coloured bar that wipes in, then out. Once per speaker per video, not on every shot.
- At y1150 on 1080x1920 for talking head. Never over the face.

**Graphics.**
- One graphic per point, on screen at the moment it is said. A point with no visual is a point the viewer forgets.
- Graphics explain or emphasise only. A diagram that shows the idea (Manim), a number that counts up, a mapping that reframes the thing (Jake's file tree). A graphic that decorates is a graphic to cut.
- Numbers the script claims appear as on-screen text, so a muted viewer still gets them. Every number needs a checkable source (skill 03, bullseye proof).
- Storyboard before animating: motion graphics planned as reviewable static frames, Vedant accepts, revises, or rejects each frame before anything is animated (skill 57 step 4, skill 66 stage 3).
- One style per video. Two styles in one video looks like two videos stitched together. If the style hides the idea, cut the style.

## §5 Pacing and sound standards

**Pacing.**
- Pattern interrupt every 3 to 5 seconds, measured, longest gap 5 seconds or less (check 8). A static talking head for 10 seconds is a podcast, not a short.
- Rehook every 20 to 25 seconds on videos over 30 seconds: a new claim, a contrast, a question, a proof beat. A video with no rehook before a drop-off loses the viewer there (skill 64 §3).
- One effect per moment, never a showcase. Zoom punch on the key word, whip pan at most once per video unless the format is built on it, speed ramp on the beat. An effect earns its place only if it lands the line being said.
- Motion principles on every animation (skill 34): bigger moves take longer, fast out, long settle, small overshoot then settle back, parts arrive 2 to 4 frames apart, exits about 40 percent faster than entrances, it lands, then holds still so you can read it. Everything moving at the same speed, in straight lines, landing on the same frame is the AI-made tell. Fix the stagger first.
- Cuts land on beats and on word boundaries. Find tempo and onsets with librosa first, then place cuts (skill 57 step 9). A cut half a beat off feels wrong even when the viewer cannot say why.

**Sound.**
- Chain, in order, every time: denoise first, separate only if needed, generate music or SFX only where needed, mix with voice clear above music, normalise loudness last (skill 58).
- Music ducked at least 12 dB under voice. One music bed, low, never competing. If you notice the music, it is too loud.
- Whoosh on transitions, sparingly: one soft whoosh on a rehook or a big cut. A whoosh on every cut is noise, not design. One whoosh per rehook at most.
- Silence is a cue: 0.5 seconds of silence before a key line hits harder than any effect.
- Loudness minus 14 LUFS plus or minus 1, true peak at or below minus 1 dBTP (check 12). Measure with pyloudnorm. Peak safety beats the loudness target when both cannot be hit, but a miss is still recorded as a fail and fixed by rebalancing the mix.
- Licences: keep a source link for every music track, B-roll clip, and SFX file. MMAudio and AudioCraft weights are CC-BY-NC (non-commercial), flag for commercial use.

## §6 What never ships

The amateur tells. Any one of these is a fail, and most of them are already named in the v2 failure notes.

- **A static slide.** A chart, slide, or screenshot held still for the whole clip while a voice talks over it. The slide is proof, not the video. If the visual does not change, the video does not move. Job 1 v2: the slide is static for the whole 42 seconds, motion comes only from overlays.
- **A blurred-background filler.** A blurred copy of the same frame behind a fitted frame, used because the source does not fill 9:16. Job 1 v2. Fix it by re-shooting, re-framing with a designed layout, or choosing a source that fills the frame. Never by blurring the same frame.
- **A caption crossing a cut.** A caption that stays on screen across a cut it does not belong to. v1 failure, fixed in v2 by construction. Never regress.
- **A soft upscale.** 480p source blown up to 1080 and shown full screen. Job 1 v2. If the only source is low resolution, the layout must hide it (proof visual carries the frame) or the source is not used.
- **A jump cut at a punch.** A framing jump mid-sentence, especially on the payoff word. Job 2 v2 at 26.12s. A face cut in half is worse, but the jump still fails.
- **A tip-list hook.** "5 ways to", "3 habits for", "how to save more". The channel is a perspective shift, not tips (skill 64 §11). A tip list promises information. Only a reframe promises a new view.
- **A topic-list bio or title.** Listing subjects ("money, AI, psychology, GTM") instead of implying one shift. The bio rule stands: no NITK, no Mimesis, no topic list, no word "power" in the bio.
- **AI-face visuals.** AI-generated faces or imagery standing in for real visuals. A commenter on Jack Gordon said it plainly: "i like what you have to say, but wont folow until you get rid of AI face." Use real visuals. Never copy the AI-face look (skill 68).
- **A plain clip.** Talking head plus captions only. No title card, no lower third, no diagram, no B-roll, no effect. A clip is not an edit (skill 64).
- **A missing takeaway card, a missing CTA, or a missing reframe.** Checks 4, 19, and 2. A video that ends without restating the new view, without a next step, or without ever flipping a belief is unfinished, even if the edit is clean.
- **Text cut mid-word, mid-number, or mid-face.** By any crop, cut, or zoom. v1 failure. Never regress.
- **Lost frames at the tail, black frames at the head.** v1 lost the last 0.17s. Check the head and the tail frame by frame on every export (checks 14, 15).

## §7 Figma filter: which Lego Bricks fit Vedant, which to ignore

Source: skills 26, 27, 28 (Figma Lego Bricks board, read 8 Dec 2026). The filter rule: a format or layout fits only if it can carry a first-principles explainer, a belief named and flipped, with one idea per video. Master just the fit set. Do not practise the ignore set.

**Formats that fit (master these).**
- **Breakdowns / Explainers (effort 6.5).** Start with a concept, research it deeply, simplify it with visuals. The default format for first-principles explainers. Job 1 v2 used it.
- **Case Studies (effort 8.5).** Start with one example of success, verify the facts, document the proof. The proof-led format. Job 2 v2 used it, honestly.
- **A vs B Comparison (effort 4.5).** Two sides, contrasts must be real. The reframe as a comparison: the old view versus the new view.
- **Q&A (effort 2.5).** One question, one answer. Best example watched in full: why no AI can answer how many Rs in strawberry, tokenization explained, 6.37M views.
- **Common Trap / Mistake (effort 3).** Name the mistake, give the fix. For Vedant this is the "everyone believes X" trap: the belief itself is the trap.
- **Personal Learning / Epiphany (storytelling 15).** Start with a core learning to share. The reframe as a personal discovery, not a lecture.
- **Hero's Journey (storytelling 14).** A core problem leading to a transformation arc. Jack Gordon's parable format lives here.
- **Problem Solution (effort 4).** Frame a pain, then walk the fix. Only when the pain is a wrong way of seeing, not a productivity problem.

**Formats to ignore.**
- **Listicle (effort 2).** "Pick a number, list the items." Tip lists are banned for this channel (skill 64 §11). Most crowded cell on Board 3.
- **Tutorial (effort 7).** Step by step how-to. Teaches a skill, does not shift a view.
- **Reaction (effort 3.5).** Needs a base clip to react to plus a real take. No base clip, no format.
- **Skit / Humor, Day In The Life, Personal Update, About Me, Episodic Series.** Storytelling formats that need a life, a day, or a series to carry them. Not explainers.
- **Challenge (effort 10).** "You have to actually do the thing, on camera." Most open cell on Board 3, but not executable now. Revisit when a challenge is the idea, not the format.
- **Yap (effort 1).** Point camera, talk. The crowded corner. Never the default.

**Layouts that fit (master these).**
- **Split Screen (polish 6).** The speaker plus the proof visual, side by side. Kallaway's own stack (Board 3, "YOU ARE HERE"). Job 1 v2's layout family.
- **Full Screen / Hybrid (polish 7).** Talking head full screen, graphics layered in. Job 2 v2's layout. The clean default.
- **Whiteboard (polish 4).** Face plus whiteboard, big bold synced captions. Jake Van Clief's visual system. The mapping move needs a surface to draw the map on.
- **Visual Explainer, faceless (polish 7).** The idea shown as a visual, no face needed. For concepts where the diagram is the video.
- **Animation, faceless (polish 8.5).** Full motion graphics. The premium end. Only pick it when the animation can be executed cleanly on this VM (Motion Canvas, Manim, GSAP). A half-finished premium layout reads worse than a clean raw one.
- **Comparison / Clone (polish 5.5).** Two versions of the speaker argue it out. The A vs B format, made visual.
- **Visual Greenscreen (polish 5).** Background replaced with the proof image or video. The screen is the evidence (Angus Sewell model).
- **Vlog Hybrid, Direct plus VO (polish 8).** Direct to camera plus voiceover in-world. For proof that has to be filmed in the world, not on a screen.

**Layouts to ignore.**
- **Car Yap (1), Office / Room Yap (1.5), Notes / Article Greenscreen (2), Text Conversation (2.5), Gameplay Narration (3), Reaction Greenscreen (3).** Raw layouts in the crowded corner. Cheap format plus cheap layout is the oversupplied cell.
- **Podcast Clips, raw (3.5).** A podcast clip with no added visual is a plain clip. Only usable when upgraded with a proof visual, a title card, and interrupts, which is what Job 1 v2 attempted and what check 8 still failed.
- **Static Image / Slideshow.** No Board 2 card, no Effort Map row, no score. Unranked. A static slide held for a whole clip is the v2 failure in §6. Never the layout.
- **Man on Street, Skit layouts, Vlog Music, Vlog POV.** Need a street, a skit, or a wordless montage. Not explainers.
- **Stop-Motion (9).** Highest polish on the board, not executable on this VM in a reasonable edit time. Filed, not used.

**The master set (6 formats, 5 layouts).** Formats: Breakdown, Case Study, A vs B, Q&A, Common Trap, Epiphany. Layouts: Split Screen, Full Screen / Hybrid, Whiteboard, Visual Explainer, Animation. Every @runbyved reel starts inside this set. A video outside it needs Vedant's yes before scripting starts, with the reason written on the formula line.

## §8 How Vera enforces this file

1. **Every edit passes through this checklist before Vedant sees it.** No draft reaches him with an unchecked box. The checklist in §2 replaces skill 64's 14-point list as the working QA list for @runbyved edits. Skill 64 stays the reasoning behind the rules. If a rule here and a rule in skill 64 disagree, the source skill wins and the conflict is noted here.
2. **Score it in writing.** Vera writes the scorecard for each draft: check number, PASS or FAIL, one line of evidence (a timestamp, a measurement, a frame number). "Looks fine" is not evidence. A gap measured at 10 seconds is evidence. A loudness reading of minus 15.62 LUFS is evidence.
3. **NO-SHIP checks block the draft.** Checks 1, 2, 5, 8, and 17. A draft failing any one of them does not go to Vedant, no exceptions. Fix the weakest item first, then re-run the full checklist, not just the failed check.
4. **A fail with an honest reason is still a fail.** Job 2 v2's missing CTA and missing reframe were deliberate, honest calls, recorded in its README. They still fail checks 19 and 2. Honesty changes the note, not the verdict. A deliberate fail ships only with Vedant's explicit yes on that exact check, named by number.
5. **Compare against the model.** Every draft is also checked against the creator model it was built from (skill 68): same hook strength, same pace, same one-idea landing. Fix the weakest one first.
6. **Log the failures.** Vera keeps a running log per check: which checks fail most often, which edits failed them, what fixed them. When one check fails three edits in a row, it becomes the next thing the engine learns, not a note that gets re-read.
7. **Re-check the map monthly.** A formula that was open in December may be crowded by February (skill 26). Vera re-runs the Effort Map check on the master set monthly and updates §7 when a cell moves.
8. **Vera does not publish.** No publish, post, schedule, or send without Vedant approving the exact file, caption, and platform first. Vera's job ends at the scorecard.

## Checks before using

- This file does not replace skills 01, 02, 08, 26, 27, 28, 29, 36, 57, 58, 59, 64, 65, 66, 68. It is the pass/fail layer on top of them. Read those first when a rule needs its reasoning.
- Effort scores and crowded/open readings are the board's, read 8 Dec 2026, not measurements. Score each format again for yourself after one rep.
- The Effort Map's 14th column was cut off in the browser read. Do not cite cells from it.
- Board view counts and the "x" multiplier do not match current platform figures. Never quote a board figure as a current fact.
- The v2 scorecard in §2 is the baseline this file is judged against. The next edit that fails fewer checks is progress. The next edit that fails a check v2 passed is a regression.
