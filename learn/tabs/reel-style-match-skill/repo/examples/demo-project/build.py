#!/usr/bin/env python3
"""Demo reel project for reel-style-match: placeholder footage, captions and three overlay beats.

It has the shape the skill expects from a reel project. One generator, build.py, writes a HyperFrames composition
(index.html) from the cut list (segments.json), the captions and one function per overlay beat. It has the STYLE
plug-in, so a style module (work/style_<name>.py) can replace any beat without touching the default version.

  python3 make_placeholder.py                       makes the placeholder footage in assets/ (once; setup does it)
  python3 build.py                                  writes index.html, the default version
  STYLE=demo OUTDIR=styles/demo python3 build.py    writes the style version into styles/demo/index.html
  SAFE=1                                            draws the Reels safe zone in red (snapshots only, never render it)
  END=<s>                                           cuts the composition at <s> seconds (a preview)

The footage is a test pattern; it stands in for a talking-head clip. The words it "says" (source seconds of the raw
clip; 6.00 to 7.00 was cut out as dead air, so everything after it plays one second earlier in the reel):
  0.00  "Stop writing one hook. Write THREE. Same video, three different OPENINGS."
  7.00  "Post all three, keep the one that WINS. Comment HOOKS and I'll send the checklist."

Beats (what STYLE=<name> can replace; the layer is decided here in build(), never by the style):
  hooks()  -> (list of html, tweens, sfx)   three hook cards, right column, behind the speaker
  steps()  -> (html, tweens, sfx)           the "test" card, left column, behind the speaker
  cta()    -> (html, tweens, sfx)           an Instagram comment sheet, in front of the speaker
  Captions are not a beat: a style changes them through PALETTE and CSS only.

What a style module gets as `ns` (this module's globals at build time): reel(), DUR, FPS, the palette constants
(MAIN PAY PAPER INK ACC SHADOW FONT), HOOKS, STEPS, CTA_WORD, HANDLE, the Instagram tokens (IG_BLUE IG_TEXT IG_GREY
IG_LINE IG_BTN IG_SHEET), DEFAULT_AV and SEND_ICON. Contract: <skill>/references/plugin-contract.md.
"""
import json
import os
import shutil
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)                  # every path below is relative to the project folder

# ------------------------------------------------------------------ the default look (a style's PALETTE can change these)
MAIN, PAY = '#FFFFFF', '#8EC5FF'                           # caption words, payoff words
PAPER, INK, ACC = '#F4F1EA', '#1C1F24', '#2D6CDF'          # cards: surface, text, accent
SHADOW = '0 3px 9px rgba(12,10,9,.55),0 0 35px rgba(12,10,9,.45),0 0 76px rgba(12,10,9,.30)'   # soft halo for light text
FONT = "system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"

# ------------------------------------------------------------------ STYLE plug-in (reel-style-match)
# STYLE=<name> loads work/style_<name>.py: its PALETTE (applied right here, so only the constants above can change),
# its CSS (appended last) and every beat function it defines (swapped in at the bottom of this file).
if os.environ.get('STYLE') and not os.environ.get('OUTDIR'):
    sys.exit('STYLE needs OUTDIR (for example OUTDIR=styles/' + os.environ['STYLE'] + '): without it the style '
             'version would overwrite this folder\'s index.html, which is the default version.')
STYLE_MOD = None
if os.environ.get('STYLE'):
    import importlib.util
    _sspec = importlib.util.spec_from_file_location('style_alt', f'work/style_{os.environ["STYLE"]}.py')
    STYLE_MOD = importlib.util.module_from_spec(_sspec)
    _sspec.loader.exec_module(STYLE_MOD)
    globals().update(getattr(STYLE_MOD, 'PALETTE', {}))

# ------------------------------------------------------------------ timing
SEGS = json.load(open('segments.json'))
FPS = 30
FULL = max(s['frame'] / FPS + s['src_out'] - s['src_in'] for s in SEGS)
DUR = min(FULL, float(os.environ.get('END', FULL)))


def reel(t):
    """source second of the raw clip -> reel second (a time inside a cut-out gap snaps to the next kept piece)"""
    nxt = None
    for s in SEGS:
        if s['src_in'] - 1e-3 <= t <= s['src_out'] + 1e-3:
            return s['frame'] / FPS + (t - s['src_in'])
        if s['src_in'] > t and (nxt is None or s['src_in'] < nxt['src_in']):
            nxt = s
    return nxt['frame'] / FPS if nxt else FULL


