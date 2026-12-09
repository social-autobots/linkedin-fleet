# GTM + marketing agents — what they do, inside Vedant's rules

Class: System skill — how go-to-market agents work (research, list building, drafting, repurposing, diagnosis), and where the human gate sits.
Source: research 8 Dec 2026 — open-source GTM systems read (not installed or run): The First 1000 Customers Kit (Matt Berman, https://github.com/TheMattBerman/first-1000-kit), The GTM Co-Founder (https://github.com/AIDevGTM/gtm-cofounder, 349 stars, 32 forks, MIT, created Jul 2026), Founder's GTM "AI Pipeline for B2B Founders" (free edition, https://www.foundersgtm.com/p/ai-pipeline-system-for-founders). Builds on skills 18 (competitor customer list), 22 (Gojiberry frameworks), 52 (X system), 55 (LinkedIn system).
Owner agents: Vera (Checker — owns the review gate and the metrics) → Wren (Writer — drafts) → Steve (X) / Tyler (LinkedIn) (distribution, human-approved only).
Date: 8 Dec 2026. Free to read; nothing installed, cloned, or run.

## What a GTM agent does — six jobs

1. **Research the market** — finds named communities, newsletters, GitHub threads, subreddits where the ICP already talks about the problem; records the problem in strangers' own words; finds how comparable products launched and what got them first users. Every finding link-sourced. (gtm-cofounder: `research-the-market`)
2. **List building, public sources only** — from your own list (CRM export, event attendees, signups) or agent web search for ICP-fit companies, each with a source URL. Enrich with company details + work emails via licensed providers (Hunter/Apollo — optional, paid). Score against your ICP (A/B/C/D tiers). Prioritise with sourced buying signals: funding, hiring, launches, job changes. (first-1000-kit; foundersgtm layers 1–2)
3. **Outreach drafting** — short, personal drafts from your offer + approved claims only; linted for opt-out line, postal address, approved numbers, length/subject rules. (first-1000-kit: draft → lint → load)
4. **Content repurposing** — one idea, four surfaces (Substack/LinkedIn/Medium/X); long-form → thread → clips; founder-led content skill for when "marketing feels gross" — the fix is documenting real work, not performing marketing. (gtm-cofounder: `founder-led-content`)
5. **Diagnosis + roadmap** — founder brief (5 questions: who it's for, problem, proof, offer, constraints) → honest diagnosis → one Now move, Next, park Later. Separates what you've validated with real users from what you're still assuming; routes assumptions to user interviews. (gtm-cofounder: `00-start-here`, `01-strategy-and-roadmap`)
6. **Review gate** — a skeptic skill stress-tests every piece before shipping so weak/unprovable claims never reach the user. (gtm-cofounder: `review-the-work`)

## The pipeline (first-1000-kit shape)

Your list / ICP web search → enrich → verify → score (ICP A/B/C/D) → signals → draft → lint → load to sending tool. Human control built in: every paid lookup shows an estimate and waits for OK; nothing uploaded or sent until drafts are reviewed and confirmed.

## The five layers (foundersgtm shape)

1. Targeting — AI builds a list from public data on exact buyer criteria.
2. Research/enrichment — finds the right contact + documents why they're a fit before writing.
3. Messaging — AI drafts personalised outreach in your voice; you review/approve.
4. Sending infra — warmed domains, deliverability.
5. Signal-based follow-up — AI tracks engagement, hot leads surface automatically.
- Stack cost claim (their numbers, not verified): Claude Code ($20–100/mo) + Apollo/Prospeo or Sales Navigator ($99–200/mo) + Smartlead/Instantly ($50–150/mo) = $170–450/mo total. First-1000-kit claims ~$120–250/mo in tools. **Free-only rule (Vedant, 8 Dec 2026): these paid stacks are noted, not adopted.** The free version is: your own lists + public web search + drafts + human sends. Nothing in this file needs a paid tool to work.

## Agent roles — mapped to Vedant's fleet

- Wren = writer (drafts, threads, founder-led content).
- Steve = X (distribution, replies, launch).
- Tyler = LinkedIn (ABM-adjacent content, operator audience).
- Vera = checker (review-the-work gate, tracks which format drives signups, outlier scan).
- One shared engine, different configs — same as the 8 Dec fleet decision. No new agents needed; GTM is a job the existing fleet does, not a new build.

## Founder-led GTM content (how it works for mimesis)

- The founder is the face; trust sits with the person, not the logo. Sequence: value (frameworks you actually use — e.g. how you map a departure) → stories (why you started, the real reason) → building in public (wins, failures, ugly first versions, public goals) → selling (soft CTA at the end of value posts, testimonials with permission, free blueprint).
- **ABM-adjacent content** = content for named accounts/operators, not cold spam: write about the operator's problem in their words (departure → lost context → handover pain), name the job not the person, let operators recognise themselves and come to you. Inbound DMs from ICP are the conversion event; cold-DM only after a real public exchange.
- This fits the ABM wedge: the Departure Protection buyer is a CS operator at a B2B SaaS/martech/fintech vendor. Content that names their exact pain, in their exact words, is the top of the funnel. The tracker and the content system feed each other — Vera watches which posts operators reply to, Wren writes more of that.

## Inputs → outputs

- Inputs: founder brief (5 questions); ICP definition; your own lists (CRM/events/signups); public web (company sites, job posts, funding news, public posts); approved claims + numbers only.
- Outputs: scored prospect list with source URL per row; buying-signal notes; human-approved draft emails/DMs/posts; repurposed content per platform; GTM roadmap with one next move; weekly metrics (signups, DMs, replies → conversations).

## What it must NEVER do — Vedant's rules, confirmed by the sources' own compliance notes

- Never send or post anything without human approval — drafts only, human presses send. All three GTM systems are built this way.
- One account only; slow; no automation of sends/posts/DMs; no auto-DM to new followers.
- No scraping LinkedIn or X; no fake/warmed accounts; no engagement pods; no bought followers.
- No guessed emails, URLs, or profile slugs — blank with source noted beats invented; verify every address before it can be sent to (fail closed).
- No mining LinkedIn commenters by default — first-1000-kit makes it an opt-in extra with a terms warning; treat as out of scope unless Vedant explicitly opts in.
- No bulk cold email at Gojiberry scale (6,000/day, 124 inboxes) — that is exactly the banned behaviour; take the frameworks (sequence, intent, value-first offer), not the volume. Cold email needs a legal check (GDPR/PECR/CAN-SPAM) before anything is sent.
- No unapproved claims or numbers in any draft — only approved claims, named people + exact numbers you actually have, with the honest limit admitted.
- No copying another creator's format 1:1, footage, face, or voice without consent.
- No paid stack adopted without Vedant's yes — free-only rule stands.

## Checks before using

- The three GTM repos were read, not cloned or executed. Their skill contents beyond the READMEs were not read in full — file them later only if Vedant wants the full skill text.
- gtm-cofounder's design is the closest to a ready-made spec: strategy-first, validated-vs-assumed split, skeptic review gate. Start there if one system is adopted.
- GTM content and ABM outreach are two lanes that share a list: content warms the named accounts, outreach follows the warm signal. Neither lane sends without a human.
