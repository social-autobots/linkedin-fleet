# Caption Training: the caption system for @runbyved

Class: Craft skill, the caption layer every @runbyved edit is built to and checked against.
Source: caption study, 9 Dec 2026, 04:30-05:00 IST. Four reference reels from ~/workspace/runbyved-reference, studied frame by frame at 1fps plus faster-whisper tiny transcripts, measured against our v2 caption files (/tmp/j1-captions.ass, /tmp/j2-captions.ass, built by /tmp/v2common.py). No paid tools, no Gemini, ffmpeg + faster-whisper only.
Owner agents: Alex (short-form, builds captions to this file) → Vera (Checker, runs the test procedure in section 7 on every edit, fails drafts that do not pass it).
Date: 9 Dec 2026. Free-only rule stands. No em dashes in any writing, ever.

## 0. The one-line verdict

Reference reels never show one word at a time. They show a short phrase, 2 to 5 words, that stays on screen while it is spoken, with the current word marked in colour. Our v2 showed one word at a time, alone, flashing on and off. That is the whole gap. Everything in this file is how to close it.

## 1. What the references actually do

Measured, not guessed. Caption bands were located by pixel measurement on full resolution frames (white text rows, 1080x1920 unless noted). Word counts were read off 1fps frame sheets.

| Reel | Words on screen | Lines | Style | Size on 1080x1920 | Position (baseline) | Colour in captions |
|---|---|---|---|---|---|---|
| Jake, @lostandlucky, "How much more evidence" (96s) | 3 to 5 words, one phrase | 1 | White bold, black outline, no box | Cap height 34px, about 48pt | y 1300, 68% down | None, all white |
| Angus, @angus.sewell, "How to jailbreak the US Army" (66s, 1440x2560 source) | 2 to 3 words, one phrase | 1 | White bold, black outline, BIG | Cap height about 39px at 1080 scale, about 55pt | Bottom third, about 78% down | None in captions. Yellow is used inside on-screen article graphics, not in captions |
| Jack, @truejackofalltrades, "Canon event: reading Nietzsche" (62s) | 2 to 3 words, one phrase | 1 | White, black outline, small | Cap height 33px, about 47pt | y 1420, 74% down, over the chest, not the bottom third | None in captions. Yellow highlight lives inside the quote card at the top |
| philosophyminis, Arendt "Why can you spend a whole day busy" (106s) | 5 to 8 words, one sentence chunk | 2 | White on solid black box | Cap height 25px, about 36pt | y 1410 and 1500, 73 to 78% down | None |

What all four agree on:

1. **A phrase, never one word.** 2 to 5 words per line, one line (philosophyminis is the only two-line case, and it is a slow philosophy voiceover, not the default). The phrase is visible for its whole spoken duration, 0.6 to 2.5 seconds.
2. **No per-word colour karaoke in captions.** None of the four colours the current word or a keyword inside the caption line. Colour lives in title cards, quote cards, and on-screen graphics. The caption line itself is plain white (or white on a black box).
3. **Captions sit high, not at the very bottom.** Baselines at y 1300 to 1510 on a 1920 tall frame. That is 68 to 79% down. Nothing sits at y 1700 or lower. The bottom 15% belongs to platform UI.
4. **Captions change with the shot, not mid-shot.** Each shot carries its own caption phrase. When the picture cuts to a new speaker or a new screen, the phrase restarts. The one exception proves the rule: philosophyminis keeps a caption running over a title-card cut, because the voice keeps talking over the card. A graphic overlay on the same voice does not force a caption break. A cut to a new speaker does.
5. **Sentence case, never all caps.** All four use normal casing in captions. All caps is reserved for title cards.
6. **Timing: the phrase appears on its first word and leaves after its last.** From the 1fps frames and the tiny transcripts, no caption ever leads the speech by a visible phrase and none lags a phrase behind. The phrase on screen always matches the words being spoken in that shot. Exact millisecond lead/lag could not be measured from 1fps frames plus tiny-model timestamps, so this file does not claim a number. The construction rule in section 4 (word start equals whisper start, no artificial lead) is what enforces it.

