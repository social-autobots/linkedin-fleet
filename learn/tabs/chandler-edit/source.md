# Source: Chandler EDIT workflow doc, how to edit videos with Claude

URL: https://feedmedia.notion.site/How-to-edit-videos-with-Claude-every-effect-from-my-video-4041d073e26281f690a6f4ab2f5f1e93
By: Chanyoung Ryu (@chandlerintelligence).
Fetched: 10 Dec 2026, public Notion page, no login. Text as returned by the page fetch.
Gap: the fetch returned only the first part, ending mid section 4 (Tool labels). The rest of the workflow, whip-pan transitions, the FFmpeg moody grade, the 3x3 grid prompt, and the storyboard rule, comes from the reel analysis in ~/workspace/video-editing-learn/dm-videos/Chanyoung Ryu (Chandler)-De8SPjEAuV0-analysis.md, which covers the full 84.8 second video frame by frame.
Em dashes in the original replaced with commas for house style. Nothing else changed.

---

# How to Edit Videos with Claude

By @chandlerintelligence | Watch the video this guide is from

The prompts below include the exact styling I used in my video: fonts, colors, sizes and timing. Swap any of it for your own style.

## Setup

Install Claude Code, then paste this:

```
Set me up to edit videos with you. Install Remotion, FFmpeg, Whisper (with word-level timestamps) and yt-dlp. Check each one runs.
```

For anything behind your head you need a person cutout. On a Mac it's built in: tell Claude to use Apple Vision person segmentation. On Windows or Linux, run `pip install rembg`.

## 1. Storyboard first

Before Claude edits anything, have it write a storyboard, so you both agree on what the video looks like first.

```
Before you touch the footage, write a storyboard as a table: one row per beat with the time, my exact words, what's on screen, and the tool. Don't render anything until I approve it.
```

## 2. Text behind your head

```
Cut me out with person segmentation. In Remotion, put the title "Text behind / your head" on two lines between the footage and my cutout, so my head covers part of the letters. Font: Geist Pixel Square, 150 px, #F4F4F2, centred at 20% and 27% of the frame height. Each line fades up over 12 frames (ease-out cubic, rising 2% of the frame), the second 4 frames after the first.
```

## 3. Captions

```
Transcribe my clip with Whisper, word-level timestamps. Caption it in Remotion: Helvetica Neue Bold, 64 px, white, soft shadow, centred at 61.5% of the frame height. Up to 3 words at a time. The word being spoken sits on a coral (#D97757) box with 8 px rounded corners; the others have no box. Each chunk cuts on exactly when its first word is spoken.
```

Make it better: don't put a coloured box behind every caption. Highlight only the word being spoken.

## 4. Tool labels

When I name a tool, its logo appears and the name slides out of it.

[Fetch ends here, mid section 4. See the reel analysis for the rest of the workflow.]