# ------------------------------------------------------------------ content shared with any style (same words)
HOOKS = ['Stop writing one hook.', 'Same video, new opening.', 'Three shots at going viral.']
STEPS = ['One video', 'Three openings', 'Keep the winner']
CTA_WORD = 'HOOKS'
HANDLE = 'yourhandle'           # the creator's Instagram handle (the skill's config.json has the real one)

# Instagram app, light mode (references/brand-ui.md)
IG_BLUE, IG_TEXT, IG_GREY, IG_LINE, IG_BTN, IG_SHEET = '#0095F6', '#000000', '#737373', '#DBDBDB', '#EFEFEF', '#FFFFFF'
DEFAULT_AV = ('<svg class="igav" viewBox="0 0 40 40"><circle cx="20" cy="20" r="20" fill="#C7C7C7"/>'
              '<circle cx="20" cy="15.5" r="7" fill="#FFFFFF"/><path d="M6.6 34.6c2.6-6.3 7.6-9.5 13.4-9.5s10.8 3.2 '
              '13.4 9.5A19.9 19.9 0 0 1 20 40a19.9 19.9 0 0 1-13.4-5.4z" fill="#FFFFFF"/></svg>')
SEND_ICON = (f'<svg class="igsend" viewBox="0 0 40 40"><circle cx="20" cy="20" r="20" fill="{IG_BLUE}"/>'
             '<path d="M20 29V12M13 18.5l7-7 7 7" fill="none" stroke="#FFFFFF" stroke-width="3.4" '
             'stroke-linecap="round" stroke-linejoin="round"/></svg>')

# sound cues: (cue, reel seconds, volume); cue = a file name in SFX_DIR without its extension
SFX_DIR, SFX_GAIN = 'assets/sfx', 1.0

# captions in SOURCE seconds: (line start, line end, [(word time, word, payoff), ...])
G = [
    (0.00, 1.45, [(0.08, 'Stop', False), (0.36, 'writing', False), (0.74, 'one', False), (0.98, 'hook.', False)]),
    (1.45, 2.95, [(1.52, 'Write', False), (1.98, 'THREE.', True)]),
    (2.95, 5.98, [(3.02, 'Same', False), (3.30, 'video,', False), (3.86, 'three', False), (4.18, 'different', False),
                  (4.78, 'OPENINGS.', True)]),
    (7.00, 8.85, [(7.06, 'Post', False), (7.38, 'all', False), (7.62, 'three,', False)]),
    (8.85, 10.95, [(8.92, 'keep', False), (9.18, 'the', False), (9.36, 'one', False), (9.62, 'that', False),
                   (9.98, 'WINS.', True)]),
    (10.95, 14.00, [(11.04, 'Comment', False), (11.62, 'HOOKS', True), (12.20, 'and', False), (12.36, "I'll", False),
                    (12.56, 'send', False), (12.78, 'the', False), (12.96, 'checklist.', False)]),
]


def captions():
    """word-by-word captions, one line at a time (not a replaceable beat)"""
    html, tw = [], []
    for n, (a, b, words) in enumerate(G):
        t0, t1 = reel(a), min(reel(b), DUR)
        spans = []
        for k, (t, word, pay) in enumerate(words):
            wid = f'c{n}w{k}'
            spans.append(f'<span id="{wid}" class="w{" pay" if pay else ""}">{word}</span>')
            tw.append(f"gsap.set('#{wid}',{{autoAlpha:0,y:14,filter:'blur(8px)'}});")
            tw.append(f"tl.to('#{wid}',{{autoAlpha:1,y:0,filter:'blur(0px)',duration:.32,ease:'power3.out'}},{reel(t):.3f});")
        html.append(f'<div id="cap{n}" class="cap">{" ".join(spans)}</div>')
        if t0 <= .001:
            tw.append(f"gsap.set('#cap{n}',{{autoAlpha:1}});")         # on screen from frame 0: set outside the timeline
        else:
            tw.append(f"gsap.set('#cap{n}',{{autoAlpha:0}});")
            tw.append(f"tl.set('#cap{n}',{{autoAlpha:1}},{t0:.3f});")
        tw.append(f"tl.set('#cap{n}',{{autoAlpha:0}},{t1:.3f});")
    return html, tw


