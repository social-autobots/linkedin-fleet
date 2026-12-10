# 155. Hook Stack: one body, many hooks, edit and launch on Meta

Class: Method, organic and paid. What it is: record one body once, record many hooks against it, let Claude cut each hook plus the body into its own ad, then launch the whole stack on Meta in one go and rank the hooks by hook rate and cost per result.

Source: Marc Cleroux (@tenfoldmarc), Hook Stack skill repo, https://github.com/tenfoldmarc/hook-stack-skill. Reference copy in ~/workspace/video-editing-learn/tabs/hook-stack-skill/repo/. Built by @tenfoldmarc. This file is written in our own words from that repo. It does not copy the repo's scripts or files. The repo is the reference; this skill is the method.
Owner: Wren (writer, hooks and body) + Alex (editing) + Tessa (tester, ranks the hooks).
Date: 10 Dec 2026. Repo is free and open. Launching ads costs real money and needs a yes every time. No em dashes ever.

## The rule

The body is the idea. The hook is the test. Record the body once, record many hooks against it, cut one ad per hook, launch them all, and let the numbers pick the winner. 12 hooks means 12 new video ads, all testing one thing: the hook. Same copy on every ad, so the hook is the only variable.

## The workflow, in our words

### 0. First-time setup, once

The repo has a setup script that checks ffmpeg and Python, installs its own Python environment, and asks for the ad basics: brand name, landing page link, goal (sales, leads, or traffic, and the price of the offer if sales), daily budget for a hook test (about 10 to 20 per hook per day in your currency is the suggestion), countries, and words the captions must spell right (brand, product, your name). Save those in config. The Meta part (ad account, Page, Instagram, pixel) is filled in at the first launch, so editing works before Meta is connected.

### 1. Find the clips

Name the files or a folder. Otherwise take the newest batch of videos, for example an AirDropped batch that lands within a few minutes of each other. Say in one line which files you took, then keep going.

### 2. Transcribe

Transcribe every clip with word times. Read all of it. The transcript is what decides body versus hook, not the file order.

### 3. Sort the clips and write the plan

- Body: the clip or clips that explain the offer and end with the call to action, usually the longest. A body recorded in several clips becomes a list of segments in order.
- Hooks: short openers that each grab attention a different way. One clip can hold several hooks (split it by the pauses). One hook can have several takes (use the last complete clean take: people repeat a line until it lands). Drop false starts, "wait, let me redo that", and anything that is not a hook.
- In and out points: start about 0.1 seconds before the first word of the take, end about 0.15 seconds after its last word. Pauses inside get cut automatically, so do not chop by hand unless a restart sits mid-take.
- Hook text per ad: the on-screen line for the first seconds, Instagram-native style. 3 to 8 words that carry the hook's promise in plain words, complementing (not repeating word for word) what is said.
- Fixes for words the transcript gets wrong (for example, "cloud" should be "Claude").
- Write the plan down, then show the user a short table: ad id, hook (what is said), hook text. Keep going without waiting.

### 4. Edit and check

Cut each hook and the body once, render every ad to 9:16 with burned-in captions and on-screen hook text, then re-transcribe every cut and run a word check. Ok means the cut says what the plan expects. A CHECK line shows what was heard, with times in the original clip. An extra word at the start (a restart) means move the start to just before the clean take. A planned word not heard means a clipped word: start earlier or end later. Same meaning, different spelling ("got to" for "gotta") is fine. Fix the plan, rebuild only those ads, check again until every line is ok.

Look at the QA sheet: hook text readable and not over the face, captions inside the frame and over the chest, not the face. If the face sits high or low, move the hook text and caption positions.

Edit-only mode ends here: send the user the ads and a one-line summary per ad.

### 5. Launch plan, wait for approval

Money moves only on a yes. Nothing is uploaded to Meta or switched on until the user approves the launch plan in chat. The plan states:

- How many video ads, one hook each, same body. A table: ad, hook said, hook text, length.
- Campaign, goal, what it optimises for. Budget per day at the campaign level, in plain numbers.
- Audience: countries, ages, broad (Meta finds the buyers). Placements: Facebook plus Instagram, automatic.
- Copy, the same on every ad: one primary text (hook-free, the body's promise in 1 to 3 short sentences, first 125 characters carry it), one headline (under 40 characters), CTA button, link with UTM tags. Use the user's own words from the body transcript. No invented numbers or claims.
- Ads go live as soon as you approve, or stay paused if you say so.

Meta only through Meta's official connector. No tokens, no other upload routes. Default is a new hook-test campaign (one campaign with the daily budget, one broad ad set, all the ads in it). If the user already runs a campaign they like, offer to add the ads to one of its ad sets instead.

### 6. Launch

On approve: get the videos and thumbnails into the ad account, create the campaign and ad set (or use the existing ad set), then a creative and an ad for every hook, all paused, saving every ID as it comes back. Only once every ad exists, switch on the ads, then the ad set, then the campaign. A failure stops with everything still paused: say what failed in plain words, fix it, continue from the saved state, never recreate what already exists. Then read the ads back and report how many are live or in review (new ads sit in review for minutes to hours, which is normal), the Ads Manager link, and when to check results (after about 3 days or 1,000+ impressions per ad).

### 7. Results

Pull ad-level numbers for the project's ads, complete days only, and rank every hook. Hook rate (3-second views divided by impressions) is the hook's own score. Above about 30 percent is strong, under 20 percent weak. Cost per result decides the winner once there are a few results; before that, lean on hook rate and CTR. Recommend: keep the top 2 or 3, pause the clear losers (only after the user says so, pausing is their call), and record new hooks in the style of the winner. Never change budgets without a yes.

## Hard rules, from the source

1. Money moves only on a yes.
2. Meta only through Meta's official connector.
3. Pause, never delete. The skill never deletes a campaign, ad set, ad, video, or file.
4. Same copy on every ad. Different bodies or offers means a separate stack.
5. Captions and hook text say what was said. Fix misheard brand words, never invent claims. Every number in the ad copy comes from the user.
6. No em dashes in any on-screen text or ad copy.
7. Original clips are never changed. Everything is written to the project folder.

## How it fits the system

- This is the paid version of skill 95 (one body plus many hooks). Skill 95 is the method for organic trial reels. This skill is the same method with the full launch and ranking system for paid ads. Same body, same hooks, different distribution.
- Trial reels (skill 95) find the winner for free. Hook Stack launches the winner's siblings as paid ads. Run trial reels first, then launch the stack.
- The approval gate is the same trust device as skill 151's storyboard approval and skill 95's launch plan card: the human approves before anything goes live.

## Checks before using

- Is the copy identical on every ad?
- Is the hook the only thing changing between ads?
- Did the word check pass on every ad?
- Is the launch plan approved in chat, with the budget in plain numbers?
- Are all ads created paused before anything is switched on?

## What to avoid

- Testing three different bodies and calling it a hook test.
- Launching without the plan approved.
- Deleting anything. Pause, never delete.
- Changing budgets without a yes.
- Inventing a number for the ad copy. Every number comes from the user.

## What was NOT verified

- The repo's scripts were not run. This skill is the method, not a tested install. The setup script, scan, build, and rank scripts are in the reference copy; run the setup check on first use before promising it works here.
- The repo's Meta connector reference was not tested against a live ad account. No ad account was connected.
- The 10 to 20 per hook per day budget suggestion is the source's, not the fleet's. The fleet has not spent it.
