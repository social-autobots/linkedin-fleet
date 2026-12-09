# Job 1 v4 - Podcast clip, "IT WASN'T THE AUDIENCE" (Victor Guo)

## What v4 is
44.3 seconds, 1080x1920 9:16, 30fps, H.264 + AAC, 5.2 MB. Same moment as v2/v3
(source 457.3s to 499.6s) plus a 2.0s frozen-frame end card. Rendered by the
loop worker (this session). Worker A's v3 (42.3s, sound recipe only) is the
baseline this version builds on; v3 scored 14/20, same as v2.

## What changed vs v3 (worker A) and v2
- **Takeaway card (check 4, was FAIL).** Frozen last frame + 2.0s, dark overlay,
  huge Noto Serif sentence: "THE VIDEO DID IT." (white) / "NOT THE AUDIENCE."
  (yellow) + "FOLLOW @RUNBYVED FOR THE NEXT REFRAME". Text measured in the
  render: line 1 ends x966, line 2 ends x949, CTA ends x1008, nothing cut.
- **Designed background (check 7, was FAIL).** The blurred copy of the slide is
  gone. Background is solid dark #0b0b10 with a yellow rule under the fitted
  frame (y1014). Frame still at y400, 1080x607.
- **Pattern interrupts (check 8, was FAIL).** Nine new word pops on the spoken
  words: VIEWS vs FOLLOWERS 8.68, WHY? 11.0, 1M VIEWS 14.62, 10M FOLLOWERS
  16.66, THE AUDIENCE DID IT 19.74, 1K FOLLOWERS 25.36, THE VIDEO DID IT
  27.78, FORMATS 36.4, BREAKING OUT 38.94. Interrupt list: 0, 3.4, 8.68,
  11.0, 14.62, 16.66, 19.74, 21.6, 25.36, 27.78, 32.2, 36.4, 38.94, 41.7,
  42.3. Longest gap 4.42s (27.78 to 32.2). OUTLIER and ARBITRAGE pops moved
  from y1120 to y1350 to sit with the new pops.
- **Captions (check 9, was FAIL).** Every word event is clamped at the cuts
  (21.6, 26.2, 30.4, 31.0) and capped at 42.25 so nothing bleeds into the
  frozen end card. Build script asserts 0 events crossing a cut: 143 words,
  26 keyword-highlighted, 0 crossing. The actual word-level ASS used in the
  render is shipped as captions-word-v4.ass and also overwrites captions.ass.
  Caption layer is still libass (v2common build_ass). Auto-caption
  (CapCut-style karaoke, installed 9 Dec) was NOT used in this version; a
  12s test on the clean master is the next step, verdict to be recorded in
  the v5 README.
- **Sound (skill 72 recipe).** Music base 0.35, sidechain ducked
  (threshold 0.05, ratio 8, attack 20, release 250). Whooshes at 21.6, 26.2,
  32.2, 41.7. Two-pass loudnorm to -14 LUFS (mix measured -16.21 LUFS,
  TP -3.17 before the loudnorm pass).
- **CTA (check 19, still FAIL).** On-screen follow CTA is now present on the
  end card. No spoken CTA exists because the podcast audio is fixed; the
  check wording needs on screen AND spoken, so this stays a fail, recorded
  honestly. Only a re-recorded voiceover would fix it.

## QA (checked on the final file)
- ffprobe: 1080x1920, 30fps, H.264 + AAC, 44.3s, 1,329 frames, audio present.
- Frames looked at: 0.5, 8.7, 9.3, 14.6, 22, 27.9, 32.2, 43.5. Pops render
  (VIEWS vs FOLLOWERS at 9.3, THE VIDEO DID IT at 27.9). Dark background and
  yellow rule confirmed. End card text measured, nothing cut. No black frames
  at the head. Tail frame is the takeaway card.
- Loudness (ffmpeg loudnorm measure on the final file): integrated -13.12
  LUFS, true peak -0.39 dBTP, LRA 3.0.
- REGRESSION, check 12: true peak -0.39 dBTP is ABOVE the -1 dBTP bar.
  Cause: the v4 chain dropped v2's final volume 0.85 trim and relied on
  alimiter 0.89 alone; the AAC encoder adds about 0.6 dB of peak after the
  filter chain. Loudness -13.12 is inside -14 plus or minus 1. Fix for v5:
  add volume 0.90 after the limiter (predicted -14.0 LUFS, about -1.3 dBTP).

## Score vs skill 69 (20 checks)
- v2: 14/20 (fails 4, 6, 7, 8, 9, 19). Worker A v3: 14/20 (same fails;
  sound recipe only, check 9 unverified, their caption file not shipped).
- v4: 17/20. PASS now: 4, 7, 8, 9. Still failing: 6 (480p source stays
  soft, no fix exists without a better source), 12 (true peak -0.39 dBTP,
  fix identified for v5), 19 (spoken CTA impossible with fixed audio).
- Checks 1, 2, 3, 5, 10, 11, 13, 14, 15, 16, 17, 18, 20 all PASS.

## Known remaining flaws (honest)
- Source is 854x480, soft throughout, especially the speaker windows.
- The slide is static for the whole clip; motion comes from overlays only.
- The cutaway holds a static chart region for 4.6s with only a slow push in.
- True peak misses the bar (see QA regression above).
- No spoken CTA by design of the source audio.

## Files
- `v4.mp4` - 44.3s, 1080x1920, H.264 + AAC, 5.2 MB
- `captions-word-v4.ass` - the word-level ASS actually used in this render
- `captions.ass` - same word-level file (overwrites the old line-level one)
- `captions-word-v3.ass` - the v3-attempt word-level file from the killed run
- Build script: /tmp/build_job1_v4.py (pass 1 master, pass 2 overlays +
  tpad end card, pass 3a mix, pass 3b two-pass loudnorm + mux)
- Worker A v3 files: v3.mp4 (their render), no v3 README found
