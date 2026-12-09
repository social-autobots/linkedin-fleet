# Video ads with Claude — Meta Ad Library + Creatify

Class: Launch skill — Claude for paid video ads: read competitors' live ads, then make your own.
Source: Skool Applied AI, Free Resources, guides 14 + 15 — "Claude for Paid Ads" (Luke Garv, 2 pp.) and "Creatify Ad Agent" (Luke Garv, 1 p.). Read as PDFs 8 Dec 2026. No videos watched.
Owner agents: Steve (X — owns ad angles) → Tyler (LinkedIn ads) → Alex (cuts the video ads). Vera checks which ads actually work.

## Part 1 — Claude for Paid Ads (Meta)

Meta's official Claude connector plus the public Ad Library, so Claude can read your competitors' live ads (predominantly video ads on Meta) and look at your own ad account.

### Steps

1. **See what your competitors run** — open the Meta Ad Library (public and free); search a competitor's name and see every ad they have live right now.
2. **Let Claude read them** — the Ad Library is a website, so Claude needs a browser to read it; use Claude in Chrome, or paste in screenshots of the ads.
3. **Add Meta's connector** — in Claude, open Customize, then Connectors; tap the plus, pick Add custom connector, name it Meta Ads and paste this address: https://mcp.facebook.com/ads
4. **Sign in with Facebook** — tap Connect and sign in with the Facebook account that can already see your ad account.
5. **Look first, change nothing** — start with the read-only prompt below; the connector can also make and change ads, so tell Claude to ask before it touches anything.

### Prompts

- **Read my competitors' ads:** "Open the Meta Ad Library and search for [competitor name]. Look at every ad they have live. Tell me the 3 hooks they use most, what they offer, and which ads have run the longest. Then give me 3 ad ideas for [my business] that are not copies."
- **Look at my account (read only):** "Use the Meta Ads connector to look at my ad account for the last 30 days. Do not change, pause or create anything. Tell me in plain English which ads are working, which are wasting money, and the one change you would make first."
- **Compare me to them:** "Here is what my competitors run: [paste what Claude found]. Compare it with my own ads from the last 30 days. Tell me what they do that I don't, and write 3 new ads for me to test. Don't publish anything. Show me first."
- **Ask before any change:** "From now on, before you change anything in my Meta ad account (budgets, ads or audiences), tell me exactly what you want to change and why, and wait for my yes."

### Good to know

- It's in open beta (Meta is still rolling it out; if Claude says the connector is off for your account, try again in a few days).
- It can spend money: the connector can make and change ads, not only read them — keep the ask-first prompt on and check your budgets yourself.
- What you need: a Facebook account that can see your ad account; no coding and no developer account.
- Links: Meta Ad Library, Meta's post on the connector, Meta's help page.

## Part 2 — Creatify Ad Agent

A plugin that lets Claude Code make video ads with Creatify: it reads your page, writes the scripts and builds every scene.

Setup — paste into Claude Code: "Set up this free GitHub repo for me: https://github.com/creatify-ai/creatify-ad-agent-skill. It's called Creatify Ad Agent. Plugs Creatify into Claude Code, so Claude can read your page, write ad scripts and build video ads you can tweak in the same chat. I'm not technical, so read the README, install it the recommended way, and walk me through anything you need from me in simple steps. When it's done, show me one quick example of it working."

Plugin on GitHub: github.com/creatify-ai/creatify-ad-agent-skill; try Creatify Agent free: app.creatify.ai/ad-agent.

### Prompts

- **Make 3 ads:** "Using Creatify, make three short video ads for [my business or community] at [link]. Make one for [a busy business owner], one for [a content creator] and one for [a total beginner]. Give each one a different reason to [join or buy]."
- **New opening:** "Give ad [2] a new opening. Keep the rest the same and show me the old and new first line."
- **Check my ads:** "Use Creatify to look at how my ads are doing. Suggest what to change, and wait for me to approve before you change anything."

## Checks before using

- Nothing installed or connected here. Do not connect the Meta Ads connector or install the Creatify skill without Vedant's yes.
- **The connector can spend real money.** Always start read-only, keep the ask-before-change prompt on, and check budgets yourself. Never let it change, pause or create anything without a human yes.
- Ad Library reading is public and free — that's the safe first step, and it works without any connector.
- Beta status and connector availability are as in the guide (Nov 2026); re-check before relying on it.
