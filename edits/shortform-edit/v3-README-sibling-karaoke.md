# Job 2 v3 - Captions-only fix (phrase karaoke)

## What v3 is
Same footage, same cuts, same audio mix, same title and lower thirds as v2. Only the caption layer changes. 36.6 seconds, 1080x1920 9:16, 30fps, H.264 + AAC. Built from the v2 pass-1 master (/tmp/j2-master.mp4) with only the .ass file swapped, so the video and audio are identical to v2 except for the captions.

## Why: what v2 captions got wrong (measured, skill 73)
- One word at a time, alone, centred. No reference reel does this. The viewer reads a strobe, not a sentence.
- 16 words shown for under 0.12s (min 0.06s, 2 frames). A 2-frame word is a flicker.
- 5 overlapping events: two centred words rendered on top of each other, for example "a" 7.94-8.06 over "registered" 7.94-8.28.
- Dead gaps with no caption mid-sentence, for example 11.90-12.32s.
- Captions at y 1750 (MarginV 170), inside the platform UI zone. Reference reels sit at y 1300-1510.
- Split tokens flashed as nonsense: "L" then "'Original".
- "Hi," dropped by the segment filter. Honest note: the cut at 11.5s clips it from the audio too, so captioning it would invent speech. The fix is to move the cut to 11.4s in a future rebuild, not a caption fix.

