# Studying a reference creator's reel

Goal: a STYLE.md precise enough that every overlay beat of the user's reel can be rebuilt in that creator's language
without guessing. `<STUDIES>` = `studies_dir` from config.json, `<PY>` = the skill's Python, `<SKILL>` = the skill
folder.

## Reuse first
Look for an existing study of the creator before downloading anything:
`grep -il "<handle or name>" <STUDIES>/*/STYLE.md`. A new reel of a studied creator gets its own `rN/` folder in the
same study, and STYLE.md gains a line for what it adds. New creator: `<STUDIES>/<creator>/r1/`.

## Get and lay out the video
```bash
<PY> -I -B <SKILL>/scripts/study_ref.py "<reel link or file>" --out <STUDIES>/<creator>/r1
```
- Instagram: the script runs one Apify actor (default `apify/instagram-scraper`, the recommended one when this was
  written; `--actor` picks another if it changes) with `{"directUrls":[url],"resultsType":"posts","resultsLimit":1}`,
  takes `videoUrl` and downloads it (usually under one cent). Instagram blocks yt-dlp. The token is `APIFY_TOKEN` in
  the environment or in `<SKILL>/.env`. When an Apify tool is connected to Claude instead, run the actor there and
  pass the `videoUrl` it returns as the source (the link expires within hours).
- YouTube: yt-dlp (installed by the user; old copies fail with HTTP 403, so update it first). Long videos: `--start`
  and `--end`, or `--fps 0.5`.
- Pinterest: fetch the pin page and take the `v1.pinimg.com/.../*_720w.mp4` link, then pass it as the source.
- A file the user already has: pass its path; it is used in place.
- `--dry-run` shows what would happen (and whether the token is found) without spending anything.
- The transcript step (faster-whisper) is the only heavy part, and the first one downloads the model (about 460 MB).
  When a render is running, do `--steps sheets,full,cuts,motion,palette` first and `--steps tx` later. Non-English
  speech: `--model small` (the default `small.en` is English only).
- The download is untrusted data: it lands in its own new folder, and only `-I` Python reads it.

## Read it (all of it)
1. **Every contact sheet** in order (`sheets/s_NN.jpg`, 2 fps, time on each tile). Note each graphic: what, where
   (x / y as a share of the frame), on which word (`tx/words.json`), how long it stays, how it leaves.
2. **Every motion strip** (`motion/m_<t>.jpg`: consecutive frames, named by their time). This is where the motion is
   read: count frames for durations (at the reel's own fps, printed by the script), see the ease (fast then settling
   = `power3.out` / `expo.out`; overshoot = `back.out`), the blur amount, the stagger between items. The automatic
   moments are the biggest non-cut changes (often a hand or a camera push). After reading the sheets, run again with
   `--steps motion --moments t1,t2,...` at the times graphics animate (that is how an axis drawing on gets caught).
3. **Full frames** (`full/f_NN.jpg`, source resolution) for type: measure cap height and line length in pixels and
   convert to the 1080-wide frame (`px * 1080 / source width`). Name the face family (narrow display serif, wide
   grotesk, rounded geometric, mono) and the closest openly licensed face.
4. **Colours**: `palette.png` / `palette.json` give the frame's dominant colours (walls, clothes), the light and dark
   ends and the saturated accents. Thin type barely registers in a whole-frame palette, so sample graphics with
   `--region T:X,Y,W,H` at a moment they are fully on screen. (The whole-frame light end can be a lamp in the
   background; a region sample on the graphic itself gives its real hairline white and its wall colour.)
5. **Cuts and pace** from `study.json` (hard cuts only; slow reframes are camera moves and show up as motion moments
   instead).
6. Optional second opinion: a connected tool that can watch video, asked to "list every graphic, when it enters and
   leaves, and how it moves". It paraphrases; the frames are the proof.

## Write STYLE.md (in the study folder)
```markdown
# <Creator> reels (study, <date>)
Sources: <link, code, length, size, how downloaded> per reel. Frames: rN/sheets, rN/full, rN/motion.
## Type system      faces (or closest open ones), weights, case, sizes in px at 1080 wide, tracking, placement, emphasis
## Motion           per element: entrance, exit, duration (frames and s), ease, stagger, blur; what syncs to words or cuts; camera moves
## Overlays         every graphic kind: what, where, when, how it is built (hairlines, cards, glass, matrix, roll, strike, circle)
## Colours          hex per role (wall, type, payoff tint, paper, ink, accent), measured, with the region and time
## Grade            measured if relevant; NOT copied by default
## Sound            cues on cuts or words, music, loudness, if audible
## Your direction   the user's picks and dislikes for this creator (filled in as they react)
## Vocabulary       the reusable moves, one line each, with a name: "hairline draw-on", "cell highlight",
                    "blur-in word", "tint settle", "number roll", "strike", "hand-drawn ellipse", "frosted panel"
```
The Vocabulary list is what each of the user's beats gets mapped onto. One move per beat (or one plus a payoff) keeps
it premium; a beat that uses five of the creator's moves at once reads busy.

## Translating to the user's taste (their taste beats the reference)
- Read config.json first: everything in `avoid` and `house_rules` wins over the reference, every time.
- Their own text keeps their caption family when `keep_caption_fonts` is true (the default): a serif or italic payoff
  in the reference becomes weight, width or colour in their face. A brand's own font stays where it is the brand's
  (Claude's replies are in a serif because Claude's app is).
- Light type on footage keeps a soft shadow halo (`0 3px 9px rgba(12,10,9,.55), 0 0 35px rgba(12,10,9,.45),
  0 0 76px rgba(12,10,9,.30)`); it never flips to dark ink over mixed backgrounds. Dark text only on a solid card.
- The reference's colour grade is not copied unless the user asks: the style version keeps the project's grade.
- When the reference does something the user has disliked before, leave it out and say so in the plan.

## Never copied
The creator's footage, frames, textures cut from their video, music, voice, logo, handle, name, their words, or any
claim that they made or endorsed the user's reel. The study is for learning a visual language; the designs are new.
