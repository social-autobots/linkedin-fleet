# Job 2 v7 - Ka'Chava testimonial montage

## What v7 is
38.6 seconds, 1080x1920 9:16, 30fps, H.264 + AAC, 22.1 MB. Same eight
moments as v2-v6 plus a 2.0s frozen-frame end card. Rendered by the loop
worker (this session). Build script: tools/build_job2_v7.py (same as v6,
VER 7).

## What changed vs v6
- **Active-word size pop in the captions.** The current spoken word now
  renders at 115% size (67pt vs the 58pt base) as well as in yellow
  #FFD60A. Same change as Job 1 v7: the one thing auto-caption did better
  than libass, stolen into the skill-73 libass builder
  (tools/skill73.py) instead of using auto-caption itself, because
  auto-caption mishears this footage badly (the sibling's comparison
  turned "L'Original Enterprise is always going above and beyond" into
  "L'ARIACHMAN ORANGE SURPRISE IS BUM DOWN FOR THE"). Verified in the
  frame at 25.0s: "healthier," is visibly larger and yellow in "you want
  to be healthier, you". No overflow, no collision with the lower third.
- **Everything else identical to v6:** 7a/7b split at 26.12s with the
  time-varying crop inside 7b (x = 523 + 483t, capped at 1093), lower
  third suppressed on the last segment, volume 0.85 trim (-14.76 LUFS,
  -1.49 dBTP), takeaway end card, pops, punch bumps, skill-72 sound,
  skill-73 phrase captions (124 events, 0 crossing a cut, 0 overlaps,
  0 under 0.04s).

## QA (checked on the final file)
- ffprobe: 1080x1920, 30fps, H.264 + AAC, 38.6s, 1,158 frames, audio present.
- Frames looked at: 12.62, 25.0. Active-word pop renders cleanly; the
  face is fully in frame, lower third over the torso, caption at ~y1500.
- Loudness: -14.76 LUFS, -1.49 dBTP, LRA 3.7. Check 12 PASSES (same mix
  as v6).
- Caption file parsed: 0 events crossing the nine cuts, 0 overlaps,
  0 under 0.04s.

## Score vs skill 69 (20 checks)
- v2: 12/20. v3 (sibling, captions only): 12/20. v4: 14/20. v5: 15/20.
  v6: 16/20.
- v7: 16/20, same as v6. The size pop is a caption-quality upgrade, not
  a new checklist pass. Still failing: 2 (no reframe in testimonial
  footage), 13 (the 26.12 reframe is a mid-sentence framing jump),
  16 (eight testimonials, no single idea), 19 (no CTA in the fixed
  source audio). This line is at its ceiling with this footage: every
  fixable check passes.
- Checks 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 17, 18, 20 all PASS.

## Known remaining flaws (honest)
- The 26.12s reframe cannot pass check 13 without a different source cut.
- The dip at 20.5s is still the most artificial moment.
- "Hi," still not captioned, correctly: the 11.5s cut clips it in the
  audio too. Moving the cut to 11.4s would recover it but shifts every
  later pop, lower third and caption by 0.1s; queued, low priority, no
  check-score impact.
- No CTA and no reframe, by design (test edit, no lead magnet).
- At 26.5 the face sits right of centre against the right edge (source
  pushes in as well as panning; the crop tracks the pan, not the push-in).

## Files
- `v7.mp4` - 38.6s, 1080x1920, H.264 + AAC, 22.1 MB
- `captions-phrase-v7.ass` - skill-73 phrase captions with the 115%
  active-word pop
- `captions.ass` - same phrase file
- Build script: workspace/video-edits/tools/build_job2_v7.py
- Caption builder: workspace/video-edits/tools/skill73.py (pop added)
