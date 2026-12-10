"""A sample style for the demo project, made from scripts/style_template.py (STYLE=demo).

"demo" stands in for a reference creator's look, as a study's STYLE.md would describe it: warm paper cards with
charcoal ink and one brick accent, a peach tint on every incoming word that settles to white, cream hairlines drawn
on, words and labels arriving out of a blur, a hand-drawn ellipse around the one word that matters, calm negative
space. Its Vocabulary (one move per beat, plus one payoff):
  hooks  "frame draw-on + cell highlight": an L frame draws on, three hairline cells blur in one per hook, the
         newest cell fills with the tint and hands it on
  steps  "hairline diagram + number roll + hand-drawn check" (the template's example beat)
  cta    "paper sheet + hand-drawn ellipse": Instagram's comment sheet keeps its structure, its blue send button and
         its wording, while its surface takes the style's paper and ink (the skill's default for brand surfaces);
         a brick ellipse circles the typed comment word

Build:  cd <demo project> && STYLE=demo OUTDIR=styles/demo python3 build.py
Check:  python3 <skill>/scripts/style_template.py --check <demo project>/work/style_demo.py
"""

NAME = 'demo'
PREFIX = 'dm'

REF = dict(white='#FFFDFA', tint='#E8C9B8', paper='#E9E4DA', ink='#1E1D1B', accent='#8C2F28', rule='#CFC7B8')
HAIR = 'rgba(255,250,244,.66)'
HAIR_FAINT = 'rgba(255,250,244,.42)'
SOFT = '0 3px 9px rgba(12,10,9,.55),0 0 35px rgba(12,10,9,.45),0 0 76px rgba(12,10,9,.30)'
FONT = "system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"

# captions keep the project's caption font and motion and take the style's colours
PALETTE = dict(MAIN=REF['white'], PAY=REF['tint'], PAPER=REF['paper'], INK=REF['ink'], ACC=REF['accent'])


# ------------------------------------------------------------------ motion kit (from style_template.py)
def blur_in(sel, t, d=.5, dy=8, blur=10, x=0, ease='power3.out'):
    return [f"gsap.set('{sel}',{{autoAlpha:0,filter:'blur({blur}px)',y:{dy},x:{x}}});",
            f"tl.to('{sel}',{{autoAlpha:1,filter:'blur(0px)',y:0,x:0,duration:{d},ease:'{ease}'}},{t:.3f});"]


def blur_out(sel, t, d=.24, dy=-22):
    return [f"tl.to('{sel}',{{autoAlpha:0,filter:'blur(10px)',y:{dy},duration:{d},ease:'power2.in'}},{t - d:.3f});",
            f"tl.set('{sel}',{{autoAlpha:0}},{t:.3f});"]


def draw_x(sel, t, d=.5, origin='0% 50%', ease='power2.inOut'):
    return [f"gsap.set('{sel}',{{scaleX:0,transformOrigin:'{origin}'}});",
            f"tl.to('{sel}',{{scaleX:1,duration:{d},ease:'{ease}'}},{t:.3f});"]


def draw_y(sel, t, d=.5, origin='50% 100%', ease='power2.inOut'):
    return [f"gsap.set('{sel}',{{scaleY:0,transformOrigin:'{origin}'}});",
            f"tl.to('{sel}',{{scaleY:1,duration:{d},ease:'{ease}'}},{t:.3f});"]


def draw_path(sel, t, d=.55, ease='power2.inOut'):
    return [f"gsap.set('{sel}',{{strokeDasharray:1,strokeDashoffset:1}});",
            f"tl.to('{sel}',{{strokeDashoffset:0,duration:{d},ease:'{ease}'}},{t:.3f});"]


def settle(sel, t, start, final, d=.6):
    return [f"gsap.set('{sel}',{{color:'{start}'}});",
            f"tl.to('{sel}',{{color:'{final}',duration:{d},ease:'power1.inOut'}},{t:.3f});"]


