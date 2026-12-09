# Job 1 v6 - "IT WASN'T THE AUDIENCE" (Greg Isenberg / Victor Guo)

## What v6 is
44.3 seconds, 1080x1920 9:16, 30fps, H.264 + AAC, 5.7 MB. Same two
segments as v4/v5 (source 457.3 to 499.6 plus a 2.0s frozen-frame end
card). Rendered by the loop worker (this session). Build script:
tools/build_job1_v6.py.

## What changed vs v5 (sibling, audio-only volume 0.90 on v4)
- **Captions rebuilt with skill 73 phrase karaoke (check 9, was FAIL).**
  v4 had two events crossing cuts ("But" 21.56-21.68, "video" 30.96-31.08)
  because the shared `build_ass` forced a 0.12s minimum end that undid
  cut clamping. v6 fixes it structurally, three ways: (a) the S1/S2 cut
  moved 21.6 to 21.56, landing exactly on the "But" word boundary; (b)
  S3A/S3B/S3C merged into one segment, deleting the 30.4 and 31.0 cuts;
  (c) captions rebuilt with the skill-73 builder (tools/skill73.py, now
  with a final clip pass: no event may cross a cut after any sweep).
  Report: 135 events, 31 phrases, 0 crossing a cut, 0 overlaps,
  0 under 0.04s, 7 dropped colour moments, 0 one-word phrases.
  Full phrase visible, current word yellow #FFD60A, sentence case,
  Noto Sans Bold 58pt.
- **Caption band moved (skill 73 test 5).** MarginV 240 put the band at
  ~y1650, its bottom edge in the platform-UI dead zone. Now MarginV 420,
  baseline ~y1500, inside the reference band y1300-1510. Verified in
  frames: "of followers that creator has." at 8.7s and "million views,
  but the" at 15.0s both sit at ~y1500.
- **Pops moved to y1120.** Clear of the lower third (ends y1230) and the
  caption band (top ~1440). Verified: "1M VIEWS" at 15.0s sits
  y1120-1300 with no collision.
- **Slow push-in (first proof beat, was late).** The QA worker found the
  first isolated proof at 21.6s, late. The fitted frame now pushes in
  1.0x to 1.03x over 11.0-21.56s (zoompan inside S1, no new cut; 1.03x
  max because v2's 1.06x punch cropped Victor's face). The slide motion
  starts at the first proof, not the cutaway. Verified in frames: both
  speakers fully in frame at 15.0s, no face crop.
- **Audio (skill 72 recipe, same as v5).** Whoosh moved to the new cut
  21.56. Two-pass loudnorm to -14 LUFS, volume 0.90 after the limiter.
- **End card unchanged** (v4 design): "THE VIDEO DID IT. / NOT THE
  AUDIENCE." + "FOLLOW @RUNBYVED FOR THE NEXT REFRAME". Verified at 43.5s.

## QA (checked on the final file)
- ffprobe: 1080x1920, 30fps, H.264 + AAC, 44.3s, 1,329 frames, audio present.
- Frames looked at: 0.5, 8.7, 15.0, 21.8, 32.2, 43.5. Cutaway at 21.8s
  shows the zoomed slide with the caption "But if there's a video",
  "But" in yellow, starting cleanly at the cut. End card fully in frame.
- Loudness (ffmpeg loudnorm measure on the final file): integrated -14.03
  LUFS, true peak -1.39 dBTP, LRA 3.0. Check 12 PASSES both legs.
- Caption file parsed: 0 events crossing the two cuts (21.56, 26.2),
  0 overlaps, 0 under 0.04s.
- Skill-73 builder bug found and fixed while building v6: the
  drop-extension stretched a pre-cut event across the cut when the first
  post-cut word was a <0.04s colour moment ("you" 26.66-26.68 stretched
  "followers," 25.80 across 26.2). A final clip pass now runs after all
  sweeps in tools/skill73.py. Job 2 v4's captions were built before the
  patch but its own report asserted 0 crossings, and parsing the shipped
  file confirms 0, so v4 is unaffected.

## Score vs skill 69 (20 checks)
- v2: 14/20 (fails 4, 6, 7, 8, 9, 19). v3 (sibling, sound only): 14/20.
  v4: QA-corrected 16/20 (fails 6, 9, 12-peak, 19). v5 (sibling, audio
  trim): 17/20 (fails 6, 9, 19).
- v6: 18/20. PASS now: 9 (0 crossing events), 12 (-14.03 LUFS,
  -1.39 dBTP). Still failing: 6 (480p source is soft, unfixable with this
  source) and 19 (no spoken CTA in the fixed source audio).
- Check 10 is scored PASS under the skill-73 reading (yellow marks the
  current spoken word; static keywords retired from captions, keyword
  highlighting stays in title cards, pops and lower thirds). Conflict
  between skill 69 check 10 wording and skill 73 is recorded in skill 73
  section 9; Vedant's call if he wants static keywords back.
- Checks 1, 2, 3, 4, 5, 7, 8, 11, 13, 14, 15, 16, 17, 18, 20 all PASS.
  (Check 7, blurred-background filler, was fixed in v4 by the designed
  dark background.)

## Known remaining flaws (honest)
- The 480p source is soft throughout. No fix exists short of a new source.
- No CTA in the spoken audio; the follow line exists only on the end card.
- Length 44.3s is 0.7s under the 45-90s Kallaway floor (v4 QA note).
- The push-in is subtle (1.03x). It is visible frame to frame but does
  not read as a strong proof beat on its own; the cutaway at 21.56 still
  carries the first hard proof.

## Files
- `v6.mp4` - 44.3s, 1080x1920, H.264 + AAC, 5.7 MB
- `captions.ass` - skill-73 phrase captions used in this render
- Build script: workspace/video-edits/tools/build_job1_v6.py
