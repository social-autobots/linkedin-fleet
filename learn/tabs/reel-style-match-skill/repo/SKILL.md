---
name: reel-style-match
description: "Makes a second, complete version of a finished reel (a HyperFrames project written by a build.py) with every overlay and animation rebuilt in the look and motion of a reference creator's reel, next to the untouched default, plus a side-by-side comparison; use when the user says 'make a version in <creator>'s style', 'restyle the animations like this reel <link>', 'do all the overlays in their style', or runs /reel-style-match."
---

# /reel-style-match

A second, complete version of a reel the user already edited: every overlay and animation rebuilt in the look and
motion of a reference creator's reel, built next to the default, with a side-by-side comparison so they can choose.
It studies the reference (2 fps contact sheets, motion strips, palette, cuts, transcript), lists the reel's overlay
beats, writes one style module per creator for the project's build.py (`STYLE=<name>`), previews about 10 s first,
renders, checks and compares. It starts from a finished edit; it does not cut raw clips.

Names used below. Write every path out in full in commands.
- `<SKILL>` = the folder this SKILL.md is in (usually `~/.claude/skills/reel-style-match`)
- `<PY>` = the skill's own Python: `<SKILL>/.venv/bin/python` (Windows: `<SKILL>\.venv\Scripts\python.exe`)
- `<P>` = the reel project folder (the one with `build.py`)
- `<STUDIES>` = `studies_dir` from config.json (where studies of reference creators live)

## What "in their style" means (the skill's defaults; the user can change any of them)
- Their style = their look AND their motion (palette, type feel, hairlines, cards, glass, blur-ins, rolls, strikes,
  how things enter and leave), applied to NEW designs for each of the user's beats. Not a recolour of the user's
  graphics, not a copy of the creator's.
- The user's footage, cuts, voice, words and timing stay. Their caption fonts stay (`keep_caption_fonts`); their
  captions only take the reference's colours.
- A style version is for testing a new direction: an alternate built next to the default so the user can compare and
  choose a look. It is not a variant to post against the default (for example as a trial reel). The default is never
  changed to make it.
