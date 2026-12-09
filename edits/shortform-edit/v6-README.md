# Job 2 v6 - Ka'Chava testimonial montage

## What v6 is
38.6 seconds, 1080x1920 9:16, 30fps, H.264 + AAC, 22.0 MB. Same eight
moments as v2-v5 plus a 2.0s frozen-frame end card. Rendered by the loop
worker (this session). Build script: tools/build_job2_v6.py.

## What changed vs v5
- **Time-varying crop INSIDE segment 7b only (check 5, was FAIL).** v5
  found the face cut off at the left edge at 26.3s: the v2 7b crop x1093
  was chosen for the punch at 27.3, when the face is centred, but at the
  segment start the face is still far left in the source (the camera pans
  right through 7b). v6 tracks the pan with a moving crop inside 7b:
  x(t) = 523 + 483t, capped at 1093, even-forced every frame (odd x flips
  width 1215/1214 and kills concat). The 483/s rate is measured: face
  source x ~1217 at 26.3, ~1700 centred at the 27.3 punch. Verified in
  frames: at 26.2 the face is fully in frame and centred (medium shot);
  at 26.5 it is a close-up, fully visible, tracking smoothly; at 27.3
  the punch lands centred. No jump, no cut face.
- **Everything else carried over from v5 unchanged:** 7a/7b split at
  26.12s, lower third suppressed on the last segment, volume 0.85 trim
  (-14.76 LUFS, -1.49 dBTP), takeaway end card, pops, punch bumps,
  skill-72 sound, skill-73 phrase captions (124 events, 0 crossing a
  cut, 0 overlaps, 0 under 0.04s, verified by parsing the shipped file).

## QA (checked on the final file)
- ffprobe: 1080x1920, 30fps, H.264 + AAC, 38.6s, 1,158 frames, audio present.
- Frames looked at: 26.2, 26.5, 27.3, 36.0. Face fully in frame through
  7b; last segment clean (hair clears, no lower third over the mouth).
- Loudness: -14.76 LUFS, -1.49 dBTP, LRA 3.7. Check 12 PASSES.
- NIT, not a fail: at 26.5 the face sits right of centre and tight
  against the right edge (the source camera pushes in as well as panning;
  the crop tracks the pan, not the push-in). The whole face is visible
  (both eyes, nose, mouth, chin), so check 5 passes, but the composition
  is looser than the 26.2 and 27.3 framings. At the 27.3 punch the top of
  the skull touches the top edge, same as v2's verified punch framing.
- The v4 lesson stands and is now precise: a moving crop cannot span
  the source's framing change (merge failed), but inside one source shot
  it tracks the pan. The 26.12s split plus the 7b track is the working
  combination.

## Score vs skill 69 (20 checks)
- v2: 12/20 (fails 2, 4, 5, 8, 12, 13, 16, 19). v3 (sibling, captions
  only): 12/20. v4: 14/20. v5: 15/20.
- v6: 16/20. PASS now: 5 (face fully in frame through 7b, hair clears,
  no lower third over the mouth). Still failing: 2 (no reframe in
  testimonial footage), 13 (the 26.12 reframe is a mid-sentence framing
  jump; the whoosh and the 27.3 punch motivate it but the check fails any
  mid-sentence jump), 16 (eight testimonials, no single idea), 19 (no CTA
  in the fixed source audio).
- Checks 1, 3, 4, 6, 7, 8, 9, 10, 11, 12, 14, 15, 17, 18, 20 all PASS.

## Known remaining flaws (honest)
- The 26.12s reframe cannot pass check 13 without a different source cut.
- The dip at 20.5s is still the most artificial moment.
- "Hi," still not captioned, correctly: the 11.5s cut clips it in the
  audio too. Moving the cut to 11.4s would recover it but shifts every
  later pop, lower third and caption by 0.1s; queued, low priority, no
  check-score impact.
- No CTA and no reframe, by design (test edit, no lead magnet).
- The 26.5 framing is tight against the right edge (see nit above).

## Files
- `v6.mp4` - 38.6s, 1080x1920, H.264 + AAC, 22.0 MB
- `captions-phrase-v6.ass` - skill-73 phrase captions used in this render
- `captions.ass` - same phrase file
- Build script: workspace/video-edits/tools/build_job2_v6.py
