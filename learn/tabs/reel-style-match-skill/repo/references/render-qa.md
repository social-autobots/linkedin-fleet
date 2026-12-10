# Build, check, render, compare, deliver

Commands are written for Mac and Linux shells (on Windows, use the equivalents). Write every path out in full.
`<P>` = the project, `<V>` = `<P>/styles/<name>` (the variant folder, references/plugin-contract.md), `<PY>` = the
skill's Python, `<SKILL>` = the skill folder.

HyperFrames needs Node.js 22 or newer (`node --version`). When setup said a Node folder is not first on the PATH, put
`PATH="<that folder>:$PATH"` in front of every `npx` command (or run `nvm use 22` first). The CLI is pinned to
`hyperframes@0.8.34`, the version this skill is tested with: if it says a newer version exists, ignore it.

## 1. Build and lint
```bash
cd <P> && STYLE=<name> OUTDIR=styles/<name> python3 build.py
npx --yes hyperframes@0.8.34 lint <V>                 # 0 errors; read every warning (the demo has none)
<PY> -I -B <SKILL>/scripts/style_template.py --check <P>/work/style_<name>.py
```

## 2. Look at every beat before any render
```bash
cd <P> && SAFE=1 STYLE=<name> OUTDIR=styles/<name> python3 build.py
npx --yes hyperframes@0.8.34 snapshot <V> --at <t1>,<t2>,... --no-end --describe false -o <P>/snapshots/<name> --against <P>/renders/<default>.mp4
cd <P> && STYLE=<name> OUTDIR=styles/<name> python3 build.py          # rebuild WITHOUT the red guide
```
- `--describe false` keeps the snapshots on this computer (without it, HyperFrames sends frames to Gemini when a
  `GEMINI_API_KEY` is set).
- Times: two per beat from `list_beats.py` (reel windows): one mid-entrance, one fully built. Snapshots seek
  approximately at cuts; frame-exact proof comes from the render.
- `--against` saves the default render's frame at each time and a pair sheet: the style next to the default. Leave it
  out until a default render exists.
- Check each frame: it reads on a phone (nothing under about 22 px at 1080 wide; proof numbers BIG), the speaker's
  face is clear, beats meant to be "behind me" sit behind the cutout with the hands in front, inserts sit where the
  speaker points (look at a 3 fps strip of that line), nothing readable in the red zone except a sheet the user hangs
  from the top, real brands look like the real app, no em dashes, one idea on screen at a time. Fix and snapshot
  again until every beat passes.

## 3. Preview first (about 10 s), then wait
A new style is never built out in full before the user has seen a piece of it.
```bash
cd <P> && END=<s> STYLE=<name> OUTDIR=styles/<name> python3 build.py      # hook + first restyled beat, ending on a word
```
Render it like step 4 to `renders/<slug>-<name>-preview.mp4`, make the phone copy (step 5), send it, and wait for
notes. When the first restyled beat sits late in the reel, render up to its end with `END` and cut the window out of
the render with ffmpeg (`-ss <a> -to <b>`) instead of sending 30 s. A single section can also go first on its own,
built and previewed in its own copy of the project.

## 4. Render (one HyperFrames render at a time)
```bash
npx --yes hyperframes@0.8.34 render <V> -o <P>/renders/<slug>-<name>.mp4 --quality high --crf 14 --video-frame-format png -w 3
```
- PNG frame extraction is sharper than the default JPG but can darken video midtones (seen on one project: median
  luma 89 down to 76 at the same moment). Measure the same moment, with no overlay on screen, in the source footage
  and in the render (the number is the average brightness, 0 to 255):
  `ffmpeg -hide_banner -ss <t> -i <file> -frames:v 1 -vf signalstats,metadata=print:key=lavfi.signalstats.YAVG -f null - 2>&1 | grep YAVG`
  When the render is darker, give the footage layers an SVG gamma lift in build.py (an `feComponentTransfer` filter
  with a gamma exponent around .87 in the video's CSS `filter`), and keep it in the style version. The style keeps the
  project's own grade: the reference's grade is not copied unless the user asks.
- Renders are heavy: one at a time, and lower `-w` (workers, about 256 MB of memory each) on a small machine.

## 5. QA the render
```bash
<PY> -I -B <SKILL>/scripts/compare_versions.py <P>/renders/<default>.mp4 <P>/renders/<slug>-<name>.mp4 --cuts <P>/segments.json --labels default,<name>
ffmpeg -v error -y -i <P>/renders/<slug>-<name>.mp4 -frames:v 1 -q:v 2 <P>/renders/<slug>-<name>-cover.jpg
ffmpeg -v error -y -i <P>/renders/<slug>-<name>.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k <P>/renders/<slug>-<name>-final.mp4
ffmpeg -v error -y -i <P>/renders/<slug>-<name>-final.mp4 -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart <P>/renders/<slug>-<name>-phone.mp4
ffmpeg -hide_banner -i <P>/renders/<slug>-<name>-final.mp4 -af volumedetect -f null - 2>&1 | grep -E "max_volume|mean_volume"
```
- The cut sheet (`--cuts`): every after-cut frame shows the new shot cleanly, nothing left over from the beat before.
- Cover frame: the first frame is the grid cover; it must look settled, not mid-animation.
- Phone copy: 1080x1920, under 30 MB (raise crf to 22 or 23 if it is over). Never a 720p copy: it looks soft and
  pixelated on a phone.
- Listen to the final mix: doubled or clipped words, cues louder than the voice, cues on the wrong moment, gaps. A
  connected tool that can listen to audio is a useful second opinion, never proof: check every suspected problem
  with a windowed transcript before changing anything:
  `<PY> -I -B <SKILL>/scripts/study_ref.py <P>/renders/<slug>-<name>-final.mp4 --out <new scratch folder> --steps tx --start <a> --end <b>`
  The style version shares the default's voice track, so new problems come from its cues.
- Sound: well under one cue per second, quieter than the voice, no sparkle, ping or chime (they read cheap). A new
  sound goes to the user as a plain numbered file for approval before it is mixed in.

## 6. Compare and deliver
```bash
<PY> -I -B <SKILL>/scripts/compare_versions.py <P>/renders/<default>.mp4 <P>/renders/<slug>-<name>.mp4 --beats <P>/work/beats.json --labels default,<name> --out <P>/renders/<slug>-<name>-compare.jpg --video <P>/renders/<slug>-<name>-sbs.mp4
```
(`beats.json` from `list_beats.py <P>/build.py --json <P>/work/beats.json`; `--video` is optional.) For your own
check, add `--reference <STUDIES>/<creator>/rN/reel.mp4 --ref-at ...` to put the creator's matching moments in a third
row; that sheet is for judging the style, never for anything that gets posted.

Send the user the style version's phone copy, the compare sheet (or the side-by-side mp4), and a short plain message:
one line per beat (what it became, which of the creator's moves it uses), what stayed native (brand UI, their
captions, their grade), the real numbers used and where they came from, open questions. Keep every version in
`renders/`. Never post.
