# 151. Edit with Claude: the storyboard-first workflow

Class: Editing skill, a full workflow. What it is: the master workflow for editing a talking-head reel with Claude Code, Remotion, Whisper, FFmpeg, and person segmentation. Storyboard first, then effects, then grade. One sentence in, one effect out.

Source: Chandler Chanyoung Ryu (@chandlerintelligence), Notion doc "How to edit videos with Claude", https://feedmedia.notion.site/How-to-edit-videos-with-Claude-every-effect-from-my-video-4041d073e26281f690a6f4ab2f5f1e93, and the EDIT reel itself, https://www.instagram.com/reel/De8SPjEAuV0/, 84.8 seconds, analysed frame by frame 10 Dec 2026. Analysis: ~/workspace/video-editing-learn/dm-videos/Chanyoung Ryu (Chandler)-De8SPjEAuV0-analysis.md. Archived copy of the doc (first part): ~/workspace/video-editing-learn/tabs/chandler-edit/source.md
Owner: Wren (writer, storyboard and taste calls) + Alex (short-form, executes the build) → Vera (checker, checks the storyboard rule was followed).
Date: 10 Dec 2026. Free tools only, Claude Code plans aside. No em dashes ever.

## The rule that governs everything

Before Claude edits anything, have it write a storyboard, so you both agree on what the video looks like first. Render second. This is the load bearing idea. Everything else in this skill is effects. The storyboard is the system.

## Setup, once

Install Claude Code, then paste this:

```
Set me up to edit videos with you. Install Remotion, FFmpeg, Whisper (with word-level timestamps) and yt-dlp. Check each one runs.
```

For anything behind your head you need a person cutout. On a Mac it is built in: tell Claude to use Apple Vision person segmentation. On Windows or Linux, run `pip install rembg`.

## 1. Storyboard first

```
Before you touch the footage, write a storyboard as a table: one row per beat with the time, my exact words, what's on screen, and the tool. Don't render anything until I approve it.
```

One row per beat. Time, exact words, what is on screen, tool. Nothing renders until the storyboard is approved. Chandler's own difference from the original creator he rebuilds: his workflow gives him the full storyboard before rendering, so he can see what Claude is thinking before it creates the video.

## 2. Text behind your head

Cut the person out with person segmentation. In Remotion, put the title on two lines between the footage and the cutout, so the head covers part of the letters. The exact styling from the source: font Geist Pixel Square, 150 px, colour #F4F4F2, centred at 20 percent and 27 percent of the frame height. Each line fades up over 12 frames (ease-out cubic, rising 2 percent of the frame), the second line 4 frames after the first.

```
Cut me out with person segmentation. In Remotion, put the title "Text behind / your head" on two lines between the footage and my cutout, so my head covers part of the letters. Font: Geist Pixel Square, 150 px, #F4F4F2, centred at 20% and 27% of the frame height. Each line fades up over 12 frames (ease-out cubic, rising 2% of the frame), the second 4 frames after the first.
```

Swap the font, colour, sizes, and timing for your own style. The structure, cutout sandwich with the head covering part of the letters, is the part to keep.

## 3. Captions

