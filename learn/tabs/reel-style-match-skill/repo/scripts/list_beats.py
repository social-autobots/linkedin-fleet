#!/usr/bin/env python3
"""List the overlay beats of a reel project's build.py, or of a style module. Read-only: the file is parsed with
`ast` and never executed (running a build.py writes index.html).

Usage:
  python3 -I list_beats.py <project>/build.py [--segments <file>] [--fps 30] [--timefn reel,S] [--json <out.json>]
  python3 -I list_beats.py <project>/work/style_<name>.py --segments <project>/segments.json

What it prints:
  1. The plug-in status of build.py: the env switches it reads (STYLE, UIW, OUTDIR, END, SAFE, ...), which beat
     functions STYLE=<name> can replace, and which module constants a style's PALETTE can reach. PALETTE is applied
     with globals().update() at one line of build.py: constants assigned ABOVE that line can be overridden, constants
     assigned BELOW it are set by build.py afterwards, so a style has to change those inside its own beat function
     or in its CSS.
  2. One row per beat-shaped function (top-level, returns a tuple of 2 or 3: html, tweens[, sfx]) plus every name in
     the STYLE override list: the source-second window found in its time calls (reel(...) by default; also through
     module constants such as CTA_IN = reel(11.04), data tables such as G, and loop lists such as
     `for t in (23.70, 24.14)`), the same window in reel seconds when segments.json maps source time to the cut
     (src_in / src_out / frame [/ clip], like examples/demo-project), and the first line of its docstring.
     Multi-clip time functions such as reel('c1', 26.65) are understood (the string argument is the clip).

--segments   defaults to segments.json next to the file when it exists
--fps        frame rate of the `frame` numbers in segments.json (default 30)
--timefn     comma-separated names of the source-to-reel time functions to look for (default: reel)
--json       also write the beats as JSON (compare_versions.py --beats reads it)
"""
import ast
import json
import os
import sys


def usage(code=0):
    print(__doc__.strip())
    sys.exit(code)


def opt(argv, name, default=None):
    if name in argv:
        i = argv.index(name)
        if i + 1 >= len(argv):
            usage(2)
        return argv[i + 1]
    return default


def num(node):
    """a numeric literal (int or float, not bool), or a negated one"""
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return float(node.value)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        v = num(node.operand)
        return None if v is None else -v
    return None


def literal_numbers(node, module_literals, depth=0):
    """every numeric literal inside an expression; module-level names that hold literal tables are followed once"""
    out = []
    negated = {id(n.operand) for n in ast.walk(node) if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub)}
    for n in ast.walk(node):
        v = num(n)
        if v is not None and id(n) not in negated:
            out.append(v)
        elif isinstance(n, ast.Name) and depth == 0 and n.id in module_literals:
            out += literal_numbers(module_literals[n.id], module_literals, depth + 1)
    return out


def target_names(t):
    if isinstance(t, ast.Name):
        return [t.id]
    if isinstance(t, (ast.Tuple, ast.List)):
        return [x for e in t.elts for x in target_names(e)]
    if isinstance(t, ast.Starred):
        return target_names(t.value)
    return []


def is_literal(node):
    """a list / tuple / dict / set built only from constants (a data table such as G or STACK_T)"""
    if isinstance(node, ast.Constant):
        return True
    if isinstance(node, ast.UnaryOp):
        return is_literal(node.operand)
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        return all(is_literal(e) for e in node.elts)
    if isinstance(node, ast.Dict):
        return all(k is None or is_literal(k) for k in node.keys) and all(is_literal(v) for v in node.values)
    return False


def time_calls(node, timefns):
    """(clip, time argument) for every call of a time function inside node. reel(20.48) -> (None, 20.48 node);
    reel('c1', 26.65) -> ('c1', 26.65 node)"""
    for n in ast.walk(node):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in timefns and n.args:
            clip = next((a.value for a in n.args if isinstance(a, ast.Constant) and isinstance(a.value, str)), None)
            arg = next((a for a in n.args if not (isinstance(a, ast.Constant) and isinstance(a.value, str))), None)
            if arg is not None:
                yield clip, arg


def direct_times(node, timefns):
    """(clip, t) pairs from time calls whose time is a literal"""
    out = []
    for clip, arg in time_calls(node, timefns):
        v = num(arg)
        if v is not None:
            out.append((clip, v))
    return out


