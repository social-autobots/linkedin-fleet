# Claude watches videos (and listens to podcasts) — Watch, watch-video, listen

Class: Reverse-engineering skill — give Claude eyes and ears so it can watch videos and listen to podcasts, then turn what it learns into skills you keep.
Source: Skool Applied AI, Free Resources, guide 20 — "Claude Watches Videos" (Luke Garv, 6 pp.). Inside: three ways to do it, 13 prompts. Free repos: Watch, yt-dlp, whisper.cpp. Read as PDF 8 Dec 2026. No videos watched.
Owner agents: Vera (Checker — watches and breaks down videos, builds the skill) → Wren (uses the skill on real jobs).

## The idea, in my own words

"Use this when you want Claude to learn from content, not just from text you paste in."

## 01 Claude learns from YouTube — the Watch skill

A free skill that lets Claude watch any YouTube video, then turn what it learned into a skill it can use again (Code tab only, not the plain chat).

Setup: "Set up this free GitHub repo for me: https://github.com/bradautomates/claude-video — It's called Watch. Lets Claude watch any video. Paste a YouTube link and it sees the pictures and reads the words. I'm not technical, so read the README, install it the recommended way, and walk me through anything you need from me in simple steps. When it's done, show me one quick example of it working."

Steps: 1) Add Watch — in the Claude desktop app, open Customize, then Plugins, and add Watch (or let the setup prompt do it); 2) Open a Code session — Watch only works in the Code tab, not the plain chat; 3) Paste a YouTube link — Claude tells you what the video teaches, even the parts shown on screen and not said; 4) Say: turn this into a skill — Claude uses Skill Creator to save the steps as a skill it can use again; 5) Test it on a real job — give it one real task and check the result against the video.

Prompts: Watch this video ("Use the watch skill on this video: [paste the YouTube link]. Tell me what it teaches, step by step, including anything shown on screen that isn't said out loud."); Turn it into a skill ("You just watched that video. Use skill-creator to turn what it teaches into a skill I can reuse. Write the steps the way the video did them and call it [short name]. Then test it once on [a real job of mine] and show me the result.").

Free repo: Watch — github.com/bradautomates/claude-video — 20.8k stars (19 Nov 2026).

"It only sticks for computer jobs — Claude can reuse what it can do on a computer, like a spreadsheet trick. It can't learn a golf swing."

## 02 Claude can watch videos — the watch-video skill

"Gives Claude eyes. Paste any reel, Short or YouTube link and it sees the frames, the cuts and every word, all free on your own computer."

Build a Claude Code skill called watch-video: "It should take a link (Instagram reel, YouTube Short or full YouTube video) or a local file and: 1. Download it with yt-dlp. 2. Use ffmpeg to pull a still every time the shot changes (at least every 3 seconds) and tile them into contact sheets with the timestamp on every frame. 3. Transcribe every word with whisper.cpp, with timestamps. 4. Write a MANIFEST.txt listing each sheet, the times it covers and the transcript. Everything runs on my own computer: no API key, no upload, free per video. I'm not technical, so install yt-dlp, ffmpeg and whisper.cpp for me the recommended way, save the skill in ~/.claude/skills/watch-video/, then test it on one video and show me what you saw."

Watch-video prompts (partially visible in the guide): watch a video and report word-for-word, on-screen text, where each cut lands, what the hands do, then why it worked — then write a script on [your topic] using the same structure.

Repos: yt-dlp — github.com/yt-dlp/yt-dlp — 207.9k stars; whisper.cpp — github.com/ggml-org/whisper.cpp — 55.2k stars (19 Nov 2026).

## 03 Claude listens to podcasts — the listen skill

"One skill lets Claude listen to any podcast, YouTube video or reel, learn what it teaches and turn it into a skill you keep forever."

Steps: 1) Paste the install prompt — open Claude (the app, claude.ai or Claude Code), paste the first prompt below and send it; that's the whole set-up. 2) Save the skill — in the Claude app, tap Save skill under the file Claude makes; no button? Download the file, open Customize, then Skills, and upload it (older apps: Settings, then Capabilities); in Claude Code it saves itself; close Claude Code and type claude again so it loads. 3) Type it like a command — type /listen in Claude Code; in the Claude app, type /listen if your app shows it, or just say "use the listen skill". 4) Drop in any episode — paste a link and say: listen to this, learn what it teaches, and turn it into a skill I can use forever. 5) Use what it learned — ask Claude to use that skill on your life: your money, your mornings, your business; every episode becomes a new skill. 6) Can't save skills on your plan? — paste the install prompt at the start of any chat anyway; Claude follows it for that whole chat, so everything below still works.

