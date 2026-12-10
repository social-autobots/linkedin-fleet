"""Style module template (reel-style-match). Copy it to <project>/work/style_<name>.py, then replace the example.

Build the style version into its own folder (the default index.html is never touched; references/plugin-contract.md,
"The variant folder"):
    cd <project> && STYLE=<name> OUTDIR=styles/<name> python3 build.py
Check a module's shape without building (standard library only, runs with any python3):
    python3 style_template.py --check [<project>/work/style_<name>.py]
When the module sits in <project>/work/, the check also reads <project>/build.py (with ast, never runs it) to learn
which beats STYLE may replace, which shape each one returns and which PALETTE keys can take effect.

Contract with build.py (the demo project's; references/plugin-contract.md has the general one):
  PALETTE   dict, applied with globals().update() before build.py writes its CSS. Only constants build.py assigns
            ABOVE that line take effect (list_beats.py prints them; in the demo: MAIN PAY = caption colours,
            PAPER INK ACC = card colours, SHADOW, FONT). Captions keep the creator's caption fonts by default and only
            take colours.
  CSS       string appended after build.py's CSS. Prefix every id and class with PREFIX so nothing collides.
  <beat>(ns) one function per overlay beat you restyle; ns = build.py's globals (reel(), HOOKS, STEPS, HANDLE, ...).
            Return the same shape as build.py's own beat (--check tells you):
              hooks              -> (list of html strings, tweens, sfx)
              steps, cta         -> (one html string, tweens, sfx)
            tweens: JS lines. gsap.set(...) = state at load (frame 0); tl.to/fromTo/set(..., <reel seconds>).
            sfx: (cue, reel seconds, volume); the cue is a sound file in the project (demo: assets/sfx/<cue>.wav).
            A new sound goes to the user for approval before it is used.
  A beat you do not define keeps the default. Return ('', [], []) (or ([], [], []) for a list beat) to drop one.
  The layer is build.py's: in the demo, hooks and steps sit behind the speaker and cta in front. A beat cannot move
  itself in front of or behind the speaker.

Rules every beat follows (SKILL.md): a new design in the reference's look and motion, with the same words and timing
as the default beat; real brands keep their real UI structure and marks; real numbers only (a roll may pass blurred
in-between values but starts and ends on real ones); text >= 22 px; nothing readable outside the Reels safe zone
(top 220, y < 1470, sides 35, right 100 from y 1155) unless the user chose a sheet that hangs from the top; no em
dashes on screen; no @keyframes (GSAP only); never tween letterSpacing (lint rejects it, use scaleX).
"""
import sys

NAME = 'tpl'          # the style's slug: work/style_<NAME>.py, STYLE=<NAME>
PREFIX = 'tp'         # every id and class this module writes starts with PREFIX + '-'

# The reference's colours, measured with study_ref.py (palette.json or a --region sample), never guessed.
# Example values only: replace them with your reference's.
REF = dict(
    white='#FFFDFA',        # type white (the light end)
    tint='#E8C9B8',         # incoming-word tint, settles to white or the accent
    paper='#E9E4DA',        # card surface
    ink='#1E1D1B',          # card text
    accent='#8C2F28',       # the accent (one use per beat at most)
)
HAIR = 'rgba(255,250,244,.66)'         # hairline drawn over footage
HAIR_FAINT = 'rgba(255,250,244,.42)'
SOFT = '0 3px 9px rgba(12,10,9,.55),0 0 35px rgba(12,10,9,.45),0 0 76px rgba(12,10,9,.30)'   # soft halo for light text
FONT = "system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"   # a face the project loads (assets/fonts/fonts.css)

# Caption and card colours for this version. Leave a key out to keep the default.
PALETTE = dict(
    # MAIN=REF['white'], PAY=REF['tint'],
    # PAPER=REF['paper'], INK=REF['ink'], ACC=REF['accent'],
)


# ------------------------------------------------------------------ motion kit (each returns a list of JS lines)
def blur_in(sel, t, d=.5, dy=8, blur=10, x=0, ease='power3.out'):
    """arrive out of a blur (a common word and label move)"""
    return [f"gsap.set('{sel}',{{autoAlpha:0,filter:'blur({blur}px)',y:{dy},x:{x}}});",
            f"tl.to('{sel}',{{autoAlpha:1,filter:'blur(0px)',y:0,x:0,duration:{d},ease:'{ease}'}},{t:.3f});"]