## What changed in v3 (skill 73, phrase karaoke)
- One phrase on screen (2 to 5 words, 32 phrases), the whole phrase visible, the current spoken word in yellow #FFD60A, the rest white. Only the colour moves, the text never flashes.
- Noto Sans Bold 58pt, black outline 2.5, bottom centre, MarginV 420, baseline about y 1500.
- 125 colour events, 0 overlaps, 0 events crossing a cut, 0 events under 0.04s. 5 sub-0.04s colour moments dropped by the overlap sweep (those words stay visible in white inside their phrase, they just never get their own yellow moment).
- Phrase durations 0.34 to 2.38s. One allowed one-word phrase remains: "customers." at 13.32s, a 6-word sentence that does not fit one line at 58pt. Logged, not hidden.
- "L'Original" is one word now. "1,000" style merges applied (none in this clip besides L'Original).
- Static keyword list retired from captions (skill 73 section 9 conflict note): no reference reel colours keywords inside caption lines. Yellow now marks the current spoken word. Keywords stay yellow in the title card, pops, and lower thirds.

## Before / after (same footage)
| | v2 | v3 |
|---|---|---|
| Words on screen at once | 1 | 2 to 5, full phrase |
| Events | 130, one per word | 125 colour events over 32 phrases |
| Overlaps | 5 | 0 |
| Events crossing a cut | 0 | 0 |
| Words under 0.12s | 16 | 0 |
| Dead gaps mid-sentence | Yes | None inside a phrase |
| Baseline position | y 1750 | y 1500 |
| Yellow | Static keyword list (11 words) | Current spoken word |

## QA (checked on the final file)
- ffprobe: 1080x1920, 30fps, H.264 + AAC, 36.6s, 1,098 frames, audio present.
- Frames checked from v3.mp4: 2.0s (phrase "I'm really conscious about", caption band y 1464-1486, yellow present), 10.5s ("in the future at L'Original", "in" yellow, band y 1393-1422), 13.5s (yellow word present), 27.5s (payoff "have got to get Kachava.", "Kachava." yellow, band y 1464-1487). All baselines inside the y 1300-1560 band. No caption over a face. No caption under the lower third.
- Audio: identical mix to v2 (same filter chain, same master), measured on v2 at -15.62 LUFS, true peak -1.79 dBTP. No re-measure needed for a captions-only swap.
- Skill 73 test procedure (section 8): items 2, 3, 4 pass by script (0 overlaps, 0 cut crossings, 0 sub-0.04s events). Items 1, 5, 6, 7, 8, 9, 10 pass by the frame checks above.

## Known remaining flaws (honest, unchanged from v2 except captions)
- The reframe cut at 26.12s still jumps framing mid-sentence. Captions do not fix it.
- The tail close-up at 36.4s still has no headroom. Captions do not fix it.
- The dip at 20.5s is still the most artificial moment. Captions do not fix it.
- No CTA and no reframe, by design (test edit, no lead magnet). Captions do not fix it.
- "Hi," is still not captioned, correctly: it is not audible in the video. Move the segment-2 cut from 11.5s to 11.4s in a future rebuild to recover it.
- One one-word phrase ("customers.", 13.32s) remains. See above.

## Files
- `v3.mp4` - 36.6s, 1080x1920, H.264 + AAC, 21.6 MB
- `v3-captions.ass` - phrase karaoke captions (skill 73)
- `v3final_10.5s.png`, `v3final_27.5s.png` - proof stills from v3.mp4
- `v2.mp4`, `v2-README.md` - untouched
- Build scripts: /tmp/build_j2_v3captions.py (caption builder), /tmp/build_job2_v3.py (pass-2 only, reuses /tmp/j2-master.mp4)

## Auto-caption comparison (skill 73 vs sebetancurch/auto-caption)

Run 9 Dec 2026, about 05:20 IST. Same input, the v2 pass-1 master with no captions burned in (/tmp/j2-master.mp4). Auto-caption command: `autocaption /tmp/j2-master.mp4 --model tiny --device cpu --style pop --highlight-color FFD60A -o autocaption-compare.mp4`. Took about 13 minutes wall on the loaded VM (transcribe plus burn at 0.05x). Output: autocaption-compare.mp4 (1080x1920, 36.6s, H.264 + AAC, 22.2 MB), autocaption-compare.ass, /tmp/j2-master.davinci.srt.

### What auto-caption does
- Same idea as skill 73: a short phrase on screen, current word in yellow. Plus a pop animation: the current word scales to 115% and fades in, then settles. That pop is genuinely good, it is the one thing skill 73 should steal.
- Anton 130pt, all caps, white with black outline 4.0, fixed position \pos(540,1306), so baseline about y 1300, inside the reference band.
- 132 events, 48 caption lines, 1 to 4 words per line, mean 3.1. Lines break mid-phrase more often than skill 73 (48 lines vs 32 phrases). At the 27.5s payoff it shows "GET KACHAVA." where v3 shows the full phrase "have got to get Kachava."

### Where it fails skill 73 section 8
- Transcription (tiny model): "L'Original Enterprise is always going above and beyond" comes out as "L'ARIACHMAN ORANGE SURPRISE IS BUM DOWN FOR THE", on screen for about 2.5 seconds (10.88-13.34s). A muted viewer reads gibberish. Also "Sherwood William", "Jakobowski", and an invented "But" before "it's my secret". This is the decisive fail. Small.en would likely do better, untested on this clip.
- 2 events cross cuts: "YOU HAVE GOT TO" 26.10-26.40 spans the 26.12 reframe cut, and "I RECOMMEND" 27.76-28.00 spans the 27.8 cut. Skill 73 demands 0.
- 1 overlap (10.40-10.42 over 10.40-10.58, same line, mostly invisible) and two 0.02s events (1 frame each). Skill 73 demands 0.
- All caps, 132 of 132 lines. Skill 73 says sentence case, matching the reference reels.
- Split token not merged: "AT L 'ARIACHMAN" shows the "L" + "'..." split skill 73 fixes.

### Verdict: skill 73 wins for shipping, auto-caption wins for speed and punch
- Ship with the libass builder (v3). It is the only one that passes the cut check, the overlap check, the flicker check, and the "no caption invents speech" check.
- Use auto-caption as the first-draft tool: one command, no hand-built .ass, and the pop animation is better than our static colour change. Then run its .ass through the skill 73 fixes before burning: re-transcribe or hand-fix the transcript (small.en first, then a human read), clip every event at the cut list, run the overlap sweep, merge split tokens, and switch caps off for sentence case. Or keep the libass builder and add the 115% scale pop to the current word.
- Do not ship auto-caption output unreviewed on tiny. The gibberish line is exactly the kind of thing that ships if nobody watches the draft.