# ------------------------------------------------------------------ beats (default look)
def hooks():
    """three hook cards stack in the right column on 'Write THREE', behind the speaker, gone at the jump cut"""
    a, b = reel(1.52), reel(5.98)
    cards, tw = [], []
    for k, (t, text) in enumerate(zip((reel(1.52), reel(1.98), reel(2.30)), HOOKS)):
        cid = f'hk{k}'
        cards.append(f'<div id="{cid}" class="hk" style="left:640px;top:{400 + k * 180}px">'
                     f'<b>Hook {"ABC"[k]}</b><span>{text}</span></div>')
        tw += [f"gsap.set('#{cid}',{{autoAlpha:0,y:36,scale:.94}});",
               f"tl.to('#{cid}',{{autoAlpha:1,y:0,scale:1,duration:.42,ease:'power3.out'}},{t:.3f});"]
    tw.append(f"tl.to('.hk',{{autoAlpha:0,y:-18,duration:.2,ease:'power2.in'}},{b - .2:.3f});")
    return cards, tw, [('tick', a, .25)]


def steps():
    """the test card in the left column: one row per step as it is said, a check on 'WINS'"""
    a, b = reel(7.06), reel(10.95)
    at = (reel(7.06), reel(7.62), reel(8.92))
    wins = reel(9.98)
    rows = ''.join(f'<div id="st{k}" class="str"><i>{k + 1}</i>{s}</div>' for k, s in enumerate(STEPS))
    check = ('<svg id="stk" class="stk" viewBox="0 0 48 48"><path d="M10 25l9 9 19-20" fill="none" '
             f'stroke="{ACC}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    html = f'<div id="st" class="stc" style="left:60px;top:420px"><div class="stt">The test</div>{rows}{check}</div>'
    tw = [f"gsap.set('#st',{{autoAlpha:0,x:-40}});",
          f"tl.to('#st',{{autoAlpha:1,x:0,duration:.4,ease:'power3.out'}},{a - .08:.3f});"]
    for k, t in enumerate(at):
        tw += [f"gsap.set('#st{k}',{{autoAlpha:0,x:-24}});",
               f"tl.to('#st{k}',{{autoAlpha:1,x:0,duration:.34,ease:'power3.out'}},{t:.3f});"]
    tw += [f"gsap.set('#stk',{{autoAlpha:0,scale:.4}});",
           f"tl.to('#stk',{{autoAlpha:1,scale:1,duration:.36,ease:'back.out(2)'}},{wins:.3f});",
           f"tl.to('#st',{{autoAlpha:0,x:-30,duration:.2,ease:'power2.in'}},{b - .2:.3f});"]
    return html, tw, [('tick', wins, .25)]


def cta():
    """an Instagram comment sheet floats in at the top, in front of the speaker; the comment word types itself and
    the send button is tapped on 'checklist'"""
    a, word, sent = reel(11.04), reel(11.62), reel(12.96)
    letters = ''.join(f'<span id="ctl{k}" class="ctl">{ch}</span>' for k, ch in enumerate(CTA_WORD))
    html = (f'<div id="ct" class="igs" style="left:60px;top:240px;width:960px">'
            f'<div class="iggrab"></div><div class="igtitle">Comments</div><div class="igline"></div>'
            f'<div class="igcomp">{DEFAULT_AV}<div class="igfield"><span id="ctph" class="igph">Add a comment for {HANDLE}</span>'
            f'<span id="ctw" class="igtyped">{letters}</span></div><div id="ctsend">{SEND_ICON}</div></div></div>')
    step = .07
    tw = [f"gsap.set('#ct',{{autoAlpha:0,y:-120}});",
          f"tl.to('#ct',{{autoAlpha:1,y:0,duration:.45,ease:'power3.out'}},{a - .1:.3f});",
          f"gsap.set('.ctl',{{display:'none'}});",
          f"tl.set('#ctph',{{display:'none'}},{word:.3f});"]
    tw += [f"tl.set('#ctl{k}',{{display:'inline'}},{word + k * step:.3f});" for k in range(len(CTA_WORD))]
    tw += [f"gsap.set('#ctsend',{{autoAlpha:0,scale:.5}});",
           f"tl.to('#ctsend',{{autoAlpha:1,scale:1,duration:.3,ease:'back.out(2)'}},{word + len(CTA_WORD) * step:.3f});",
           f"tl.to('#ctsend',{{scale:.84,duration:.09,yoyo:true,repeat:1,ease:'power1.inOut'}},{sent:.3f});"]
    return html, tw, [('tick', a, .2)]


# ------------------------------------------------------------------ sound
def media_len(path, fallback=.5):
    probe = shutil.which('ffprobe')
    if not probe:
        return fallback
    r = subprocess.run([probe, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return fallback


def audio(cues):
    out, missing = [], set()
    for k, (name, t, vol) in enumerate(sorted(cues, key=lambda c: c[1])):
        if t >= DUR - .05:
            continue
        src = next((f'{SFX_DIR}/{name}{ext}' for ext in ('.mp3', '.wav', '.m4a')
                    if os.path.exists(f'{SFX_DIR}/{name}{ext}')), None)
        if not src:
            missing.add(name)
            continue
        d = min(media_len(src), DUR - t)
        out.append(f'  <audio id="sfx{k}" src="{src}" data-start="{t:.3f}" data-duration="{d:.3f}" '
                   f'data-track-index="{50 + k}" data-volume="{vol * SFX_GAIN:.3f}"></audio>')
    if missing:
        print(f'note: no sound file in {SFX_DIR}/ for cue(s) {", ".join(sorted(missing))}: skipped')
    return out


# ------------------------------------------------------------------ CSS (after the PALETTE line, so a style's colours land here)
CSS = f'''
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;font-family:{FONT}}}
.full{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
#bgv{{z-index:0}}
#behind{{position:absolute;inset:0;z-index:2}}
#cutwrap{{position:absolute;inset:0;z-index:4}}
#front{{position:absolute;inset:0;z-index:6}}

/* captions */
.cap{{position:absolute;left:100px;right:100px;top:1190px;z-index:9;display:flex;flex-wrap:wrap;justify-content:center;
  align-items:baseline;gap:4px 16px;text-align:center}}
.w{{display:inline-block;font:700 58px/1.12 {FONT};color:{MAIN};text-shadow:{SHADOW}}}
.w.pay{{font-weight:800;font-size:76px;color:{PAY}}}

/* hook cards */
.hk{{position:absolute;width:360px;height:150px;border-radius:22px;background:{PAPER};color:{INK};padding:22px 26px;
  box-shadow:0 22px 44px rgba(10,14,18,.42),0 4px 10px rgba(10,14,18,.25)}}
.hk b{{display:block;font:800 24px/1 {FONT};letter-spacing:.12em;text-transform:uppercase;color:{ACC}}}
.hk span{{display:block;margin-top:14px;font:700 32px/1.14 {FONT}}}

/* test card */
.stc{{position:absolute;width:520px;padding:30px 34px 34px;border-radius:26px;background:{PAPER};color:{INK};
  box-shadow:0 22px 44px rgba(10,14,18,.42),0 4px 10px rgba(10,14,18,.25)}}
.stt{{font:800 24px/1 {FONT};letter-spacing:.14em;text-transform:uppercase;color:{ACC};margin-bottom:22px}}
.str{{display:flex;align-items:center;gap:18px;font:700 40px/1.2 {FONT};padding:12px 0}}
.str i{{font-style:normal;display:grid;place-items:center;width:52px;height:52px;border-radius:50%;background:{ACC};
  color:#FFFFFF;font:800 28px/1 {FONT}}}
.stk{{position:absolute;right:34px;bottom:30px;width:72px;height:72px}}

/* Instagram comment sheet (light mode tokens, references/brand-ui.md) */
.igs{{position:absolute;background:{IG_SHEET};color:{IG_TEXT};border-radius:36px;padding:18px 0 30px;
  box-shadow:0 26px 60px rgba(0,0,0,.35)}}
.iggrab{{width:80px;height:9px;border-radius:5px;background:#C7C7C7;margin:0 auto}}
.igtitle{{text-align:center;font:600 30px/1 {FONT};margin-top:24px}}
.igline{{height:1.5px;background:{IG_LINE};margin-top:26px}}
.igcomp{{display:flex;align-items:center;gap:20px;margin:28px 30px 0}}
.igav{{width:64px;height:64px;flex:none}}
.igfield{{flex:1;height:76px;border:1.5px solid {IG_LINE};border-radius:40px;display:flex;align-items:center;padding:0 28px;
  font:500 28px/1 {FONT}}}
.igph{{color:{IG_GREY}}}
.igtyped{{font-weight:600;color:{IG_TEXT}}}
.igsend{{width:64px;height:64px;display:block}}
'''

SAFE_GUIDE = ('<div style="position:absolute;inset:0;z-index:99;pointer-events:none">'
              '<div style="position:absolute;left:0;right:0;top:0;height:220px;background:rgba(255,0,0,.28)"></div>'
              '<div style="position:absolute;left:0;right:0;top:1470px;bottom:0;background:rgba(255,0,0,.28)"></div>'
              '<div style="position:absolute;left:0;width:35px;top:220px;height:1250px;background:rgba(255,0,0,.28)"></div>'
              '<div style="position:absolute;right:0;width:35px;top:220px;height:935px;background:rgba(255,0,0,.28)"></div>'
              '<div style="position:absolute;right:0;width:100px;top:1155px;height:315px;background:rgba(255,0,0,.28)"></div></div>')


def build():
    c_html, c_tw = captions()
    h_html, h_tw, h_sfx = hooks()          # called through their global names, so a style's versions run here
    s_html, s_tw, s_sfx = steps()
    t_html, t_tw, t_sfx = cta()
    nl = '\n'
    cut = ('' if not os.path.exists('assets/subject.webm') else          # the speaker cut out, when the project has one
           f'<div id="cutwrap"><video id="cut" class="full" src="assets/subject.webm" muted playsinline data-start="0" '
           f'data-media-start="0" data-duration="{DUR:.3f}" data-track-index="1"></video></div>')
    tweens = h_tw + s_tw + t_tw + c_tw
    return f'''<!doctype html>
<html lang="en" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}{STYLE_CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.3f}" data-width="1080" data-height="1920">
  <audio id="bga" src="assets/voice.wav" data-start="0" data-media-start="0" data-duration="{DUR:.3f}" data-track-index="2" data-volume="1"></audio>
{nl.join(audio(h_sfx + s_sfx + t_sfx))}
  <video id="bgv" class="full" src="assets/aroll.mp4" muted playsinline data-start="0" data-media-start="0" data-duration="{DUR:.3f}" data-track-index="0"></video>
  <div id="behind">
{nl.join(h_html)}
{s_html}
  </div>
  {cut}
  <div id="front">
{t_html}
  </div>
{nl.join(c_html)}
{SAFE_GUIDE if os.environ.get('SAFE') else ''}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{nl.join(tweens)}
tl.set({{}}, {{}}, {DUR:.3f});
window.__timelines["main"] = tl;
</script>
</body>
</html>
'''


def variant_folder(out):
    """styles/<name>: its own index.html, the project's assets through a link, the same HyperFrames config"""
    os.makedirs(out, exist_ok=True)
    link = os.path.join(out, 'assets')
    if not os.path.lexists(link):
        try:
            os.symlink(os.path.relpath(os.path.join(here, 'assets'), os.path.abspath(out)), link, target_is_directory=True)
        except (OSError, NotImplementedError):
            shutil.copytree('assets', link)          # no symlinks allowed (some Windows setups): a copy works too
            print(f'note: copied assets/ into {link}; build again after you change the assets')
    for f in ('hyperframes.json', 'package.json'):
        if os.path.exists(f) and not os.path.exists(os.path.join(out, f)):
            shutil.copy2(f, os.path.join(out, f))


# ------------------------------------------------------------------ swap in the style's beats, then write
if not os.path.exists('assets/aroll.mp4'):
    print('note: assets/aroll.mp4 is missing. Make the placeholder footage first: python3 make_placeholder.py')
STYLE_CSS = ''
if STYLE_MOD:
    for _name in ('hooks', 'steps', 'cta'):                  # every beat a style may replace
        if hasattr(STYLE_MOD, _name):
            globals()[_name] = (lambda f: (lambda: f(globals())))(getattr(STYLE_MOD, _name))
    STYLE_CSS = getattr(STYLE_MOD, 'CSS', '')
OUT = os.environ.get('OUTDIR', '.')
if OUT != '.':
    variant_folder(OUT)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(build())
print(f'wrote {os.path.join(OUT, "index.html")} ({DUR:.2f} s{", style " + os.environ["STYLE"] if STYLE_MOD else ""})')
