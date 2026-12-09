# Turn Claude into your video editor — 10-repo map

Class: System skill — 10 free GitHub repos, with every link plus the setup, that turn Claude into your video editor.
Source: Skool Applied AI, Free Resources, guide 18 — "Turn Claude Into Your Video Editor" (Max Johnson, 14 pp.). Read as PDF 8 Dec 2026. No videos watched.
Owner agents: Alex (short-form — starts with Ghost Editor or FFmpeg Skill) → Bella (long-form) → Carol (clips, Claude Shorts). Wren uses yt-dlp + Whisper for research.

## Needs

Claude Code, plus Node.js and FFmpeg for some. Most run inside Claude Code, which works directly on your computer; the Claude chat app can't install them because it can't reach your files. Node.js from nodejs.org; FFmpeg — on a Mac, install Homebrew from brew.sh, then run `brew install ffmpeg`. "When you see a command in a dark box, copy it exactly and paste it into your terminal, or into Claude where it says so."

## The 10 repos

### 01 Ghost Editor — github.com/kurbaitaev/ghost-editor

Turns one raw talking head take into a finished reel. Needs a Mac with Apple silicon (M1 or newer). Setup: clone into `~/.claude/skills`. Try: "Edit ~/Downloads/my-video.mov into a reel in Clean OS." It comes with 19 editing styles; you can also give it a reel you like and ask it to match the look.

### 02 FFmpeg Skill — github.com/kajisho5/ffmpeg-skill

Lets Claude cut, trim, caption and fix audio, with no API keys. Install with `npx ffmpeg-skill setup`. Note: the repo's README now lists the install as just `npx ffmpeg-skill`, and uses `npx ffmpeg-skill doctor` to check your computer; if the command above errors, run those two instead. Try: "Take interview.mp4, keep 0:45 to 1:20 and 5:00 to 5:25, and make it a 60 second Reel." Good to know: for automatic captions from your speech, also run `pip install faster-whisper`; your audio stays on your own computer.

### 03 Claude Shorts — github.com/AgriciDaniel/claude-shorts

Finds the best moments in a long video and cuts them into vertical clips. Needs a Mac or Linux computer with FFmpeg; on Windows you'll need WSL. Setup: `git clone https://github.com/AgriciDaniel/claude-shorts.git`, `cd claude-shorts`, `bash setup.sh`, `bash install.sh`. Try: `/shorts ~/Videos/my-talk.mp4` — it transcribes the video and scores the best moments, then asks which clips you want, the caption style and the platform before rendering.

### 04 OpenMotion — github.com/nexu-io/openmotion

Paste a reference video and it rebuilds it as an editable project. Setup: `npx skills add nexu-io/openmotion --skill openmotion`, then ask Claude: "Use OpenMotion to connect Cloud MCP, then help me make a video." It connects to OpenMotion's cloud, so you'll be asked to sign in the first time; from there you can recreate a reference video, start from a template or make something from scratch. Note: the latest version runs a local Studio on your own computer instead of connecting to a cloud — if Claude says there's no cloud to connect to, ask it to set up OpenMotion locally and follow the steps it gives you.

### 05 Motion Skills — github.com/iart-ai/motion-skills

Animated text, moving charts and explainer videos; a hub of skill packs, so you install the ones you need: `npx skills add iart-ai/kinetic-typography-skills`, `npx skills add iart-ai/data-animation-skills`, `npx skills add iart-ai/tiktok-video-skills`. There are also packs for lower thirds, maps, talking head edits and more; the full list is on the GitHub page. Good to know: once a pack is installed, Claude uses it on its own whenever your request matches.

### 06 yt-dlp — github.com/yt-dlp/yt-dlp

Downloads videos from YouTube and hundreds of other sites. On a Mac, `brew install yt-dlp`, or download the ready-made app from the GitHub page's Releases section. Try: `yt-dlp "[paste the video link here]"` — or just give Claude Code a link and ask it to download the video for you. Good to know: "Only download videos you have the rights to use."

### 07 Whisper — github.com/openai/whisper

Turns your speech into subtitles and transcripts. Needs Python and FFmpeg. Setup: `pip install -U openai-whisper`. Try: `whisper my-video.mp4 --model turbo` — that gives you a transcript and subtitle files you can drop straight into your editor. Also works in other languages, and can translate speech into English.

### 08 Three.js Skills — github.com/CloudAI-X/threejs-skills

Gives Claude up-to-date 3D knowledge for scenes, lighting and camera moves. Setup: `npx skills add cloudai-x/threejs-skills`. Try: "Build a 3D scene of my product slowly rotating with soft studio lighting and a smooth camera push in..." It covers scenes, lighting, materials, animation and more, all checked against the current version of three.js.

### 09 HyperFrames — github.com/heygen-com/hyperframes

HeyGen's open source video editor built for AI agents. Needs Node.js 22.19 or newer, plus FFmpeg. Setup: `claude plugin marketplace add heygen-com/hyperframes`, then `claude plugin install hyperframes@hyperframes`. Try: "Using /hyperframes, create a 10 second product intro with a fade in title, a background video, and subtle background music." Good to know: "It's very powerful, but it's not the fastest. For a quick simple promo, one of the lighter tools above gets you there sooner."

### 10 Awesome Claude Video Skills — github.com/zhuyansen/awesome-claude-video-skills

180 more video repos for Claude, sorted by type. Nothing to install, it's a list to browse whenever you need something more specific. Worth a look: "They ran the same brief through 16 of the tools and published the results side by side, so you can see what each one actually makes before you pick."

## Where to start

"If you only set up one this week, make it Ghost Editor or FFmpeg Skill, because they save you editing time straight away. Add Whisper for captions, then try the others as you need them."

"Save this guide. These repos update often, so if a command ever stops working, the GitHub link always has the latest version." — Max Johnson.

## Checks before using

- Nothing installed here. Do not install anything without Vedant's yes.
- Repo name spellings differ slightly between guides (e.g. kurbalteev/kurbaltaev, kajshoc/kajsho5, AgricDaniel/AgriciDaniel) — verify each URL from the README before cloning.
- Ghost Editor needs a Mac with Apple silicon — this VM is Linux, so it likely can't run here; FFmpeg Skill + Whisper is the realistic start on this machine.
- yt-dlp: only download videos you have the rights to use.
- This file overlaps skills 35 and 46 by design — 35 is the five "create from description" skills, 46 is the five "edit" skills, this one is the full 10-repo map with install detail. Start here to pick, then follow the specific file.
