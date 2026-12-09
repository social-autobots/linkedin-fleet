# Breakdown: agentic.james, "The secret to editing with Claude"

- Reel: https://www.instagram.com/reel/Dgsh3Q0yhl7/
- Creator: James Goldbach (@agentic.james), posted 8 Dec 2026
- File: source.mp4, 720x1280, 30fps, 54.37s, 5.7 MB
- At watch time: 12 likes, 13 comments, 9 shares. Comment "VIDEO" to get the prompt.
- Method: rea-video (survey plus decompose plus eye review, 15 of 15 shots). No VLM, no paid remake.
- Full machine output: out/agentic-james/VIDEO.md, report.html, breakdown.json.

## Verdict

Mixed production: live action 60 percent plus code and template render 40 percent.
Real material: live footage 32.5s, UI screenshots 16.0s, screen recording 1.4s.
Face shots are real selfie footage (native 30fps, no duplicate frames, no AIGC marker).
The tool first labelled some face shots AI video at 42 to 49 percent from pixel stats only. Corrected by eye in review.
Sound: human voice, fast, about 151 Hz. No music. 57 tiny pop, ding and whoosh hits on caption pops, unconfirmed by ear, clips in out/agentic-james/sfx/.

## Shot list

| # | Time | Made of | What happens | Job |
|---|---|---|---|---|
| 1 | 0.0-3.6 | Live | Title card plus black hours card 7h to 14h, then huge "Oh". Face in selection box. | Hook |
| 2 | 3.6-6.7 | Screenshots in template | Two phone mockups, "Already good", 2.1M views, arrow to "Your video". | Proof |
| 3 | 6.7-9.3 | Live | Face under saved reels window. Step 1: find a video whose style you like. | Step 1 |
| 4 | 9.3-13.6 | Terminal screen | Dark Claude Code terminal. Step 2: open Claude Code, Opus 5.5. | Step 2 |
| 5 | 13.6-21.3 | Live | Face under chat window. Drop the link into Claude chat, add the prompt exactly. | The action |
| 6 | 21.3-27.9 | Doc screen | prompt.txt, 4 numbered instructions, blue highlight sweeps down as he reads. | Step 3 |
| 7 | 27.9-31.1 | Live | Face under transcript check window with blue waveform. Audibly perfect, conceptually perfect. | Verification |
| 8 | 31.1-32.8 | Doc screen | prompt.txt again. Please sample, view and critique. | Prompt cont. |
| 9 | 32.8-36.6 | Live | Face under a grid of phone frames. A high density of frames from big moments. | Why it works |
| 10 | 36.6-39.7 | Doc screen | prompt.txt again. Please hill climb the visual and audio aspects. | Last step |
| 11 | 39.7-43.3 | Live | Face under black Edit quality card. 58 to 100, blue bars rise. You verify. | Payoff proof |
| 12 | 43.3-44.7 | Rendered text | Blue transcript lines. "Please just try this once." | The dare |
| 13 | 44.7-47.6 | Live | Face with hand raised, icon row. Supply the inputs, let it loop. | The loop |
| 14 | 47.6-52.7 | Live | Full screen face close up, handheld. Send this video to Claude, comment VIDEO. | CTA |
| 15 | 52.7-54.4 | Rendered card | End card: comment VIDEO, down arrow. Loops to the hook. | End card |

## What he says (rebuilt from the on-screen captions, not a verbatim transcript)

1. "Oh, no creator will tell you the secret to editing with Claude."
2. "The secret is, you get Claude to copy video that's already good."
3. "Step one, find a video whose editing style you like."
4. "Step two, open up a Claude Code session, use Opus 5.5, the better model."
5. "Literally just drop the link of that video into your Claude chat, and make sure to add this prompt exactly."
6. "Please edit the raw video footage in the exact style of the video provided in the link, to validate your outputs are perfect."
7. "The video is audibly perfect, conceptually perfect, every word checked against the script."
8. "Please sample, view and critique."
9. "A high density of frames from any big moments where there's editing in the video."
10. "Please hill climb the visual and audio aspects of this video."
11. "Through multiple iterations until you verify the entire video is perfect."
12. "Please just try this once."
13. "Literally just supply the inputs and the prompt and let it loop."
14. "If you're lazy, send this video to Claude and prompt in writing, just comment VIDEO. Follow so it'll reach you."

## The 4-step prompt (as shown on screen, paraphrased, not his exact text)

1. Edit the raw footage in the exact style of the linked video.
2. Validate the outputs are perfect.
3. Sample, view and critique the output.
4. Hill climb the visual and audio aspects.

## Numbers that matter

- 15 shots, 14 hard cuts, 15.5 cuts a minute, mean shot 3.6s.
- New visual beat every 2 to 4 seconds.
- Captions: 17 subtitle lines, 67 text labels, 2 styled text bits.
- Framing: close up 84 percent, extreme close up 16 percent, face in every shot.
- Lighting: backlit, warm 3000 to 4000K, soft, ratio about 1.9 to 1.
- Grade: natural, low saturation, neutral.
- Colours, measured from frames: blue #1B95F2, background #E3E7DD, black card #050505.

## What we copy, what we do not

- Copy: the structure, the pacing numbers, the caption style, the canvas system, the animation list, the sound pattern, the hook formula. All in template.md.
- Do not copy: his footage, his face, his exact script, his prompt text verbatim, his audio.

## Files in this folder

- source.mp4: the downloaded reel.
- frames/: 1fps frames plus two full res hero frames.
- out/agentic-james/: rea-video output. VIDEO.md (layered breakdown), report.html (reader friendly report), breakdown.json (raw data), video/ (timeline, rhythm, packaging, sound, look, content, remake, per shot files), shots/ (contact sheets), survey/ (cut and keyframe review), sfx/ (one clip per sound hit), packaging/ (subtitle files).
- rea-video/: the cloned tool plus its venv. Reusable for the next target.
- style.json, template.md, breakdown.md (this file), map.html (visual map).
