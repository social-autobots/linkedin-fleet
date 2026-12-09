# Saved reels to skills — automatic: scrape, watch, build

Class: System skill — the automatic version of skill 49: Claude scrapes your saved list in Chrome, watches every reel and writes skills from the useful ones.
Source: Skool Applied AI, Free Resources, guide 21 — "Saved Reels to Skills" (Luke Garv, 8 pp.). Sections 1–3 are the full pipeline, section 4 is the shorter saved-list path. Inside: two ways to do it, ten prompts. Read as PDF 8 Dec 2026. No videos watched.
Owner agents: Vera (Checker — runs the pipeline in batches, owns the notes and the index) → Wren (approves the skill list before anything is written).

## Section 01 — Get your saved list (Chrome or export)

- **Test the connection:** "Using Chrome, open instagram.com and tell me the username of the account that's logged in. Don't click anything else."
- **Scrape my saved reels:** "Using Chrome, open my Instagram saved posts page (instagram.com/[my username]/saved/all-posts/). Scroll down slowly, waiting 2 to 3 seconds between scrolls so Instagram doesn't flag it, and collect the link of every saved post and reel (links with /reel/ or /p/ in them). Stop when 3 scrolls in a row find no new links. Save them to saved-reels.csv in this folder, one row per post, with columns: url, type (reel or post), position (1 = most recently saved). No duplicates. Read only. Don't like, unsave, comment on or open anything else. When you're done, tell me how many you found."
- **Turn the export into a list:** "I've put my Instagram data export in this folder. Find the saved posts file (it's a JSON file in a folder called saved) and turn it into saved-reels.csv with columns: url, type (reel or post), saved_on (date), position (1 = most recent). No duplicates. Tell me how many there are."

## Section 02 — Watch every reel (yt-dlp + whisper)

