# Remotion + Claude video editor — edit video in plain English

Class: Editing skill — connect Remotion to Claude Code so you create or edit videos from plain English instructions, no separate editing software.
Source: Skool Applied AI, Free Resources, guide 6 — "Remotion + Claude Video Editor" (Rory Ridgers, 3 pp.). Read as PDF 8 Dec 2026. No videos watched.
Owner agents: Alex (short-form — builds and revises cuts in the editor) → Bella (long-form). Wren writes the plain-English description.

## The idea, in my own words

By the end: Remotion connected to Claude Code; describe a video in plain English and Claude builds it; reference any video file on your computer for editing; ask for revisions and watch Claude update the editor live; no separate editing software required.

## Requirements

Claude Desktop with Claude Code enabled, macOS or Windows, internet for the initial install.

## Setup (3 steps)

1. Open Claude Desktop and switch to Claude Code (if no Code tab, update the app — menu bar > Help).
2. Install command: `npx create-video@latest` — paste it into Claude Code and press Enter; Claude handles the rest (about a minute).
3. Open a new tab inside Claude Code and type `/remotion video` — this opens Remotion's video editor directly inside Claude.

## How to use it

- **Creating:** describe the video in plain English (style, content, length) and Claude builds it in the editor immediately.
- **Editing:** reference the file by path, e.g. "Edit the video at /Users/yourname/Downloads/myclip.mp4, add text overlays and trim the first 5 seconds".
- **Revisions:** type revision instructions in plain English and Claude updates the editor live — no restart or re-run. Be specific: the more detail, the closer the first result.

Example prompts: "Create a 30 second intro video with my company name in bold text, dark background, fade in from black" and "Edit /path/to/video.mp4, add subtitles and remove the last 10 seconds".

## Quick reference

- Install: `npx create-video@latest`
- Open the editor: `/remotion video`

## Checks before using

- Nothing installed here. Do not install without Vedant's yes.
- Remotion renders using your computer's processing power — longer or more complex videos take more time to export. This VM had ~782 MB free RAM at the last check, so run one heavy job at a time.
- Remotion is also the motion-graphics engine in skill 10 (Idea to Edit, guide 41) and in the main SKILL.md engine map — same tool, same install.
