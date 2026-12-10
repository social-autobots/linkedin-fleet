# 156. Reel Style Match: rebuild a reel in a reference creator's style

Class: Editing skill, a style transfer workflow. What it is: make a second, complete version of a finished reel, with every overlay and animation rebuilt in the look and motion of a reference creator's reel, next to the untouched default, plus a side-by-side comparison so you can choose.

Source: Marc Cleroux (@tenfoldmarc), Reel Style Match skill repo, https://github.com/tenfoldmarc/reel-style-match-skill. Reference copy in ~/workspace/video-editing-learn/tabs/reel-style-match-skill/repo/. Built by @tenfoldmarc. This file is written in our own words from that repo. It does not copy the repo's scripts or files. The repo is the reference; this skill is the method.
Owner: Alex (short-form, builds the style version) → Vera (checker, checks the default is untouched and every number is real).
Date: 10 Dec 2026. Repo is free and open. Reference downloads may cost a few cents (Apify), ask before spending. No em dashes ever.

## What "in their style" means

Their style is their look AND their motion: palette, type feel, hairlines, cards, glass, blur-ins, rolls, strikes, how things enter and leave. Applied to NEW designs for each of your beats. Not a recolour of your graphics, not a copy of the creator's. Your footage, cuts, voice, words, and timing stay. Your caption fonts stay; your captions only take the reference's colours. A style version is for testing a new direction: an alternate built next to the default so you can compare and choose. It is not a variant to post against the default (for example as a trial reel). The default is never changed to make it.

## The workflow, in our words

### 0. Setup, once, and a quick check every run

First run: set up the tools (ffmpeg, Python, Node.js 22 or newer), the skill's own Python environment, HyperFrames and the Chrome it renders with, and the demo project. Save a config: your name and handle (they appear on Instagram-style overlays), anything you never want in your edits (for example serif fonts, grain, a colour you dislike), and whether style versions keep your own caption fonts and only change their colours (recommended: yes).

References: if you will use Instagram reels as references, Instagram blocks normal downloads, so the skill gets them through Apify (free account, usually under one cent per reel). That needs a free Apify account and a Personal API token, kept in a local .env file, never printed, never committed, never asked for in chat. YouTube references need yt-dlp. Local video files need nothing extra.

### 1. Study the reference

Download the reference reel, then study it properly: contact sheets at 2 frames per second, motion strips, palette, cuts, pace, transcript. Look at every contact sheet and every motion strip, sample the graphics, then write a style study with a Vocabulary list: the creator's reusable moves, one line each. Several reference reels means one study each; note which move comes from which. A dry run shows the plan without spending anything.

### 2. List the beats

List every overlay beat in your reel with its time window: when, what is said, what the default shows. Note which beats a style version can replace, and which constants (like the palette) a style version can reach. If your project does not have the style plug-in yet, adding it is a few lines, and you prove the default is byte-identical before and after.

### 3. Plan each beat, share the plan, keep going

One row per beat: when, what is said, what the default shows, which of the creator's moves it gets, which brand or real data it carries, which layer (behind the speaker or in front). Post it as a short table and keep building. Stop only for a real decision. Real data the plan needs (counts, profile numbers, tiles) gets collected now, with provenance.

### 4. Write the style module

One style module per creator. Set the name, a short prefix, the reference colours from the study's palette, and the palette for the captions. Write one function per restyled beat with the motion kit (blur in, blur out, draw, settle, roll, type on, pop in, slide in, cue). One person writes the whole module so it stays one visual language. Check the module against the project offline before building.

### 5. Build into the variant folder, look at every beat, fix

Lint with 0 errors, snapshot every beat, fix until each beat passes the checklist. Preview first: about 10 seconds (the hook plus the first restyled beat) before building everything. Snapshot every beat and look at it before any render.

### 6. Render, compare, deliver

Render the default and the style version, then compare them beat by beat, frame-exact, with a sheet per beat and a side-by-side video. Send the phone copy and the compare sheet with one line per beat (what it became, which move), what stayed native, the real numbers used and their source, and open questions.

### 7. Keep what they say

