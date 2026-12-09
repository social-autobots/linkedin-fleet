# Job 1 v7 - "IT WASN'T THE AUDIENCE" (Greg Isenberg / Victor Guo)

## What v7 is
44.3 seconds, 1080x1920 9:16, 30fps, H.264 + AAC, 5.9 MB. Same two
segments as v4/v5/v6 (source 457.3 to 499.6 plus a 2.0s frozen-frame end
card). Rendered by the loop worker (this session). Build script:
tools/build_job1_v7.py (same as v6, VER 7).

## What changed vs v6
- **Active-word size pop in the captions.** The current spoken word now
  renders at 115% size (67pt vs the 58pt base) as well as in yellow
  #FFD60A. This is the one thing auto-caption did better than libass in
  the 12s test (its current word scaled to 115% and read as a real pop),
  stolen into the skill-73 libass builder (tools/skill73.py) instead of
  using auto-caption itself, because auto-caption mishears the hook's
  first word ("You basically have to" became "HE BASICALLY HAD") and the
  sibling's Job 2 comparison misheard far worse. The pop is implemented
  as a per-word {\fs67} override with {\fs58} restoring the base size
  for the following words, so the phrase stays centred. Verified in
  frames: at 8.7s "followers" is visibly larger and yellow in "of
  followers that creator has."; at 15.0s "views," is larger and yellow in
  "million views, but the". No overflow, no collision with the "1M VIEWS"
  pop above.
- **Everything else identical to v6:** cut at 21.56 on the "But" word
  boundary, merged S3, skill-73 phrase captions (135 events, 0 crossing
  a cut, 0 overlaps, 0 under 0.04s), caption band MarginV 420
  (baseline ~y1500), pops at y1120, slow 1.03x push-in 11.0-21.56s,
  skill-72 sound (whoosh at 21.56, two-pass loudnorm, volume 0.90),
  end card "THE VIDEO DID IT. / NOT THE AUDIENCE." + follow CTA.

## QA (checked on the final file)
- ffprobe: 1080x1920, 30fps, H.264 + AAC, 44.3s, 1,329 frames, audio present.
- Frames looked at: 8.7, 15.0. Active-word pop renders cleanly at both
  moments; the phrase stays on one line inside the frame.
- Loudness: -14.03 LUFS, -1.39 dBTP, LRA 3.0. Check 12 PASSES (same mix
  as v6).
- Caption file parsed: 0 events crossing the two cuts (21.56, 26.2),
  0 overlaps, 0 under 0.04s.

## Score vs skill 69 (20 checks)
- v2: 14/20. v3 (sibling, sound only): 14/20. v4: QA-corrected 16/20.
  v5 (sibling, audio trim): 17/20. v6: 18/20.
- v7: 18/20, same as v6. The size pop is a caption-quality upgrade, not
  a new checklist pass. Still failing: 6 (480p source soft, unfixable
  with this source) and 19 (no spoken CTA in the fixed source audio).
  This line is at its ceiling with this source: every fixable check
  passes.
- Check 10 is scored PASS under the skill-73 reading (yellow marks the
  current spoken word; static keywords retired from captions, keyword
  highlighting stays in title cards, pops and lower thirds). Conflict
  recorded in skill 73 section 9.

## Known remaining flaws (honest)
- The 480p source is soft throughout. No fix exists short of a new source.
- No CTA in the spoken audio; the follow line exists only on the end card.
- Length 44.3s is 0.7s under the 45-90s Kallaway floor (v4 QA note).
- The push-in is subtle (1.03x); the cutaway at 21.56 still carries the
  first hard proof.

## Files
- `v7.mp4` - 44.3s, 1080x1920, H.264 + AAC, 5.9 MB
- `captions.ass` - skill-73 phrase captions with the 115% active-word pop
- Build script: workspace/video-edits/tools/build_job1_v7.py
- Caption builder: workspace/video-edits/tools/skill73.py (pop added)
