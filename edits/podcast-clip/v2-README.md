# Job 1 v2 - Podcast clip, "Spot the outlier" (Victor Guo)

## Unedited original
https://www.youtube.com/watch?v=_EoL9DN3Bx8
Greg Isenberg, Startup Ideas Podcast, "How to go viral (without getting lucky)", feat. Victor Guo (Composio). Full episode about 48 min.

## What v2 is
42.3 seconds, 1080x1920 9:16, 30fps, H.264 + AAC. Source range 457.3s to 499.6s (7:37 to 8:19). Same moment as v1, kept deliberately. The reverse engineering pass found no stronger hook nearby. The line before it ("how do you find this kind of arbitrage?") is a question with no payoff inside the clip, and the line after it moves on to a different workflow. This moment is the one the idea is built on.

## Mission framing (Dec 9 update)
Vedant's content is a perspective shift, not tips. The v2 title is a reframe, not a how to. Title card: "IT WASN'T THE AUDIENCE", subline "EVERYONE READS THE NUMBERS WRONG". It says the way you read views is backwards, and it implies the topic instead of stating it. The old v1 title "SPOT THE OUTLIER" was a tip label. The clip's own words still carry the method ("spot outliers", "the video did it", "arbitrage"), the title carries the reframe.

## What changed vs v1
- **Layout rebuilt, subject grounded.** v1 cropped 270x480 off the left and cut the slide text mid-word ("Spot th..."). v2 shows the whole 854x480 source frame, fitted at 1080x607, over a dark blurred cover background. Victor and Greg are fully in frame, eye lines right, the slide is 100 percent readable, nothing is cut mid-word.
- **Colour.** Dark blurred background (brightness -0.45, saturation 0.6) so the white slide pops instead of washing out. Foreground lifted (saturation 1.15, contrast 1.07, light unsharp). One consistent look across the clip.
- **Animated title card, first 3 seconds.** "IT WASN'T THE AUDIENCE" slides in from the left with a fade, dark pill, yellow accent bar, yellow keyword. Lower third "VICTOR GUO, Composio, Spot the outlier" fades in at 3.4s and out at 8.0s.
- **Word by word captions, keyword highlighted.** 143 words, each its own event from faster-whisper word timings. Keywords (outlier, outliers, million, video, audience, arbitrage, formats, niche, views, followers, spot, 1,000) in yellow #FFD60A, everything else white, Noto Sans Bold 56, black outline, lower third, never over a face.
- **Pattern interrupt 1: cutaway zoom, 21.6 to 26.2s.** On the line "But if there's a video with a million views and the creator only has 1,000 followers", the picture cuts to the slide's green dot region ("1M views, 1K followers, The video did it") with a slow push in, then cuts back. Whoosh on both cuts. The region was measured from the source frame (x 165 to 525, y 158 to 360) so no text is cut mid-word: the "Views" label is whole, the black dot is fully out, the subtitle is fully out.
- **Pattern interrupt 2: kinetic type pops.** The word "OUTLIER" pops large in yellow on the spoken word "outlier" (32.2s), and "ARBITRAGE" pops on the payoff word "arbitrage" (41.7s). These replaced a whole frame zoom punch, which was tried and removed because it cropped Victor's face at the left edge.
- **Payoff beat.** The clip ends on the spoken payoff "you can take advantage of those kind of arbitrage" with the ARBITRAGE pop and the music holding under it. The end was extended 0.1s past v1 (499.6s) so the last word is not clipped.
- **Sound.** Same Mixkit track, sidechain ducked under speech (threshold 0.04, ratio 6). Whooshes at 21.6s, 26.2s and 32.2s. Loudness normalised to -14 LUFS, true peak -1.5 dB, limiter after loudnorm, then a final volume trim of 0.85. Measured: integrated -14.55 LUFS, true peak -1.99 dBTP, mean volume -17.3 dB, max peak -2.0 dB, no clipping. The trim was added because the first v2 render peaked at -0.6 dB, above the -1 dBTP bar (the AAC encoder adds about 0.6 dB of peak over the filter chain output).
- **Frames.** 1,269 frames, exactly 42.3s at 30fps. No lost frames at the end (v1 lost 5 frames in its remux; v2 renders in two passes with no remux step).