## 2. What v2 got wrong (measured from the real v2 files)

The shipped captions.ass files in the job folders are the v1 phrase captions. The real v2 captions are /tmp/j1-captions.ass and /tmp/j2-captions.ass. Measured against them:

| Flaw | Job 1 (143 words) | Job 2 (130 words) | Why it matters |
|---|---|---|---|
| One word at a time, alone, centred | Yes, every event is one word | Yes, every event is one word | No reference reel does this. The viewer cannot read ahead, the text flashes, the idea never sits still long enough to land |
| Words shown for 0.06s (2 frames) | 20 words under 0.12s, min 0.06s | 16 words under 0.12s, min 0.06s | A word visible for 2 frames is a flicker, not a caption. Short function words (a, my, in, to) flash and vanish |
| Overlapping events: two words on screen at once, same centre position | 7 overlaps | 5 overlaps | Whisper timestamps sometimes start two words at the same instant. build_ass forced a 0.12s minimum end, so the earlier word ran past the next word's start. Two centred words render on top of each other. Visible in the file, for example "you" 26.66-26.78 over "can" 26.68-26.84 (job 1), "a" 7.94-8.06 over "registered" 7.94-8.28 (job 2) |
| Dead gaps with no caption mid-sentence | Yes, for example 11.90-12.32s, 0.42s of speech with no caption | Yes | One-word events end at the word end, so every pause between words is a blank screen. Reference phrases persist across short pauses |
| Captions at y 1730, in the platform UI zone | MarginV 220, baseline about y 1700 | MarginV 170, baseline about y 1750 | Reference baselines are y 1300-1510. Ours sit 200-450px lower, where Instagram puts its own UI |
| Split tokens shown as separate words | "1" then ",000" for "1,000" | "L" then "'Original" for "L'Original" | Whisper tokenises these as two words. Shown separately they flash as nonsense ("L" alone on screen) |
| Dropped word | None found | "Hi," (Dawn, source 11.46s) dropped by the segment filter, because the word starts 0.04s before the segment cut at 11.5s | Honest note: the cut itself clips the word in the audio too, so captioning it would invent speech. The fix is to move the cut, not to caption inaudible speech. Logged in the v3 README, not fixed by captions |

The single biggest flaw, in one line: **v2 captions flash one word at a time, so the viewer reads a strobe, not a sentence.**

## 3. The system: phrase karaoke

One phrase on screen, the whole phrase visible, the current word in yellow. This keeps the reference shape (a phrase that persists) and keeps our one accent colour doing work (the eye follows the spoken word). It is not what the references do literally, none of them colour the current word. It is the reference shape plus our accent rule, and it renders reliably in libass, which the plain \k karaoke tag does not guarantee in ffmpeg 8.1.2.

How it is built (one ASS event per word, each event shows the full phrase):

- The phrase is grouped first (section 5). Then for each word in the phrase, one event is emitted. Event text is the full phrase, with the current word wrapped in a yellow override and the rest white: `{\c&H000AD6FF&}word{\c&H00FFFFFF&}`. Colours are ASS BGR, so #FFD60A is written `&H000AD6FF&`.
- Event i spans from word i start to word i+1 start. The last word of a phrase spans to the phrase end plus 0.15s, capped at the next phrase start.
- The text never moves, never flashes, never disappears mid-phrase. Only the colour moves. The viewer reads ahead in white and the yellow word tracks the voice.

## 4. Styling spec (the numbers)

On 1080x1920, libass, Noto Sans Bold:

- Font: Noto Sans Bold. Size 58pt. Reference range is 36 to 55pt; 58pt is kept because our phrases are short and the phone test (section 7) passes with margin. Do not go above 58pt for a one-line phrase.
- Colour: white #FFFFFF, black outline 2.5, no shadow, no backing box. One accent colour only: yellow #FFD60A, used for the current spoken word. Two accent colours is a fail.
- Alignment: bottom centre (ASS alignment 2). Margins left/right 60.
- Position: MarginV 420. Baseline sits about y 1500, inside the reference band (y 1300-1510), clear of the bottom 15% platform UI zone and clear of lower thirds (y 1150).
- Line width: one line, max 940px measured with the real font (PIL textlength at 58pt), max 5 words, max 28 characters as a first pass, 6 words allowed only when merging a one-word tail (section 5). If a phrase does not fit, split it. Never shrink the font to fit a phrase. Never let a line wrap.
- Case: sentence case, as spoken. All caps is for title cards only.
- Title cards, quote cards, pops, and lower thirds keep the existing system (skill 69 section 4): dark pill, yellow accent bar, keyword in yellow. Colour highlighting of keywords still lives there, not in the caption line.