def blur_out(sel, t, d=.24, dy=-22):
    """leave into a blur; fully gone at t (put t on the next jump cut or the end of the line)"""
    return [f"tl.to('{sel}',{{autoAlpha:0,filter:'blur(10px)',y:{dy},duration:{d},ease:'power2.in'}},{t - d:.3f});",
            f"tl.set('{sel}',{{autoAlpha:0}},{t:.3f});"]


def pop_in(sel, t, d=.42, scale=.7, rot=0, ease='back.out(1.6)'):
    """scale up with a little overshoot (a pop-style reference)"""
    return [f"gsap.set('{sel}',{{autoAlpha:0,scale:{scale},rotation:{rot * 2}}});",
            f"tl.to('{sel}',{{autoAlpha:1,scale:1,rotation:{rot},duration:{d},ease:'{ease}'}},{t:.3f});"]


def slide_in(sel, t, frm='right', dist=80, d=.45, ease='power3.out'):
    """come in from one side (a slide-style reference)"""
    axis, sign = {'right': ('x', 1), 'left': ('x', -1), 'up': ('y', -1), 'down': ('y', 1)}[frm]
    return [f"gsap.set('{sel}',{{autoAlpha:0,{axis}:{sign * dist}}});",
            f"tl.to('{sel}',{{autoAlpha:1,{axis}:0,duration:{d},ease:'{ease}'}},{t:.3f});"]


def draw_x(sel, t, d=.5, origin='0% 50%', ease='power2.inOut'):
    """a horizontal hairline or bar drawn on"""
    return [f"gsap.set('{sel}',{{scaleX:0,transformOrigin:'{origin}'}});",
            f"tl.to('{sel}',{{scaleX:1,duration:{d},ease:'{ease}'}},{t:.3f});"]


def draw_y(sel, t, d=.5, origin='50% 100%', ease='power2.inOut'):
    """a vertical hairline drawn on (default: grows up from its foot)"""
    return [f"gsap.set('{sel}',{{scaleY:0,transformOrigin:'{origin}'}});",
            f"tl.to('{sel}',{{scaleY:1,duration:{d},ease:'{ease}'}},{t:.3f});"]


def draw_path(sel, t, d=.55, ease='power2.inOut'):
    """an SVG <path pathLength="1"> drawn on (circles, underlines, checks, arrows)"""
    return [f"gsap.set('{sel}',{{strokeDasharray:1,strokeDashoffset:1}});",
            f"tl.to('{sel}',{{strokeDashoffset:0,duration:{d},ease:'{ease}'}},{t:.3f});"]


def settle(sel, t, start, final, d=.6):
    """text lands in a tint, then settles to its final colour"""
    return [f"gsap.set('{sel}',{{color:'{start}'}});",
            f"tl.to('{sel}',{{color:'{final}',duration:{d},ease:'power1.inOut'}},{t:.3f});"]


def type_on(ids, t0, t1):
    """characters shown one by one between t0 and t1 (ids = the span id of each character, in order)"""
    n = max(len(ids), 1)
    return ([f"gsap.set('{','.join('#' + i for i in ids)}',{{display:'none'}});"] +
            [f"tl.set('#{i}',{{display:'inline'}},{t0 + (t1 - t0) * k / n:.3f});" for k, i in enumerate(ids)])


def roll(rid, values, t, step=.14):
    """number roll: stacked spans swap through `values` with a blur, the last one stays.
    values[0] and values[-1] must be REAL numbers (scraped with provenance, or said in the line); the ones in
    between are motion only, blurred and on screen for `step` seconds each. Returns (html, tweens)."""
    html = ''.join(f'<span id="{rid}-{k}" class="{PREFIX}-rv">{v}</span>' for k, v in enumerate(values))
    tw = [f"gsap.set('#{rid} .{PREFIX}-rv',{{autoAlpha:0}});",
          f"tl.fromTo('#{rid}-0',{{autoAlpha:0,yPercent:30,filter:'blur(8px)'}},{{autoAlpha:1,yPercent:0,filter:'blur(0px)',"
          f"duration:.25,ease:'power2.out',immediateRender:false}},{t:.3f});"]
    for k in range(1, len(values)):
        at, last = t + .28 + (k - 1) * step, k == len(values) - 1
        tw += [f"tl.to('#{rid}-{k - 1}',{{autoAlpha:0,yPercent:-45,filter:'blur(9px)',duration:{min(step, .16):.2f},ease:'power1.in'}},{at:.3f});",
               f"tl.fromTo('#{rid}-{k}',{{autoAlpha:0,yPercent:45,filter:'blur(9px)'}},{{autoAlpha:1,yPercent:0,"
               f"filter:'blur({0 if last else 5}px)',duration:{.42 if last else max(step - .02, .04):.2f},"
               f"ease:'{'power3.out' if last else 'none'}',immediateRender:false}},{at + .02:.3f});"]
    return f'<span id="{rid}" class="{PREFIX}-roll">{html}</span>', tw


