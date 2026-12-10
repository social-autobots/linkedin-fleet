# Reel Style Match
### A Claude Code Skill by [@tenfoldmarc](https://www.instagram.com/tenfoldmarc)

See a creator whose reels look amazing and wonder what your reel would look like in their style? This skill builds
that version for you. You give Claude a reel you already edited and a reel from a creator you admire. Claude studies
the reference frame by frame (colours, fonts, how every graphic moves), then rebuilds every overlay and animation in
your reel in that style: brand-new designs, same words, same timing, same footage. Your original edit never changes.
You get both versions side by side and pick the look you like.

---

## What It Does

1. You give it a reel you already edited (a HyperFrames project, see Requirements) and a reference: an Instagram or
   YouTube link, or a video file.
2. It studies the reference: contact sheets of every frame, frame-by-frame motion strips, measured colours, cuts and
   the transcript. Then it writes a style guide with the creator's reusable moves.
3. It lists every overlay in your reel and plans a brand-new design for each one in that style, and shows you the plan.
4. It builds the new version in its own folder (your original stays untouched) and sends you a 10-second preview first.
5. After your notes it renders the full version and checks it: phone readability, Reels safe zones, cuts, sound.
6. You get a side-by-side comparison of both versions, beat by beat.

Real apps still look real (an Instagram comment sheet keeps Instagram's layout, blue buttons and badge), and every
number on screen stays real.

---

## Requirements

- A Mac, Linux, or Windows computer
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) installed and working
- A reel project whose overlays are built with [HyperFrames](https://www.npmjs.com/package/hyperframes) from a Python
  script called `build.py`. No project yet? The skill comes with a small demo project you can try first.
- Three free tools: ffmpeg, Python (3.11 to 3.14), and Node.js 22 or newer
- Optional: a free [Apify](https://apify.com) account, only if you want Instagram reels as references (Instagram
  blocks normal downloads; Apify gets them for well under one cent per reel). YouTube references need the free tool
  yt-dlp. Video files on your computer need nothing extra.

Don't worry about connecting these manually. The skill walks you through everything on first run.

---

## Install

No terminal needed.

### Step 1: Open Claude

Open the Claude Desktop app (or Claude Code, if you already use it).

### Step 2: Paste this message

Copy-paste this into the chat and hit Enter:

```
Install this skill for me: https://github.com/tenfoldmarc/reel-style-match-skill
```

Claude downloads the skill into your skills folder and tells you when it's ready. Takes a few seconds.

### Step 3: Run the skill

Type:

```
/reel-style-match
```

Hit Enter. On your first run, the skill walks you through any setup it needs. Just follow the prompts.

<details>
<summary>Prefer the terminal? Manual install</summary>

Open Terminal (Mac: `Command + Space`, type Terminal. Windows: `Win + R`, type cmd). Paste this one line and hit Enter:

```bash
git clone https://github.com/tenfoldmarc/reel-style-match-skill ~/.claude/skills/reel-style-match
```

Then type `claude` to open Claude Code and run `/reel-style-match`.
</details>

---

## Usage

**Restyle your reel after an Instagram reel you love:**
```
/reel-style-match make a version of my reel in this creator's style: https://www.instagram.com/reel/XXXXXXXXXXX/
```
Claude studies the reference, shows you a plan (one line per overlay: what it becomes), builds a 10-second preview
and waits for your notes. Then it renders the full version and sends you both versions side by side.

**Use a video file as the reference:**
```
/reel-style-match restyle all the animations in my reel like this video: ~/Downloads/reference.mp4
```

**See how it works first, on the demo:**
```
/reel-style-match show me how this works on the demo project
```
Claude builds the demo reel (a 13-second test video with three animated overlays), builds the same reel in a sample
style, renders both and shows you the comparison.

Everything runs on your computer for free. The only paid piece is optional: Instagram downloads through Apify, which
its free plan covers.

---

## Updating

Paste this into Claude:

```
Update the reel-style-match skill from https://github.com/tenfoldmarc/reel-style-match-skill
```

Or in Terminal: `cd ~/.claude/skills/reel-style-match && git pull`

---

## Built By

[@tenfoldmarc](https://www.instagram.com/tenfoldmarc). Follow for daily AI automation walkthroughs. Real systems, not theory.
