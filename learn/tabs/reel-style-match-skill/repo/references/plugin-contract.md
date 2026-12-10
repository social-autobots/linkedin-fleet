# The build.py plug-in: how a style module reaches every beat

The skill works on reel projects where one Python script, `build.py`, writes the HyperFrames composition
(`index.html`): the footage, the captions and one function per overlay beat. The style version never edits the
default beats. build.py loads a separate module that replaces them. `examples/demo-project/build.py` is a small,
complete example; the last section of this file shows how to add the same plug-in to any other project.

## Switches (the demo's; projects can add their own)

| Env var | Effect |
|---|---|
| `STYLE=<name>` | loads `work/style_<name>.py`: its `PALETTE`, its `CSS`, and every beat function it defines |
| `OUTDIR=<dir>` | writes `index.html` into `<dir>` instead of the project root, so the default composition stays untouched (the demo also prepares the folder: an `assets` link and the two config files) |
| `END=<s>` | cuts the composition at `<s>` seconds (the preview) |
| `SAFE=1` | draws the Reels safe zone in red (snapshots only; never render with it) |

Projects often add more (a cutout switch, a grade or gamma-lift value, a switch that swaps one section only).
`<PY> -I -B <SKILL>/scripts/list_beats.py <P>/build.py` prints every switch a build.py reads, the beats STYLE can
replace with their reel-second windows, and which constants PALETTE can reach.

## What a style module defines

```python
PALETTE = dict(MAIN=..., PAY=..., PAPER=..., INK=..., ACC=...)   # optional
CSS = '...'                                                        # optional, appended last
def steps(ns): ...                                                 # any beat build.py lets you replace
```

- **PALETTE** is applied with `globals().update()` right after the module loads, before build.py writes its CSS.
  Only constants build.py assigns ABOVE that line take effect. In the demo that is `MAIN PAY` (caption colours),
  `PAPER INK ACC` (card colours of the default beats), `SHADOW` and `FONT`. Everything below the line (`HANDLE`, the
  Instagram tokens, `SFX_DIR`, ...) is set by build.py afterwards and silently wins: change those inside your own
  beat function or in CSS. Captions are not a replaceable beat: they take the style through PALETTE and CSS only.
- **CSS** goes after build.py's CSS inside the same `<style>`. Prefix every id and class with a short style prefix
  (`dm-` in the demo style) so nothing collides with the default beats.
- **Beat functions** take `ns` (build.py's globals at build time) and return the same shape as build.py's own beat:

| Beat (demo) | Returns | Layer (decided by build(), not by the module) |
|---|---|---|
| `hooks` | `(list of html, tweens, sfx)` | behind the speaker |
| `steps` | `(html string, tweens, sfx)` | behind the speaker |
| `cta` | `(html string, tweens, sfx)` | in front of the speaker |

  In another project, `style_template.py --check <P>/work/style_<name>.py` reads its build.py and says which shape
  each beat needs. `tweens` are JS lines run once at load: `gsap.set(...)` for the opening state, `tl.to / tl.fromTo /
  tl.set(..., <reel seconds>)` on the paused master timeline `tl`. `sfx` is a list of `(cue, reel seconds, volume)`;
  the demo's `audio()` looks for `assets/sfx/<cue>.mp3`, `.wav` or `.m4a` and skips a cue with no file (it prints a
  note). Return `('', [], [])` (or `([], [], [])` for a list beat) to drop a beat from the style version.
  A beat cannot move itself between layers. When the user wants a beat in front of or behind the speaker, change
  build()'s layers in the project (that changes the default too, so say so).

### What `ns` offers (demo)
`reel(src_s)` (source second of the raw clip to reel second; ALWAYS use it, never hard-code reel seconds, so a re-cut
moves every beat with the words), `DUR`, `FPS`, the palette constants, `HOOKS STEPS CTA_WORD` (the words on screen),
`HANDLE`, `IG_BLUE IG_TEXT IG_GREY IG_LINE IG_BTN IG_SHEET` (Instagram light mode), `DEFAULT_AV` (Instagram's default
grey avatar) and `SEND_ICON` (its round blue send button). Read them with `ns['NAME']`. Paths are relative to the
project (build.py `chdir`s there), so `open('segments.json')` works; put the style's own assets in `assets/<name>/`.

### Reusing a section module
Some projects build one section first: a restyled app scene, say, previewed on its own through a one-section switch
before the whole reel. The style module loads that file by path and returns it as its beat:
```python
import importlib.util
import os
_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('section_for_style', os.path.join(_HERE, 'section_<name>.py'))
_sec = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_sec)
def app_scene(ns): return _sec.app_scene(ns)
CSS = _sec.CSS + '...'
```