Install yt-dlp, ffmpeg and whisper.cpp (download the whisper "base.en" model, or "base" if videos aren't in English); explain each install in one plain sentence before running it.

Test on the first reel in saved-reels.csv: 1. Download it with yt-dlp, using my Chrome login for Instagram (`--cookies-from-browser chrome`) into a folder called videos. 2. Transcribe it with whisper.cpp. 3. Pull one frame every 2 seconds with ffmpeg and look at them. 4. Tell me in 3 lines what the reel says, what it shows on screen, and whether it has anything useful in it.

Watch everything, write notes: "Go through saved-reels.csv in batches of 20, starting at the top. For each reel: 1. Download it, transcribe it and pull a frame every 2 seconds, the same way as the test. 2. Write notes/[reel id].md with: Topic (2 to 4 words); The promise (what the reel says you'll get); What's actually in it: every step, prompt, tool, setting, number or template it shows or says, written out in full; Verdict: USEFUL, THIN (one tip, no detail) or EMPTY (just 'comment for the freebie', nothing in the video); The reel link. 3. Delete the downloaded video once the note is written, to save space. 4. Add a 'done' column to saved-reels.csv and tick it so you can pick up where you left off. After each batch, tell me how many were USEFUL, THIN and EMPTY, then carry on to the next batch. If you hit your usage limit, stop cleanly. I'll say 'carry on' later and you continue from the first row that isn't done."

Repo: yt-dlp — github.com/yt-dlp/yt-dlp — 207.9k stars (19 Nov 2026).

## Section 03 — Build the skills

"Read every note in notes/ marked USEFUL or THIN. Group them by topic."

Each skill includes when to use it, the method as numbered steps, any prompts or templates word for word, the common mistakes the reels warned about, and a "Sources" list of the reel links it came from; merge what the reels agree on; where they disagree, keep both and say which reel said what; plain English, no step that isn't in the reels.

Then write skills-index.md in this folder: one line per skill (name, what it does, how many reels it came from), plus a list of the EMPTY reels so I can unsave them.

**Before writing anything, show me the list of skills you plan to make and wait for my OK.**

Monthly top-up: "Scrape my saved reels again the same way, but stop as soon as you reach a link that's already in saved-reels.csv. Add the new ones to the top of the list. Watch and write notes for only the new reels. Then update my skills: add new methods and sources to the skills that already exist, and suggest a new skill only if 2 or more new USEFUL reels share a topic that isn't covered yet. Show me what changed before saving."

## Section 04 — The saved skill (/saved)

"Download your saved list from Instagram, drop it into Claude, type /saved, and it turns the tips from every reel into skills Claude uses for you."

Install the saved skill: "Make this into a skill for me called 'saved'. If you can save skills here, save it so I can use it any time by typing /saved or saying 'use the saved skill'. In Claude Code, save it to ~/.claude/skills/saved/SKILL.md. In the Claude app, make the skill file and tell me how to save it..."

The saved skill: name `saved`; description — "Turn my Instagram saved reels into skills I can use. Use when I say saved, saved reels, saved folder or upload my Instagram saved list."

- **Step 1 — Read my saved list:** "I'll upload my Instagram download (Settings > Accounts Centre > Your information and permissions > Download your information, pick 'Saved', JSON). Find the saved posts file and list every reel link with the account name and date."
- **Step 2 — Watch each reel:** "For each link, open it and get what the reel teaches: the caption, the words on screen and what is said. If you can't open a link, put it on a 'need help' list and ask me to paste the caption or upload the video. Never guess what a reel says."
- **Step 3 — Pull out the gold:** "For each reel write down every tip, prompt and step by step guide, in plain words, with the account name and link. Skip reels with nothing you can use (memes, ads, vibes) and tell me how many you skipped."
- **Step 4 — Group them:** "Put the tips into topics (for example hooks, editing, fitness, money). Merge tips that say the same thing. Show me the topics with a count for each."
- **Step 5 — Make skills:** "For each topic I pick, write one skill that does the job, not notes about the job. A reel on writing hooks becomes a skill that writes hooks. Each skill gets a name, a one line description of when to use it, and clear steps. Save each one the same way you saved this skill."

Rules: only use what the reels actually say, credit the account; plain words, short steps; ask before making more than 5 skills at once.

Then use it: Use my saved folder — "/saved — Here's my Instagram download: [upload the saved posts file]"; Make one skill — "Use the saved skill. Take everything I saved about [topic] and turn it into one skill that does the job for me."; Get everything from one creator — "Use the saved skill. Go through my saved list and pull out everything from [creator]. Turn their best tips into one skill that does what they teach."; Build my playbook — "Use the saved skill to make my skills. Read every note in my folder. Build one skill for each topic with 2 or more USEFUL reels, and write skills-index.md with one line per skill. Before writing anything, show me the list and wait for my OK."

The guide, in one line: "YOUR SAVES WERE A LIBRARY ALL ALONG." Do this today: "Download your saved list from Instagram (Settings, then Accounts Centre, then Your information and permissions, then Download your information, and pick 'Saved'). Upload the file to Claude, type /saved, and ask it for the 3 most useful tips in your list."

## Checks before using

- Nothing installed or scraped here. Do not install yt-dlp/ffmpeg/whisper.cpp, do not scrape Instagram, do not use `--cookies-from-browser` without Vedant's explicit yes. The scrape prompt is read-only by design (no likes, unsaves, comments) and scrolls slowly (2–3 seconds between scrolls) so Instagram doesn't flag it — keep it that way.
- Never guess what a reel says. If a link can't be opened, it goes on the "need help" list.
- Delete downloaded videos once the note is written, to save space. Work in batches of 20; stop cleanly at a usage limit and resume from the first undone row.
- Show the planned skill list and wait for OK before writing any skill. Ask before making more than 5 skills at once.
- This is the automatic version of skill 49 (manual). Run 49 by hand first; automate only after it works.
- Star counts are as of 19 Nov 2026; repos update often, re-check before installing.