def cue(name, t, vol):
    """a sound cue for build.py's audio(): quieter than the voice, well under one cue per second"""
    return (name, round(t, 3), vol)


# ------------------------------------------------------------------ EXAMPLE beat (replace with your reference's moves)
def steps(ns):
    """EXAMPLE for the demo project's steps beat ('Post all three, keep the one that WINS'), in a generic
    hairline-diagram language: a thin L axis draws on in the left column, each step blurs in on its word in the tint
    and settles to white, a count rolls x1 to x3 on 'three', a hand-drawn check draws on 'WINS', and the whole layer
    leaves into a blur at the end of the line. Same words, timing and spot as the default beat; new look and motion."""
    reel, rows = ns['reel'], ns['STEPS']
    a, b = reel(7.06), reel(10.95)                    # in and out, source seconds (the same as the default beat)
    at = (reel(7.06), reel(7.62), reel(8.92))         # each step on its word
    three, wins = reel(7.62), reel(9.98)
    p = PREFIX
    x0, y0, w, h = 70, 400, 520, 380                  # left column, behind the speaker, inside the safe zone
    count, count_tw = roll(f'{p}-n', ['×1', '×2', '×3'], three)   # 1 video -> 3 openings, both said
    html = (f'<div id="{p}-st" class="{p}-layer">'
            f'<div id="{p}-ay" class="{p}-hairv" style="left:{x0}px;top:{y0}px;height:{h}px"></div>'
            f'<div id="{p}-ax" class="{p}-hair" style="left:{x0}px;top:{y0 + h}px;width:{w}px"></div>'
            f'<div id="{p}-lab" class="{p}-label" style="left:{x0 + 30}px;top:{y0 + 8}px">The test</div>'
            + ''.join(f'<div id="{p}-r{k}" class="{p}-row" style="left:{x0 + 30}px;top:{y0 + 74 + k * 92}px">{s}</div>'
                      for k, s in enumerate(rows)) +
            f'<div class="{p}-big" style="left:{x0 + w - 170}px;top:{y0 + 140}px">{count}</div>'
            f'<svg class="{p}-chk" viewBox="0 0 120 80" style="left:{x0 + w - 150}px;top:{y0 + h - 110}px">'
            f'<path id="{p}-ck" pathLength="1" d="M8 44 C 20 52, 32 64, 42 74 C 60 46, 84 20, 112 6"/></svg>'
            f'</div>')
    tw = [f"gsap.set('#{p}-st',{{autoAlpha:1}});"]
    tw += draw_y(f'#{p}-ay', a - .1) + draw_x(f'#{p}-ax', a + .05)
    tw += blur_in(f'#{p}-lab', a)
    for k, t in enumerate(at):
        tw += blur_in(f'#{p}-r{k}', t) + settle(f'#{p}-r{k}', t, REF['tint'], REF['white'])
    tw += count_tw
    tw += draw_path(f'#{p}-ck', wins, d=.45)
    tw += blur_out(f'#{p}-st', b)
    return html, tw, [cue('tick', a, .25), cue('tick', wins, .2)]


# Stubs for the demo's other beats (a real project has its own beat names: list_beats.py prints them).
# Uncomment, rename and fill in what you restyle.
# def hooks(ns):  return [html, ...], tweens, sfx     # three hook cards behind the speaker (a LIST beat); words: ns['HOOKS']
# def cta(ns):    return html, tweens, sfx            # Instagram comment sheet, in front: keep IG's structure and marks