The listen skill: name `listen`; description — "Listen to a podcast, YouTube video or reel, learn what it teaches and turn it into a skill I can use forever. Use when I share an episode, a video link or a transcript and say listen, learn or remember this."

- **Step 1 — Get every word:** if I give you a link (podcast, YouTube, Spotify, Apple Podcasts, a reel or a TikTok): in Claude Code, get the transcript first with yt-dlp (`yt-dlp --skip-download --write-auto-subs --sub-langs en --sub-format vtt`); no captions? Download the audio with yt-dlp and transcribe it with whisper (whisper.cpp or openai-whisper); both are free and run on this computer; if yt-dlp, ffmpeg or whisper are missing, ask me once, then install them (Homebrew on Mac, winget or pip on Windows). In the Claude app: try to open the link; if you can't get the whole episode, tell me in one line how to copy the transcript and wait for me to paste it; YouTube: tap "...more" under the video, then "Show transcript"; podcasts: most big shows are on YouTube too, or have a transcript on their website. If I paste a transcript or upload a file, use that. Never make up what was said — if a part is missing, tell me which part.
- **Step 2 — Learn it:** read the whole thing; skip ads, intros and small talk; pull out: 1) the big idea in one sentence; 2) every framework, rule, step or checklist the speaker teaches, in their order; 3) the numbers, examples and stories they use to prove it; 4) the mistakes they warn about; 5) what they say to do this week.
- **Step 3 — Turn it into a skill:** write a new skill named after what it teaches (like "morning-routine" or "budget-plan"), not after the show; it has a description that says when to use it, the steps as instructions you follow with me, the questions to ask me first so the advice fits my life, and where it came from (show, episode title and speaker); save it the same way you saved this skill; if you can't save it, give me the whole skill in one copy box.
- **Step 4 — Show me:** reply with the big idea, the 5 most useful lessons, and one thing to do today; then ask "Want me to use this on your life now?"

Lots of episodes: if I give you a list, do them one at a time; keep one extra skill called "my-library" with one line per skill you made, so you always pick the right one later.

Rules: plain words, short sentences; keep the speaker's ideas — don't add your own and pass them off as theirs; money, health or legal tips from a podcast: remind me to check with a pro before I act on them.

Then use it: Listen to an episode ("Use the listen skill on this episode: [paste the link or the transcript]. Listen to this, learn what it teaches, and turn it into a skill I can use forever."); Plan my money that way ("Use the skill you made from [podcast name] to plan my money. I take home about [monthly pay]. I spend about [monthly spending], and my goal is [goal]. Ask me anything you need first, then give me a plan for this month."); Build my mornings that way ("Use the skill you made from [podcast name] to build my habits and my mornings. I wake up at [time]. I have [minutes] before work, and I want to get better at [thing]. Give me a simple routine I can start tomorrow."); Learn a whole show ("Here are [number] episodes: [paste the links]. Use the listen skill on each one, one at a time. Make a skill for each and keep my library up to date. Then tell me the 3 ideas that came up the most."); YouTube and reels too ("Use the listen skill on this video: [paste the link]. Same as a podcast: learn what it teaches and make it a skill I keep."); What have I learned? ("Open my-library and list every skill you've made for me. Then tell me which one to use for [what I'm working on] and use it.").

Good to know: Claude Code does it all itself (downloads the episode and turns the audio into words on your computer, for free; it asks before it installs anything); in the Claude app, you might paste the words (the app can't always open a podcast link; if it can't, it tells you how to copy the transcript — on YouTube it's under the video: tap ...more, then Show transcript); it keeps the speaker's ideas (each skill says which show and episode it came from); money and health tips (Claude reminds you to check big money, health or legal moves with a pro first — a podcast host isn't your adviser).

## Checks before using

- Nothing installed here. Do not install yt-dlp, ffmpeg, whisper.cpp or Watch without Vedant's yes.
- Watch only works in the Code tab, not plain chat.
- Never make up what was said — if a part of a transcript is missing, say which part.
- This is the tooling behind skill 04 (creator breakdown) and skill 51 (saved reels auto) — watch-video is the engine, those are the workflows.
- Star counts are as of 19 Nov 2026; repos update often, re-check before installing.