## Fonts, media, timing gotchas (HyperFrames and GSAP)
- Fonts: a project that ships its own fonts loads them from `assets/fonts/fonts.css`, and only faces declared there
  render. A new face needs its woff2 in `assets/fonts/` and an `@font-face` line; openly licensed faces only (Google
  Fonts, Fontsource). The demo uses a system font stack (`system-ui`, Helvetica Neue, Arial, `sans-serif`) to stay
  small; HyperFrames 0.8.34 fetched Inter for it in testing, but when a look depends on an exact face, ship that face
  in `assets/fonts/`.
- New `<video>` / `<img>` clips need `data-start` and `data-duration` (videos also `muted playsinline`,
  `data-media-start`). `data-track-index` is only a Studio lane; keep each beat's media in its own block of numbers so
  Studio stays readable (demo: 0 to 2 base, 50 and up sound cues; give a style's new media 80 and up). Two
  overlapping `<audio>` on one index raise a lint warning.
- Set every opening state with `gsap.set(...)` outside the timeline. Two `tl.set` on one element at t=0 resolve to
  the wrong state on frame 0 (the cover frame).
- `autoAlpha:1` overrides a CSS `opacity`: put a low opacity on an inner element or tween to the target opacity.
- Never tween `letterSpacing` (lint rejects it; use `scaleX`). CSS `@keyframes` do not play in the renderer and
  `-webkit-mask-image` does not survive it: animate with GSAP, bake alpha into a VP9 webm.
- Tweens on one element must not overlap in time on the same property (lint: `overlapping_gsap_tweens`): end one
  before the next starts.
- A later `tl.fromTo` on an element that already has a state needs `immediateRender:false`.
- An entrance that should land ON a jump cut: the cut time is `frame / fps - .002` (from segments.json), else the set
  fires a frame late.
- Deterministic only: no `Math.random()`, no `Date`, no timers. A "random" look is a fixed list of values.
- Textures are made, not lifted: CSS gradients or a generated grain image, never pixels cropped out of the reference
  creator's video.

## The variant folder (build the style without touching the default)
The demo's build.py makes it when `OUTDIR` is set. In a project without that helper:
```bash
mkdir -p <P>/styles/<name>
ln -s ../../assets <P>/styles/<name>/assets
cp <P>/hyperframes.json <P>/package.json <P>/styles/<name>/
cd <P> && STYLE=<name> OUTDIR=styles/<name> python3 build.py
```
(Windows without symlink rights: copy the assets folder instead of linking it, and copy it again after the assets
change.) Lint, snapshot and render point at `styles/<name>`; renders still go to `<P>/renders/`. Keep `index.html`
the only HTML with `data-composition-id` in that folder: a test copy next to it is a lint error
(`multiple_root_compositions`, duplicate audio at render). Never run `STYLE=<name>` without `OUTDIR`: it overwrites
the project's own `index.html`, which is the default version.

When the default changes later (the user's notes on the default edit), beats the style does NOT replace follow
automatically. Beats it DOES replace keep their own copy of placement and timing: re-read the changed default beat and
carry the change over.

## Adding the plug-in to a project that does not have it
`list_beats.py` says "STYLE plug-in: NOT FOUND". Put this right AFTER the palette constants and BEFORE the CSS string
and the beat functions:
```python
if os.environ.get('STYLE') and not os.environ.get('OUTDIR'):
    sys.exit('STYLE needs OUTDIR (styles/<name>): without it the default index.html would be overwritten')
STYLE_MOD = None
if os.environ.get('STYLE'):
    import importlib.util
    _sspec = importlib.util.spec_from_file_location('style_alt', f'work/style_{os.environ["STYLE"]}.py')
    STYLE_MOD = importlib.util.module_from_spec(_sspec)
    _sspec.loader.exec_module(STYLE_MOD)
    globals().update(getattr(STYLE_MOD, 'PALETTE', {}))
```
and this right before index.html is written, listing that project's overlay beat functions:
```python
STYLE_CSS = ''
if STYLE_MOD:
    for _name in ('cards', 'odometer', 'photo'):          # this project's beats
        if hasattr(STYLE_MOD, _name):
            globals()[_name] = (lambda f: (lambda: f(globals())))(getattr(STYLE_MOD, _name))
    STYLE_CSS = getattr(STYLE_MOD, 'CSS', '')
open(os.path.join(os.environ.get('OUTDIR', '.'), 'index.html'), 'w').write(build())
```
then add `{STYLE_CSS}` after the project's CSS inside `<style>` in build()'s template (and `import sys` at the top if
it is not there). Requirements: build() must call each beat through its global name at call time (a list of function
objects made earlier at module level would keep the old functions), and the project must `chdir` to its own folder
(the demo does `os.chdir(here)`).
Prove the default did not change: `cp index.html work/index_before.html` before the edit, rebuild without STYLE after
it, and `cmp index.html work/index_before.html` must print nothing (Windows: `fc /b`).