## Skills and repos used, and where
- Skill 01 Triple Hook: hook is Context ("IT WASN'T THE AUDIENCE") plus Whiplash (it was the video, not the audience). Skill 29 three channel alignment: text, spoken and visual all say the same reversal in the first 3 seconds.
- Skill 02 and 08 Kallaway structure: Hook 0 to 3s, Lock-in 3 to 8s (lower third plus definition), Body 1 the 10M follower contrast, Rehook the cutaway at 21.6s, Body 2 the 1,000 follower proof, Closing plus payoff at 41.7s.
- Skill 36 Hook Retain Reward: the hook promises an answer (who really makes a video work), the middle retains with the two contrasts, the reward pays it off ("take advantage of those kind of arbitrage").
- Skills 26 to 28 Lego Bricks: Topic plus Format plus Layout is Breakdown (effort 6.5) plus Split Screen / Full Screen Hybrid (the slide as proof visual beside the speakers). Layout is the deliberate choice that fixes v1.
- Skill 57 video pipeline: ingest, transcript, rough cut, motion, sound, colour, export, QA, in that order.
- Skill 58 sound design: denoise is not needed (clean podcast audio), ducked music bed, sparse SFX, loudness last.
- Skill 59 art styles and animation: motion principles applied to the title (fast out, long settle, hold still so it can be read). No AI style filter, the idea must stay readable.
- Repos, plain English: faster-whisper turns speech into word timings for captions. ffmpeg does every cut, crop, overlay and mix. PIL draws the title, lower third and pop graphics. libass (inside ffmpeg) burns the captions in.

## Music and licence
"Upbeat Jazz" by Francisco Alvear, Mixkit item 644, https://assets.mixkit.co/music/644/644.mp3. Free for commercial use, no attribution required. Same track as v1, mixed at volume 0.10 and sidechain ducked. No copyrighted trending song was used.

## Shot list (output time, source time, what happens)
| Output | Source | What happens |
|---|---|---|
| 0.0 to 3.4s | 457.3 to 460.7 | Title card slides in: "IT WASN'T THE AUDIENCE". Hook line: "You basically have to spot outliers within your niche." |
| 3.4 to 8.0s | 460.7 to 465.3 | Lower third: Victor Guo, Composio. Definition of an outlier begins. |
| 8.0 to 21.6s | 465.3 to 478.9 | Definition plus the 10M follower contrast ("the audience did it"). |
| 21.6 to 26.2s | 478.9 to 483.5 | CUTAWAY: zoomed slide, green dots, "1M views, 1K followers, The video did it". Whoosh in and out. |
| 26.2 to 32.2s | 483.5 to 489.5 | Back to full frame. "You can likely assume the video was the reason." |
| 32.2 to 33.4s | 489.5 to 490.7 | "OUTLIER" pops on the word "outlier". |
| 33.4 to 42.3s | 490.7 to 499.6 | Payoff: "look for formats in your niche... take advantage of those kind of arbitrage." "ARBITRAGE" pops at 41.7s. |

## QA (checked on the final file)
- ffprobe: 1080x1920, 30fps, H.264 + AAC, 42.3s, 1,269 frames, audio present.
- Frames looked at: 0.5, 1.5, 5, 12, 22, 24, 26, 32.5, 41.9s. Face centred and fully in frame everywhere. Slide fully readable in the base layout. Cutaway region has no text cut mid-word. Captions readable, yellow keywords clear, never over a face. No black frames.
- Audio: voice clear above music, no clipping, loudness as measured above.

## Known remaining flaws (honest)
- The source is 854x480. Upscaled to 1080 wide it is soft, especially the speaker windows. Nothing can fix that without a better source. The slide text stays readable because it is large and high contrast.
- The slide is static for the whole clip and the speakers barely move. The motion comes from the title, the cutaway, the pops and the captions, not from the footage. That is the source, not an edit choice.
- The cutaway holds a static chart region for 4.6s with only a slow push in. It works as a proof beat, but it is the least alive moment in the clip.
- The blurred background is a darkened blur of the same white slide. It reads as a deliberate dark canvas, but it is still a filler background, not a designed set.
- "1,000" is transcribed by Whisper as two words ("1" and ",000"). Both are keyword highlighted, so it reads correctly on screen.

## Files
- `v2.mp4` - 42.3s, 1080x1920, H.264 + AAC, 5.0 MB
- `final.mp4` - v1, untouched
- `transcript.txt`, `transcript-words.json`, `source.mp4`, `music-upbeat-jazz.mp3` - reused from v1
- Build scripts: /tmp/build_job1.py, /tmp/v2common.py (kept in /tmp, not shipped)
