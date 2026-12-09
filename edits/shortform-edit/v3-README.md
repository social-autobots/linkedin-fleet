# Job 2 v3 - Ka'Chava testimonial montage (pit pass, 9 Dec 2026)

## What v3 is
36.6 seconds, 1080x1920 9:16, 30fps, H.264 + AAC, 21,291,877 bytes.
md5 `c55246228e810d98ae06e6368f4fe520`.
Same eight moments, same order, same words as v2.

## What changed vs v2
- **Michelle segment split at source 9.42s.** The source camera pushes in and pans right during her line, so one static crop held her at the start and cut her face in half at 3.0s output in v2. The segment is now two: 1a (6.7 to 9.42s, facex 1300) and 1b (9.42 to 11.1s, facex 1630), split at the phrase pause after "nutrition". Face centres were skin-centroid measured at 6.8/9.7/11.0s. Verified at 2.8, 3.0 and 3.5s: her face is fully in frame and centred.
- **Dip-to-black at 20.5s removed.** Hard cut plus whoosh instead. The dip was the most artificial moment in v2.
- **Captions grouped into 2 to 3 word phrases.** v2 flashed one word every ~0.3s (130 events). v3 has 47 phrase events ("I'm Michelle. I'm", "nutrition and Kachava", "makes my life", "get Kachava."), same size and position as v2 (Noto Sans Bold 58, MarginV 170), keywords still yellow per word. Zero events cross a cut (checked in the builder).
- **Title present from frame 0.** v2 faded it in over 0.3s, so frame 0 had no title. v3 shows it fully from the first frame, fade-out only.
- **Music rebalanced.** Same Mixkit track, base 0.35 with real sidechain ducking (threshold 0.05, ratio 8, attack 20, release 250, the tested skill 72 recipe) instead of the flat 0.10 bed. Whooshes now at 20.5 (hard cut), 17.4 and 27.3s (punches).

## Caption-crossing bug, found and fixed in this pass
The first v3 caption builder let a phrase event span a cut whenever a word started exactly on the cut (8 events in this edit, worst overhang 0.34s). Fixed in `.pit-scripts/v3common.py` (break groups at a cut, clamp event end to the next cut minus 0.02s). This build was re-rendered with the fix and re-checked: 0 crossing events.

## Measured
- ffprobe: 1080x1920, 30fps, H.264 + AAC, 36.6s, 1,098 frames.
- Loudness: -15.53 LUFS integrated, true peak -1.51 dBTP, LRA 2.8.
- Frames checked: 0 (title present), 2.7/2.8/3.0/3.5 (Michelle face whole, new phrase "Kachava makes my" starts after the 2.72s reframe cut), 4.4 (no caption spanning the Dawn cut), 17.4 (punch on "secret"), 20.5/21 (hard cut, no dip), 27.3 (punch on "Kachava.").

## What still fails (from the pit verdict)
- No CTA, by design (no lead magnet exists). Needs Vedant to name one; none was invented.
- Same jazz track as job 1. Pick music per video, or run voice only like the Jake reference.
- The 26.12s reframe cut is still visible as a framing jump.
- The 36.4s tail close-up still has no headroom (hair touches the frame edge).

## Files
- `v3.mp4` - this build
- `v3-sibling-karaoke.mp4` - a duplicate worker's captions-only v3, preserved untouched (phrase karaoke captions on the v2 master; it left the Michelle face cut, the dip, the missing frame-0 title and the flat music in place). Its README is preserved as `v3-README-sibling-karaoke.md`.
- `v2.mp4`, `final.mp4` (v1) - untouched
- `captions-phrases-v3.ass` - the real burned captions (47 phrase events)
- `captions.ass` - stale, line-based, does not match any render
- Build scripts: `workspace/video-edits/.pit-scripts/build_job2_v3_pit.py` (+ `build_job2_v3_pit_pass2.py`), `.pit-scripts/v3common.py`, `.pit-scripts/v2common.py`
- Full pit verdict: `workspace/runbyved-reference/reverse-engineering/PIT-V2-vs-REFERENCE.md`
