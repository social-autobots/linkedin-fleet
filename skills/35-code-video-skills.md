# 5 skills that create videos — describe it, Claude builds it

Class: Editing skill — five Claude Code skills that make a real video from a description, no timeline, no editing software, no AI video model. Claude writes the code (often with ffmpeg) that builds the video.
Source: Skool Applied AI, Free Resources, guide 4 — "5 Skills That Create Videos" (Max Johnson, 8 pp.). Read as PDF 8 Dec 2026. No videos watched.
Owner agents: Alex (short-form — runs HyperFrames first) → Bella (long-form, Lemo-Opuscar films) → Carol (clips). Wren writes the description Claude builds from.

## Needs

Claude Code, Node.js and ffmpeg. Each skill page covers: install it, use it (give Claude Code the prompt), change the prompt.

## The five skills

### 01 HyperFrames — start here

- Repo: github.com/heygen-com/hyperframes. Describe the video, Claude builds it and renders straight to MP4.
- Install: `claude plugin marketplace add heygen-com/hyperframes`, then `claude plugin install hyperframes@hyperframes`.
- Try: "Using /hyperframes, create a 10 second product intro with a fade in title, a background video and subtle background music."
- Start with this one — quickest to see a video from a single prompt.

### 02 Collage B-Roll

- One voiceover line becomes a paper cutout clip.
- Install: `git clone https://github.com/pyong5189/qbro-collage-broll.git ~/.agents/skills/qbro-collage-broll`, then start a message with "collage b-roll [your voiceover line]".
- It shows the idea, then a still image, and only makes the video once you've approved both.
- Needs a Gemini API key from Google AI Studio; video generation is charged per clip.
- Heads-up: its still-image step relies on an image tool from OpenAI's Codex, so it may not run inside Claude Code on its own — check the repo.

### 03 Claude Animation Base

- Repo: github.com/JohnHeibel/ClaudeAnimationBase. Hand-painted cartoon animations made entirely in code.
- Install: `cd ClaudeAnimationBase`, `npm install`. Try: "Read ANIMATION_GUIDE.md, then make a 15 second video of the character trying to catch a butterfly."
- It plans a storyboard first, then builds the video shot by shot. Also needs Google Chrome.

### 04 One Take — licence warning

- Repo: github.com/fsitangyuan/onetake. Launch films where the camera never cuts, so every scene flows into the next.
- Try: "Make a 15 second launch video for my app." Give it product screenshots and ask for a feature demo with no screen recording.
- **Licence: free for non-commercial use only.** Commercial work like a launch video for a product you sell needs a paid licence (One Take Pro). Check the licence for brand-deal content before using it commercially.

### 05 Lemo-Opuscar

- Repo: github.com/lemomo-ai/lemo-opuscar. 66 film styles, from 1920s silent films to satellite briefings.
- Install: `claude plugin marketplace add lemomo-ai/lemo-opuscar`, then `claude plugin install lemo-opuscar@lemolab`. It walks you through picking a style and your topic.
- A full film takes around 30–60 minutes and uses a fair amount of tokens, so start with a short one.

## Do this today (from the guide)

Install HyperFrames and run the prompt from page 3 — "You'll have your first Claude made video in minutes." Then post what you made in the community.

## Checks before using

- Nothing installed here. Do not install anything or spend tokens without Vedant's yes.
- One Take is non-commercial only — do not use it for a product launch or brand deal without the paid licence.
- Collage B-Roll needs a Gemini key and charges per clip; check the Codex image-tool caveat first.
- Repos update often — re-check the README before installing; commands in the guide are as of Nov 2026.
- Lemo-Opuscar is already in the engine map (SKILL.md) — same repo, same 66 styles.
