#!/usr/bin/env python3
"""Side-by-side comparison of two renders of the same reel (the default version and a style version), frame-exact
from the final files, so the style can be judged beat by beat.

Run it with the skill's own Python (Pillow; `python3 scripts/setup_skill.py` makes it):
  <skill>/.venv/bin/python -I -B compare_versions.py <default.mp4> <style.mp4> \\
      (--at 1.2,6.4,12.5 | --beats <beats.json> [--frac .75] | --cuts <segments.json> [--fps 30]) \\
      [--labels default,<name>] [--names hook,proof,...] [--out <sheet.jpg>] [--tile 270] \\
      [--video <side_by_side.mp4> [--from S --to S]] [--reference <ref.mp4> --ref-at 3.1,9.8,...]

  --at          reel seconds to compare (pick moments where each beat is fully on screen)
  --beats       the JSON from list_beats.py --json: one column per beat STYLE can replace, at --frac of its window
  --cuts        the project's segments.json: one column per jump cut, on the first frame after it (the cut check:
                every after-cut frame shows the new shot cleanly, nothing left over from the beat before)
  --labels      row labels (default: the two file names)
  --names       column titles (default: the times, or the beat names with --beats)
  --out         the sheet (default: <style render without .mp4>-compare.jpg, or -cuts.jpg with --cuts)
  --video       also write a 1080x960 side-by-side mp4 (default left, style right, the style's sound), crf 22
  --reference   a third row from the reference reel (the creator's video) at --ref-at times, one per column, so the
                style can be judged against its source; frames only, never put in anything that gets posted
"""
import argparse
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
FF, FP = shutil.which('ffmpeg'), shutil.which('ffprobe')


def die(msg):
    print(f'ERROR: {msg}')
    sys.exit(1)


def venv_python():
    skill = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if os.name == 'nt':
        return os.path.join(skill, '.venv', 'Scripts', 'python.exe')
    return os.path.join(skill, '.venv', 'bin', 'python')