## 5. Phrase grouping rules

Input is faster-whisper word timestamps, mapped to output time per segment.

1. **Clean the words first.** Merge split tokens: a token starting with an apostrophe, a comma, or "n't" joins the previous word ("L" + "'Original" is "L'Original", "1" + ",000" is "1,000"). Sort by start time.
2. **Group into phrases of 2 to 5 words.** Greedy, in order. Start a new phrase when any of these is true: the phrase already has 5 words, adding the word would pass 28 characters or 940px, the gap since the previous word end is over 0.45s, the segment (cut) changes, or the previous word ends a sentence (. ! ?) and the phrase already has 2 or more words.
3. **No one-word phrases.** After grouping, merge a one-word phrase forward into the next phrase when the combined phrase still fits (5 words, 28 chars, 940px, same segment). If it cannot merge forward, merge it backward into the previous phrase (6 words allowed for this case only). One genuine exception is allowed and must be logged: a sentence tail that cannot fit either neighbour, for example "customers." at 13.32s in job 2 v3, a 6-word sentence that does not fit one line at 58pt. Log it, do not shrink the font.
4. **Never cross a cut.** A phrase ends at the cut. If a word's span crosses a cut, the phrase ends at the cut and a new phrase starts after it. Checked by script, count must be 0.
5. **Phrase duration.** Typical 0.6 to 2.0s. Slow speech may run to about 2.5s ("My friends or my colleagues," 31.42-33.95s in job 2 v3). Do not split a phrase on the clock alone. Split on pauses, sentence ends, and cuts.
6. **Word timing.** Event start equals the whisper word start. No artificial lead. No event shorter than 0.04s: if whisper starts two words at the same instant, the overlap sweep (section 6) drops the shorter colour moment and the word stays visible in white inside its phrase. It is never shown overlapping another word.

## 6. Timing rules (the hard numbers)

- Max milliseconds per word as a colour moment: none set by the clock. The colour moves when the next word starts. The floor is 0.04s (40ms, just over 1 frame at 30fps). Anything shorter is dropped as a colour moment, never rendered as overlapping text.
- Min phrase on screen: 0.34s. Max phrase on screen: about 2.5s for slow speech, 2.0s typical.
- Phrase tail: the last word of a phrase holds the full phrase for 0.15s past the last word end, capped at the next phrase start. No caption outlives its phrase by more than a beat.
- Re-time at every cut: every event is clipped at the cut boundary. Zero events crossing a cut, checked by script.
- Overlaps: zero, checked by script after the overlap sweep. The sweep forces each event end to the next event start minus 0.005s, then drops events under 0.04s.
- Gaps: a phrase persists across pauses up to 0.45s inside a sentence. A gap over 0.45s ends the phrase and the screen goes blank until the next phrase. That blank is honest silence, not a missing caption.

## 7. Before / after: job 2 v2 vs v3 (same footage, same audio, captions only)

| | v2 (captions.ass as built) | v3 (v3-captions.ass) |
|---|---|---|
| Words on screen at once | 1 | 2 to 5, full phrase |
| Events | 130, one per word | 125 colour events over 32 phrases (5 sub-0.04s colour moments dropped, words stay visible in white) |
| Overlaps (two words rendered on top of each other) | 5 | 0 |
| Events crossing a cut | 0 | 0 |
| Words under 0.12s | 16 | 0 (shortest colour moment 0.04s, and the phrase itself persists 0.34s minimum) |
| Dead gaps mid-sentence | Yes | None inside a phrase; blanks only at real pauses over 0.45s |
| Baseline position | y 1750 (MarginV 170) | y 1500 (MarginV 420) |
| Yellow | Static keyword list (11 words) | Current spoken word, moving through the phrase |
| "L'Original" | Two flashes: "L", then "'Original" | One word, "L'Original", inside its phrase |
| "Hi," | Dropped | Still not captioned, correctly: the cut at 11.5s clips it from the audio. Fix is to move the cut to 11.4s in a future rebuild, logged in v3-README.md |