Transcribe the clip with Whisper, word-level timestamps. Caption it in Remotion. The exact styling from the source: Helvetica Neue Bold, 64 px, white, soft shadow, centred at 61.5 percent of the frame height. Up to 3 words at a time. The word being spoken sits on a coral (#D97757) box with 8 px rounded corners, the others have no box. Each chunk cuts on exactly when its first word is spoken.

```
Transcribe my clip with Whisper, word-level timestamps. Caption it in Remotion: Helvetica Neue Bold, 64 px, white, soft shadow, centred at 61.5% of the frame height. Up to 3 words at a time. The word being spoken sits on a coral (#D97757) box with 8 px rounded corners; the others have no box. Each chunk cuts on exactly when its first word is spoken.
```

Taste call from the video, keep it: do not put a coloured box behind every caption. Highlight only the word being spoken. Plain text with shadow looks cleaner than a green box behind everything.

## 4. Tool labels

When you name a tool, its logo appears and the name slides out of it. One tool, one label, at the exact moment it is named. The label is the visual beat, not a decoration after the fact.

## 5. One-sentence effects

One sentence and the whole video is edited. The interface is a sentence in, a finished effect out. Examples from the video: "Ask Claude to draw these for you as vector graphics." FFmpeg for the colour change, Remotion again for a slider effect. Magazine cutout style titles. Name the tool per effect, every time. Never say "then I edited it". Say which tool, for which job, in which order.

## 6. Real timeline, not a mockup

Show the real editor timeline, a screenshot of the actual tracks with clip names visible. It proves the edit has layers. Chandler's line: he could make a mockup of the timeline, but a real screenshot looks much better. A mockup looks like a mockup.

## 7. Taste calls, written into the script

Do not copy a reference exactly. Improve it out loud. His calls in this video: lose the green box, the zooms are too much, make it moody. One opinion per effect keeps a tutorial from becoming a manual. Taste is shown by contrast, same footage, two choices, the quieter one wins.

## 8. The moody grade, a recipe with numbers

"Make it moody, the colour is called dark." FFmpeg. Curves to pull the highlights down and lift the blacks. Saturation down 15 percent, then a soft vignette. This is the only place in the video with actual numbers, and they are specific enough to copy. One recipe with numbers beats ten adjectives.

## 9. The 3x3 grid prompt, exact

```
Shrink my shot into the centre tile of a 3x3 grid, then pop 8 of these reels in around it, one per frame.
```

Show prompts as on screen text, in full, long enough to screenshot. A prompt spoken once is lost. A prompt on screen for three seconds is saved. yt-dlp is the free tool named for downloading reels for study, from Instagram, TikTok, YouTube, pretty much anywhere. Fleet rule: downloading for study is one thing, re-uploading someone else's reel is another. Study and save, never re-upload others' footage, audio, or scripts.

## How it works per platform

- Instagram / TikTok / Shorts (Alex, 9:16): the whole workflow is built for vertical talking head. Storyboard first, then the five effects, then the grade.
- YouTube long (Bella, 16:9): the storyboard before render rule scales directly. Long form should have a written storyboard agreed before any render, and the video should show that storyboard on screen.
- LinkedIn (Tyler): the storyboard rule is the post. "Before Claude edits anything, have it write a storyboard, so you both agree on what the video looks like first." The video is the proof.
- X (Steve): the 3x3 grid prompt is a post on its own. One prompt, one screenshot, no thread needed.
- Clips (Carol): the 3x3 grid prompt, the storyboard rule, and the moody grade recipe are each a standalone clip. One idea, complete, with its own visual.

## Checks before using

- Is there an approved storyboard before any render?
- Is every effect named with its tool?
- Is exactly one word highlighted in the captions at a time?
- Is the timeline shown a real screenshot?
- Is there at least one taste call, stated out loud?

## What to avoid

- Do not skip the storyboard step. A video rendered without a storyboard is the counterexample to its own lesson.
- Do not present Claude as magic. Name the stack every time: segmentation, Remotion, Whisper, FFmpeg.
- Do not copy a reference without the taste calls. A straight copy reproduces the thing the original criticised.
- Do not use yt-dlp to pull other creators' footage for reuse. Study only.
- Do not make the comment ask earlier or louder. In the source it comes once, at the end, after 82 seconds of value.

## What was NOT verified

- The original creator's $97 price is stated in the video, not shown. Do not repeat it as fact.
- The Notion doc fetch returned only the first part, ending mid section 4 (Tool labels). The rest of the workflow in this skill comes from the reel analysis, which covers the full video.
- Several short transcript lines are garbled by the tiny transcription model, flagged in the analysis. The corrections in brackets are sense from context and on screen text, not a second transcription pass.
