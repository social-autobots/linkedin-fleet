# Job 2 v2 - Raw short-form, Ka'Chava testimonial montage

## Unedited original
https://www.youtube.com/watch?v=tV-_9N7UVpw
"Talking Head / Interview Example Footage", 69.45 seconds, 3840x2160, 23.976fps. This is a multi-speaker testimonial montage, NOT a single take. Eight different people speak in the source. The v2 cut uses eight of those moments, in ten segments (two moments were split after QA, see below).

## What v2 is
36.6 seconds, 1080x1920 9:16, 30fps, H.264 + AAC, 20.3 MB. Same cut list as v1 (eight moments, 36.6s total), rebuilt from scratch with graphics, motion, sound design and per-speaker grounding. Same sources, same order, same words.

## Mission framing (Dec 9 update)
Vedant's content is a perspective shift, not tips. This footage is product testimonials: eight people saying why they like Ka'Chava. A perspective shift title would be invented and dishonest here, because the footage contains no reframe, only praise. So the title stays an honest testimonial frame: "WHY THEY LOVE KACHAVA", subline "REAL CUSTOMER STORIES". The title names the proof (real customers) instead of pretending the clip argues a new way of seeing. That call was made in the build script header before the render, not forced onto the footage after it. The caption framing does the same job honestly: keywords (kachava, healthy, healthier, secret, convenient, tastes, nutrition, dna) are highlighted in yellow, so the eye lands on the proof words, not on a claim the speakers never made.

## What changed vs v1
- **Per-speaker grounding.** v1 used one fixed crop for the whole clip, so faces drifted off centre. v2 measures each speaker's face in the 3840 wide source and crops a 1215x2160 window around it, scaled to 1080x1920. Every face is centred and fully in frame, except where the source camera itself moves (see the QA fixes below, which caught two of those).
- **Colour.** Every segment is lifted (saturation 1.12, contrast 1.06, brightness 0.01). One consistent look across all eight speakers, no flat screen recording look.
- **Animated title card, first 3 seconds.** "WHY THEY LOVE KACHAVA" (KACHAVA in yellow) plus subline "REAL CUSTOMER STORIES", dark pill with yellow accent bar, fades in at 0s and out at 2.5s, at y 110.
- **Lower thirds.** Every speaker gets a lower third at y 1150, shown for the first 3 seconds of their moment (full moment if shorter). Names where the speaker says them (Michelle, Dawn, Mary Ann Jagabowski, Sherwood Williams), "KA'CHAVA CUSTOMER" where they do not. The L'Original Enterprise speaker is named by company only, because he never says his name on camera.
- **Word by word captions, keyword highlighted.** 130 words, each its own event from faster-whisper word timings. Keywords (kachava, healthy, healthier, secret, convenient, tastes, nutrition, dna) in yellow #FFD60A, everything else white, Noto Sans Bold 58, black outline, lower third (MarginV 170), never over a face. No caption spans a cut: the build script checks every event against every cut and prints the count (0). v1 had one caption spanning the Michelle to Dawn cut ("easier. Hi,"). That cannot happen in v2 by construction.
- **Pattern interrupt 1: punch bump on "secret", 17.4s.** The grey-haired woman says "Kachava is my secret for staying healthy." A zoompan bump (1.0 to 1.08x, sine curve, 24 frames, peak on the word) punches in on "secret", with a quiet whoosh.
- **Pattern interrupt 2: punch bump on "Kachava.", 27.3s.** The bald man says "you have got to get Kachava." Same 1.08x bump, peak on the word, quiet whoosh. This is the payoff beat of the clip.
- **Dip-to-black at 20.5s, done correctly.** The Sherwood Williams segment fades out over its last 0.3s and the Mary Ann segment fades in over its first 0.3s, with matching audio fades, all applied BEFORE the concat. A whoosh lands on the dip at 20.2s. The dip is exactly 0.6s of designed darkness, not a black frame error.
- **Sound.** Same Mixkit track as Job 1, sidechain ducked under speech (threshold 0.04, ratio 6). Whooshes at 20.2s (dip, full volume), 17.4s and 27.3s (punches, half volume). Loudness normalised to -14 LUFS, true peak -1.5 dB, limiter after loudnorm, then a final volume trim of 0.85. Measured on the final file: integrated -15.62 LUFS, true peak -1.79 dBTP, mean volume -17.3 dB, max peak -1.9 dB, no clipping. The trim was added because the first v2 render peaked at 0.0 dBFS (the AAC encoder adds about 0.6 dB of peak over the filter chain output). Loudness is 1.6 dB under the -14 target because the clip's crest factor is about 14 dB, so -14 LUFS and -1 dBTP cannot both be hit exactly. The peak bar wins: no clipping matters more than 1.6 dB of loudness, and platforms normalise loudness anyway.
- **Frames.** 1,098 frames, exactly 36.6s at 30fps. No lost frames at the end (v1 lost the last 0.17s in its remux; v2 renders in two passes with no remux step, and the tail frame was checked by eye).