CSS = f'''
/* {NAME} style ({PREFIX}-) */
.{PREFIX}-layer{{position:absolute;inset:0;pointer-events:none}}
.{PREFIX}-hair{{position:absolute;height:2px;background:{HAIR}}}
.{PREFIX}-hairv{{position:absolute;width:2px;background:{HAIR}}}
.{PREFIX}-label{{position:absolute;font:700 24px/1 {FONT};letter-spacing:.2em;text-transform:uppercase;
  color:{REF['white']};text-shadow:{SOFT};white-space:nowrap}}
.{PREFIX}-row{{position:absolute;font:700 46px/1.1 {FONT};color:{REF['white']};text-shadow:{SOFT};white-space:nowrap}}
.{PREFIX}-big{{position:absolute;font:800 96px/1 {FONT};color:{REF['white']};text-shadow:{SOFT}}}
.{PREFIX}-chk{{position:absolute;width:120px;height:80px;overflow:visible}}
.{PREFIX}-chk path{{fill:none;stroke:{REF['tint']};stroke-width:7;stroke-linecap:round;stroke-linejoin:round}}
.{PREFIX}-roll{{position:relative;display:inline-block;min-width:1.6em;height:1em}}
.{PREFIX}-rv{{position:absolute;right:0;top:0;white-space:nowrap}}
'''


# ------------------------------------------------------------------ --check: shape test without running build.py
KIT = {'blur_in', 'blur_out', 'pop_in', 'slide_in', 'draw_x', 'draw_y', 'draw_path', 'settle', 'type_on', 'roll', 'cue'}


def _fake_ns():
    """harmless stand-ins for the names the demo project's build.py offers (enough to call a beat and look at it)"""
    return dict(reel=(lambda t: float(t)), DUR=13.0, FPS=30,
                MAIN='#FFFFFF', PAY='#8EC5FF', PAPER='#F4F1EA', INK='#1C1F24', ACC='#2D6CDF', SHADOW=SOFT, FONT=FONT,
                HOOKS=['Hook one.', 'Hook two.', 'Hook three.'], STEPS=['One video', 'Three openings', 'Keep the winner'],
                CTA_WORD='HOOKS', HANDLE='yourhandle',
                IG_BLUE='#0095F6', IG_TEXT='#000000', IG_GREY='#737373', IG_LINE='#DBDBDB', IG_BTN='#EFEFEF',
                IG_SHEET='#FFFFFF', DEFAULT_AV='<svg class="igav"></svg>', SEND_ICON='<svg class="igsend"></svg>')


def _kind(v):
    """'list' or 'html' for an expression that builds a beat's first return value, None when unclear"""
    import ast
    if isinstance(v, (ast.List, ast.ListComp)):
        return 'list'
    if isinstance(v, ast.JoinedStr) or (isinstance(v, ast.Constant) and isinstance(v.value, str)):
        return 'html'
    if isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute) and v.func.attr == 'join':
        return 'html'
    if isinstance(v, ast.BinOp) and isinstance(v.op, ast.Add):
        return _kind(v.left) or _kind(v.right)
    return None


def _shape(fn):
    """the shape a build.py beat returns ('list' or 'html'), from its own return statements"""
    import ast
    nested = {id(x) for d in ast.walk(fn) if isinstance(d, (ast.FunctionDef, ast.Lambda)) and d is not fn
              for x in ast.walk(d)}
    kinds = {}
    for n in ast.walk(fn):
        if id(n) in nested or not isinstance(n, ast.Assign):
            continue
        for t in n.targets:
            pairs = [(t, n.value)]
            if isinstance(t, ast.Tuple) and isinstance(n.value, ast.Tuple) and len(t.elts) == len(n.value.elts):
                pairs = list(zip(t.elts, n.value.elts))
            for tgt, val in pairs:
                k = _kind(val)
                if isinstance(tgt, ast.Name) and k:
                    kinds.setdefault(tgt.id, set()).add(k)
    for n in ast.walk(fn):
        if id(n) in nested or not isinstance(n, ast.Return) or not isinstance(n.value, ast.Tuple):
            continue
        if len(n.value.elts) != 3:
            continue
        first = n.value.elts[0]
        k = _kind(first)
        if k:
            return k
        if isinstance(first, ast.Name) and len(kinds.get(first.id, ())) == 1:
            return next(iter(kinds[first.id]))
    return None


