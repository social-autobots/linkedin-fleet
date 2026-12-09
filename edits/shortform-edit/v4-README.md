# Job 2 v4 - Ka'Chava testimonial montage

## What v4 is
38.6 seconds, 1080x1920 9:16, 30fps, H.264 + AAC, 22.1 MB. Same eight
moments as v2/v3 (source 6.7s to 61.4s) plus a 2.0s frozen-frame end card.
Rendered by the loop worker (this session) after the VM reboot ~23:58 UTC
9 Dec wiped /tmp mid-render; all intermediates now live in workspace
.render-tmp, never /tmp. Build script: tools/build_job2_v4.py.

## What changed vs v3 (sibling, skill-73 captions only)
- **Takeaway card (check 4, was FAIL).** Frozen last frame + 2.0s, dark
  overlay, huge Noto Serif sentence: "EIGHT CUSTOMERS." (white) / "ONE
  VERDICT: IT FITS REAL LIFE." (yellow) + "FOLLOW @RUNBYVED".
- **Pattern interrupts (check 8, was FAIL).** New pops: REGISTERED NURSE
  7.94, ABOVE AND BEYOND 12.62, BUSY PARENTS 29.40. New punch bump on
  "customers" 13.32. Interrupt list: 0, 0.6, 4.4, 7.94, 9.9, 12.62, 13.32,
  16.9, 17.4, 18.5, 20.5, 24.2, 27.28, 27.8, 29.4, 34.05, 36.6. Longest
  gap 4.65s (29.4 to 34.05). Pops are compact 140px PNGs at y1310 so they
  clear the lower thirds (end y1310) and the skill-73 caption band
  (top ~1440).
- **Captions rebuilt (skill 73).** Phrase karaoke rebuilt for the merged
  segment list (tools/skill73.py, reimplemented after the /tmp wipe from
  the skill spec). 124 events, 0 crossing a cut, 0 overlaps, 0 under
  0.04s (verified by parsing the shipped file). Shipped as
  captions-phrase-v4.ass, also overwrites captions.ass.
- **Sound (skill 72 recipe).** Music base 0.35, sidechain ducked
  (threshold 0.05, ratio 8). Whooshes at 20.2 (dip), 17.4, 27.3, 13.32
  (punches). Two-pass loudnorm to -14 LUFS, volume 0.90 after the limiter.
- **26.12s framing jump (check 13): ATTEMPTED FIX, FAILED, see below.**
  Segments 7a/7b were merged into one segment with a time-varying crop
  (x = 843 + 69t, forced even every frame) meant to track the face pan.
  It does not work: skin-centroid measurement on the master shows the face
  drifting left (centroid x 357 at 24.3s, 293 at 25.0s, 218 at 26.0s, where
  the face is clipped at the left frame edge) and then jumping right
  (678 at 27.0s). The source framing itself changes at ~50.7s faster than
  the track, so a moving crop cannot fix it. The merge is reverted in v5.
- **36.4s hair (check 5, part): FIXED, but with a new flaw.** The last
  segment is scaled 0.96 and padded dark, so the hair clears the top edge.
  But the scale-down moves the speaker's mouth down to y1150, where the
  lower third sits, so the "KA'CHAVA CUSTOMER" bar covers his mouth in
  the v4 frames. Fixed in v5 by suppressing the lower third on that
  segment.

## QA (checked on the final file)
- ffprobe: 1080x1920, 30fps, H.264 + AAC, 38.6s, 1,158 frames, audio present.
- Frames looked at: 1.0, 12.62, 25.0, 29.4, 36.0, 37.5. Merged-segment
  face fully in frame at 25.0 but left of centre; at 36.0 the lower third
  covers the speaker's mouth (new flaw, see above). End card renders.
- Loudness (ffmpeg loudnorm measure on the final file): integrated -14.26
  LUFS, true peak -0.83 dBTP, LRA 3.7.
- REGRESSION NOTE, check 12: loudness is inside -14 plus or minus 1, but
  true peak -0.83 dBTP is still ABOVE the -1 bar. The mix peaked at 0.01 dB
  before loudnorm; inter-sample overshoot after the limiter plus the AAC
  encoder's ~0.6 dB ate the volume 0.90 trim's margin. Fix for v5: one more
  0.45 dB trim (volume 0.85, predicted -14.71 LUFS, -1.28 dBTP).

## Score vs skill 69 (20 checks)
- v2: 12/20 (fails 2, 4, 5, 8, 12, 13, 16, 19). Sibling v3: captions only,
  same 12/20 on the checklist (caption quality is not a separate check
  number; check 10 passes in both).
- v4: 14/20. PASS now: 4, 8. Still failing: 2 (no reframe in testimonial
  footage), 5 (face clipped at ~26.0 in the merged segment; hair fixed but
  LT covers the mouth at 36.0), 12 (true peak -0.83 dBTP), 13 (framing
  jump moved to ~26.5, not removed), 16 (no single idea in the footage),
  19 (spoken CTA impossible with fixed source audio).
- Checks 1, 3, 6, 7, 9, 10, 11, 14, 15, 17, 18, 20 all PASS.

## Known remaining flaws (honest)
- The merged segment 7 is a failed experiment (see above). Reverted in v5.
- The dip at 20.5s is still the most artificial moment in the edit.
- No CTA and no reframe, by design (test edit, no lead magnet).
- "Hi," is still not captioned, correctly: the cut at 11.5s clips it in the
  audio too. Fix queued for v5/v6: move the cut to 11.4s.

## Files
- `v4.mp4` - 38.6s, 1080x1920, H.264 + AAC, 22.1 MB
- `captions-phrase-v4.ass` - skill-73 phrase captions used in this render
- `captions.ass` - same phrase file
- Build script: workspace/video-edits/tools/build_job2_v4.py (pass 1 master,
  pass 2 overlays + tpad end card, pass 3a mix, pass 3b two-pass loudnorm)