def times_in(node, timefns, module_times, module_literals, loop_map):
    found = []
    for clip, arg in time_calls(node, timefns):
        v = num(arg)
        if v is not None:
            found.append((clip, v))
            continue
        # reel(t) - .06 / reel(t) + k * .08 keep their literal time inside a BinOp only when t is the literal
        base = arg.left if isinstance(arg, ast.BinOp) else arg
        if isinstance(base, ast.Name) and base.id in loop_map:
            found += [(clip, x) for x in loop_map[base.id]]
        elif isinstance(base, ast.Subscript) and isinstance(base.value, ast.Name) and base.value.id in module_literals:
            found += [(clip, x) for x in literal_numbers(module_literals[base.value.id], module_literals)]
    # module constants made of time calls (UIW_IN = reel(20.48), CARDS = [(..., reel('c1', 26.65), ...)])
    for n in ast.walk(node):
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and n.id in module_times:
            found += module_times[n.id]
    return found


def loop_targets(fn, module_literals):
    """loop / comprehension variable -> the numbers it iterates over (for t in (23.70, 24.14): ... reel(t))"""
    iters = {}
    for n in ast.walk(fn):
        gens = []
        if isinstance(n, (ast.For, ast.AsyncFor)):
            gens = [(n.target, n.iter)]
        elif isinstance(n, (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)):
            gens = [(g.target, g.iter) for g in n.generators]
        for tgt, it in gens:
            for name in target_names(tgt):
                iters.setdefault(name, []).append(it)
    return {name: [x for it in its for x in literal_numbers(it, module_literals)] for name, its in iters.items()}


