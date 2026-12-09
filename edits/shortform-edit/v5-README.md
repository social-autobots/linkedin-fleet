# Job 2 v5 - Ka'Chava testimonial montage

## What v5 is
38.6 seconds, 1080x1920 9:16, 30fps, H.264 + AAC, 21.9 MB. Same eight
moments as v2/v3/v4 plus a 2.0s frozen-frame end card. Rendered by the
loop worker (this session). Build script: tools/build_job2_v5.py.

## What changed vs v4 (my merge experiment)
- **Merged segment 7 REVERTED (check 5, was FAIL in v4).** The v4
  time-varying crop could not track the source framing change: skin
  centroid measurement showed the face drifting left and clipping at the
  frame edge around 26.0s, then jumping right at ~26.5s. v5 is back to
  the v2 7a/7b split at 26.12s (source 50.72), crops x843 and x1093,
  which re-centre the face in each half. Verified at 25.0s (7a): face
  fully in frame with headroom, lower third over the torso, not the face.
- **Lower third suppressed on the last segment (check 5).** v4's 0.96
  scale-down moved the grey-bearded speaker's mouth to y1150, where the
  lower third covered it. v5 shows no lower third on that segment.
  Verified at 36.0s: face fully visible, hair clears the top edge
  (dark pad bars visible), no bar over the mouth. Caption "but it tastes
  good at" sits clean at ~y1500.
- **Audio trim (check 12, was FAIL).** v4 measured -14.26 LUFS but true
  peak -0.83 dBTP, still above the -1 bar. v5 adds one more 0.45 dB trim
  (volume 0.85 after the limiter, same two-pass loudnorm to -14 LUFS).
  Measured on the final file: -14.76 LUFS, -1.49 dBTP, LRA 3.7. Check 12
  PASSES both legs now.
- **Captions rebuilt with the patched skill-73 builder.** 124 events,
  0 crossing a cut, 0 overlaps, 0 under 0.04s (verified by parsing the
  shipped file). The patch (final clip pass after all sweeps) was added
  while building Job 1 v6; v5 is the first Job 2 render to use it.
- Everything else carried over from v4 unchanged: takeaway end card
  ("EIGHT CUSTOMERS." / "ONE VERDICT: IT FITS REAL LIFE." / "FOLLOW
  @RUNBYVED"), pops REGISTERED NURSE 7.94, ABOVE AND BEYOND 12.62,
  BUSY PARENTS 29.40, punch bump on "customers" 13.32 and "Kachava" 27.3,
  skill-72 sound (music base 0.35 ducked 0.05/8, whooshes at 20.2, 17.4,
  27.3, 13.32).

## QA (checked on the final file)
- ffprobe: 1080x1920, 30fps, H.264 + AAC, 38.6s, 1,158 frames, audio present.
- Frames looked at: 25.0, 26.3, 27.3, 36.0, 37.5. 7a face fully in frame
  at 25.0; last segment clean at 36.0; end card renders.
- NEW FLAW FOUND at 26.3s (7b start): the face is CUT OFF at the left
  edge, only its right half visible. The v2 7b crop x1093 was chosen for
  the punch moment at 27.3, when the face is centred; at the segment
  start the face is still far left in the source (the camera pans right
  through 7b). So check 5 STILL FAILS in v5, at 26.3 instead of 26.0.
  Fix for v6: a time-varying crop INSIDE 7b only (x ~513 to 1093,
  even-forced), tracking the pan. The v4 lesson stands (a moving crop
  cannot span the source's framing change), but within one source shot
  it can track the pan.
- Loudness: -14.76 LUFS, -1.49 dBTP. Check 12 PASSES.

## Score vs skill 69 (20 checks)
- v2: 12/20 (fails 2, 4, 5, 8, 12, 13, 16, 19). v3 (sibling, captions
  only): 12/20. v4: 14/20 (fails 2, 5, 12, 13, 16, 19).
- v5: 15/20. PASS now: 12. Still failing: 2 (no reframe in testimonial
  footage), 5 (face cut at the left edge at 26.3 in 7b), 13 (the 26.12
  reframe is a mid-sentence framing jump; the whoosh and the 27.3 punch
  motivate it but the check fails any mid-sentence jump), 16 (eight
  testimonials, no single idea), 19 (no CTA in the fixed source audio).
- Checks 1, 3, 4, 6, 7, 8, 9, 10, 11, 14, 15, 17, 18, 20 all PASS.

## Known remaining flaws (honest)
- Face cut at the left edge at 26.3s (7b start). v6 fix queued.
- The 26.12s reframe is inherent to the source's framing change plus our
  split; it cannot pass check 13 without a different source cut.
- The dip at 20.5s is still the most artificial moment.
- "Hi," still not captioned, correctly: the 11.5s cut clips it in the
  audio too. Moving the cut to 11.4s would recover it but shifts every
  later pop, lower third and caption by 0.1s; queued, low priority, no
  check-score impact.
- No CTA and no reframe, by design (test edit, no lead magnet).

## Files
- `v5.mp4` - 38.6s, 1080x1920, H.264 + AAC, 21.9 MB
- `captions-phrase-v5.ass` - skill-73 phrase captions used in this render
- `captions.ass` - same phrase file
- Build script: workspace/video-edits/tools/build_job2_v5.py