v3 proof: v3.mp4 rendered from the v2 pass-1 master with only the caption layer swapped, ffprobe verified, frames checked at 2.0s, 10.5s, 13.5s, 27.5s. At 27.5s the payoff phrase "have got to get Kachava." shows with "Kachava." in yellow on the punch word. Frame stills in the v3 README notes.

## 8. Test procedure: Vera runs this on every edit

Run on the final export, phone-sized preview, sound on and sound off. FAIL means fix before Vedant sees it.

1. **Phrase check.** Pause at 5 random timestamps while someone is speaking. Each pause must show 2 to 5 words, never 1, never 0 mid-sentence. One-word phrases: at most one per video, logged with its reason.
2. **Overlap check (script).** Parse the .ass. Count events where event i end is after event i+1 start. Must be 0.
3. **Cut check (script).** Count events where start is before a cut and end is after it. Must be 0.
4. **Flicker check (script).** Count colour events under 0.04s. Must be 0. Count phrases under 0.34s. Must be 0.
5. **Position check (frames).** Extract frames at 3 timestamps with captions. Caption baseline must sit between y 1300 and y 1560. Never below y 1600. Never over a face. Never under the lower third.
6. **Readability check (phone).** Watch 10 seconds on a phone-sized preview in bright light. If you squint, the font is too small. If the yellow word is unreadable on a light background, the outline is too thin.
7. **Silent-viewing test.** Watch the whole draft on mute. The idea must land from the phrases alone. If a phrase is missing at a moment the speaker is making the point, the captions failed.
8. **Sync check.** Play 10 seconds with sound. The yellow word must match the word being spoken, never a word ahead, never a word behind. One visible mismatch is a fail.
9. **Token check.** Search the transcript for split tokens (single letters, leading apostrophes, ",000"). None may appear as a standalone caption word.
10. **No caption invents speech.** Every captioned word must be audible in the video. A word clipped by a cut is not captioned. The cut is logged as a cut flaw instead.

## 9. Conflict note (skill 69 check 10)

Skill 69 check 10 says "Captions word by word, keyword highlighted, one accent colour". This file changes how that is read, and the change is recorded here honestly. The reference study found no creator colouring keywords statically inside caption lines. The static keyword list is retired from captions. What stays: one accent colour (yellow #FFD60A) and word-by-word timing, now expressed as the current spoken word turning yellow inside a persistent phrase. Keyword highlighting still applies to title cards, pops, and lower thirds, where the references do use it. If Vedant wants static keywords back in captions, that is his call, and this file gets updated with his words.

## 10. What this file does not cover

- Title cards, takeaway cards, lower thirds, and on-screen graphics: skill 69 section 4 still governs those.
- Caption language for non-English speech, or two-line captions for slow voiceovers: philosophyminis uses two lines at 36pt on a black box. That is a filed variant for slow, dense speech, not the default. Use it only when one-line phrases cannot carry the sentence, and note it in the edit README.
- Whisper timestamp quality: faster-whisper tiny is fast and good enough for caption timing on clean speech. If word starts are visibly wrong on a noisy clip, re-run with the small model before hand-fixing timestamps.

## Files

- This skill: 73-caption-training.md
- Builder: /tmp/build_j2_v3captions.py (job 2 v3 phrase karaoke, reusable pattern: clean tokens, group phrases, overlap sweep, emit per-word events with full-phrase text)
- Proof: ~/workspace/video-edits/shortform-edit/v3.mp4, v3-captions.ass, v3-README.md
- Study frames: /tmp/captrain/sheet_*.jpg (1fps contact sheets), /tmp/captrain/*_words.json (tiny transcripts, Jake + Angus)