def _project_info(build_py):
    """what the project's build.py says, read with ast (never run): the beats STYLE may replace, each default beat's
    return shape, the constants a PALETTE can reach and the sound folder"""
    import ast
    tree = ast.parse(open(build_py, encoding='utf-8').read(), filename=build_py)
    override, palette_line, sfx_dir = [], None, 'assets/sfx'
    for n in ast.walk(tree):
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'update'
                and isinstance(n.func.value, ast.Call) and isinstance(n.func.value.func, ast.Name)
                and n.func.value.func.id == 'globals' and n.args and 'PALETTE' in ast.dump(n.args[0])):
            palette_line = n.lineno
        if isinstance(n, ast.For) and isinstance(n.iter, (ast.Tuple, ast.List)) and n.iter.elts and all(
                isinstance(e, ast.Constant) and isinstance(e.value, str) for e in n.iter.elts):
            if 'globals' in ast.dump(ast.Module(body=n.body, type_ignores=[])):
                override = [e.value for e in n.iter.elts]
    reach = set()
    for st in tree.body:
        if not isinstance(st, ast.Assign):
            continue
        for t in st.targets:
            pairs = [(t, st.value)]
            if isinstance(t, ast.Tuple) and isinstance(st.value, ast.Tuple) and len(t.elts) == len(st.value.elts):
                pairs = list(zip(t.elts, st.value.elts))
            for tgt, val in pairs:
                if not isinstance(tgt, ast.Name):
                    continue
                if palette_line and st.lineno < palette_line and tgt.id.isupper():
                    reach.add(tgt.id)
                if tgt.id == 'SFX_DIR' and isinstance(val, ast.Constant) and isinstance(val.value, str):
                    sfx_dir = val.value
    shapes = {st.name: _shape(st) for st in tree.body if isinstance(st, ast.FunctionDef)}
    return dict(override=override, palette_line=palette_line, reach=reach, shapes=shapes, sfx_dir=sfx_dir)


