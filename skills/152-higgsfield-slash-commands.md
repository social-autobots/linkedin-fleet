# 152. One-command video effects in Claude (Higgsfield slash commands)

Class: Editing skill, a tool workflow. What it is: seven one-command video effects inside Claude, through the Higgsfield MCP connector. Type the command, attach the clip, get the effect. One command per effect, named on screen.

Source: Chandler Chanyoung Ryu (@chandlerintelligence), Notion doc "The Most Useful Video Effects in Claude", https://chandlerintelligence.notion.site/The-Most-Useful-Video-Effects-in-Claude-4091d073e26281e5a8b9fc4fe67f69c1, and the reel it comes from, https://www.instagram.com/reel/DfIBpu-DEN2/, Oct 30 2026. Archived copy: ~/workspace/video-editing-learn/tabs/chandler-slash/source.md
Owner: Alex (short-form, runs the commands) → Vera (checker, checks the words on screen match the words spoken).
Date: 10 Dec 2026. Higgsfield is a paid tool with a free trial, see the cost note. No em dashes ever.

## The setup prompt, exact

Paste this into a new Claude chat. It walks you through everything step by step. This is the whole setup, keep it verbatim.

```
I want to use Higgsfield's one-command video edits in Claude. Be my guide, one short step at a time.

STEP 1 - Check the connection.

Check whether you have the Higgsfield video-edit tools in this chat (not just balance or model lookups). If you don't, stop and walk me through connecting it. If I already have a Higgsfield connector from Claude's directory, it doesn't include the edits, so I still need to add this one. I have to do this part myself, you can't do it for me:

1. Open https://higgsfield.ai/s/higgsfield-commands-in-claude-ig-chandlerintelligence-yqMhxO and sign up or log in. New users get a 3-day free trial.

2. In Claude: Settings > Connectors > Add custom connector. Name: Higgsfield. URL: https://mcp.higgsfield.ai/mcp

3. Click Connect and sign in to Higgsfield.

4. Start a new chat and paste this message again.

STEP 2 - Pick the edit.

Once connected, show me these and ask which I want (I can pick several):

- /tier-list: a ranking board that fills in with logos as I name each tool and its tier.

- /glass-graph: a glass card with a line climbing between two numbers I say.

- /freeze-frame: the frame freezes, I get outlined and a name tag slides in (great for intros).

- /over-the-shoulder: before and after cards behind me, for a before/after I say.

- /text-behind: a big word behind my head, in front of the background.

- /captions: captions synced to my speech (spotlight, cascade or classic look).

- /grade-wipe: a band of light sweeps across and reveals a cinematic color grade.

STEP 3 - Tell me what to film.

For the edits I picked, give me a short script to say on camera, because the edits follow what I say: the numbers, names, rankings and words on screen are the ones I speak. Remind me: vertical, one person talking, under 60 seconds, face well lit, room above my head, and no black top against a dark wall for freeze-frame, over-the-shoulder or text-behind. I film it and attach the clip myself.

STEP 4 - Make it.

When I attach the clip, run the Higgsfield effect for each edit I picked (the same as typing the command), using my words. If a number, name or ranking isn't clear in the audio, ask me instead of guessing. Before freeze-frame, over-the-shoulder or text-behind, tell me they use a background-removal step that costs a few Higgsfield credits.

STEP 5 - Fix it.

Show me the result, then ask what to change (size, color, position, timing, wording) and render again.
```

## Connect, once, 2 minutes

1. Sign up or log in at Higgsfield. New users get a 3-day free trial.
2. Open Claude (claude.ai or the desktop app), Settings, Connectors.
3. Click Add custom connector. Name: `Higgsfield`. URL: `https://mcp.higgsfield.ai/mcp`
4. Click Connect and sign in to Higgsfield. Already have a Higgsfield connector from Claude's directory? Add this one anyway: the directory one does not have the edit commands.
5. In a new chat, type `/`. You should see the Higgsfield commands, each with the Higgsfield tag next to it.

Steps only a human can do: sign up, add the connector, film and attach the clip, click Allow when Claude asks to use the Higgsfield tools. Claude cannot do those for you.

## The seven commands

| Command | What it does | When to use it |
| --- | --- | --- |
| /tier-list | A ranking board that fills in with logos as you name each tool and its tier | Ranking tools, ranking anything with tiers |
| /glass-graph | A glass card with a line climbing between two numbers you say | Showing a before and after number, a result, a growth |
| /freeze-frame | The frame freezes, you get outlined, a name tag slides in | Intros, introducing yourself or a person |
| /over-the-shoulder | Before and after cards behind you, for a before and after you say | Before and after, transformations |
| /text-behind | A big word behind your head, in front of the background | One big word as the visual, the word is the point |
| /captions | Captions synced to your speech, spotlight, cascade, or classic look | Every talking head video |
| /grade-wipe | A band of light sweeps across and reveals a cinematic colour grade | Revealing a grade, marking a before and after in look |

## How to film for these effects

- Vertical, one person talking to camera, under 60 seconds.
- Say the thing out loud. Every effect follows your words: the numbers, names, and rankings on screen are the ones you say, and they pop in the moment you say them.
- Plain background and a top that contrasts with it. The cutout effects (freeze frame, over the shoulder, text behind) struggle with a black shirt on a dark wall.
- Face well lit, room above your head.

## How to run one

Attach your video in Claude, type the command, add a line if you want something specific. That is it. If a number, name, or ranking is not clear in the audio, Claude asks instead of guessing. Before freeze-frame, over-the-shoulder, or text-behind, remember they use a background-removal step that costs a few Higgsfield credits.

Then fix it: Claude shows the result, asks what to change (size, colour, position, timing, wording), and renders again. Iterate with smaller, move it lower, use blue. Small concrete changes, one at a time.

## Cost note

Higgsfield is a paid tool. New users get a 3-day free trial, per the source. The cutout effects cost a few credits per use for background removal. The fleet has not bought it and has not checked current pricing. A commenter on the source warned that Higgsfield "unlimited" is not unlimited. Treat any unlimited claim as false until proven otherwise. The referral link from the tenfoldmarc tab is https://higgsfield.ai/?fpr=marc66. Do not use tokenised redirect links.

## How it fits the system

- These seven commands are the quick version of skill 151. Skill 151 builds the same ideas by hand in Remotion and FFmpeg, free, with full control. These commands trade control for speed: one command, one effect, no code.
- The 20 styles in skill 153 run through the same Higgsfield connector, with `@Higgsfield /shorts-studio` prompts instead of slash commands.
- The effect catalogue in skill 159 (Creator Studio, 46 effects) is the bigger library these seven come from in spirit. These seven are the ones Chandler picked as most useful, and the only ones with exact commands on record.

## Checks before using

- Is the Higgsfield connector the custom one at https://mcp.higgsfield.ai/mcp, not the directory one?
- Did you say every number, name, and ranking out loud on camera?
- Is your top contrasting with the background, for cutout effects?
- Did you check the credit cost before running a cutout effect?

## What to avoid

- Do not guess a number, name, or ranking the audio does not make clear. Ask, or re-record.
- Do not run a cutout effect in a black top against a dark wall. It will struggle, and the result will look cut out badly.
- Do not treat the 3-day trial as free forever. It ends. Check the cost before building a workflow on it.

## What was NOT verified

- Current Higgsfield pricing beyond the 3-day free trial in the source. Not checked.
- The per-effect sections of the Notion doc below the "Tier list" heading were not returned by the fetch. The command descriptions in this skill come from the setup prompt and the reel, which name all seven.
- The HIGGS DM guide for the June reel never arrived. Do not re-comment, do not chase.
