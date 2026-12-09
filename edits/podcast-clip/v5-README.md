# Job 1 v5 - Podcast clip, audio peak fix

## What v5 is

44.309s, 1080x1920 9:16, 30fps, H.264 plus AAC, 5.2 MB. Same video as v4, frame for frame. Only the audio changed.

## What changed vs v4

- **True peak (skill 69 check 12, was FAIL).** Volume 0.90 applied to the v4 audio, video stream copied untouched. This is exactly the fix the v4 README queued for v5.
- Measured on v5 with ffmpeg loudnorm: integrated -14.06 LUFS, true peak -1.37 dBTP, LRA 3.0. Check 12 now passes (bar: -14 plus or minus 1 LUFS, peak at or below -1 dBTP).
- v4 measured -13.12 LUFS, true peak -0.39 dBTP, loudest moment about 4.4s.
- Duration 44.309s vs v4 44.300s, 9ms from AAC priming, no frames changed.

## QA (checked on the final file)

- ffprobe: 1080x1920, 30fps, H.264 plus AAC, 44.309s, audio present.
- Loudness verified by re-measure, see above. No visual re-check needed, the video stream is a copy of v4.

## Score vs skill 69 (20 checks)

- v4: 16/20 (corrected from the README claim of 17/20, check 9 fails, see qa-report.md).
- v5: 17/20. Only change: check 12 now passes.
- Still failing: 6 (480p source stays soft, no fix without a better source), 9 (2 caption events cross cuts: "But" 21.56 to 21.68s, "video" 30.96 to 31.08s), 19 (spoken CTA impossible with fixed audio).

## Known remaining flaws (honest)

- Caption cut crossings and the low caption band (MarginV 240, about y1600 to 1680) are queued for v6. They need the caption layer re-clamped and the overlay pass re-rendered, a full rebuild, not an audio trim.
- Source is 854x480, soft throughout, especially the speaker windows.
- The slide is static for the whole clip, motion comes from overlays only.
- The cutaway holds a static chart region for 4.6s with only a slow push in.
- No spoken CTA by design of the source audio.
- First proof beat is late at 21.6s. See qa-report.md section 4a.

## Files

- `v5.mp4` - 44.309s, 1080x1920, H.264 plus AAC, 5.2 MB
- `v4.mp4` - unchanged, the before file
- `qa-report.md` - full QA report for v4, with the v5 fix
- `qa-side-by-side.mp4` - v4 next to v2 next to the Jack Gordon reference reel, 1824x1080, 42.3s
- Build command: `ffmpeg -i v4.mp4 -map 0:v -map 0:a -c:v copy -af volume=0.90 -c:a aac -b:a 192k -movflags +faststart v5.mp4`