- In a style version, brand surfaces take the creator's look: an Instagram comment sheet or a Claude window can sit
  on the reference's paper and colours, while the brand's structure and identifying marks stay native (Instagram's
  layout, its #0095F6 buttons and verified badge; Claude's spark and wordmark).
- Every number stays real.

When the user confirms or changes one of these, save it in config.json `house_rules` so every later run follows it.

## Step 0: Setup on the first run, a quick check on every run
Every run starts with the check (a few seconds, changes nothing):
```bash
python3 <SKILL>/scripts/setup_skill.py --check
```
(Windows: `py <SKILL>\scripts\setup_skill.py --check`. No Python at all: Mac `brew install python@3.12` or
https://www.python.org/downloads/, Windows `winget install --id Python.Python.3.12 -e`.)
- READY and `<SKILL>/config.json` exists: load the config and go to "Before starting".
- NOT READY and config.json exists: run the same script without `--check` (it repairs only what is missing), then go on.
- No config.json: first-time setup.

First-time setup:
1. Say: "Welcome to /reel-style-match! Let's get you set up. This takes a few minutes and only happens once."
2. Ask in one message (only what the skill uses):
   - your name and your Instagram handle (they appear on Instagram-style overlays, like a comment sheet that says
     "Add a comment for <handle>", or a profile header)
   - anything you never want in your edits (for example serif fonts for your own text, script fonts, grain, a colour
     you dislike); "none" is fine
   - should style versions keep your own caption fonts and only change their colours? (recommended: yes)
3. Run `python3 <SKILL>/scripts/setup_skill.py`. It checks ffmpeg and Node.js 22+, makes the skill's own Python
   environment from requirements.txt (exact, tested versions), proves it works, fetches HyperFrames 0.8.34 and the
   Chrome it renders with, and makes the demo project's placeholder footage. First run: a few minutes.
4. For every `fix:` line it prints, tell the user what is missing and the exact fix in plain words. Commands that need
   their password (Homebrew, sudo) are theirs to paste into Terminal: say exactly that, and that it is one line. Run
   setup again until it says READY. ffmpeg, Python 3.11 to 3.14 and Node.js 22 or newer are required.
5. Ask: "Will you use Instagram reels as references? Instagram blocks normal downloads, so the skill gets them through
   Apify (free account, usually under one cent per reel)." If yes:
   1. Create a free account at https://apify.com (the free plan includes monthly credit; no card needed).
   2. In Apify Console open Settings > API & Integrations (https://console.apify.com/settings/integrations) and copy
      the Personal API token.
   3. Create `<SKILL>/.env` containing the one line `APIFY_TOKEN=paste_your_token_here` and open it for them (Mac:
      `open -e <SKILL>/.env`, Windows: `notepad <SKILL>\.env`). They replace the placeholder with the token, save and
      close. Never ask for the token in the chat and never print it. `.env` is never committed (.gitignore).
      (A token already in the environment as `APIFY_TOKEN` works too.)
   4. Check: `<PY> -I -B <SKILL>/scripts/study_ref.py https://www.instagram.com/reel/test/ --out <any new folder> --dry-run`
      says "token found: yes".
   YouTube references need yt-dlp (Mac: `brew install yt-dlp`, and `brew upgrade yt-dlp` when downloads fail with
   403). Local video files need nothing extra.
6. Save `<SKILL>/config.json` (never keys or tokens in it):
   ```json
   {"name": "Your Name", "handle": "yourhandle", "avoid": [], "keep_caption_fonts": true, "house_rules": [],
    "studies_dir": "~/reel-style-studies", "setupComplete": true, "setupDate": "YYYY-MM-DD"}
   ```
7. Say: "Setup complete! Everything is connected." Then go on with their request. No reel project yet: offer the
   demo ("Try it on the demo project" below).

## Before starting
- Read config.json: `name`, `handle`, `avoid`, `keep_caption_fonts`, `house_rules` (the user's own rules beat this
  file's defaults), `studies_dir`. Read the header of the project's build.py.
- Project = the reel edited in this conversation unless the user names another. Reference = the link or file they
  give; a bare name ("in Sam's style") means an existing study of that creator (references/study-method.md, "Reuse
  first").
- A `<P>/work/style_<name>.py` that already exists is the starting point: continue it, do not start over.
- The project needs the STYLE plug-in in its build.py. `list_beats.py` (step 2) says whether it has it; adding it is a
  few lines (references/plugin-contract.md, last section).

## Hard rules
1. **Default untouched.** All style work lives in `<P>/work/style_<name>.py` and builds into its own folder
   (`OUTDIR=styles/<name>`). Never run `STYLE=` without `OUTDIR`: that overwrites the default's `index.html` (the
   demo's build.py refuses to; add the same guard when you add the plug-in to a project).
2. **New designs, same message.** Each beat keeps its words, its timing (`reel()` of the same source seconds, never
   hard-coded reel seconds) and its place in the frame. Look and motion come from the reference: one of its moves per
   beat, plus one payoff. Premium = one idea on screen at a time, clean in and out.
3. **Real brands look real.** Claude = the desktop app, Instagram = the native app in light mode, any other brand
   measured from a real capture (references/brand-ui.md). The creator's colours and motion go around the brand and
   onto its surface; its structure, marks, key colour, its fonts for its own words and its wording stay
   recognisable.
4. **Real data only.** Scraped numbers, photos and screenshots, with provenance; viewers are "yourname" with the
   default grey avatar; never invent comments, people, proof or numbers. A number roll starts and ends on real values.
5. **Readable on a phone.** No text under about 22 px at 1080 wide; numbers on proof cards BIG.
6. **Placement.** "Behind me" = behind the speaker's cutout (in projects that have one, such as `assets/subject.webm`;
   the hands pass in front). When the speaker points, the insert goes where they point. Everything stays in the
   Reels safe zone (at 1080x1920: top 220, nothing readable below y 1470, sides 35, right 100 from y 1155), except a
   sheet the user chose to hang from the top of the frame like Instagram's own sheets: it may start in the top band
   and must end above the speaker's eyes.
7. **The user's taste beats the reference.** config.json `avoid` and `house_rules` win over anything the reference
   does. Defaults until the user says otherwise: their caption fonts stay (only colours change); light text on
   footage keeps a soft shadow halo and never flips to dark ink over mixed backgrounds (dark text only on a solid
   card); the reference's colour grade is not copied; nothing that belongs to the creator is copied
   (references/study-method.md, "Never copied").
8. **Picture quality.** Render with PNG frame extraction and crf 14; if the footage comes out darker than the source,
   add a gamma lift (references/render-qa.md). Deliver a 1080x1920 phone copy under 30 MB (crf about 21), never a
   720p one.
9. **Preview first.** About 10 s (the hook plus the first restyled beat) before building everything; snapshot every
   beat and look at it before any render; listen to the final mix and check every suspected problem with a windowed
   transcript before changing anything.
10. **Safety and cost.** Never delete the user's files: keep every render; when something must go, move it to the
    Trash and say where. No em dashes in on-screen text (they read as written by AI). One HyperFrames render at a
    time. Ask before spending money: list paid runs and their cost first (more than a couple of Apify runs, any paid
    generation), and a new sound goes to the user for approval before it is mixed in. Never print API tokens. Never
    post anything.

## Workflow

### 1. Study the reference (references/study-method.md)
```bash
<PY> -I -B <SKILL>/scripts/study_ref.py "<reel link or file>" --out <STUDIES>/<creator>/r1
```
An Instagram link costs one Apify run (usually under one cent); `--dry-run` shows the plan without spending. The
first transcript downloads the Whisper model once (about 460 MB). Look at every contact sheet and every motion strip,
sample the graphics with `--region`, then write STYLE.md with its Vocabulary list (the creator's reusable moves, one
line each). Several reference reels: one `rN/` each; note which move comes from which.

### 2. List the beats
```bash
<PY> -I -B <SKILL>/scripts/list_beats.py <P>/build.py --json <P>/work/beats.json
```
It prints every overlay beat with its reel-second window, which beats `STYLE` can replace, and which constants a
PALETTE can reach. "STYLE plug-in: NOT FOUND": add it (references/plugin-contract.md, last section) and prove the
default `index.html` is byte-identical before and after.

### 3. Plan each beat, share the plan, keep going
One row per beat: when, what is said, what the default shows, which of the creator's moves it gets, which brand or
real data it carries, which layer (behind the speaker or in front). Post it to the user as a short table and keep
building; stop only for a real decision. Real data the plan needs (counts, profile numbers, tiles) gets scraped now,
with provenance (references/brand-ui.md).

### 4. Write the style module (references/plugin-contract.md)
```bash
cp <SKILL>/scripts/style_template.py <P>/work/style_<name>.py
```
Set `NAME`, a short `PREFIX`, `REF` colours from the study's palette.json and region samples, and `PALETTE` for the
captions. Write one function per restyled beat with the motion kit (`blur_in`, `blur_out`, `draw_x`, `draw_y`,
`draw_path`, `settle`, `roll`, `type_on`, `pop_in`, `slide_in`, `cue`); replace the example. One agent writes the
whole module so it stays one visual language; a sub-agent can build one section in its own copy of the project, or
do the data scraping.
```bash
<PY> -I -B <SKILL>/scripts/style_template.py --check <P>/work/style_<name>.py
```
The check reads the project's build.py (never runs it) and says which beats it accepts and what shape each returns.

### 5. Build into the variant folder, look at every beat, fix (references/render-qa.md, 1 and 2)
Lint with 0 errors, `SAFE=1` snapshots of every beat (with `--against` the default render when there is one), fix
until each beat passes the checklist in render-qa.md.

### 6. Send the ~10 s preview and wait for notes (references/render-qa.md, 3)

### 7. Build the rest, render, QA (references/render-qa.md, 4 and 5)

### 8. Compare and deliver (references/render-qa.md, 6)
```bash
<PY> -I -B <SKILL>/scripts/compare_versions.py <P>/renders/<default>.mp4 <P>/renders/<slug>-<name>.mp4 --beats <P>/work/beats.json --labels default,<name>
```
Send the phone copy and the compare sheet with one line per beat (what it became, which move), what stayed native,
the real numbers used and their source, and open questions. Open the files for the user (Mac `open`, Windows
`start`, Linux `xdg-open`).

### 9. Keep what they say
- Notes on the creator's style go into the study's STYLE.md ("Your direction").
- Notes on this reel go into the style module's docstring.
- A new brand's UI tokens go into `<STUDIES>/BRANDS.md` (references/brand-ui.md shows the format).
- A confirmed or changed default, or a new taste rule, goes into config.json (`house_rules` or `avoid`).

## Try it on the demo project
`<SKILL>/examples/demo-project` is a 13-second reel on placeholder footage (a test pattern, no person) with captions,
three overlay beats (hook cards and a steps card behind the speaker, an Instagram comment sheet in front), the STYLE
plug-in and one finished style module, `work/style_demo.py`. Use it to show a new user the whole loop, or as the
skeleton of a first project. Copy it out of the skill folder first, so skill updates never clash with their work:
```bash
cp -R <SKILL>/examples/demo-project <their work folder>/demo-project
cd <their work folder>/demo-project && python3 make_placeholder.py && python3 build.py
cd <their work folder>/demo-project && STYLE=demo OUTDIR=styles/demo python3 build.py
```
Then steps 2, 5, 7 and 8 work on it as written: list the beats, lint and snapshot both versions, render the default
(`index.html` in the project folder) and the style (`styles/demo`), and compare them beat by beat. To turn it into a
real project: put their edited footage in `assets/aroll.mp4` and the voice in `assets/voice.wav`, then rewrite
`segments.json`, the captions and the beats in build.py.

## Files
| File | What it is |
|---|---|
| `scripts/setup_skill.py` | first-run setup and the per-run check: tools, the skill's `.venv` from requirements.txt, HyperFrames 0.8.34 and its Chrome, the demo footage, optional yt-dlp and Apify token |
| `scripts/study_ref.py` | reference reel to study folder: download (Apify for Instagram, yt-dlp for YouTube, direct links, local files), 2 fps contact sheets, full frames, motion strips, cuts and pace, k-means palette and region samples, faster-whisper words. `--dry-run` spends nothing |
| `scripts/list_beats.py` | read-only beat inventory of a build.py or a style module: windows in source and reel seconds, plug-in status, PALETTE reach |
| `scripts/style_template.py` | the style module to copy: contract, motion kit, a tested example beat, stubs; `--check` tests any module against its project's build.py offline |
| `scripts/compare_versions.py` | default vs style, frame-exact from the renders: a sheet per beat or per jump cut (plus an optional reference row) and a side-by-side mp4 |
| `requirements.txt` | the exact Python packages the scripts were tested with |
| `references/study-method.md` | how to study a reference and write STYLE.md; translating the style to the user's taste |
| `references/plugin-contract.md` | the STYLE / OUTDIR / END / SAFE plug-in, beat return shapes, layers, `ns`, GSAP and HyperFrames gotchas, the variant folder, adding the plug-in to another project |
| `references/brand-ui.md` | Claude desktop and Instagram tokens, how to capture any other brand, real data and provenance rules |
| `references/render-qa.md` | build, snapshot, preview, render, QA, compare and deliver commands with the quality numbers |
| `references/worked-example.md` | a whole reel restyled beat by beat, and what to learn from it |
| `examples/demo-project/` | the demo reel: `build.py` with the plug-in, `make_placeholder.py`, `segments.json`, `work/style_demo.py` |

---
Built by [@tenfoldmarc](https://instagram.com/tenfoldmarc). Follow for daily AI automation builds. Real systems, not theory.
