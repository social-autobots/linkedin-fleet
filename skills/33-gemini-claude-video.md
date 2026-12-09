# Gemini + Claude video — fill Claude's three gaps

Class: System skill — give Claude eyes (watch video), hands (make images), and a voice (voiceover) via Gemini.
Source: Skool Applied AI, Free Resources, guides 1 + 2 — "Claude + Gemini - The 3 Gaps" (Max Johnson, 8 pp.) and "Gemini for Claude" (Rory Ridgers, 9 pp.) + gemini.zip. Read as PDFs 8 Dec 2026. No videos watched.
Owner agents: Wren (Writer — writes scripts and breakdown prompts) → Alex (short-form, uses thumbnails and voiceovers) → Bella (long-form, uses video breakdowns). Vera checks whether the breakdowns actually predict performance.

## The idea, in my own words

Claude can't make images, watch videos, or talk. Gemini fills all three. The setup is: a free Gemini API key from Google AI Studio, saved in a file called `gemini-key.txt` (or exported as `GEMINI_API_KEY`), never pasted into chat. Some image/video/voice models need billing — pennies per run, set a spending limit first.

## Costs (Google pricing, as in the guide, 9 Nov 2026)

- Video watching and voiceovers have a free tier. YouTube links are free while in preview, up to 8 hours of YouTube video a day.
- Images need billing: at least $5 prepaid credit, about $0.034 per 1K image (about $0.13 for a batch of 4).
- On the free tier Google can use what you send to improve its products; on the paid tier it doesn't. Set a monthly spend cap in AI Studio under Spend.
- Prices are as in the guide (Nov 2026). Re-check Google's pricing page before spending.

## Video — watch and break down

- Put YouTube links in `links.txt` and ask: "Watch this video. Break down the hook, the structure and the CTA. Give the timestamp for each point."
- Find patterns across top videos and write a script from them. Your own files go in a `videos` folder. Links must be public YouTube videos.
- TikTok/Instagram links don't work — save the video and drag the file in.
- The breakdown prompt lives in `references/breakdown-prompt.md`: watch the whole video, listen to audio, read on-screen text, use MM:SS timestamps, don't guess. Sections in order: Summary, Hook (first 3 seconds), Pacing, Retention tricks, On-screen text, CTA, Why it worked (3–5 ranked), What to steal (hook template, structure outline, editing moves, CTA wording), Transcript (every 10–15 seconds; over 5 minutes, just the first 2 minutes).
- Useful prompts: break down a video and tell me exactly why it worked; break down a reel, then write 3 hooks for my own video; break down 3 videos from a creator, then tell me what they all do that I'm not doing.

## Images — Nano Banana

- Default model is Nano Banana 2.1. Sizes: 16:9 thumbnails, 9:16 Reels/TikTok covers, 1:1 carousel slides.
- Keep a style folder with 2–3 example images; edit your own photos. Set up the style with a `STYLE.md` + `style-refs` folder (1–3 images). Prompt: "Set up my Gemini image style... Fill in STYLE.md in the gemini skill for me."
- Style reference images only work in Nano Banana Pro (roughly 4x per image).
- Back up `STYLE.md` and `style-refs` before reinstalling.
- Example prompts: make 4 YouTube thumbnail options for a video, 16:9, with 3–4 words on the image; make 4 images of me doing X, 9:16.
- Every image Gemini makes carries Google's invisible SynthID watermark.

## Voice — text-to-speech voiceover

- Gemini text-to-speech reads from `script.txt`. Describe delivery, not just voice; try 3 voices.
- Run prompts 2–5 from the Hook, Retain, Reward guide (skill 36) first, so the script is worth voicing.
- Voiceovers read the script word for word. Leave stage directions out; add `<short pause>` or `<laugh>`; capitalise a word to stress it. Example delivery in the guide: calm and confident, slightly fast, Charon voice.

## Install (Gemini for Claude)

1. Unzip `gemini.zip` to a folder called `gemini`, move it into `~/.claude/skills/`.
2. Quit and reopen Claude Code, then type "Run the gemini skill check."
3. Needs Python 3. Export `GEMINI_API_KEY` (never in chat or in a project file).

## All-in-one prompt

"Watch these 5 videos, tell me what's working, write me a script using those patterns, make 4 thumbnail options and record a voiceover."

## Fixes

- Key file must contain only the key. Wrong folder/file names break it.
- `GEMINI_API_KEY` isn't set: add the key, quit and reopen.
- Billing error: switch on billing. Quota/billing errors mean turn on billing in AI Studio.
- Verify error: one-off phone verification. HTTP 429: wait a minute or ask for fewer images.
- YouTube video won't load: it must be public. SSL error: install Python certificates.

## Checks before using

- Nothing installed here, no Gemini key set up. Do not set up a key or turn on billing without Vedant's yes.
- Never paste the key in chat. The key file contains only the key.
- Prices/dates are as in the guides (Nov 2026); re-check before installing or spending.
- YouTube-only for links; TikTok/Instagram need a saved file dragged in.
