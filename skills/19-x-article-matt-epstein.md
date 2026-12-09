# How to use X to Raise Money — launch first, raise second

Class: Launch skill — how a launch on X turns into a fundraise, by making investors come to you.
Source: X Article "How to use X to Raise Money" — https://x.com/mattepstein/status/2123475125106540557
Author: Matt Epstein (@mattepstein), 19 Nov 2026. Read in full 9 Dec 2026 via Vedant's logged-in X session.
Owner agents: Steve (X, owns it) → Wren (Writer, writes the launch post + hooks) → Vera (Checker, tracks investor inbound + replies).

## Core idea, in one line

Launch first, raise second: a public launch that gets real attention makes investors reach out — the raise follows the attention, not the other way round.

## Framework, in my own words

Epstein's claim, from companies he has worked with: one company raised $100M after its launch on X; others raised an $80M Series B and multiple eight-figure seed rounds. The mechanism is reach — the launch put the company in front of the people who write cheques. Those are the author's claims, not verified here.

### 1. The 3 hooks

A launch post needs a hook that makes someone stop and read. Epstein uses three kinds:

- **Number hook** — lead with a number so big it forces a second look (a raise size, a revenue figure, a growth number).
- **Fight hook** — lead with a conflict: us vs the old way, us vs an incumbent, a fight the reader wants to see play out.
- **Result-so-big-it-sounds-fake hook** — lead with an outcome that sounds impossible until the post proves it. The post then has to deliver the proof, or the hook backfires.

Pick one hook per launch post. Do not stack all three — one clear hook, then proof.

### 2. The Attention Check (Claude prompt)

Before posting, run the launch post through an Attention Check in Claude. The prompt below is Epstein's, reproduced verbatim as published in the article.

```
The attention check for any announcement. You're reviewing a launch post for X before it goes live. Be harsh. I'd rather hear it from you than find out from a post that does 30,000 views. MY DRAFT: [paste your launch post] ABOUT US: - What we do in one line: [ ] - What we've raised, if anything: [ ] - Our closest competitor: [ ] - The most extreme true thing our product has done: [ ] MY VIDEO (optional): [describe the first 15 seconds] Check the draft against these rules, one at a time. 1. The first line. Does it give a stranger a reason to care? Flag 'we're excited to announce', any opener that's about us and not the reader, and any niche category label. 2. The hook. The post has to lead with one of these: the size of the raise, a fight people already have an opinion on, or a result so big it sounds fake. Tell me which one my draft uses. If it uses none, tell me which ones I could truthfully claim from ABOUT US. 3. The swap test. Replace my company name with my competitor's. List every sentence that still works after the swap. Those are the ones to rewrite. 4. The reply test. Predict the 5 most likely replies. If none of them is 'congrats, that's huge' or an argument, the post gives people nothing to react to. 5. The video. Only if I filled in MY VIDEO: flag a logo animation at the start, or twelve seconds of a founder talking before anything happens. If I left it blank, skip this rule. Then give me: - A score out of 10 for each rule you checked, with the exact line that cost me points - 3 rewritten first lines, each using a different hook - The one question I need to answer before this is ready Only use facts from my draft and ABOUT US. Don't invent numbers.
```

Use it as a gate: if the post fails the Attention Check, rewrite the hook before posting. Do not post a launch that fails its own attention test.

### 3. The swap test

Swap the company name in the launch post for a competitor's name. If the post still reads true, the post says nothing specific — rewrite it until only your company could be the subject. The launch must be uncopyable, not generic.

### 4. The reply test

Read the launch post as if you were a stranger seeing it cold. Would you reply? If the honest answer is no, the post has no conversation in it — add the thing that makes someone want to respond (a claim to argue with, a question to answer, a result to congratulate). Replies are distribution on X; a launch nobody replies to dies in the first hour.

### 5. The uncopyable story

The launch needs a story only this company can tell. Epstein's example: Concurrence, and Ali Khokhar — a story rooted in a specific person, a specific history, a specific thing they did that nobody else did. Generic "we're building the future of X" is copyable by anyone. A real, specific, uncopyable story is not. Find the one detail, decision, or history that only this founder/company has, and build the launch around it.

