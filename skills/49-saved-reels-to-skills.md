# Saved reels to Claude skills — manual: sort, merge, stack

Class: System skill — turn the hooks and formats sitting in your saved reels into skills Claude uses every time it writes.
Source: Skool Applied AI, Free Resources, guide 19 — "Saved Reels to Claude Skills" (Max Johnson, 11 pp.). Read as PDF 8 Dec 2026. No videos watched.
Owner agents: Wren (Writer — builds the Master Playbook and the 5 skills) → Vera (checks the cut list, keeps the playbook current monthly).

## The idea, in my own words

"Stop saving and never going back, and start stacking what's already working." Built for creators: hooks, scripts, trial reels, pitches. Three moves: sort, merge, stack.

"Every hook, format and template you've saved is just sat there. You saved it because it looked useful, then it went into a pile you never open again, and the next time you write a script, Claude starts from zero."

What you end up with: a Claude that writes your hooks, scripts and brand pitches from what's already working, instead of from generic advice.

Before you start: 01 your saved reels (the Saved tab on your Instagram profile); 02 the Viral Format Vault (plus any guides creators have DM'd you); 03 a Claude account (skills work on Free, Pro, Max, Team and Enterprise).

## Step 01 — Sort into 5 folders

- **Hooks** — openers that stopped you scrolling.
- **Scripts** — full videos worth copying.
- **Trial Reel Formats** — formats to test with trial reels.
- **CTAs & Guides** — endings and comment-to-get guides.
- **Brand Pitches** — sponsored posts and pitch emails.

Steps: 1) Open your saved tab — profile, then the menu (three lines, top right), then Saved; 2) Make the 5 collections — tap + and create each one using the names above; 3) Move only the best in — tap the bookmark on a reel and choose the collection; 4) Stop when it feels complete — you're picking what you want Claude to learn from, not archiving.

Leave it out if: it's opinion or news with nothing to copy, or you saved it and can't remember why. Keep it if: it shows a real hook, script, format or prompt, or you'd actually use it in your own content.

"Add the Viral Format Vault too: Every format in the Vault has already been tested. Add them to your Trial Reel Formats folder so Claude learns from proven formats as well as your saves. Ten great reels in a folder beat sixty you half remember."

## Step 02 — Make it readable for Claude

Each reel and guide needs to become a file first. Honest limit: "Claude can't open Instagram links or watch a reel from your Saved tab. To get a reel in, you need its words on..." — paste the spoken words (use any transcription tool, or type the key lines for short reels); copy the caption (creators often put the full steps here); if text is shown on screen, screenshot that frame (Claude reads images).

For each guide or vault format: PDF — download it, it's ready to upload as it is; Notion page — export as a PDF or Markdown file; Google Doc — File, then Download, as a PDF, or connect Google Drive to Claude.

**Reel Note Template** (one per reel): FOLDER: Hooks; CREATOR: @handle; WHAT IT TEACHES: [one line]; HOOK, FORMAT OR PROMPT SHOWN: [paste exactly as shown]; CAPTION: [paste]; TRANSCRIPT: [paste].

Tip: "Start every file name with its folder, like hooks - @creator - curiosity opener. Claude uses the folder name to group everything in the next step."

## Step 02 — Build one knowledge base

1. Create a Claude Project — open Projects and make a new one, call it something like My Creator Playbook; this is the one place everything lives.
2. Upload every file — add all your reel notes, screenshots, guides and Vault formats to the project's files.
3. Run the knowledge base prompt: "Everything in this project's files is content I've saved: reel transcripts, captions, screenshots and guides from different creators. Go through all of it and build one knowledge base. Group everything by the folder name at the start of each file name. Under each folder, list every distinct hook, script structure, format, CTA and pitch, with the creator it came from. Keep any prompts and scripts word for word. Don't summarise them. Flag anything that looks out of date or depends on a tool or feature you can't confirm still works."

Note: each file can be up to 30MB; when a project gets close to Claude's limit, it searches the files instead of reading everything at once — if you've saved a lot, run this one folder at a time.

## Step 02 — Compare and cut

"This is the part that makes it work. Where five creators cover the same thing, Claude keeps the one that works and bins the rest."

Compare prompt (same chat, straight after): "Now compare everything inside each folder. Where two or more sources cover the same topic, put them side by side and decide which one actually works best. Judge them on: how specific and complete the steps are; whether I could use it today without filling gaps; whether it's still current. Keep the winner and bin the rest, with one line on why each one was cut. If two sources each have a part worth keeping, merge them into one version and say so. Give me the result as one document called Master Playbook, organised by folder."

Read the cut list before moving on: if Claude bins a format that worked for you, tell it and it'll swap it back in; then save the Master Playbook into the project's files.

## Step 03 — Turn it into skills

"A skill is a set of instructions Claude loads by itself whenever a task matches it. You'll end up with one per folder."

Before you start: "Skills need code execution switched on. Go to Settings, then Capabilities, and turn on Code execution and file creation."

Skills prompt (inside your project): "Use the Master Playbook to build my skills. Make one skill per folder. Each skill should hold the winning hooks, scripts, formats and templates for that area, written as instructions to follow whenever I ask for work in that area. Keep every prompt and script word for word. Give each skill a specific description that says exactly when it should be used. Package each one as a skill file I can save."

Saving the skills to your account: check it's switched on — it shows in your skills list with a toggle; repeat for all 5 folders. Note: "Uploaded skills are private to your account and work in every chat, not just this project. That's what lets the setup follow you into every script you write."

## Step 03 — Stack it into one setup

"Next time you hand Claude a script, it knows the whole playbook before you've typed a single prompt." The how — your 5 skills (account-wide, load by themselves); the what — Master Playbook (saved in your project's files); the result — one setup (every script starts informed).

Project instructions (paste into the project's instructions): "Before starting any task, check which of my skills apply and use all of them. Treat the Master Playbook in this projects files as my standard way of working. If something in the playbook conflicts with my request, tell me before going ahead."

If something doesn't work: 01 a skill isn't being used — its description is too vague; ask Claude to rewrite it to name the exact tasks, then re-upload. 02 the knowledge base misses things — too much at once; run the prompts one folder at a time. 03 you can't see Skills — code execution is off; turn it on in Settings, then Capabilities.

## Your first test

"Write me 3 trial reel scripts for this week about [your topic], using everything you know about how I work. Give each one a different hook from my Hooks skill." — watch for "using skill".

Keep it growing: "New saves go straight into a folder. Once a month, drop them into the project and run the compare prompt again. The playbook keeps getting sharper without you starting over."

The guide, in one line: "STOP SAVING. START STACKING." Do this today: "Make the 5 collections in your Instagram Saved tab and move your 10 best reels in. That's step one done in ten minutes."

## Checks before using

- Claude can't open Instagram links or watch a reel from the Saved tab — every reel has to become a note file first (transcript + caption + screenshot). That's the honest bottleneck; skill 51 automates it.
- Keep prompts and scripts word for word in the knowledge base; don't summarise them.
- Read the cut list before accepting it — Claude can bin a format that worked for you.
- This is the manual version of skill 51 (automatic). Do this one first to learn the system; automate only after it works by hand.
