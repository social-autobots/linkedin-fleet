# Carousels that don't look AI — Claude Design

Class: Design skill — give Claude Design a topic and a style, get a designer-grade Instagram carousel in minutes, plus four refine prompts.
Source: Skool Applied AI, Free Resources, guide 7 — "Carousels That Don't Look AI" (Jamie Shuell, 9 pp.). Read as PDF 8 Dec 2026. No videos watched.
Owner agents: Tyler (LinkedIn — carousels are a LinkedIn format too) → Wren (writes the hook and the one idea per slide). Alex adapts carousel frames into reel covers.

## Needs

A paid Claude plan — Claude Design is on Pro, Max, Team, Enterprise. No free tier.

## What Claude Design is

Anthropic's canvas-based design tool, not the chat box. An Anthropic Labs product in research preview, launched April 2026, powered by the Opus 4.7 vision model. Its own canvas where you describe what you want, Claude builds a first version, and you refine it visually — dragging, restyling and editing single elements without breaking the rest.

"Asking the chat to 'write carousel copy' just gives you words you then have to rebuild in Canva. Claude Design produces the actual slides, layout, typography, hierarchy, the lot, as an editable design you can export. One input, a finished set."

Flow: 1) Describe (topic, style, brand basics); 2) Claude builds (all slides laid out on the canvas, in minutes); 3) Refine and export (tweak per slide, then send to Canva, PDF or PNG).

Honest version of "in minutes": the first draft lands in a couple of minutes; a carousel you'd actually post takes a refine pass or two — call it 10 to 15 minutes for a polished set.

## The six tells that give an AI carousel away

1. **The default font** — Inter, Roboto, system sans. Anthropic's own design guidelines tell Claude to avoid these; the typographic fingerprint of AI output.
2. **Four cards in a grid** — stacked, evenly-sized boxes with no focal point. The layout every AI tool reaches for when you don't tell it otherwise.
3. **The purple-to-cyan gradient** — the universal "AI made this" background.
4. **Perfect symmetry** — everything centred, evenly spaced, no tension. Real design has a hierarchy and a focal point.
5. **No narrative** — a topic chopped into slides instead of a story. Good carousels pull you through hook, then tension, then payoff.
6. **Generic everything** — stock icons, median spacing, nothing you remember.

"The one fix behind all six: Stop describing, start referencing. Swap 'modern and clean' for a real aesthetic, exact fonts and exact colours. Specific inputs can't collapse to the median."

## The setup — three inputs decide everything

- **Topic:** narrow and outcome-led.
- **Style:** reference, don't describe.
- **Brand:** make the set feel like one designer made it.

Structure, every time: slide 1 is a hook (under 8 words), every middle slide carries one idea (a short headline and a line or two, never a wall of text), last slide is the CTA.

## The full prompt

Quick prompt: "Build me a 7-slide Instagram carousel about [topic] for [audience]. Style: [reference, e.g. bold editorial print, dark mode, one big idea per slide]. Format 4:5, 1080 x 1350px. Slide 1 is a hook under 8 words. Last slide is a CTA to [action]. Don't use Inter or Roboto. No gradient backgrounds. One focal point per slide with generous negative space."

"It works because every line is doing a job: a narrow topic, a referenced style, an exact format, a hook-and-CTA structure, and three explicit bans that kill the most common tells."

Tip: drag in a screenshot of a carousel you love before you send — Claude Design reads images, so a reference beats any description.

Full prompt: "I want a [number]-slide Instagram carousel. TOPIC: [topic], for [specific audience] who want to [outcome]. FORMAT: 4:5 portrait, 1080 x 1350px per slide, [number] slides total..." DESIGN: style reference — design it like a real reference (e.g. an editorial print magazine, Swiss typographic, a premium fintech brand); do NOT default to generic SaaS. Type: do not use Inter, Roboto, Arial or Space Grotesk — pair one characterful display face for headlines with one clean body face. Palette: use exactly these colours, [2–3 hex codes]; no purple-to-cyan gradients. One visual anchor per slide. Big type, generous negative space. Not four cards in a grid. Vary where the headline sits across slides so the set feels designed, not templated, but keep one consistent system: same margins, same type scale, same accent on every slide. Put [@yourhandle] small in the same corner of every slide. Build all [number] slides on the canvas, then I'll refine.

"Why it beats the AI look: Every line from Chapter 02 has a matching instruction here... You're not asking for 'good design', you're removing the room it has to be generic."

## Refine and export

"The first draft is a starting point, not the post. Two or three plain-English tweaks take it from 'AI built this' to 'a designer built this'."

Refine prompts (talk to it like an art director): "Make slide 3 the boldest in the set, bump the headline, cut the body to one line." / "Swap the accent to #35C4A2 across every slide." / "Slide 1 hook is weak. Give me five sharper options, then apply your favourite." / "Tighten the spacing on slides 4 to 6 so they match slide 2."

Refine per slide — Claude Design edits one element without touching the rest, work slide by slide. Export to Canva, PDF or PNG.

Note: Instagram allows up to 20 slides per carousel, but 6 to 10 is the sweet spot — set the count in your prompt; don't pad to fill space.

## The honest limits

- Research preview: output quality varies, the tool is still changing — treat first drafts as drafts and check before publishing.
- Paid plans only (no free tier).
- It burns usage fast: Design draws from the same usage pool as chat, Code and Cowork — batch a week of carousels in one sitting rather than dipping in all day.
- Fonts can silently fall back: it writes the CSS for your font but uses a system font if that font didn't load — always eyeball the type.
- It's a front-end, not a finisher: built for exploration and first drafts; Canva and PDF handoffs exist for final polish.
- Don't mass-produce slop: the promise only holds while you keep feeding it specific, referenced inputs.

Closing (from the guide): "Give it a topic. Give it a style. Run the prompt, refine it twice, and you've got a week of content in the time it used to take to make one slide. The tool does the layout. You bring the taste: a narrow topic, a real reference, and the discipline to keep your inputs specific."

## Checks before using

- No paid Claude plan bought here. Do not buy one without Vedant's yes.
- Dates are as in the guide (launched April 2026, Opus 4.7); re-check what Claude Design looks like now before using it — research previews change.
- Always eyeball the fonts before export; silent fallback is a known failure.