def main(argv):
    if not argv or argv[0] in ('-h', '--help'):
        usage(0)
    path = os.path.abspath(argv[0])
    if not os.path.isfile(path):
        print(f'not a file: {path}')
        sys.exit(1)
    timefns = set(opt(argv, '--timefn', 'reel').split(','))
    fps = float(opt(argv, '--fps', '30'))
    seg_path = opt(argv, '--segments', os.path.join(os.path.dirname(path), 'segments.json'))
    json_out = opt(argv, '--json')

    tree = ast.parse(open(path, encoding='utf-8').read(), filename=path)
    body = tree.body

    # ---- module level: literal tables, constants made of time calls, assignments with their line numbers
    module_literals, module_times, assigns = {}, {}, []
    for st in body:
        if not isinstance(st, (ast.Assign, ast.AnnAssign)) or st.value is None:
            continue
        targets = st.targets if isinstance(st, ast.Assign) else [st.target]
        value = st.value
        for t in targets:
            names = target_names(t)
            assigns += [(st.lineno, nm) for nm in names]
            if isinstance(t, ast.Name) and is_literal(value):
                module_literals[t.id] = value
            if isinstance(t, ast.Tuple) and isinstance(value, ast.Tuple) and len(t.elts) == len(value.elts):
                for e, v in zip(t.elts, value.elts):          # A, B = reel(1), reel(2)
                    ts = direct_times(v, timefns)
                    if ts and isinstance(e, ast.Name):
                        module_times[e.id] = ts
            else:
                ts = direct_times(value, timefns)
                if ts:
                    for nm in names:
                        module_times[nm] = ts

    # ---- plug-in: PALETTE line, override list, env switches
    palette_line, override, override_line = None, [], None
    for n in ast.walk(tree):
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'update'
                and isinstance(n.func.value, ast.Call) and isinstance(n.func.value.func, ast.Name)
                and n.func.value.func.id == 'globals' and n.args and 'PALETTE' in ast.dump(n.args[0])):
            palette_line = n.lineno
        if isinstance(n, ast.For) and isinstance(n.iter, (ast.Tuple, ast.List)) and n.iter.elts and all(
                isinstance(e, ast.Constant) and isinstance(e.value, str) for e in n.iter.elts):
            if 'globals' in ast.dump(ast.Module(body=n.body, type_ignores=[])):
                override = [e.value for e in n.iter.elts]
                override_line = n.lineno
    envs = []
    for n in ast.walk(tree):
        key = None
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'get' and n.args:
            if ast.unparse(n.func.value) == 'os.environ' and isinstance(n.args[0], ast.Constant):
                key = n.args[0].value
        elif isinstance(n, ast.Subscript) and ast.unparse(n.value) == 'os.environ' and isinstance(n.slice, ast.Constant):
            key = n.slice.value
        if isinstance(key, str):
            envs.append((n.lineno, key))
    env_names = []
    for _, k in sorted(envs):
        if k not in env_names:
            env_names.append(k)

    # ---- segments.json: source second -> reel second (the same mapping as the demo project's reel())
    segs = None
    if seg_path and os.path.isfile(seg_path):
        try:
            data = json.load(open(seg_path))
            if isinstance(data, list) and data and all(k in data[0] for k in ('src_in', 'src_out', 'frame')):
                segs = data
        except (ValueError, OSError):
            segs = None

    def to_reel(clip, t):
        if segs is None:
            return None
        pool = [s for s in segs if clip is None or s.get('clip', clip) == clip]
        nxt = None
        for s in pool:
            if s['src_in'] - 1e-3 <= t <= s['src_out'] + 1e-3:
                return s['frame'] / fps + (t - s['src_in'])
            if s['src_in'] > t and (nxt is None or s['src_in'] < nxt['src_in']):
                nxt = s
        return nxt['frame'] / fps if nxt else None

    # ---- functions
    rows = []
    for st in body:
        if not isinstance(st, ast.FunctionDef) or st.name.startswith('_'):
            continue
        nested = {id(r) for d in ast.walk(st) if isinstance(d, (ast.FunctionDef, ast.Lambda)) and d is not st
                  for r in ast.walk(d) if isinstance(r, ast.Return)}
        own = [n.value for n in ast.walk(st) if isinstance(n, ast.Return) and n.value is not None and id(n) not in nested]
        beat_shaped = any(isinstance(r, ast.Tuple) and len(r.elts) in (2, 3) for r in own)
        if not beat_shaped and st.name not in override:
            continue
        pairs = times_in(st, timefns, module_times, module_literals, loop_targets(st, module_literals))
        pairs = [(c, t) for c, t in pairs if t >= 0]
        clips = sorted({c for c, _ in pairs if c is not None})
        src_w = None
        if pairs:
            lo, hi = min(t for _, t in pairs), max(t for _, t in pairs)
            src_w = [lo, hi, clips[0] if len(clips) == 1 else ('mixed clips' if clips else None)]
        reels = [r for r in (to_reel(c, t) for c, t in pairs) if r is not None]
        doc = (ast.get_docstring(st) or '').strip()
        rows.append(dict(name=st.name, line=st.lineno, src=src_w, reel=[min(reels), max(reels)] if reels else None,
                         overridable=st.name in override, shape='beat' if beat_shaped else 'other',
                         doc=doc.splitlines()[0] if doc else '', args=[x.arg for x in st.args.args]))

    # ---- print
    print(f'file: {path}')
    is_module = any(r['args'][:1] == ['ns'] for r in rows) and not override
    if is_module:                      # in a style module only functions of ns are beats (roll, cue are helpers)
        rows = [r for r in rows if r['args'][:1] == ['ns']]
        print('kind: style module (functions take ns = build.py globals)')
        for nm in ('PALETTE', 'CSS'):
            print(f'  {nm}: {"defined" if any(n == nm for _, n in assigns) else "not defined"}')
    else:
        if override:
            print(f'STYLE plug-in: yes (override list at line {override_line})')
            print('  STYLE=<name> can replace: ' + ', '.join(override))
        else:
            print('STYLE plug-in: NOT FOUND. Add it first (references/plugin-contract.md, "Adding the plug-in").')
        if palette_line:
            style_const = (lambda n: n.isupper() and not n.startswith(('STYLE_', '_')))
            before, after = [], []
            for ln, n in assigns:
                if style_const(n):
                    (before if ln < palette_line else after).append(n)
            before = list(dict.fromkeys(before))
            after_only = [n for n in dict.fromkeys(after) if n not in before]
            print(f'  PALETTE is applied at line {palette_line}. It can override: ' + (', '.join(before) or '(nothing)'))
            if after_only:
                print('  set after that line (PALETTE cannot change them; do it in a beat function or CSS): '
                      + ', '.join(after_only))
            lost = [n for n in before if n in after]
            if lost:
                print('  WARNING: set again after the PALETTE line, so a PALETTE value is lost: ' + ', '.join(lost))
        if env_names:
            print('env switches read: ' + ', '.join(env_names))
    if segs is None:
        print('reel times: no segments.json with src_in/src_out/frame found (source seconds only)')
    print()
    print('| beat | line | source s | reel s | STYLE can replace | what it is |')
    print('|---|---|---|---|---|---|')
    for r in rows:
        s = r['src']
        src_txt = '-' if not s else (f'{s[2]} ' if s[2] else '') + f'{s[0]:.2f} to {s[1]:.2f}'
        reel_txt = '-' if not r['reel'] else f'{r["reel"][0]:.2f} to {r["reel"][1]:.2f}'
        flag = '(module beat)' if is_module else ('yes' if r['overridable'] else 'no')
        print(f'| {r["name"]} | {r["line"]} | {src_txt} | {reel_txt} | {flag} | {r["doc"][:90]} |')
    missing = [n for n in override if n not in {r['name'] for r in rows}]
    if missing:
        print(f'\nin the override list but no top-level function of that name: {", ".join(missing)}')
    if json_out:
        json.dump(dict(file=path, override=override, palette_line=palette_line, env=env_names, beats=rows),
                  open(json_out, 'w'), indent=1)
        print(f'\nwrote {json_out}')


if __name__ == '__main__':
    main(sys.argv[1:])