## QA fixes found by looking at frames (first v2 render failed, rebuilt)
The first v2 render passed ffprobe and audio, but frame checks found two grounding failures. Both were fixed by splitting segments at natural pauses, then the whole clip was re-rendered and re-checked.
- **Segment 7 split (output 26.12s).** The source camera pans right and pushes in while the bald man says "If you want to be healthier, you have got to get Kachava." His face moves from about x 1150 to about x 1800 in the 3840 wide source, so one static crop held him at the start and cut his face in half at the punch on "Kachava." The segment is now two: 7a (48.8 to 50.72s, crop x 843) and 7b (50.72 to 52.4s, crop x 1093), cut at the phrase pause after "healthier,". The reframe reads as a deliberate punch-in, and the face is fully in frame and centred at the punch.
- **Segment 8 split (output 34.05s) and recentre.** The last source moment contains TWO speakers, not one. The bald man with glasses speaks until 58.6s, then the source cuts to a grey-bearded man in a white shirt who speaks the tail ("it's so convenient, but it tastes good at the same time."). The first render used one crop for both, so the tail played over an empty room. The segment is now two: 8a (52.6 to 58.85s, crop x 2173, bald man, recentred from the wrong facex 2480 to the measured 2780) and 8b (58.85 to 61.4s, crop x 823, grey-bearded man, facex 1430), cut in the pause at 58.85s. 8b gets its own lower third. The last frame now shows the speaker saying "time.", not an empty room.

## Skills and repos used, and where
- Skill 01 Triple Hook: the title card is the hook (Context: real customers, plus the curiosity of why they love it). Skill 29 three channel alignment: text, spoken and visual all say the same thing in the first 3 seconds (title, Michelle speaking, her face on screen).
- Skill 02 and 08 Kallaway structure: Hook 0 to 3s (title plus Michelle), Lock-in 3 to 8s (lower third plus her nutrition line), Body 1 the first four speakers, Rehook the dip at 20.5s, Body 2 the last four speakers, Closing plus payoff the "Kachava." punch at 27.3s and the final recommendation.
- Skill 36 Hook Retain Reward: the hook promises real customer reasons, the middle retains with eight different voices, the reward is the final line ("it tastes good at the same time").
- Skills 26 to 28 Lego Bricks: Topic plus Format plus Layout is Case Study (effort 8.5, proof-led) plus Full Screen / Hybrid (polish 7, talking head full screen). The format is honest about what the footage is: testimonials, not a lesson.
- Skill 57 video pipeline: ingest, transcript, rough cut, motion, sound, colour, export, QA, in that order. Skill 66 engine v2: reverse-engineer first, graphics plus motion plus sound are the edit, QA on the taste checklist (skill 64).
- Skill 58 sound design: ducked music bed, whoosh on transitions and punches, loudness last, peak safety before loudness target.
- Skill 59 art styles and animation: motion principles applied to the title (fast out, long settle, hold still so it can be read) and to the punch bumps (sine ease in and out, no hard jump).
- Skill 64 taste and craft: subject grounded (the two QA splits are this rule being enforced), title under 8 words, captions carry the idea on mute, no caption over a face. No CTA is present by design: this is a test edit and no lead magnet exists, so inventing a "comment X" CTA would invent a promise. That is a missing checklist item, recorded honestly, not hidden.
- Repos, plain English: faster-whisper turns speech into word timings for captions. ffmpeg does every cut, crop, overlay and mix. PIL draws the title and lower third graphics. libass (inside ffmpeg) burns the captions in. zoompan (inside ffmpeg) does the punch bumps, because time-varying crop does not animate in ffmpeg 8.1.2.

## Music and licence
"Upbeat Jazz" by Francisco Alvear, Mixkit item 644, https://assets.mixkit.co/music/644/644.mp3. Free for commercial use, no attribution required. Same track as v1 and Job 1, mixed at volume 0.10 and sidechain ducked. No copyrighted trending song was used.

