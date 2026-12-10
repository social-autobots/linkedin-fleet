# 153. Twenty video styles in Claude (Higgsfield Shorts Studio)

Class: Editing skill, a style picker. What it is: 20 ready-made video styles, each one a single prompt pasted into Claude with a short clip and a script. Pick a style, paste, attach, done.

Source: Chandler Chanyoung Ryu (@chandlerintelligence), Notion guide "20 Video Styles You Can Make Right Inside Claude", https://chandlerintelligence.notion.site/20-Video-Styles-You-Can-Make-Right-Inside-Claude-4101d073e26281768bebf04ce6358e20, and the reel it comes from, https://www.instagram.com/reel/DfZ7zw8ghma/, Nov 6 2026. Archived copy: ~/workspace/video-editing-learn/tabs/chandler-styles/source.md
Owner: Alex (short-form, runs the styles) → Vera (checker, checks the style fits the idea, not just the look).
Date: 10 Dec 2026. Styles run through Higgsfield, paid tool with a free trial, see the cost note in skill 152. No em dashes ever.

## The 19 styles retrieved

The page title says 20 styles. The fetch returned 19. Style 20 is not in the fetched text. Do not guess it. Each prompt is a Higgsfield Shorts Studio command: `@Higgsfield /shorts-studio/new-27-10-<style id>`.

| # | Style | Prompt |
| --- | --- | --- |
| 1 | Anime Morph | `@Higgsfield /shorts-studio/new-27-10-91-toykind-sunday` |
| 2 | Retro Game | `@Higgsfield /shorts-studio/new-27-10-004-pixel-avatar` |
| 3 | Hand-Drawn Doodle | `@Higgsfield /shorts-studio/new-27-10-033-garden-storytime` |
| 4 | 3D Kinetic Type | `@Higgsfield /shorts-studio/new-27-10-85-scan-your-street` |
| 5 | Countdown Teaser | `@Higgsfield /shorts-studio/new-27-10-71-redesign-your-room` |
| 6 | Fisheye Vlog | `@Higgsfield /shorts-studio/new-27-10-006-talking-head-setup-006` |
| 7 | Scrapbook Collage | `@Higgsfield /shorts-studio/new-27-10-92-gifts-with-a-story` |
| 8 | Swiss Poster | `@Higgsfield /shorts-studio/new-27-10-114-speak-with-confidence` |
| 9 | B&W Punch-In | `@Higgsfield /shorts-studio/new-27-10-108-from-images-to-anime` |
| 10 | Neon UI | `@Higgsfield /shorts-studio/new-27-10-79-storm-to-summer` |
| 11 | Monochrome Luxe | `@Higgsfield /shorts-studio/new-27-10-3-your-first-tattoo` |
| 12 | Green Screen | `@Higgsfield /shorts-studio/new-27-10-48-colosseum-secrets` |
| 13 | Tier List | `@Higgsfield /shorts-studio/new-27-10-81-pack-more-travel-light` |
| 14 | Floating Cards | `@Higgsfield /shorts-studio/new-27-10-116-learn-to-draw` |
| 15 | Editorial Type | `@Higgsfield /shorts-studio/new-27-10-106-bonsai-patience` |
| 16 | Podcast Split | `@Higgsfield /shorts-studio/new-27-10-82-build-your-keyboard` |
| 17 | Text Behind Subject | `@Higgsfield /shorts-studio/new-27-10-25-the-film-look` |
| 18 | Handwritten List | `@Higgsfield /shorts-studio/new-27-10-005-perfume-shot-ideas` |
| 19 | Dark Confessional | `@Higgsfield /shorts-studio/new-27-10-4-starting-a-clothing-brand` |
| 20 | Not retrieved | Not in the fetched text. Do not guess. |

Also named in the source video, as styles the video mentions: Wes Anderson, Anora, Noir, Ghibli, La La Land, GTA, Lego, Pixar, Cyberpunk, Film Noir, Paper Craft, Pop Art, Claymation, Anime, Retro Game, Watercolor, Neon, Storybook. These are style names from the video, not prompts. The prompts above are the only ones on record.

## How to use one

1. Add Higgsfield to Claude. See skill 152 for the connector setup: custom connector, URL https://mcp.higgsfield.ai/mcp, sign in.
2. In a new chat, paste a style's prompt, attach your clip, and add your script. Or type `@Higgsfield /shorts-studio` on its own to browse every style.

## Filming and script rules, from the source

- One clip is enough: a clean 7 to 10 second clip of you talking to the camera. Good light, no music, one person.
- Give the exact script: say "here's my script, word for word" and the video stays on message. About 80 words fills 30 seconds.
- Write keywords in lowercase: a word in all caps like SHORTS gets spelled out letter by letter. Write "shorts" instead.
- Plan for time and credits: one 30 second reel took about 30 minutes and roughly 370 to 540 credits.
- The voice is close but not exact: it copies your voice from the clip, so it sounds like you but not perfectly.

## How to pick

- One style per video. The style is the look and the motion together. Mixing two styles in one video is how you end up looking like a template again.
- The style must fit the idea, not just look good. A dark confessional style on a cheerful announcement is a mismatch the viewer feels before they can name it.
- Rapid-fire list as a format: the source video runs 20 styles in 21 seconds, one item per second. The pace is the point. A fast list feels like a trailer, trailers get saved. Use that pace when showing styles, not when teaching one.

## How it fits the system

- These styles are the look layer. Skill 152 is the effects layer (seven slash commands). Skill 151 is the hand-built layer (Remotion and FFmpeg, free, full control). Same video can use one style from here, one effect from 152, and the workflow from 151.
- Style transfer split (skill 95 area): two references with two jobs, one for captions, one for colour grade and effects. Never say "copy this style" as one vague instruction. Pick one style from this list and name it.
- The mograph style in skill 150 is a hand-built style, not a Higgsfield one. It sits next to these as the free, code-built option.

## Checks before using

- Is the style named in the prompt, with its exact id?
- Is the script given word for word?
- Are keywords lowercase?
- Is the credit cost acceptable for this reel?

## What to avoid

- Do not paste a style prompt without the clip and the script. The style needs all three inputs.
- Do not use all caps keywords. They get spelled out letter by letter.
- Do not expect the cloned voice to sound exactly like you. It is close, not exact. If the voice matters, record the real voiceover.

## What was NOT verified

- Style 20 is missing from the fetched text. The list is 19 of 20.
- Current Higgsfield pricing and credit costs beyond the 370 to 540 credits per 30 second reel in the source. Not checked.
- The style ids are as fetched. If one fails, type `@Higgsfield /shorts-studio` and browse, do not guess a corrected id.