Notes on the creator's style go into the study ("Your direction"). Notes on this reel go into the style module. A new brand's UI tokens go into the brands file. A confirmed or changed default, or a new taste rule, goes into config.

## Hard rules, from the source

1. Default untouched. All style work lives in its own variant folder. Never build a style version without a separate output folder: that overwrites the default.
2. New designs, same message. Each beat keeps its words, its timing, and its place in the frame. Look and motion come from the reference: one of its moves per beat, plus one payoff. Premium means one idea on screen at a time, clean in and out.
3. Real brands look real. Claude is the desktop app, Instagram is the native app in light mode, any other brand measured from a real capture. The creator's colours and motion go around the brand and onto its surface; its structure, marks, key colour, its fonts for its own words, and its wording stay recognisable.
4. Real data only. Collected numbers, photos, and screenshots, with provenance. Never invent comments, people, proof, or numbers. A number roll starts and ends on real values.
5. Readable on a phone. No text under about 22 px at 1080 wide. Numbers on proof cards BIG.
6. Placement. "Behind me" means behind the speaker's cutout. When the speaker points, the insert goes where they point. Everything stays in the Reels safe zone (at 1080x1920: top 220, nothing readable below y 1470, sides 35, right 100 from y 1155), except a sheet the user chose to hang from the top like Instagram's own sheets, which may start in the top band and must end above the speaker's eyes.
7. Your taste beats the reference. Your avoid list and house rules win over anything the reference does. Defaults until you say otherwise: caption fonts stay (only colours change); light text on footage keeps a soft shadow halo and never flips to dark ink over mixed backgrounds; the reference's colour grade is not copied; nothing that belongs to the creator is copied.
8. Picture quality. Render with PNG frame extraction and crf 14; if the footage comes out darker than the source, add a gamma lift. Deliver a 1080x1920 phone copy under 30 MB (crf about 21), never a 720p one.
9. Preview first. About 10 seconds before building everything; snapshot every beat and look at it before any render; listen to the final mix.
10. Safety and cost. Never delete your files: keep every render; when something must go, move it to the Trash and say where. No em dashes in on-screen text. One render at a time. Ask before spending money. Never print API tokens. Never post anything.

## The demo project

The repo includes a 13-second demo reel on placeholder footage (a test pattern, no person) with captions, three overlay beats, the style plug-in, and one finished style module. Copy it out of the skill folder first, so skill updates never clash with your work, then run it to see the whole loop. To turn it into a real project: put your edited footage and voice in, then rewrite the segments, captions, and beats.

## How it fits the system

- This is the style transfer method, done properly. Skill 153 picks a ready-made style from a list. This skill builds a style from a real creator you choose, beat by beat, with a study first. Skill 95's style transfer split (two references, two jobs) is the quick version of the same idea.
- Study first is the same rule as skill 151's storyboard first: agree on the look before rendering. The style study is the storyboard for a style version.
- The mograph style in skill 150 is a hand-built style. This skill is how you take someone else's style (like the mograph style, or any creator's) and apply it to your own reel, without copying their work.

## Checks before using

- Is the default render untouched and byte-identical?
- Does every beat keep its words, timing, and place?
- Is every number real, with its source?
- Is the text readable on a phone, inside the safe zone?
- Did you preview 10 seconds before building everything?

## What to avoid

- Do not recolour your graphics and call it a style. A style is look plus motion, applied as new designs.
- Do not copy anything that belongs to the creator: their footage, their words, their personal marks.
- Do not build a style version to post against the default as a trial reel. It is for choosing a direction, not for testing against the default.
- Do not invent comments, people, proof, or numbers for a style version. Real data only.
- Do not spend on reference downloads without asking first.

## What was NOT verified

- The repo's scripts were not run. This skill is the method, not a tested install. The setup check, study, beat list, style template, and compare scripts are in the reference copy; run the setup check on first use before promising it works here.
- HyperFrames 0.8.34 and its Chrome are named as requirements in the repo. The fleet has not installed them.
- The Apify cost (usually under one cent per reel) is the source's, not tested by the fleet.