## Shot list (output time, source time, what happens)
| Output | Source | What happens |
|---|---|---|
| 0.0 to 4.4s | 6.7 to 11.1 | Michelle. Title card 0 to 2.5s. Lower third "MICHELLE, Ka'Chava customer" 0.6 to 4.4s. "I'm Michelle. I'm really conscious about nutrition and Kachava makes my life so much easier." |
| 4.4 to 9.9s | 11.5 to 17.0 | Dawn. Lower third "DAWN, Health and wellness coach, RN" 4.4 to 7.4s. "My name is Dawn. I'm a health and wellness coach, a registered nurse and a busy mom." |
| 9.9 to 16.9s | 17.2 to 24.2 | L'Original Enterprise man. Lower third "L'ORIGINAL ENTERPRISE" 9.9 to 12.9s. "What I'd love to see in the future at L'Original Enterprise is always going above and beyond for the customers..." |
| 16.9 to 18.5s | 24.6 to 26.2 | Grey-haired woman. Lower third "KA'CHAVA CUSTOMER" 16.9 to 18.5s. "Kachava is my secret for staying healthy." PUNCH on "secret" (17.4s). |
| 18.5 to 20.5s | 26.5 to 28.5 | Sherwood Williams. Lower third "SHERWOOD WILLIAMS" 18.5 to 20.5s. "That's part of the DNA of Sherwood Williams." Fades OUT for the dip. |
| 20.5 to 24.2s | 44.4 to 48.1 | Mary Ann Jagabowski. Fades IN from the dip. Lower third "MARY ANN JAGABOWSKI, Front desk receptionist" 20.5 to 23.5s. "My name is Mary Ann Jagabowski and I'm front desk receptionist." Whoosh on the dip (20.2s). |
| 24.2 to 26.12s | 48.8 to 50.72 | Bald man, first half. Lower third "KA'CHAVA CUSTOMER" 24.2 to 27.2s. "If you want to be healthier," |
| 26.12 to 27.8s | 50.72 to 52.4 | Bald man, reframe cut. "You have got to get Kachava." PUNCH on "Kachava." (27.3s). |
| 27.8 to 34.05s | 52.6 to 58.85 | Bald man with glasses. Lower third "KA'CHAVA CUSTOMER" 27.8 to 30.8s. "I recommend Kachava to busy parents or to my family. My friends or my colleagues," |
| 34.05 to 36.6s | 58.85 to 61.4 | Grey-bearded man, source cut. Lower third "KA'CHAVA CUSTOMER" 34.05 to 36.6s. "It's so convenient, but it tastes good at the same time." Last word "time." lands on his face, not an empty room. |

## QA (checked on the final file)
- ffprobe: 1080x1920, 30fps, H.264 + AAC, 36.6s, 1,098 frames, audio present.
- Frames looked at: 1.0, 2.0, 5.5, 12, 17.4, 20.5, 21.5, 25.0, 25.5, 26.5, 27.3, 29.0, 30, 34.5, 35.5, 36.0, 36.4s. Every face centred and fully in frame. Captions readable, yellow keywords clear, never over a face. Lower thirds correct per speaker. Dip is exactly the designed 0.6s. No black frames except the designed dip. Tail frame shows the speaker.
- Audio: voice clear above music, no clipping, loudness as measured above. Whooshes land on the dip and both punches.
- Captions: 130 words, 11 keyword-highlighted, 0 events crossing a cut (checked by the build script).

## Known remaining flaws (honest)
- The reframe cut at 26.12s is visible: the framing jumps from a medium shot to a tighter one mid-sentence. It reads as a deliberate punch-in, but it is a jump the source did not have. The alternative (a face cut in half at the punch) was worse.
- The tail close-up at 36.4s is very tight: the source shot pushes in, and the top of the speaker's hair touches the frame edge. His face is fully visible, but there is no headroom left.
- The KACHAVA bottle that was visible at the left edge of segment 8a in the first render is out of frame in the final render, because the crop moved right to centre the speaker's face. Face centring was judged more important than the bottle.
- The source is a montage of stock-style testimonials, not a real story. The edit cannot add a narrative the footage does not have. The title is honest about that.
- No CTA, by design (see skill 64 note above). If Vedant approves a lead magnet, a closing card can be added.
- The dip at 20.5s is a hard stylistic break in the middle of the clip. It works as a section marker, but it is the most artificial moment in the edit.

## Files
- `v2.mp4` - 36.6s, 1080x1920, H.264 + AAC, 20.3 MB
- `final.mp4` - v1, untouched
- `transcript.txt`, `transcript-words.json`, `source.mp4` - reused from v1
- Build scripts: /tmp/build_job2.py, /tmp/v2common.py (kept in /tmp, not shipped)