def roll(rid, values, t, step=.14):
    """values[0] and values[-1] are real (said in the line); the ones between are blurred motion only"""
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
    return (name, round(t, 3), vol)


# ------------------------------------------------------------------ beats
def hooks(ns):
    """'Write THREE': an L frame draws on in the right column, three hairline cells blur in one per hook (same times
    and words as the default cards), the newest cell fills with the tint and hands it on; all leave into a blur on
    the jump cut"""
    reel = ns['reel']
    a, b = reel(1.52), reel(5.98)
    times = (reel(1.52), reel(1.98), reel(2.30))
    p = PREFIX
    x0, y0 = 620, 380
    frame = (f'<div id="{p}-hk" class="{p}-layer">'
             f'<div id="{p}-hy" class="{p}-hairv" style="left:{x0}px;top:{y0}px;height:540px"></div>'
             f'<div id="{p}-hx" class="{p}-hair" style="left:{x0}px;top:{y0 + 540}px;width:400px"></div></div>')
    cells = [f'<div id="{p}-c{k}" class="{p}-cell" style="left:{x0 + 28}px;top:{y0 + 12 + k * 176}px">'
             f'<div id="{p}-cf{k}" class="{p}-fill"></div><b>Hook {"ABC"[k]}</b><span>{text}</span></div>'
             for k, text in enumerate(ns['HOOKS'])]
    tw = draw_y(f'#{p}-hy', a - .12) + draw_x(f'#{p}-hx', a)
    for k, t in enumerate(times):
        tw += blur_in(f'#{p}-c{k}', t, d=.45)
        tw += [f"gsap.set('#{p}-cf{k}',{{autoAlpha:0}});",
               f"tl.to('#{p}-cf{k}',{{autoAlpha:1,duration:.18,ease:'power1.out'}},{t + .05:.3f});"]
        if k + 1 < len(times):                     # the highlight moves on to the next hook
            tw.append(f"tl.to('#{p}-cf{k}',{{autoAlpha:0,duration:.3,ease:'power1.inOut'}},{times[k + 1]:.3f});")
    tw.append(f"tl.to('#{p}-cf{len(times) - 1}',{{autoAlpha:0,duration:.5,ease:'power1.inOut'}},{times[-1] + .9:.3f});")
    for k in range(len(times)):
        tw += blur_out(f'#{p}-c{k}', b)
    tw += blur_out(f'#{p}-hk', b)
    return [frame] + cells, tw, [cue('tick', a, .22)]


def steps(ns):
    """'Post all three, keep the one that WINS': a thin L axis draws on in the left column, each step blurs in on its
    word in the tint and settles to white, a count rolls x1 to x3 on 'three', a hand-drawn check draws on 'WINS'"""
    reel, rows = ns['reel'], ns['STEPS']
    a, b = reel(7.06), reel(10.95)
    at = (reel(7.06), reel(7.62), reel(8.92))
    three, wins = reel(7.62), reel(9.98)
    p = PREFIX
    x0, y0, w, h = 70, 400, 520, 380
    count, count_tw = roll(f'{p}-n', ['×1', '×2', '×3'], three)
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


