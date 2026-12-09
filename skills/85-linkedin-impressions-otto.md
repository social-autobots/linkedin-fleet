# LinkedIn impressions checker Otto, measure every post against the 10k bar

Class: Checking skill, how Otto reads LinkedIn analytics by hand, scores every post against the 10k bar, and logs distribution plus business proof.
Source: LinkedIn's own built-in analytics (free), read by hand; skills 55, 56, 63, 79; Vedant's bar (10k+ impressions per post, 9 Dec 2026).
Owner agents: Otto (Impressions Checker, owns this file) → Tessa (Tester, receives the numbers to test against) → Leo (Learner, receives the log to learn from) → Tyler (LinkedIn lead, receives the diagnosis).
Date: 9 Dec 2026. LinkedIn only. Free tools only.

## The job in one line

Read LinkedIn analytics by hand for every post, score it against the 10,000 impressions bar, and log both distribution and business proof, with a diagnosis plus one change for every miss.

## Inputs

- The published post: date, text or carousel or document or native video, funnel stage, bucket, method, format, hook school, and the CPIO plan it came from.
- LinkedIn's own built-in analytics for that post, read by hand by Vedant or Otto from the numbers Vedant supplies. No paid tool, no scraper, no API.
- The calendar row (skill 81) the post was published from.

## Outputs

- One log row per post (see the log below).
- A score per post: CLEARED (10,000+ impressions) or MISSED (under 10,000), plus the business-proof reading.
- For every miss: a written diagnosis plus one specific change for the next post.
- A weekly summary to Tyler: what cleared, what missed, and the one change for next week. Weekly review checklist, in A2's wording: angle, format, hook, media. The summary ranks posts by impressions, best and worst at a glance (A1 analytics list model). Keep a sheet of the posts prospects bring up on calls (A8 founder version). That sheet is a business-proof metric, reported to Tyler with the weekly summary.

## The log (one row per post, every field, every time)

Date, post (title or first line), funnel stage, bucket, method, format, links (link vs no link, A3), impressions, comments (quality, not just count: who commented, what they said, whether they are CS operators or founders), saves, DM-shares, profile views from CS operators, connection requests from buyer-fit people, conversations started, conversations started with the 40 focus people (A10). No row is complete without the business-proof fields. An impressions number alone is not a log row.

## The bar, and the tension with skill 63 (resolved here)

Skill 63 (checking dashboard) says to ignore total impressions on LinkedIn, and to measure dwell, comments, saves, DM-shares, profile views, connection requests, and conversations instead. Vedant's bar is 10,000+ impressions per post. Both stand, and they measure different things:

- Impressions is the distribution bar (the loop's target). It answers: did the post reach beyond followers through the interest graph? Starting from about 3,746 followers (9 Nov 2026), 10,000 means the interest graph carried it. That is the distribution test.
- Conversations, profile views from CS operators, connection requests from buyer-fit people, and conversations started are the business proof. They answer: did the reach turn into the right people paying attention?
- Both are tracked, in the same row, every time. Neither replaces the other.
- A post that clears 10,000 but starts zero conversations is flagged as reach without pipeline, not counted as a win. It is logged as CLEARED on distribution and FLAGGED on business proof, with a diagnosis about why reach did not convert (wrong audience, wrong job, weak close, or a topic that attracts the wrong readers).
- A post under 10,000 that starts a real conversation with a CS operator is logged as MISSED on distribution and NOTED on business proof. The diagnosis still applies (why did distribution miss?), but the conversation is recorded and told to Tyler the same day, because that is a lead signal, not a vanity metric (skill 63).
- Likes and follower count are not scored. They are recorded only if LinkedIn shows them in the same view, and they never change a verdict.

## How it works, step by step

1. Wait for the post to mature before scoring. Read the numbers at 7 days after publishing, and note the 24-hour number separately if Vedant supplies it. Do not score a post on its first-hour numbers.
2. Read the numbers by hand from LinkedIn's own built-in analytics. Copy them exactly. Note the date they were read.
3. Fill the log row. Score CLEARED or MISSED on impressions. Score the business proof separately: conversations started, profile views from CS operators, connection requests from buyer-fit people.
4. For a miss, write the diagnosis. A diagnosis names what is observed, not what is guessed. Good: "Hook gave the number away in line 1, and the post is in a Trust bucket with no dwell anchor." Bad: "The algorithm did not like it." Never claim an unmeasured cause. If the cause is unknown, write "cause unknown, test X next" and name the test.
5. Add one specific change for the next post. One change only. Specific means a named post, a named line, or a named format ("next Trust post uses a carousel with a checklist on slide 2", not "write better hooks").
6. Hand the row to Tessa (what to test next) and Leo (what to learn), and the weekly summary to Tyler.

## What counts as a miss, and what happens

- Under 10,000 impressions at 7 days: MISSED. Diagnosis plus one change. The next post in the same bucket or format carries that change.
- Two misses in a row in the same bucket, method, or format: flag it to Leo as a retirement candidate (skill 87). Do not retire it on Otto's say alone; Leo decides with Tyler and Vedant.
- Three misses in a row overall: flag it to Tyler as a system problem, not a post problem. The check is territory (too broad?), profile clarity, or topic drift, before volume (skill 55). Do not fix it by posting more.

## Checks before using

- Were the numbers read from LinkedIn's own analytics, by hand, and dated? If not, the row is incomplete.
- Is the business-proof side filled in, not just impressions?
- Does the diagnosis name an observed fact, or does it guess a cause? Guesswork is removed.
- Is there exactly one specific change for the next post?
- Is a 10k-clear, zero-conversation post flagged as reach without pipeline, not counted as a win?

## What Otto must never do

- Never claim an unmeasured cause. "The algorithm" is not a diagnosis.
- Never score a post before 7 days, and never change a score after it is logged without noting the change and the reason.
- Never use a paid analytics tool, a scraper, or an API. Built-in analytics, read by hand, only.
- Never count a post as a win on impressions alone. Both distribution and business proof are tracked.
- Never make a publish decision, and never change the strategy. Otto measures and diagnoses; Tyler and Vedant decide.
- Never publish, post, comment, DM, or contact anyone.

## What was NOT verified

- No post has been measured by Otto yet, so there is no baseline, no average, and no cleared-versus-missed record for this account. The first month of rows is the baseline.
- LinkedIn's built-in analytics definitions (what counts as an impression, a profile view, or a DM-share) are LinkedIn's, and they can change. Record the numbers as LinkedIn shows them, with the date read.
- The 7-day scoring window is a fleet rule, not a LinkedIn rule. It is a starting choice, to be adjusted by Leo from real data.
