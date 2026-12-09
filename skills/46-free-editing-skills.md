# Free skills that edit videos — Ghost, FFmpeg, Higgsfield, Shorts, OpenMontage, SupoClip, Brag

Class: Editing skill — five ways to get Claude editing your videos: cutting pauses, captioning every word, making graphics and clipping long videos. Nine free repos, 18 prompts.
Source: Skool Applied AI, Free Resources, guide 16 — "Free Skills That Edit Videos" (Luke Garv, 9 pp.). Star counts as of 19 Nov 2026. Read as PDF 8 Dec 2026. No videos watched.
Owner agents: Alex (short-form — runs the edit prompts) → Carol (clipping, Claude Shorts + SupoClip) → Bella (long-form). Wren writes the brand.md the captions follow.

## The setup prompt

Paste into Claude Code: "Set up these free GitHub repos for me, one at a time: Ghost Editor (github.com/kurbalteev/ghost-editor), FFmpeg Skill (github.com/kajshoc/ffmpeg-skill), Claude Shorts (github.com/AgricDaniel/claude-shorts), OpenMontage (github.com/OpenMontageInc/OpenMontage), Impeccable (github.com/pbakaus/impeccable). I'm not technical, so read each README, install it the recommended way, and walk me through anything you need from me in simple steps. Show me one quick example of each one working."

Note: the guide's repo list spells some names slightly differently in different sections (e.g. kurbalteev/kurbaltaev, kajshoc/kajsho5, AgricDaniel/AgriciDaniel). Re-check the README links before installing — do not guess the spelling.

## The edit prompt (edit-prompt.txt)

"Edit raw.mp4 in this folder into a finished Instagram Reel. I won't touch it after you, so it has to be postable as it comes out.
1. Cut every pause and bit of dead space between my words. Transcribe the video first and cut on the word timings.
2. Captions, in my colours, fonts and style. Caption every word I say. My brand is in brand.md in this folder.
3. Motion graphics that explain what I'm saying. Draw every graphic yourself: no stock footage, no images pulled off the web, no other people's clips. Official product logos are fine.
4. Transitions and sound effects, wherever they improve the pacing. Keep the sound effects sparse.
5. Custom assets I can reuse in future videos. Build at least one reusable asset into assets/reusable/, with a one-line README saying how to use it again.

Rules: 1080x1920, 30fps, H.264 plus AAC. Render to renders/edit.mp4. Keep my face in shot the whole time. Text starts at y 240 or lower, below Instagram's top bar, and graphics sit above my head, never over it. End on 'follow me and comment [WORD]', with no captions over my face.

Tools: HyperFrames (npx hyperframes) or Remotion, whichever is installed here, plus ffmpeg. Install anything missing and tell me what you installed."

Plus: "One shot, no follow-ups from me. When you've finished, write DONE.md: what you built, where each graphic lands, and the reusable assets."

Also in the guide: a prompt to make a brand.md file; a fix-list prompt — "What looks cheap or off in this video? [the video or its file] Make me a fix list, worst first."; and "Use a 21st.dev piece — Here is a piece I like from 21st.dev: [paste its code or link] Keep how it moves, swap in my brand file's colours and fonts, and put it in my video at [the moment]." Links: 21st.dev (free ready-made pieces) and higgsfield.ai/skills.

## The 5 skills that edit your videos

"Pick the one that fixes your problem — Don't install all five. Each has its own prompt below."

- **Ghost Editor** — raw video in, edited video out: best takes, captions, graphics and sound. Prompt: "Use Ghost Editor on [my video file]. Pick my best takes, keep the captions off my face, and add graphics and sound."
- **FFmpeg Skill** — cuts the pauses, makes it vertical, balances the sound, adds subtitles. Prompt: "Use the FFmpeg Skill on [my video file]. Cut the pauses, make it vertical, balance the sound and add subtitles."
- **Higgsfield motion graphics** — animated explainers with scenes, a voiceover and subtitles. Prompt: "Use the Higgsfield motion graphics skill to make an animated video about [topic], with scenes, a voiceover and subtitles." Skill: higgsfield.ai/skills/editorial-motion-graphics.
- **Claude Shorts** — finds the strongest moments in a long video. Prompt: "Use Claude Shorts on [my long video]. Show me the strongest moments first. I'll pick which ones to cut."
- **OpenMontage** — breaks down why a reel worked, then rebuilds that structure on your topic. Prompt: "Use OpenMontage on [link to a reel I like]. Break down the hook, pacing and editing, then rebuild that structure on [my topic]."

## OpenMontage

"Show it a reel and it copies the pacing and style." Setup: "Set up this free GitHub repo for me: https://github.com/OpenMontageInc/OpenMontage. It's called OpenMontage. Turns Claude into a full video studio: script, shots, voice and the edit. I'm not technical, so read the README, install it the recommended way, and walk me through anything you need from me in simple steps. When it's done, show me one quick example of it working."

Prompts: Make a video from a few lines ("Use OpenMontage to make a 30-second video about [topic]. Write the script, pick the shots, add a voiceover and cut the final edit. Show me the script before you build it."); Copy a reel's style ("Here's a reel I like: [link]. Use OpenMontage to study its pacing and style, then make my version about [topic]."). Website: openmontage.video.

## SupoClip

"Paste a YouTube link and Claude cuts the best moments into vertical clips with captions, keeps your face centred and adds no watermark." Setup: "Set up this free GitHub repo for me: https://github.com/FujiwaraChoki/supoclip. It's called SupoClip. A free, open-source Opus Clip. It runs on my own computer with Docker, so there's nothing to pay and no watermark, and it has an MCP server so you (Claude) can use it. I'm not technical, so read the README, install it the recommended way, and walk me through anything you need from me in simple steps. Start with docker compose, connect its MCP server to Claude, and when it's done, show me one quick example of it working."

Prompts: Clip a video ("Use SupoClip on this video: [YouTube link]. Find the...") and A week of posts ("Turn this podcast into 7 clips, one for each day this...") — both partially visible in the guide; the tails were cut off in the PDF view.

## Brag

"A free Claude skill that makes your launch video for you." Setup: "Set up this free GitHub repo for me: https://github.com/latent-spaces/brag. It's called Brag. A Claude skill that makes your launch video for you, and it doesn't look like a slideshow. I'm not technical, so read the README, install it the recommended way, and walk me through anything you need from me in simple steps. When it's done, show me one quick example of it working."

## Every repo (star counts 19 Nov 2026)

Nine repos in total; the ones captured in the guide: Ghost Editor — github.com/kurbaltaev/ghost-editor — 538; FFmpeg Skill — github.com/kajsho5/ffmpeg-skill — 5.8k; SupoClip — github.com/FujiwaraChoki/supoclip — 3.2k; Free Opus Clip — github.com/Anil-matcha/AI-Youtube-Shorts-Generator — 0.1k; Brag — github.com/latent-spaces/brag — 21.5k. The middle rows of the repos table were only partially visible in the guide, so the other four repos' counts are not claimed here.

## Checks before using

- Nothing installed here. Do not install anything without Vedant's yes — and don't install all five; pick the one that fixes the problem.
- Repo name spellings differ between sections of the guide; verify each URL from the README before cloning.
- The edit-prompt rules (1080x1920, text y240+, graphics above the head, end CTA) match the main SKILL.md export spec — use them as the house standard.
- Star counts are as of 19 Nov 2026; repos update often, re-check before installing.
