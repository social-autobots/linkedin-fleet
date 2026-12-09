# Instagram team skills — 13 free skills, one agent team

Class: Posting (with Hook, Writing, Checking, and Reverse-engineering inside) — a full Instagram operating system: write reels, find what works, plan the week, answer comments and DMs, audit what happened, and strip AI-sounding text before anything goes live.
Source: https://flashy-buffalo-465.notion.site/SKILL-Turn-Claude-into-your-Instagram-team-13-free-skills-4297751159d48135833ee603cc906ed0
Original repo (the real source, MIT, free): https://github.com/Jakeschincariol/instagram-agent-skill
Creator: Jake Schincariol (@opusjake, opusjake.ai). The Notion page is a setup guide by someone else sharing his work; all credit to Jake.
Owner agents: Alex (short-form, owns it) → Wren (Writer, writes to it) → Vera (Checker, audits and human-checks) → Carol (clips/repurpose). Tyler and Steve borrow the hook and humanizer parts for LinkedIn and X.

## The idea in one line

Thirteen small skills that run an Instagram account as a team. Each one does one job, each ends in a draft, and nothing posts itself — a human reads, edits, and posts.

## The 13 skills, in my own words

### 1. /ig-reel — write the reel (Hook + Structure)
One idea in, a full reel out: three hooks picked from 26 formulas, scored, then the script, the on-screen text, and a timed beat sheet.
- Write 3 hooks, never 1. Score each on five things: is it specific (names, numbers, exact details), does it speak to the viewer directly, are the stakes clear, does the payoff come first, is it short enough to say in under 3 seconds.
- Kill hooks that open with a greeting, a preamble ("in this video I'm going to..."), or asking for attention ("stop scrolling"). A greeting scores near zero; asking for attention proves you have not earned it.
- Time the script before shooting: estimate seconds per line, stack into timecodes. Flag four edit-killers: hook past 3 seconds, one beat running long enough for the viewer to leave, a run of lines with nothing concrete in them, no loop back to the first line at the end (the loop earns the rewatch).
- Voice file first: fill in a voice profile (how you actually talk) before writing anything, or send three of your own reels and have the writer build it from those. It matters more here than on other platforms because you have to say the words out loud.

### 2. /ig-viral — find what is working (Reverse-engineering)
Go find reels in your niche that beat their own account's normal views, and rewrite the idea for you.
- Raw views are not evidence. A 2M-follower account doing 400K views had a quiet Tuesday; a 4K-follower account doing 400K found something.
- Rank by the multiple over each account's own median views, not by raw views. Name the hook formula each winner uses, and keep a swipe file of the top ones.
- Read, do not scrape: look at about ten accounts, a dozen reels each, at human speed, in your own browser. Never log in as the user, never ask for a password. Automated collection at volume is what gets accounts restricted.

### 3. /ig-caption — write the caption (Writing)
Write the caption and show exactly what the feed shows before "... more".
- Instagram shows about 125 characters in the feed and hides the rest behind a tap. Almost every caption that fails, fails there. Always preview that window as a box, the way a scrolling stranger reads it.
- Checklist per caption: length under the limit, first line under 125 characters and cut mid-thought nowhere, hook is concrete (numbers or names in the visible window), max 5 hashtags (Instagram cut the cap from 30 to 5 in Dec 2025), one call to action only, search terms present.
- If a draft needs a number you have not given, leave a placeholder and flag it. Never invent a metric, client, or outcome under your name.

### 4. /ig-carousel — plan the swipe post (Structure)
The cover that earns the swipe, slide copy, and the 1080x1350 files. Cover first: if the cover does not earn the swipe, the slides do not exist.

### 5. /ig-story — plan the story sequence (Posting)
The daily story sequence, which sticker does which job, and the DM funnel that starts with the viewer moving first — never pitch cold in a story.

### 6. /ig-profile — score the profile (Checking)
Score the profile against a 12-part rubric out of 100, then rewrite in fix-first order — biggest point loss first. Re-score after the rewrite.

### 7. /ig-plan — plan the week (Posting)
What to post, which format, when, and the 10 accounts to engage with. One plan, one week, no guessing day by day.

### 8. /ig-comment — comment on other people's posts (Writing)
Nine comment types, picked by what the post actually is. Never a bare fire emoji. Add something real or do not comment.

### 9. /ig-reply — answer your own comments (Writing)
Sort the thread first: keyword, lead, substance, question, support, noise — then reply in that order. Leads and real questions first, noise last or never.

### 10. /ig-dm — DM replies and follow-ups (Posting)
The keyword delivery, the first message, the collab pitch, and two follow-ups. Two. Not five. The one exception to "never automate": keyword auto-replies that only fire after somebody comments first, which Instagram supports through its own tools and approved partners.

### 11. /ig-repurpose — one long piece, a week of posts (Structure)
One video, podcast, or newsletter into a week of reels and carousels that each stand alone. This is Carol's core job — each clip must work without the original.

