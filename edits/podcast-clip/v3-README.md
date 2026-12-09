# Job 1 v3 - Podcast clip, "IT WASN'T THE AUDIENCE" (pit pass, 9 Dec 2026)

## What v3 is
42.3 seconds, 1080x1920 9:16, 30fps, H.264 + AAC, 5,196,616 bytes.
md5 `b16c0abcf1d0f26272aaee8a2ab4cad5`.
Same moment as v2 (source 457.3 to 499.6s), same title, same lower third, same pops, same words.

## What changed vs v2
- **Title present from frame 0.** v2 slid the title in from x -700, so frame 0 had no hook text. v3 shows it fully from the first frame, fade-out only.
- **Second cutaway, 16.0 to 18.0s, black dot.** "1M views, 10M followers / The audience did it", slow push in, whooshes in and out. It mirrors the green-dot cutaway at 21.6s and kills the 13.6s dead stretch (8.0 to 21.6s) that had no visual change except captions. The crop was measured twice: first try (260px wide) cut "followers" to "follow"; second try (300x170) caught the "Look for formats" block below. Final crop is (430,140,300,100) rendered at 1080x360 centred in the 607 band, so no text is cut and nothing is stretched. Verified at 16.5, 17.0 and 17.9s.
- **Captions grouped into 2 to 3 word phrases.** v2 flashed one word every ~0.3s (143 events). v3 has 49 phrase events ("to spot outliers", "it has 10", "million followers,"), same size and position, keywords still yellow per word. Zero events cross a cut (checked in the builder). The real burned captions are shipped as `captions-phrases-v3.ass`. The old line-based `captions.ass` in this folder is stale and does not match any render; replace it with the phrases file next loop.
- **"1,000" fixed.** Whisper split it into "1" and ",000", rendering "1 ,000". Merged into one token before caption building.
- **Music rebalanced.** Same Mixkit track, base 0.35 with real sidechain ducking (threshold 0.05, ratio 8, attack 20, release 250, the tested skill 72 recipe) instead of the flat 0.10 bed. Whooshes now at 16.0, 18.0, 21.6, 26.2 and 32.2s.

## Measured
- ffprobe: 1080x1920, 30fps, H.264 + AAC, 42.3s, 1,269 frames.
- Loudness: -14.51 LUFS integrated, true peak -1.98 dBTP, LRA 2.5.
- Frames checked: 0 (title present), 16.5/17/17.9 (black cutaway clean), 22 (green cutaway clean), 32.5 (OUTLIER pop), 41.9 (ARBITRAGE pop).

## What still fails (from the pit verdict)
- The layout is unchanged: the fitted frame is 1080x607, so 68 percent of the frame is still blurred grey cover. A real fix needs a new layout, and the 92px speaker windows cannot survive a 4 to 6 times upscale. Design decision for Vedant, not a render fix.
- No CTA or end card. Needs Vedant to name one; none was invented.
- Same jazz track as job 2. Pick music per video, or run voice only like the Jake reference.
- Source is 854x480. Softness is unfixable.

## Files
- `v3.mp4` - this build
- `v2.mp4`, `final.mp4` (v1) - untouched
- `captions-phrases-v3.ass` - the real burned captions (49 phrase events)
- `captions.ass` - stale, line-based, does not match any render
- Build scripts: `workspace/video-edits/.pit-scripts/build_job1_v3_pit.py`, `.pit-scripts/v3common.py`, `.pit-scripts/v2common.py`
- Full pit verdict: `workspace/runbyved-reference/reverse-engineering/PIT-V2-vs-REFERENCE.md`
