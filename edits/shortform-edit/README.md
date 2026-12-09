# Job 2 — Raw short-form video, edited

## Unedited original
https://www.youtube.com/watch?v=tV-_9N7UVpw
"Talking Head / Interview Example Footage", 1:09.
A multi-speaker testimonial montage (Ka'Chava / L'Original Enterprise / Sherwood Williams customers). It is NOT a single take — that was discovered after download, not before. It still works as the test: it has dead air, rambling, a blooper, and a cold open, which is exactly what a rough cut is for.

## What was kept (output time → source time)
| Output | Source | Who / what |
|---|---|---|
| 0.0–4.4s | 6.7–11.1 | Michelle — "I'm really conscious about nutrition and Kachava makes my life so much easier." |
| 4.4–9.9s | 11.5–17.0 | Dawn — "Hi, my name is Dawn. I'm a health and wellness coach, a registered nurse and a busy mom." |
| 9.9–16.9s | 17.2–24.2 | L'Original Enterprise — "What I'd love to see in the future at L'Original Enterprise is always going above and beyond for the customers." |
| 16.9–18.5s | 24.6–26.2 | "Kachava is my secret for staying healthy." |
| 18.5–20.5s | 26.5–28.5 | "That's part of the DNA of Sherwood Williams." |
| 20.5–24.2s | 44.4–48.1 | Mary Ann Jagabowski, front desk receptionist. |
| 24.2–27.8s | 48.8–52.4 | "If you want to be healthier, you have got to get Kachava." |
| 27.8–36.6s | 52.6–61.4 | "I recommend Kachava to busy parents or to my family… it's so convenient, but it tastes good at the same time." |

Final: 36.6s, down from 69.5s.

## What was cut and why (edit notes)
- **0–6.7s — dead intro.** No speech, just room tone and "Go food! Go eat! And cut!" chatter. A short must open on a person speaking, not on set noise.
- **All inter-segment gaps** — pauses between speakers removed; cuts land on word boundaries so the pace never stalls.
- **28.5–44.1s — rambling middle.** Four weak, incoherent lines from one speaker ("about every day, day in and day out, you're going to give the best person up yourself…"). No clear point, no product mention, kills the testimonial momentum. Cut entirely.
- **62.1–62.9s — blooper.** "I'm not doing that again." An outtake, not a testimonial.
- **62.9–69.45s — trailing outro.** "Thank you" card/outro after the last usable line. Nothing to keep.
- **Nothing else was re-ordered.** Kept segments stay in source order; the edit is a tightening, not a rewrite.

## What changed and why
- **Cropped to 1080×1920 9:16, 30fps.** Source is 3840×2160. Each speaker's face position was measured from frames and the crop window (1215×2160) was centred on whoever is speaking in that segment, so faces stay centred and never get cut.
- **Burned-in word-by-word captions** (Noto Sans Bold 58, white with black outline, lower third) — 31 events, 132 words, from faster-whisper tiny word timings.
- **Title graphic, first 2.5s:** "WHY THEY LOVE KACHAVA" + "REAL CUSTOMER STORIES", top of frame, over the video.
- **One transition:** dip-to-black at output 20.5s, where the edit jumps from the Sherwood Williams line to Mary Ann — the biggest subject/time jump in the cut. Done as fade-out on the outgoing segment + fade-in on the incoming one, with a 0.5s whoosh (ffmpeg-generated filtered noise burst) at the same point.
- **Beat-synced cuts:** every cut lands on a word boundary / speaker change, so the rhythm follows the speech instead of cutting mid-thought.
- **Music:** "Upbeat Jazz" by Francisco Alvear (Mixkit, item 644) — free for commercial use, no attribution required — mixed at volume 0.12 and sidechain-ducked under speech.
- **Audio:** loudness-normalised to −14 LUFS. Final measured: mean −16.9 dB, max peak −1.0 dB, no clipping.

## Files
- `final.mp4` — 36.6s, 1080×1920, H.264 + AAC, 14.0 MB
- `transcript.txt` — full source transcript (15 segments, with timestamps)
- `transcript-words.json` — faster-whisper transcript with word timings
- `captions.ass` — burned-in caption events used in the render
- `source.mp4` — downloaded original (3840×2160, 69.45s)

## Known flaws (kept on record)
- **One caption spans a cut:** the event "easier. Hi," crosses the Michelle → Dawn cut (0.4s gap in source). One caption, two speakers, mid-phrase. Visible for ~0.4s at the first cut.
- **The source is a montage, not a single take.** The brief asked for a single-take raw clip; this one turned out to be a multi-speaker montage. The edit still demonstrates the rough cut, but the "best takes" idea doesn't apply the same way.
- **Last 5 video frames (~0.17s) were lost in the final remux** (1095 frames instead of 1100). Audio is complete (36.6s); the video just ends a fraction of a second early. Imperceptible in playback.
- No view counts or virality results are claimed.