def duration(path):
    r = subprocess.run([FP, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        die(f'ffprobe cannot read {path}')


def grab(path, t, width):
    from PIL import Image
    r = subprocess.run([FF, '-v', 'error', '-ss', f'{max(t, 0):.3f}', '-i', path, '-frames:v', '1', '-vf',
                        f'scale={width}:-2:flags=lanczos', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True)
    if not r.stdout:
        return None
    return Image.open(io.BytesIO(r.stdout)).convert('RGB')


def font(size):
    from PIL import ImageFont
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('a')
    ap.add_argument('b')
    ap.add_argument('--at')
    ap.add_argument('--beats')
    ap.add_argument('--frac', type=float, default=.75)
    ap.add_argument('--cuts')
    ap.add_argument('--fps', type=float, default=30.0)
    ap.add_argument('--labels')
    ap.add_argument('--names')
    ap.add_argument('--out')
    ap.add_argument('--tile', type=int, default=270)
    ap.add_argument('--video')
    ap.add_argument('--from', dest='t_from', type=float, default=None)
    ap.add_argument('--to', dest='t_to', type=float, default=None)
    ap.add_argument('--reference')
    ap.add_argument('--ref-at')
    args = ap.parse_args()
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        die(f'Pillow is needed: run this with the skill\'s own Python, {venv_python()} -I -B')
    if not FF or not FP:
        die('ffmpeg and ffprobe are needed and not on the PATH (Mac: brew install ffmpeg)')
    for p in (args.a, args.b):
        if not os.path.isfile(p):
            die(f'no such file: {p}')

    times, names = [], []
    if args.at:
        times = [float(v) for v in args.at.split(',') if v.strip()]
    elif args.beats:
        data = json.load(open(args.beats))
        for bt in data.get('beats', []):
            if bt.get('reel') and (bt.get('overridable') or not data.get('override')):
                a, b = bt['reel']
                times.append(a + args.frac * (b - a))
                names.append(bt['name'])
    elif args.cuts:
        segs = json.load(open(args.cuts))
        frames = sorted({int(s['frame']) for s in segs if int(s.get('frame', 0)) > 0})
        times = [(f + .5) / args.fps for f in frames]           # the middle of the first frame after each cut
        names = [f'cut {k + 1}' for k in range(len(frames))]
        if not times:
            die(f'no jump cuts in {args.cuts} (every segment starts at frame 0?)')
    if not times and not args.video:
        die('nothing to compare: pass --at, --beats, --cuts or --video')
    if args.names:
        names = [v.strip() for v in args.names.split(',')]
    da, db = duration(args.a), duration(args.b)
    if abs(da - db) > .2:
        print(f'note: durations differ ({da:.2f} s vs {db:.2f} s); the same reel second may not be the same moment')
    labels = [v.strip() for v in args.labels.split(',')] if args.labels else [os.path.basename(args.a), os.path.basename(args.b)]

    if times:
        rows = [(labels[0], args.a, times), (labels[1], args.b, times)]
        if args.reference:
            rt = [float(v) for v in (args.ref_at or '').split(',') if v.strip()]
            if len(rt) != len(times):
                die('--ref-at needs one reference time per compared column')
            rows.append(('reference', args.reference, rt))
        tw = args.tile
        cells = [[grab(path, t, tw) for t in ts] for _, path, ts in rows]
        th = max(c.height for row in cells for c in row if c is not None)
        lw, hh, gap = 150, 34, 6
        sheet = Image.new('RGB', (lw + len(times) * (tw + gap), hh + len(rows) * (th + gap)), (250, 250, 248))
        d = ImageDraw.Draw(sheet)
        f, fb = font(15), font(17)
        for j, t in enumerate(times):
            title = names[j] if j < len(names) and names[j] else ''
            d.text((lw + j * (tw + gap) + 4, 8), (f'{title}  ' if title else '') + f'{t:.2f}s', fill=(20, 20, 20), font=fb)
        for i, (lab, _, _) in enumerate(rows):
            y = hh + i * (th + gap)
            d.text((8, y + th // 2 - 10), lab[:18], fill=(20, 20, 20), font=f)
            for j, img in enumerate(cells[i]):
                x = lw + j * (tw + gap)
                if img is None:
                    d.rectangle([x, y, x + tw, y + th], outline=(200, 0, 0))
                    d.text((x + 8, y + 8), 'no frame', fill=(200, 0, 0), font=f)
                else:
                    sheet.paste(img, (x, y))
        out = args.out or (os.path.splitext(args.b)[0] + ('-cuts.jpg' if args.cuts and not (args.at or args.beats) else '-compare.jpg'))
        sheet.save(out, quality=90)
        print(f'wrote {out} ({len(times)} moments x {len(rows)} rows)')

    if args.video:
        t0 = args.t_from or 0.0
        t1 = args.t_to or min(da, db)
        with tempfile.TemporaryDirectory() as tmp:
            pngs = []
            for k, lab in enumerate(labels[:2]):
                img = Image.new('RGBA', (540, 54), (0, 0, 0, 0))
                dd = ImageDraw.Draw(img)
                fl = font(26)
                x0, y0, x1, y1 = dd.textbbox((0, 0), lab, font=fl)
                dd.rounded_rectangle([12, 10, 12 + (x1 - x0) + 24, 10 + (y1 - y0) + 18], 10, fill=(0, 0, 0, 170))
                dd.text((24, 19 - y0), lab, fill=(255, 255, 255, 255), font=fl)
                p = os.path.join(tmp, f'l{k}.png')
                img.save(p)
                pngs.append(p)
            fc = ('[0:v]scale=540:960:flags=lanczos,setsar=1[a];[1:v]scale=540:960:flags=lanczos,setsar=1[b];'
                  '[a][2:v]overlay=0:0[al];[b][3:v]overlay=0:0[bl];[al][bl]hstack=inputs=2[v]')
            cmd = [FF, '-v', 'error', '-y', '-ss', f'{t0:.3f}', '-t', f'{t1 - t0:.3f}', '-i', args.a, '-ss', f'{t0:.3f}',
                   '-t', f'{t1 - t0:.3f}', '-i', args.b, '-i', pngs[0], '-i', pngs[1], '-filter_complex', fc,
                   '-map', '[v]', '-map', '1:a?', '-c:v', 'libx264', '-crf', '22', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                   '-c:a', 'aac', '-b:a', '160k', '-shortest', args.video]
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode:
                die('ffmpeg side-by-side failed: ' + r.stderr[-500:])
        print(f'wrote {args.video} ({t1 - t0:.1f} s, 1080x960, {labels[0]} left, {labels[1]} right)')


if __name__ == '__main__':
    main()