def cta(ns):
    """'Comment HOOKS': Instagram's comment sheet in the style's paper and ink (structure, wording, the blue send
    button and the default avatar stay Instagram's), arriving out of a blur; the word types itself, a brick ellipse
    is drawn around it, and the send button is tapped on 'checklist'"""
    reel = ns['reel']
    a, word, sent = reel(11.04), reel(11.62), reel(12.96)
    p = PREFIX
    letters = ''.join(f'<span id="{p}-l{k}" class="{p}-ltr">{ch}</span>' for k, ch in enumerate(ns['CTA_WORD']))
    html = (f'<div id="{p}-ct" class="{p}-sheet" style="left:60px;top:240px;width:960px">'
            f'<div class="{p}-grab"></div><div class="{p}-title">Comments</div><div class="{p}-line"></div>'
            f'<div class="{p}-comp">{ns["DEFAULT_AV"]}<div class="{p}-field">'
            f'<span id="{p}-ph" class="{p}-ph">Add a comment for {ns["HANDLE"]}</span>'
            f'<span id="{p}-typed" class="{p}-typed">{letters}'
            f'<svg class="{p}-ring" viewBox="0 0 220 90"><path id="{p}-ell" pathLength="1" '
            f'd="M36 18 C 92 2, 196 6, 210 40 C 222 74, 118 88, 54 82 C 6 76, 2 44, 30 24 C 44 14, 70 8, 96 8"/></svg>'
            f'</span></div><div id="{p}-send">{ns["SEND_ICON"]}</div></div></div>')
    step = .07
    n = len(ns['CTA_WORD'])
    tw = blur_in(f'#{p}-ct', a - .1, d=.5, dy=-40)
    tw += [f"gsap.set('.{p}-ltr',{{display:'none'}});", f"tl.set('#{p}-ph',{{display:'none'}},{word:.3f});"]
    tw += [f"tl.set('#{p}-l{k}',{{display:'inline'}},{word + k * step:.3f});" for k in range(n)]
    tw += draw_path(f'#{p}-ell', word + n * step + .05, d=.5)
    tw += [f"gsap.set('#{p}-send',{{autoAlpha:0,scale:.5}});",
           f"tl.to('#{p}-send',{{autoAlpha:1,scale:1,duration:.3,ease:'back.out(2)'}},{word + n * step:.3f});",
           f"tl.to('#{p}-send',{{scale:.84,duration:.09,yoyo:true,repeat:1,ease:'power1.inOut'}},{sent:.3f});"]
    return html, tw, [cue('tick', a, .2)]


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

/* hooks: hairline cells */
.{PREFIX}-cell{{position:absolute;width:372px;height:150px;border:2px solid {HAIR_FAINT};border-radius:14px;padding:22px 24px;
  overflow:hidden}}
.{PREFIX}-fill{{position:absolute;inset:0;background:rgba(232,201,184,.30)}}
.{PREFIX}-cell b{{position:relative;display:block;font:700 23px/1 {FONT};letter-spacing:.2em;text-transform:uppercase;
  color:{REF['tint']};text-shadow:{SOFT}}}
.{PREFIX}-cell span{{position:relative;display:block;margin-top:14px;font:700 32px/1.14 {FONT};color:{REF['white']};
  text-shadow:{SOFT}}}

/* cta: Instagram's sheet structure on the style's paper */
.{PREFIX}-sheet{{position:absolute;background:{REF['paper']};color:{REF['ink']};border-radius:36px;padding:18px 0 30px;
  box-shadow:0 26px 60px rgba(20,14,10,.38)}}
.{PREFIX}-grab{{width:80px;height:9px;border-radius:5px;background:{REF['rule']};margin:0 auto}}
.{PREFIX}-title{{text-align:center;font:600 30px/1 {FONT};margin-top:24px}}
.{PREFIX}-line{{height:1.5px;background:{REF['rule']};margin-top:26px}}
.{PREFIX}-comp{{display:flex;align-items:center;gap:20px;margin:28px 30px 0}}
.{PREFIX}-comp .igav{{width:64px;height:64px;flex:none}}
.{PREFIX}-field{{flex:1;height:76px;border:1.5px solid {REF['rule']};border-radius:40px;display:flex;align-items:center;
  padding:0 28px;font:500 28px/1 {FONT}}}
.{PREFIX}-ph{{color:#6E675E}}
.{PREFIX}-typed{{position:relative;font-weight:600;color:{REF['ink']}}}
.{PREFIX}-ring{{position:absolute;left:-34px;top:-30px;width:190px;height:86px;overflow:visible}}
.{PREFIX}-ring path{{fill:none;stroke:{REF['accent']};stroke-width:3.5;stroke-linecap:round}}
#{PREFIX}-send .igsend{{width:64px;height:64px;display:block}}
'''