### 12. /ig-audit — post-mortem (Checking)
Look back at what you posted and tell the truth about what worked. Rank by outlier multiple (views vs that account's median) and by saves per reach, not by raw views.

### 13. /ig-human — the humanizer (Checking)
The reason the rest are usable. Strip the AI tells out of a draft, then score what is left against a five-check panel before anyone sees it.
- Auto-clean: invisible characters (zero-width spaces, joiners, soft hyphens, byte-order marks — they survive copy-paste and are invisible in every editor), em dash to comma, curly quotes to straight, ellipsis to three dots, and a lexicon of 154 stock AI words and phrases replaced with plain English. The Instagram-specific block: "stop scrolling", "in today's video", "follow for more", "tag someone who needs this", "the algorithm loves", "run don't walk".
- Flag, do not auto-fix: "it's not just X, it's Y", rule-of-three triads, the video preamble, emoji bullet lists, three shouted words in a row, hashtag walls, reflex follow bait, uniform sentence length. Changing sentence shape needs judgement, so these come back for a rewrite.
- Five-check score: burstiness (sentence-length variety), specificity (concrete markers per 100 words), slop density (stock terms per 100 words), fingerprint (invisible characters and tells), voice (structural tells). A draft written to be as bad as possible scored 32.5 (flagged); after cleaning, 79.7 (pass) — with the flagged structures still needing a human rewrite.

## The honest measurement (from the creator's own test)

He tested the hook scorer on 74 real short-form hooks (top 8 and bottom 8 shorts from 5 channels, 931 to 550K views). Three results, two uncomfortable:
1. It catches bad hooks well: against 10 deliberately bad hooks, 9 of 10 scored below the median of the real corpus.
2. It does NOT pick winners: separating one creator's hits from the same creator's misses was barely better than a coin flip. Only specificity separated the bands meaningfully. Stakes and direct-address measured nothing on that corpus.
3. The formula classifier was broken at first and the test caught it — it only matched 8% of real hooks until rewritten against real transcribed speech (49% after; the rest abstain, which is correct — many clips have no hook formula at all).
- Honest use: kill the obviously weak hooks before you shoot, then trust your own retention graph. No text tool can tell you which of two decent hooks will travel — that is decided by your face, your edit, your audio, and who Instagram shows it to.
- The corpus was YouTube Shorts, not Reels, because Instagram does not hand out view counts without logging into an account, and scraping it would violate the terms. Same hook grammar, stated limitation.

## How it works per platform

- Instagram (Alex, main use): all 13, in this order per week — /ig-viral finds, /ig-plan plans, /ig-reel writes, /ig-caption lints, /ig-human cleans, /ig-story + /ig-comment + /ig-reply + /ig-dm run the conversation, /ig-audit closes the loop. /ig-profile monthly.
- TikTok (Alex): /ig-reel, /ig-viral, /ig-human, /ig-repurpose. Same hook scoring, same beat sheet. Caption linter does not transfer — TikTok's preview rules differ, so re-check the visible window there.
- YouTube Shorts (Bella / Carol): /ig-reel and /ig-viral transfer directly — the creator's own test corpus was Shorts. /ig-repurpose turns long videos into the week's shorts.
- X (Steve): /ig-human and the hook scorer only. Shorter hooks, no beat sheet, no caption linter.
- LinkedIn (Tyler): /ig-human (the lexicon + five checks) and /ig-repurpose. The hook formulas are built for spoken video, not text posts — use skill 05 for LinkedIn writing, not these.
- Clips (Carol): /ig-repurpose is the job; /ig-reel scores each clip's hook; /ig-human cleans each clip caption.

## Checks before using

- Did every hook get scored, and did the weakest one get killed before shooting?
- Does the caption preview show a complete thought inside 125 characters?
- Did /ig-human run last, after all other edits? (Any edit after it can reintroduce tells.)
- Is any number in the draft a real number Vedant gave, or a placeholder flagged for him?
- Is anything in this batch set to post itself? If yes, stop — drafts only, human posts.
- Did /ig-audit rank by outlier multiple and saves per reach, not raw views?

## What to ignore

- The Notion page's webinar pitch (free live webinar, Wed 9 Dec, WhatsApp community signup) — marketing for the sharer's own offer, not part of the skills.
- The install shortcut ("paste this into Claude Code and it installs all 13") — we are not installing anything; we are learning the system and rebuilding the checklists in our own agent. Do not copy their code or prompts verbatim; the checklists above are the usable part.
- Any growth or revenue claims attached to the skills — the creator's honest measurement is quoted above; nothing else was verified.
- The "undetectable AI text" idea — the creator himself says nobody can honestly sell that. The humanizer makes text sound human; it does not defeat detectors.
- Platform numbers go stale: the hashtag cap already moved once (30 to 5, Dec 2025). If a number here contradicts what Instagram is doing when you read it, Instagram is right.
