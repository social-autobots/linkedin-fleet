---
videomd: 1
name: source
description: 'A creator shows his exact workflow for editing a video with Claude Code: find a good reel, paste the link, give Claude a 4-step prompt, verify the output against the transcript, hill-climb the quality Made with (inferred): live action 60%, code / template render 40%'
source:
  file: source.mp4
  sha256: ff20bb7fbfbe99e198dd35f766b19ca173bae7536ab0ea6ad24798b24c770d40
  duration: 54.367
  size: 720x1280
  fps: 30.0
  aspect: '9:16'
shots: 15
lang: en
made_mix:
  live_action: 0.5972
  code_render: 0.4028
confidence: 0.643
readers:
- tools
- agent
open_questions: 6
generator:
  name: rea-video
  version: 0.1.0
---

# source.mp4

**Verdict** (inferred): Mixed production: live action 60% + code / template render 40%; overlays: styled text, text labels, static graphics, subtitles, title (composited in code / an editor); real material used: live footage (32.5s), UI screenshot (16.0s), screen recording (1.4s); audio: voice + 57 possible sound effects (unconfirmed signal candidates); packaging: 17 subtitle lines, styled text ×2, text labels ×67, 35 possible sound effects at text / sticker pops (unconfirmed)
**What it says**: A creator shows his exact workflow for editing a video with Claude Code: find a good reel, paste the link, give Claude a 4-step prompt, verify the output against the transcript, hill-climb the quality
**Narrative**: #01 grab attention → #02 Proof that the m… → #03 Step 1 of the wo… → #04 Step 2: open Cla… → #05 add information → #06 Step 3: the exac… → #07 Verification ste… → #08-10 add information → #11 The payoff proof… → #12 deliver the conclusion → #13 add information → #14 The CTA: comment… → #15 End card repeats…
**Made with** (inferred, by duration): live action 60%, code / template render 40%
**Remake**: live action 8 shots → 1 scene, 4 camera setups; code render / screen capture 7 shots → 1 code project (7 parts)
**Real material to collect**: 13 shots (89% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures

## Open questions

- Shot #2 (3.6–6.7s): code / template render at only 55% confidence, runner-up 3D render
- Shot #3 (6.7–9.3s): live action at only 49% confidence, runner-up AI-generated video
- Shot #5 (13.6–21.3s): live action at only 49% confidence, runner-up AI-generated video
- Shot #11 (39.7–43.3s): live action at only 44% confidence, runner-up code / template render
- Shot #13 (44.7–47.6s): live action at only 48% confidence, runner-up AI avatar (talking head)
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were picked off the mix…

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 1507 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 475 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 409 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 1657 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 661 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 1037 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 2984 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 6352 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 762 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 165736 | Full raw data · for programs; a model rarely needs it
shots/ | - | contact sheet, first and last frame of each shot · checking by eye
storyboard.jpg | - | storyboard of the whole video · the whole video at a glance
stems/ | - | voice, music and effects stems · listening, remaking the sound
sfx/ | - | a clip of each sound effect · finding matching effects
packaging/ | - | subtitle files, packaging timeline, sticker frames · remaking subtitles and packaging
frames/ | - | picture scenes: full-size frames, the drawn layer cut out and sampled, measurements · remaking rendered pictures
audio.png | - | waveform and beat chart · seeing the rhythm
```

## How to read

- One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
- `story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
- Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).
- What is “seen” can be checked against the frames; what is “inferred” is the tools' and image readers' judgement, with the basis in each shot file. When they disagree, trust the frames.
