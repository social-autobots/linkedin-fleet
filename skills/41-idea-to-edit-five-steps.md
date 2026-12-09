# Idea to edit in 5 steps — Rory's whole process

Class: Workflow skill — one person's whole process for every video: idea, research, script, film, edit, with every tool and prompt.
Source: Skool Applied AI, Free Resources, guide 10 — "Idea to Edit in 5 Steps" (Luke Garv, 8 pp.). Read as PDF 8 Dec 2026. No videos watched.
Owner agents: Wren (idea, research, script) → Alex (film + edit) → Vera (checks the outlier data weekly).

## Before you start

Set up Remotion so Claude can build your motion graphics. Prompt: "Set up this free GitHub repo for me: https://github.com/remotion-dev/remotion. It's called Remotion. Make videos with code, so Claude can build your motion graphics for you. I'm not technical, so read the README, install it the recommended way, and walk me through anything you need from me in simple steps. When it's done, show me one quick example of it working."

## Step 1 — Idea

Find this week's ideas: "Here is my Apify API key: [paste key]. Save it in a .env file in this folder. Use Apify's Instagram scraper to pull the last 30 days of reels from these accounts: [list 5 to 10 accounts in your niche]. Find the outliers: any reel with 5x or more the views that account normally gets. Give me a list of 30 ideas based on them, with the link, the views, and the hook from the first 3 seconds. Save it as ideas.md."

## Step 2 — Research

Install yt-dlp, ffmpeg and a local Whisper on this computer; then install the last30days skill from github.com/mvanhorn/last30days-skill; test each one, and tell me in plain English what you did.

Study a video: "Download this video and write down every word that's said. Then tell me: the hook in the first 3 seconds, how it's built, and why it did so well. Link: [paste link]" (plus a "check the topic" step).

## Step 3 — Script

Build your voice file: "Interview me so you can learn how I talk on camera. Ask me one question at a time, about 10 in total: who I make videos for, words I always use, words I never use, how I open and close a video, and what I sound like. Here are links to 3 of my best videos too, so you can hear me: [paste links]. Then write it all into voice.md in this folder. Read voice.md before you write any script for me."

Write the script: "Read voice.md. Using the video you just studied, write me a script under 150 words on [my topic] in my voice. Hook in the first 3 seconds, no filler, and end with 'Comment [WORD] and I'll send you [the free thing]'. Keep it simple enough that a 10 year old could follow it. Give me 3 hook options at the top."

Also in the guide:
- "Study a video that went viral" — download with yt-dlp, transcribe with Whisper, tell me the hook in the first 3 seconds, the structure, and why it worked; then write 3 hooks in the same style for my niche: [your niche].
- "Script from a winner" — using the transcript you just made, write a 30-second script on [my topic] with the same structure; short sentences, how I talk, no filler, and a comment-word call to action at the end.

## Step 4 — Film

Sunday filming list: "Take this week's scripts and give me a filming list. Spoken words only, no notes, one block per script. Put the ones where I talk to camera first, then the ones where I react to something on a green screen, then any voiceovers. Save it as filming.md."

## Step 5 — Edit

- **First cut:** "Install video-use from github.com/browser-use/video-use. Then edit raw.mp4 in this folder: keep my best take of each line, cut the ums, mistakes and dead space, and add captions. Save it as cut.mp4."
- **Motion graphics:** "Install HyperFrames from github.com/heygen-com/hyperframes. Using cut.mp4, put a title above my head for the hook, show a card or screenshot for each thing I mention, right as I say it, and make the key words in the captions blue. Export a 9:16 video as final.mp4."

## Section 06 — My $30 content system

The whole content setup for about $30 a month (research, scripts, editing and captions), built on free repos. Setup prompt: "Set up this free GitHub repo for me: https://github.com/heygen-com/hyperframes. It's called HyperFrames. Claude writes it, HyperFrames turns it into a finished video. Luke edits his reels with it." Plus: "Install yt-dlp, ffmpeg and a local Whisper for me on this computer. Check each one works with a short test, and explain what you did in plain English." And "Edit my take" — install video-use from github.com/browser-use/video-use, then edit raw.mp4: cut the ums, mistakes and dead space, add captions, give me final.mp4.

Free repos on GitHub (stars 19 Nov 2026): yt-dlp 297.9k; Whisper 112.7k; Last 30 Days 7.7k; Video-Use 51.1k; HyperFrames 84.5k; Remotion 73.2k.

**No line-item $30 cost breakdown is shown in the guide, so none is claimed here.** The $30 is the guide's headline figure for the whole setup, not an itemised budget.

## Checks before using

- Nothing installed here. Do not install anything (yt-dlp, Whisper, video-use, HyperFrames, Remotion) or paste an Apify API key without Vedant's yes. Keys go in a `.env` file, never in chat.
- This is the end-to-end workflow that ties skills 33, 35, 42, 46 and 48 together — use it as the weekly runbook, not as five separate installs.
- Star counts are as of 19 Nov 2026; repos update often, re-check the README before installing.
