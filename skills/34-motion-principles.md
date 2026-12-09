# Motion principles — stop vibe-coded motion

Class: Motion skill — rules Claude reads every time it builds anything that moves.
Source: Skool Applied AI, Free Resources, guide 3 — "The Motion skill for Claude Code" (Rory Ridgers, 2 pp.) + motion.zip. Credit to Ian Tang (@withian.t). Read as PDF 8 Dec 2026. No videos watched.
Owner agents: Alex (short-form — motion in every reel) → Bella (long-form) → Carol (clips). Wren checks the motion serves the script, not the other way round.

## The problem, in my own words

Vibe-coded motion looks wrong in the same ways every time: everything moving at the same speed, in straight lines, landing on the same frame. This skill makes Claude read motion principles before it animates anything — video edits, motion graphics, animated UI — so movement looks made, not generated.

## The rules

1. **Bigger moves take longer** — but not proportionally. A big move is slower than a small one, not twice as slow.
2. **Fast out of the gate, then a long settle.** Things start moving quickly and ease into place.
3. **Things overshoot a little and settle back.** A small overshoot past the landing point, then back.
4. **Parts arrive one after another, 2–4 frames apart.** Nothing lands all at once — stagger it.
5. **Long moves travel on an arc.** Not a straight line.
6. **Exits are about 40% faster** than entrances.
7. **It lands, then holds still** so you can read it. No motion while the viewer is supposed to be reading.

The skill also gives Claude the exact curves and timings, plus a quick check before it renders.

## What's in the zip

- `SKILL.md` — principles, curves, checklist. Works for any tool: Remotion, CSS, Framer Motion, GSAP.
- `references/motion.ts` — ready-made helpers for Remotion.

## Install

Unzip `motion.zip` to a folder called `motion`, move into `~/.claude/skills/` (or a project's `.claude/skills/`), restart Claude Code. It kicks in by itself when animating.

## How to use it

- "Use the motion skill and redo the animations in this video so they don't look AI-made."
- "Animate these three cards in, one after another, landing on the words 'one', 'two' and 'three'."
- "Check every animation in this project against the motion skill and fix anything that breaks the rules."

## Checks before using

- Nothing installed here. Do not install without Vedant's yes.
- Apply the rules to our own motion graphics (Manim, Remotion, HyperFrames) — the principles are tool-agnostic.
- If an animation still looks AI-made after the fix, check the stagger first: same-frame landings are the most common tell.