def _check(path):
    import importlib.util
    import inspect
    import os
    import re
    sys.dont_write_bytecode = True          # never leave a __pycache__ next to the module under check
    path = os.path.abspath(path)
    spec = importlib.util.spec_from_file_location('style_under_check', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    problems, notes = [], []

    folder = os.path.dirname(path)
    project = os.path.dirname(folder) if os.path.basename(folder) == 'work' else None
    build_py = os.path.join(project, 'build.py') if project else None
    info = _project_info(build_py) if build_py and os.path.isfile(build_py) else None
    if info:
        print(f'project: {project} (build.py read, not run)')
        if not info['override']:
            problems.append('build.py has no STYLE plug-in (no override list): add it first, references/plugin-contract.md')
    else:
        print('project: none found next to this module (generic check; put the module in <project>/work/ to check it '
              'against that build.py)')

    pal = getattr(mod, 'PALETTE', {})
    if not isinstance(pal, dict):
        problems.append('PALETTE is not a dict')
        pal = {}
    elif any(not (isinstance(k, str) and k.isupper()) for k in pal):
        problems.append('PALETTE keys must be build.py constant names (upper case)')
    if info and info['palette_line']:
        lost = [k for k in pal if k not in info['reach']]
        if lost:
            notes.append(f'PALETTE key(s) {", ".join(lost)} are not constants build.py sets above its PALETTE line, so they '
                         'change nothing (list_beats.py shows the ones that work); change them in a beat or in CSS')
    css = getattr(mod, 'CSS', '')
    if not isinstance(css, str):
        problems.append('CSS is not a string')
        css = ''
    if '@keyframes' in css:
        problems.append('CSS has @keyframes: they do not play in the renderer, animate with GSAP')
    for m in re.finditer(r'font(?:-size)?:\s*(?:\d{3}\s+)?(\d+(?:\.\d+)?)px', css):
        if float(m.group(1)) < 22:
            notes.append(f'CSS text size {m.group(1)}px is under 22 px (unreadable on a phone): {m.group(0)}')

    fns = [n for n, f in vars(mod).items() if inspect.isfunction(f) and f.__module__ == mod.__name__
           and not n.startswith('_') and n not in KIT and list(inspect.signature(f).parameters)[:1] == ['ns']]
    if info and info['override']:
        ignored = [n for n in fns if n not in info['override']]
        if ignored:
            notes.append(f'{", ".join(ignored)}: not in build.py\'s override list ({", ".join(info["override"])}), so '
                         'build.py will not use it')
        beats = [n for n in fns if n in info['override']]
    else:
        beats = fns
    if not beats:
        notes.append('no beat functions defined (only PALETTE / CSS change)')

    sfx_dir = os.path.join(project, info['sfx_dir']) if info else None
    pref = getattr(mod, 'PREFIX', None)
    ns = _fake_ns()
    for b in beats:
        try:
            out = getattr(mod, b)(ns)
        except KeyError as e:
            notes.append(f'{b}: needs ns[{e}] which the offline check does not fake; build with build.py to test it')
            continue
        except (OSError, ValueError, TypeError, IndexError, AttributeError) as e:
            notes.append(f'{b}: could not run offline ({type(e).__name__}: {e}); build with build.py to test it')
            continue
        if not (isinstance(out, tuple) and len(out) == 3):
            problems.append(f'{b}: must return (html, tweens, sfx)')
            continue
        html, tw, sfx = out
        want = info['shapes'].get(b) if info else None
        if not (isinstance(html, str) or (isinstance(html, list) and all(isinstance(x, str) for x in html))):
            problems.append(f'{b}: html must be one string or a list of strings')
        elif want == 'list' and not isinstance(html, list):
            problems.append(f'{b}: build.py\'s {b}() returns a LIST of html strings; return a list too')
        elif want == 'html' and not isinstance(html, str):
            problems.append(f'{b}: build.py\'s {b}() returns ONE html string; return one string too')
        elif info and want is None and b in info['override']:
            notes.append(f'{b}: could not tell from build.py whether it returns a list or one string; build to test it')
        text = ''.join(html) if isinstance(html, list) else str(html)
        if chr(0x2014) in text or chr(0x2013) in text:
            problems.append(f'{b}: em or en dash in on-screen text (house style: they read as written by AI)')
        if not all(isinstance(x, str) for x in tw):
            problems.append(f'{b}: tweens must be strings of JS')
        if any('letterSpacing' in x for x in tw):
            problems.append(f'{b}: tweens letterSpacing (lint rejects it; use scaleX)')
        for s in sfx:
            if not (isinstance(s, tuple) and len(s) == 3 and isinstance(s[0], str)):
                problems.append(f'{b}: sfx item {s!r} is not (cue, t, volume)')
                continue
            if any(w in s[0].lower() for w in ('sparkle', 'chime', 'ping')):
                notes.append(f'{b}: cue "{s[0]}": sparkle, ping and chime sounds read cheap (default house style)')
            if sfx_dir and not any(os.path.exists(os.path.join(sfx_dir, s[0] + ext)) for ext in ('.mp3', '.wav', '.m4a')):
                notes.append(f'{b}: cue "{s[0]}" has no sound file in {sfx_dir}; add one the user approved, or the build '
                             'skips or fails on it')
            if not 0 < float(s[2]) <= .6:
                notes.append(f'{b}: cue volume {s[2]} (keep cues quiet, about .2 to .45)')
        if pref:
            ids = re.findall(r'\bid="([^"]+)"', text)
            stray = [i for i in ids if not i.startswith(pref + '-')]
            if stray:
                notes.append(f'{b}: ids without the "{pref}-" prefix: {", ".join(stray[:6])}')
        for m in re.finditer(r'font-size:\s*(\d+(?:\.\d+)?)px', text):
            if float(m.group(1)) < 22:
                notes.append(f'{b}: inline text size {m.group(1)}px is under 22 px')
        print(f'  {b}: {"list of " + str(len(html)) if isinstance(html, list) else "html"} ({len(text)} chars), '
              f'{len(tw)} tween lines, {len(sfx)} cues')
    print(f'checked {path}: beats {", ".join(beats) or "none"}; PALETTE keys {", ".join(pal) or "none"}')
    for n in notes:
        print('  note:', n)
    for p_ in problems:
        print('  PROBLEM:', p_)
    print('result:', 'PROBLEMS FOUND' if problems else 'ok')
    return 1 if problems else 0


if __name__ == '__main__':
    args = sys.argv[1:]
    if not args or args[0] in ('-h', '--help'):
        print(__doc__.strip())
        sys.exit(0)
    if args[0] == '--check':
        sys.exit(_check(args[1] if len(args) > 1 else __file__))
    print('unknown option; use --help or --check [path]')
    sys.exit(2)