### 6. Connections, not followers

For a fundraise, connections beat followers. What matters is who sees the launch and who reshares it — a quote-tweet from the right person is worth more than an intro email, and worth far more than raw follower count. Optimise the launch for being quote-tweeted by people investors listen to, not for follower growth. One quote-tweet from a respected founder or investor can do more than a thousand likes.

### 7. The top-25 launch support list (Claude prompt)

Before launch, build a list of the 25 people whose support matters most on launch day — the people whose comment, repost, or quote-tweet would move the launch. Epstein gives a Claude prompt for building that list, reproduced verbatim as published in the article.

```
Find your best connections. You're helping me build a launch support list. I'm announcing on X on [date]. WHAT I'M GIVING YOU: - LinkedIn connection exports (CSV) from: [everyone on the team who exported theirs] - A list of our X followers, if we have one: [paste or attach] - People no export shows (investors, advisors, customers, beta testers, portfolio founders, founder friends): [paste names] WHO I WANT TO SEE THIS LAUNCH: [for example: seed and Series A investors in AI, plus the buyers of my product] Do this in order. 1. Merge everything into one list and remove duplicates. Keep name, company, title, and which teammate knows them. 2. For each person, judge their reach into the audience above. Reach means two things: how many people follow them, and whether those followers are the people I described. Someone with a small following of exactly the right people beats a big account followed by the wrong ones. Don't guess follower counts. If you don't know, ask me or mark it unknown. 3. Show me the top 30 and ask me to mark each one: know them well, know them somewhat, don't know them. 4. Put them in tiers. Tier 1 (top 25 or so): strong relationship and real reach. These get a personal message from the founder. Tier 2: good reach, weaker relationship. These get a message from whichever teammate knows them best. Tier 3: everyone else worth a heads-up. 5. Give me the final list as a table: name, tier, who on my team sends the message, and one line on why their audience matters. Don't guess at relationships. If you can't tell how well I know someone, ask me.
```

Work the list personally, one by one, before launch day — ask each person, individually, for the specific support you want from them. Do not mass-DM the list.

### 8. Timing

- **4 days out:** start the countdown — tease the launch, warm the top-25 list, line up the support.
- **First hour:** the launch lives or dies in the first hour. The top-25 list, the replies, the quote-tweets all have to land in that window. If the first hour is quiet, the algorithm buries it.

### 9. Launch multiplies what you have

A launch does not create something from nothing — it multiplies what is already there. A company with a real product, a real story, and real connections gets multiplied. A company with none of those gets multiplied by zero. Do not launch to fix a missing product or a missing story; fix those first, then launch.

## How to use it

- Before a launch: write the post, pick ONE of the three hooks, run the Attention Check, run the swap test, run the reply test. If it fails any of them, rewrite.
- Build the top-25 list with the prompt, and contact each person individually before launch day.
- Launch day: post, then work the first hour — reply to every comment, thank every quote-tweet, keep the conversation alive.
- After: Vera tracks investor inbound (DMs, follows, replies from investors) and whether it came from the launch post or from a quote-tweet. If inbound came from a quote-tweet, note whose — that is the connection that matters.

## How it works per platform

- X (Steve, main use): full framework, as above.
- LinkedIn (Tyler): same structure, slower, and with real relationships only — the top-25 list works there too, but no coordinated comment pods.
- Instagram / TikTok (Alex): the hook types and the first-hour rule transfer; the investor audience mostly does not live there, so use it for attention, not for the raise itself.

## Checks / risks before using

- The $100M raise, $80M Series B, and eight-figure seeds are Epstein's claims about companies he worked with, not verified here. Do not quote them as facts about what a launch guarantees.
- A launch that sounds fake without proof damages credibility — the "result so big it sounds fake" hook only works if the post proves it immediately.
- Do not use fake accounts, paid engagement pods, or automated reposts to manufacture the first hour. Use real people from the top-25 list, with their consent.
- This file overlaps with the other X launch frameworks (skill 21 tr1ckastley, skill 24 reallochentos). They agree on creators + network + first-hour orchestration, but Epstein's angle is different: the launch is aimed at investors, and the metric is inbound, not views. Do not mix the playbooks as if they were one.
