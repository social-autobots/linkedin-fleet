#!/usr/bin/env python3
"""Study a reference reel for reel-style-match: get the video, lay every sampled frame out on contact sheets, pull
frame-by-frame motion strips, find the cuts, sample the colours, transcribe the words. It measures and lays out;
the agent LOOKS at every sheet and strip and writes STYLE.md (template in references/study-method.md).

Run it with the skill's own Python (numpy, Pillow, faster-whisper; `python3 scripts/setup_skill.py` makes it):
  <skill>/.venv/bin/python -I -B study_ref.py <source> --out <new folder> [options]
  (Windows: <skill>\\.venv\\Scripts\\python.exe)

<source>
  https://www.instagram.com/reel/<code>/  one Apify run (--actor, default apify/instagram-scraper) -> videoUrl ->
                                          download, usually under one cent. Token: APIFY_TOKEN in the environment,
                                          else the line APIFY_TOKEN=... in <skill>/.env. Never printed.
                                          (Instagram blocks yt-dlp, so Instagram goes through Apify.)
  https://www.youtube.com/... or youtu.be yt-dlp (install it yourself and keep it updated: old copies fail with 403)
  https://...mp4                          a direct link, e.g. a videoUrl an Apify run returned (it expires in hours)
  /path/to/video.mp4                      a local video, used in place
  /path/to/still.png                      a still (a brand UI capture, a pin): palette and --region samples only

Writes into --out:
  reel.mp4 + meta.json     downloads only (meta: creator, caption, counts, posted time, fetch time; no token)
  sheets/s_01.jpg ...      every sampled frame with its time (6x3 at 2 fps = 9 s a sheet)
  full/f_01.jpg ...        one full-size frame every --full-every s (type sizes and colours)
  motion/m_<t>.jpg ...     consecutive frames around each motion moment (HOW things animate: frames, ease, overshoot)
  regions/r_01.jpg ...     the crops behind each --region sample
  palette.png, palette.json  k-means colours with share, light / dark ends, saturated accents, region samples
  tx/words.json, tx/transcript.txt   faster-whisper word timings (skipped when the file has no audio stream). The first
                           transcript downloads the Whisper model once (small.en, about 460 MB)
  study.json               size, fps, duration, cuts, shot lengths, pace, moments, palette, speech rate

Examples
  study_ref.py https://www.instagram.com/reel/<code>/ --out ~/reel-style-studies/<creator>/r1
  study_ref.py ~/Downloads/reference.mp4 --out ~/reel-style-studies/<creator>/r2 --steps sheets,cuts,palette
  study_ref.py <same> --out <same folder> --steps motion --moments 9.8,12.4,15.0      (after reading the sheets)
  study_ref.py app_capture.png --out <folder> --region 0:0.05,0.80,0.90,0.12          (sample a brand's real UI)
  study_ref.py <render.mp4> --out <scratch folder> --steps tx --start 10 --end 14     (a windowed transcript)
"""
import argparse
import datetime
import io
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

sys.dont_write_bytecode = True


SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_FILE = os.path.join(SKILL_DIR, '.env')          # optional, never committed (.gitignore)
TOKEN_VAR = 'APIFY_TOKEN'
DEFAULT_ACTOR = 'apify/instagram-scraper'           # the recommended actor when this was written; --actor changes it
STILLS = ('.png', '.jpg', '.jpeg', '.webp', '.bmp', '.gif', '.tif', '.tiff')
ALL_STEPS = ('sheets', 'full', 'cuts', 'motion', 'palette', 'tx')


def venv_python():
    if os.name == 'nt':
        return os.path.join(SKILL_DIR, '.venv', 'Scripts', 'python.exe')
    return os.path.join(SKILL_DIR, '.venv', 'bin', 'python')


def tool(name):
    """a command-line tool: next to this Python first (a yt-dlp installed into the venv), then the PATH"""
    here = os.path.dirname(sys.executable)
    for cand in (os.path.join(here, name), os.path.join(here, name + '.exe')):
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return shutil.which(name)


FF, FP, YTDLP = tool('ffmpeg'), tool('ffprobe'), tool('yt-dlp')


def die(msg):
    print(f'ERROR: {msg}')
    sys.exit(1)


def need_ffmpeg():
    if not FF or not FP:
        die('ffmpeg and ffprobe are needed and not on the PATH. Mac: brew install ffmpeg. Windows: winget install '
            'Gyan.FFmpeg. Linux: sudo apt install ffmpeg. Or run: python3 ' + os.path.join(SKILL_DIR, 'scripts', 'setup_skill.py'))


def need_libs():
    try:
        import numpy  # noqa: F401
        from PIL import Image  # noqa: F401
    except ImportError:
        die(f'numpy and Pillow are needed: run this with the skill\'s own Python, {venv_python()} -I -B '
            f'(make it with: python3 {os.path.join(SKILL_DIR, "scripts", "setup_skill.py")})')


# ------------------------------------------------------------------ getting the source
def kind_of(src):
    if re.match(r'https?://(www\.)?instagram\.com/', src):
        return 'instagram'
    if re.match(r'https?://((www|m)\.)?(youtube\.com|youtu\.be)/', src):
        return 'youtube'
    if re.match(r'https?://', src):
        return 'direct'
    return 'image' if os.path.splitext(src)[1].lower() in STILLS else 'file'


def apify_token():
    """(token, where) without ever printing the token: APIFY_TOKEN in the environment, else in <skill>/.env"""
    tok = os.environ.get(TOKEN_VAR, '').strip()
    if tok:
        return tok, 'environment'
    if os.path.isfile(ENV_FILE):
        for line in open(ENV_FILE, encoding='utf-8', errors='replace'):
            m = re.match(r'\s*(?:export\s+)?' + TOKEN_VAR + r'\s*=\s*(.*)$', line)
            if m:
                tok = m.group(1).strip().strip('"').strip("'")
                if tok and not tok.startswith('paste'):
                    return tok, ENV_FILE
    return '', None


def apify_url(actor):
    return (f'https://api.apify.com/v2/acts/{urllib.parse.quote(actor.replace("/", "~"), safe="~")}'
            '/run-sync-get-dataset-items?timeout=300')


def download(url, dst):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0)'})
    with urllib.request.urlopen(req, timeout=120) as r, open(dst, 'wb') as f:
        shutil.copyfileobj(r, f, 1 << 20)
    if os.path.getsize(dst) < 1024:
        die(f'download too small, the link probably expired: {urllib.parse.urlparse(url).netloc}')


def fetch_instagram(url, out, actor):
    tok, where = apify_token()
    if not tok:
        die(f'no Apify token: set {TOKEN_VAR} in the environment or put the line {TOKEN_VAR}=<your token> in {ENV_FILE} '
            '(SKILL.md, "Instagram reference reels"). Or download the reel another way and pass the file.')
    body = json.dumps({'directUrls': [url], 'resultsType': 'posts', 'resultsLimit': 1}).encode()
    req = urllib.request.Request(apify_url(actor), data=body, method='POST',
                                 headers={'Authorization': f'Bearer {tok}', 'Content-Type': 'application/json'})
    print(f'Apify {actor} run for {url} (usually under one cent, token from {where}) ...')
    try:
        with urllib.request.urlopen(req, timeout=330) as r:
            items = json.load(r)
    except urllib.error.HTTPError as e:
        msg = e.read()[:400].decode('utf-8', 'replace').replace(tok, '***')
        die(f'Apify HTTP {e.code}: {msg}')
    except urllib.error.URLError as e:
        die(f'Apify not reachable: {str(e.reason).replace(tok, "***")}')
    item = items[0] if isinstance(items, list) and items else {}
    if not item.get('videoUrl'):
        die('no videoUrl in the Apify result (not a video post, private, or removed)')
    meta = {k: item.get(k) for k in ('url', 'shortCode', 'ownerUsername', 'ownerFullName', 'caption', 'timestamp',
                                     'videoDuration', 'videoPlayCount', 'videoViewCount', 'likesCount', 'commentsCount')}
    meta.update(source=actor, input_url=url,
                fetched_at=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
                video_url_host=urllib.parse.urlparse(item['videoUrl']).netloc)
    dst = os.path.join(out, 'reel.mp4')
    download(item['videoUrl'], dst)
    return dst, meta


def fetch_youtube(url, out):
    if not YTDLP:
        die('yt-dlp is not installed. Mac: brew install yt-dlp (keep it current: brew upgrade yt-dlp). Other systems: '
            'python3 -m pip install -U yt-dlp. Old copies fail with HTTP 403: update before blaming the link.')
    tmpl = os.path.join(out, 'reel.%(ext)s')
    r = subprocess.run([YTDLP, '--no-playlist', '--no-simulate', '-O', '%(title)s\t%(uploader)s\t%(upload_date)s\t%(view_count)s',
                        '-f', 'bv*[height<=1920][ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b', '--merge-output-format', 'mp4',
                        '-o', tmpl, url], capture_output=True, text=True)
    dst = os.path.join(out, 'reel.mp4')
    if r.returncode or not os.path.exists(dst):
        die('yt-dlp failed: ' + (r.stderr or r.stdout)[-600:])
    parts = (r.stdout.strip().splitlines() or [''])[0].split('\t') + ['', '', '', '']
    meta = dict(source='yt-dlp', input_url=url, title=parts[0], uploader=parts[1], upload_date=parts[2], view_count=parts[3],
                fetched_at=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
    return dst, meta


# ------------------------------------------------------------------ video helpers
def probe(path):
    r = subprocess.run([FP, '-v', 'error', '-show_entries',
                        'stream=codec_type,width,height,r_frame_rate:stream_side_data=rotation:stream_tags=rotate:format=duration',
                        '-of', 'json', path], capture_output=True, text=True)
    try:
        d = json.loads(r.stdout)
    except ValueError:
        die(f'ffprobe cannot read {path}')
    v = next((s for s in d.get('streams', []) if s.get('codec_type') == 'video'), None)
    if not v:
        die(f'no video stream in {path}')
    w, h = int(v['width']), int(v['height'])
    rot = 0
    for sd in v.get('side_data_list', []) or []:
        if 'rotation' in sd:
            rot = int(float(sd['rotation']))
    rot = int(float((v.get('tags') or {}).get('rotate', rot)))
    if abs(rot) % 180 == 90:
        w, h = h, w
    a, b = (v.get('r_frame_rate') or '30/1').split('/')
    fps = float(a) / max(float(b), 1.0)
    dur = float(d.get('format', {}).get('duration') or 0)
    has_audio = any(s.get('codec_type') == 'audio' for s in d.get('streams', []))
    return w, h, fps, dur, has_audio


def frames(path, w, h, start=0.0, length=None, fps=None, gray=False, count=None):
    """yield decoded frames (numpy uint8) scaled to w x h"""
    import numpy as np
    args = [FF, '-v', 'error']
    if start > 0:
        args += ['-ss', f'{start:.3f}']
    args += ['-i', path]
    if length is not None:
        args += ['-t', f'{length:.3f}']
    if count:
        args += ['-frames:v', str(count)]
    vf = ([f'fps={fps}'] if fps else []) + [f'scale={w}:{h}:flags=area']
    args += ['-vf', ','.join(vf), '-an', '-f', 'rawvideo', '-pix_fmt', 'gray' if gray else 'rgb24', '-']
    p = subprocess.Popen(args, stdout=subprocess.PIPE)
    size = w * h * (1 if gray else 3)
    try:
        while True:
            buf = p.stdout.read(size)
            if len(buf) < size:
                break
            a = np.frombuffer(buf, np.uint8)
            yield a.reshape(h, w) if gray else a.reshape(h, w, 3)
    finally:
        p.stdout.close()
        p.wait()


def grab(path, t):
    """one full-resolution frame as a PIL image"""
    from PIL import Image
    r = subprocess.run([FF, '-v', 'error', '-ss', f'{max(t, 0):.3f}', '-i', path, '-frames:v', '1', '-f', 'image2pipe',
                        '-vcodec', 'png', '-'], capture_output=True)
    if not r.stdout:
        die(f'could not read a frame at {t:.2f}s')
    return Image.open(io.BytesIO(r.stdout)).convert('RGB')


def font(size):
    from PIL import ImageFont
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def label(img, text, size=15):
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    f = font(size)
    x0, y0, x1, y1 = d.textbbox((0, 0), text, font=f)
    d.rectangle([3, img.height - (y1 - y0) - 11, 3 + (x1 - x0) + 8, img.height - 3], fill=(0, 0, 0))
    d.text((7, img.height - (y1 - y0) - 8 - y0), text, fill=(255, 255, 255), font=f)
    return img


def sheet(tiles, cols, gap=4):
    from PIL import Image
    tw, th = tiles[0].size
    rows = (len(tiles) + cols - 1) // cols
    out = Image.new('RGB', (cols * tw + (cols - 1) * gap, rows * th + (rows - 1) * gap), (255, 255, 255))
    for k, t in enumerate(tiles):
        out.paste(t, ((k % cols) * (tw + gap), (k // cols) * (th + gap)))
    return out


# ------------------------------------------------------------------ colour
def rgb2lab(rgb):
    import numpy as np
    c = rgb.astype(np.float64) / 255.0
    lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    m = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]])
    xyz = lin @ m.T / np.array([0.95047, 1.0, 1.08883])
    e = (6 / 29) ** 3
    f = np.where(xyz > e, np.cbrt(xyz), xyz / (3 * (6 / 29) ** 2) + 4 / 29)
    return np.stack([116 * f[:, 1] - 16, 500 * (f[:, 0] - f[:, 1]), 200 * (f[:, 1] - f[:, 2])], 1)


def kmeans(x, k, iters=20, seed=7):
    import numpy as np
    rng = np.random.RandomState(seed)
    n = len(x)
    k = max(1, min(k, n))
    centers = [x[rng.randint(n)]]
    d2 = ((x - centers[0]) ** 2).sum(1)
    for _ in range(1, k):
        s = d2.sum()
        i = rng.choice(n, p=d2 / s) if s > 0 else rng.randint(n)
        centers.append(x[i])
        d2 = np.minimum(d2, ((x - x[i]) ** 2).sum(1))
    c = np.array(centers, np.float64)
    xx = (x ** 2).sum(1)[:, None]
    lab = np.zeros(n, int)
    for _ in range(iters):
        dist = xx - 2 * x @ c.T + (c ** 2).sum(1)[None, :]
        lab = dist.argmin(1)
        new = np.array([x[lab == j].mean(0) if (lab == j).any() else c[j] for j in range(k)])
        if np.allclose(new, c, atol=1e-3):
            break
        c = new
    return c, lab


def hexof(rgb):
    return '#%02X%02X%02X' % tuple(int(round(v)) for v in rgb)


def clusters(px, k):
    """k-means in Lab; returns [{hex, share, L, chroma, tag}] by share"""
    import numpy as np
    lab = rgb2lab(px)
    _, idx = kmeans(lab, k)
    out = []
    for j in range(idx.max() + 1):
        m = idx == j
        if not m.any():
            continue
        rgb = px[m].mean(0)
        L = float(lab[m, 0].mean())
        ch = float(np.hypot(lab[m, 1].mean(), lab[m, 2].mean()))
        tag = 'light' if L > 85 else 'dark' if L < 18 else 'accent' if ch > 30 else 'muted' if ch > 12 else 'neutral'
        out.append(dict(hex=hexof(rgb), share=round(float(m.mean()), 4), L=round(L, 1), chroma=round(ch, 1), tag=tag))
    return sorted(out, key=lambda c: -c['share'])


def palette_of(px, k):
    import numpy as np
    lab = rgb2lab(px)
    L = lab[:, 0]
    ch = np.hypot(lab[:, 1], lab[:, 2])
    hi, lo = np.percentile(L, 99.5), np.percentile(L, 0.5)
    res = dict(colors=clusters(px, k),
               light_end=hexof(np.median(px[L >= hi], 0)), dark_end=hexof(np.median(px[L <= lo], 0)), accents=[])
    sat = ch >= 30
    if sat.mean() >= .004 and sat.sum() >= 50:
        acc = clusters(px[sat], 3)
        for a in acc:
            a['share'] = round(a['share'] * float(sat.mean()), 4)      # share of ALL pixels
        res['accents'] = acc
    return res


def parse_region(spec, w, h):
    m = re.match(r'^\s*([\d.]+)\s*:\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*$', spec)
    if not m:
        die(f'bad --region "{spec}" (want T:X,Y,W,H, e.g. 12.5:0.55,0.20,0.40,0.35)')
    t, x, y, rw, rh = (float(v) for v in m.groups())
    if max(x, y, rw, rh) <= 1.0:
        x, y, rw, rh = x * w, y * h, rw * w, rh * h
    x0, y0 = int(max(0, x)), int(max(0, y))
    x1, y1 = int(min(w, x + rw)), int(min(h, y + rh))
    if x1 - x0 < 2 or y1 - y0 < 2:
        die(f'--region "{spec}" is empty inside a {w}x{h} frame')
    return t, (x0, y0, x1, y1)


def swatch_png(pal, regions, path):
    from PIL import Image, ImageDraw
    rows = [('frames', pal.get('colors', []))]
    if pal.get('accents'):
        rows.append(('saturated', pal['accents']))
    if pal.get('light_end'):
        rows.append(('ends', [dict(hex=pal['light_end'], share=None, tag='light end'), dict(hex=pal['dark_end'], share=None, tag='dark end')]))
    for r in regions:
        rows.append((f'region {r["n"]} @{r["t"]:.2f}s', [dict(hex=r['median'], share=None, tag='median')] + r['colors']))
    sw, sh, lw = 150, 96, 200
    cols = max(len(c) for _, c in rows)
    img = Image.new('RGB', (lw + cols * (sw + 8), len(rows) * (sh + 40) + 10), (250, 250, 248))
    d = ImageDraw.Draw(img)
    f, fs = font(17), font(14)
    for i, (name, cs) in enumerate(rows):
        y = 10 + i * (sh + 40)
        d.text((10, y + sh // 2 - 8), name, fill=(30, 30, 30), font=f)
        for j, c in enumerate(cs):
            x = lw + j * (sw + 8)
            d.rectangle([x, y, x + sw, y + sh], fill=c['hex'], outline=(200, 200, 200))
            txt = c['hex'] + (f'  {c["share"] * 100:.1f}%' if c.get('share') is not None else '') + f'  {c.get("tag", "")}'
            d.text((x, y + sh + 4), txt, fill=(30, 30, 30), font=fs)
    img.save(path)


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('source')
    ap.add_argument('--out', required=True)
    ap.add_argument('--fps', type=float, default=2.0)
    ap.add_argument('--grid', default=None, help='COLSxROWS, default 6x3 (portrait) or 4x4 (landscape)')
    ap.add_argument('--tile', type=int, default=None, help='tile width, default 216 (portrait) or 384 (landscape)')
    ap.add_argument('--full-every', type=float, default=3.0)
    ap.add_argument('--start', type=float, default=0.0)
    ap.add_argument('--end', type=float, default=None)
    ap.add_argument('--moments', default='auto')
    ap.add_argument('--strip', type=int, default=12)
    ap.add_argument('--colors', type=int, default=8)
    ap.add_argument('--region', action='append', default=[])
    ap.add_argument('--steps', default=','.join(ALL_STEPS))
    ap.add_argument('--model', default='small.en')
    ap.add_argument('--threads', type=int, default=3)
    ap.add_argument('--actor', default=DEFAULT_ACTOR, help=f'Apify actor for Instagram links (default {DEFAULT_ACTOR})')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    kind = kind_of(a.source)
    steps = [s.strip() for s in a.steps.split(',') if s.strip()]
    bad = [s for s in steps if s not in ALL_STEPS]
    if bad:
        die(f'unknown step(s) {bad}; choose from {",".join(ALL_STEPS)}')
    out = os.path.abspath(a.out)
    existing = os.path.join(out, 'reel.mp4')
    if kind == 'image':
        steps = [s for s in steps if s == 'palette'] or ['palette']

    if a.dry_run:
        print(f'source kind: {kind}')
        if kind == 'instagram':
            tok, where = apify_token()
            print(f'  would run Apify {a.actor} (usually under one cent); token found: {"yes, in " + where if tok else "NO"}')
        elif kind == 'youtube':
            print(f'  would run yt-dlp ({YTDLP or "MISSING: install it first"})')
        elif kind == 'direct':
            print(f'  would download {urllib.parse.urlparse(a.source).netloc}')
        else:
            print(f'  local file {"exists" if os.path.exists(a.source) else "MISSING"}: {a.source}')
        if kind in ('instagram', 'youtube', 'direct') and os.path.exists(existing):
            print(f'  {existing} already exists: it would be reused, nothing downloaded')
        print(f'out: {out}   steps: {",".join(steps)}')
        print(f'ffmpeg {FF or "MISSING"}, ffprobe {FP or "MISSING"}')
        try:
            import numpy  # noqa: F401
            from PIL import Image  # noqa: F401
            libs = 'numpy + Pillow ok'
        except ImportError:
            libs = f'numpy / Pillow MISSING (run with the skill\'s own Python: {venv_python()})'
        try:
            import faster_whisper  # noqa: F401
            libs += ', faster-whisper ok'
        except ImportError:
            libs += ', faster-whisper missing (tx step will be skipped)'
        print(libs)
        return

    need_libs()
    if kind != 'image':                 # a still needs only Pillow
        need_ffmpeg()
    import numpy as np
    from PIL import Image

    # ---- get the source
    meta = {}
    if kind in ('instagram', 'youtube', 'direct'):
        if os.path.exists(existing):
            print(f'using the copy already in {existing} (delete nothing; pass a new --out to fetch again)')
            path = existing
            if os.path.exists(os.path.join(out, 'meta.json')):
                meta = json.load(open(os.path.join(out, 'meta.json')))
        else:
            if os.path.isdir(out) and os.listdir(out):
                die(f'{out} is not empty: downloads go into a new, empty folder')
            os.makedirs(out, exist_ok=True)
            if kind == 'instagram':
                path, meta = fetch_instagram(a.source, out, a.actor)
            elif kind == 'youtube':
                path, meta = fetch_youtube(a.source, out)
            else:
                path = os.path.join(out, 'reel.mp4')
                download(a.source, path)
                meta = dict(source='direct link', video_url_host=urllib.parse.urlparse(a.source).netloc,
                            fetched_at=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
            json.dump(meta, open(os.path.join(out, 'meta.json'), 'w'), indent=1, ensure_ascii=False)
    else:
        path = os.path.abspath(a.source)
        if not os.path.isfile(path):
            die(f'no such file: {path}')
        os.makedirs(out, exist_ok=True)

    study_path = os.path.join(out, 'study.json')
    study = json.load(open(study_path)) if os.path.exists(study_path) else {}
    study.update(source=a.source, kind=kind, file=path, made_at=datetime.datetime.now().strftime('%Y-%m-%d %H:%M'))
    if meta:
        study['meta'] = meta

    # ---- a still: palette and regions only
    if kind == 'image':
        img = Image.open(path).convert('RGB')
        w, h = img.size
        small = img.copy()
        small.thumbnail((480, 480))
        px = np.asarray(small).reshape(-1, 3).astype(np.float64)
        pal = palette_of(px, a.colors)
        regions = []
        for n, spec in enumerate(a.region, 1):
            _, box = parse_region(spec, w, h)
            regions.append(region_sample(img, box, n, 0.0, out))
        pal['regions'] = regions
        json.dump(pal, open(os.path.join(out, 'palette.json'), 'w'), indent=1)
        swatch_png(pal, regions, os.path.join(out, 'palette.png'))
        study.update(size=[w, h], palette=pal)
        json.dump(study, open(study_path, 'w'), indent=1, ensure_ascii=False)
        print_palette(pal)
        print(f'wrote {out}/palette.png and palette.json')
        return

    w, h, vfps, dur, has_audio = probe(path)
    start = max(0.0, a.start)
    end = min(dur, a.end) if a.end else dur
    span = max(0.0, end - start)
    portrait = h >= w
    cols, rows = (int(v) for v in (a.grid or ('6x3' if portrait else '4x4')).lower().split('x'))
    tw = a.tile or (216 if portrait else 384)
    th = int(round(tw * h / w / 2) * 2)
    study.update(size=[w, h], fps=round(vfps, 3), duration=round(dur, 3), window=[start, end], has_audio=has_audio)
    print(f'{os.path.basename(path)}: {w}x{h}, {vfps:.3f} fps, {dur:.2f} s, audio {"yes" if has_audio else "NO"}; '
          f'studying {start:.2f} to {end:.2f} s')

    # ---- contact sheets
    if 'sheets' in steps:
        d = os.path.join(out, 'sheets')
        os.makedirs(d, exist_ok=True)
        per = cols * rows
        n_expected = int(span * a.fps)
        if n_expected > 400:
            print(f'note: {n_expected} frames at {a.fps} fps; pass --fps 0.5 or --start/--end for a long video')
        tiles, files, k = [], [], 0
        for k, fr in enumerate(frames(path, tw, th, start, span, fps=a.fps)):
            tiles.append(label(Image.fromarray(fr), f'{start + k / a.fps:.1f}'))
            if len(tiles) == per:
                files.append(f'sheets/s_{len(files) + 1:02d}.jpg')
                sheet(tiles, cols).save(os.path.join(out, files[-1]), quality=88)
                tiles = []
        if tiles:
            files.append(f'sheets/s_{len(files) + 1:02d}.jpg')
            sheet(tiles, cols).save(os.path.join(out, files[-1]), quality=88)
        study['sheets'] = dict(files=files, fps=a.fps, grid=f'{cols}x{rows}', seconds_per_sheet=per / a.fps)
        print(f'sheets: {len(files)} ({per / a.fps:.1f} s each) in {d}')

    # ---- full-size frames
    if 'full' in steps:
        d = os.path.join(out, 'full')
        os.makedirs(d, exist_ok=True)
        full, t, n = [], start, 0
        while t < end - 0.05:
            n += 1
            name = f'full/f_{n:02d}.jpg'
            subprocess.run([FF, '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', path, '-frames:v', '1', '-q:v', '2',
                            os.path.join(out, name)], check=True)
            full.append(dict(file=name, t=round(t, 2)))
            t += a.full_every
        study['full'] = full
        print(f'full frames: {len(full)} (every {a.full_every:g} s) in {d}')

    # ---- cuts and change curve
    eff = min(vfps, 30.0)
    if 'cuts' in steps or ('motion' in steps and a.moments == 'auto'):
        sw_, sh_ = (54, 96) if portrait else (96, 54)
        diffs, prev = [], None
        for fr in frames(path, sw_, sh_, start, span, fps=eff if vfps > 30 else None, gray=True):
            f32 = fr.astype(np.float32)
            diffs.append(0.0 if prev is None else float(np.abs(f32 - prev).mean()))
            prev = f32
        dif = np.array(diffs)
        cuts = []
        for i in range(1, len(dif)):
            lo_, hi_ = max(1, i - 6), min(len(dif), i + 7)
            ctx = np.delete(dif[lo_:hi_], i - lo_) if hi_ - lo_ > 1 else np.array([0.0])
            # a hard cut is a one-frame spike well above its neighbours; slow pushes and slides (camera reframes)
            # raise the curve for many frames and are not cuts: they show up as motion moments instead
            if dif[i] > 8 and dif[i] > 3 * float(np.median(ctx)) + 2:
                t = start + i / eff
                if not cuts or t - cuts[-1] > .15:
                    cuts.append(round(t, 3))
        bounds = [start] + cuts + [end]
        shots = np.diff(bounds)
        study['cuts'] = cuts
        study['shots'] = dict(count=len(shots), mean=round(float(shots.mean()), 2), median=round(float(np.median(shots)), 2),
                              shortest=round(float(shots.min()), 2), longest=round(float(shots.max()), 2))
        study['cuts_per_10s'] = round(len(cuts) / max(span, .01) * 10, 2)
        open(os.path.join(out, 'cuts.txt'), 'w').write('\n'.join(f'{c:.3f}' for c in cuts) + '\n')
        print(f'cuts: {len(cuts)} ({study["cuts_per_10s"]} per 10 s), shots {study["shots"]}')

    # ---- motion strips
    if 'motion' in steps:
        if a.moments == 'auto':
            win = max(1, int(round(eff * .25)))
            sm = np.convolve(dif, np.ones(win) / win, mode='same')
            for c in study.get('cuts', []):
                i = int(round((c - start) * eff))
                sm[max(0, i - win * 2):i + win * 2] = 0
            order = [i for i in np.argsort(-sm) if sm[i] > 0]
            picks = []
            for i in order:
                t = start + i / eff - .15
                if all(abs(t - p) >= 1.5 for p in picks):
                    picks.append(t)
                if len(picks) >= 8:
                    break
            if all(abs(p - start) > 1.0 for p in picks):
                picks.append(start)
            moments = sorted(max(start, p) for p in picks)
        else:
            moments = [float(v) for v in a.moments.split(',') if v.strip()]
        d = os.path.join(out, 'motion')
        os.makedirs(d, exist_ok=True)
        stw = 180 if portrait else 320
        sth = int(round(stw * h / w / 2) * 2)
        files = []
        for t in moments:
            t0 = max(0.0, t - 2 / vfps)
            tiles = [label(Image.fromarray(fr), f'{t0 + k / vfps:.2f}', 13)
                     for k, fr in enumerate(frames(path, stw, sth, t0, None, count=a.strip))]
            if tiles:
                name = f'motion/m_{t:06.2f}.jpg'          # named by time: a re-run adds strips, never renumbers
                sheet(tiles, 6).save(os.path.join(out, name), quality=88)
                files.append(name)
        # a re-run with --moments adds to what an earlier run found
        study['moments'] = sorted({round(m, 2) for m in moments} | set(study.get('moments') or []))
        study['motion_strips'] = sorted(set(files) | set(study.get('motion_strips') or []))
        print(f'motion strips: {len(files)} at {", ".join(f"{m:.2f}" for m in moments)} ({a.strip} frames each) in {d}')

    # ---- palette
    if 'palette' in steps:
        pw, ph = (90, 160) if portrait else (160, 90)
        rng = np.random.RandomState(3)
        chunks = []
        for fr in frames(path, pw, ph, start, span, fps=1.0 if span > 20 else 2.0):
            px = fr.reshape(-1, 3)
            chunks.append(px[rng.choice(len(px), min(len(px), 2500), replace=False)])
        px = np.concatenate(chunks).astype(np.float64)
        pal = palette_of(px, a.colors)
        regions = []
        for n, spec in enumerate(a.region, 1):
            t, box = parse_region(spec, w, h)
            regions.append(region_sample(grab(path, t), box, n, t, out))
        pal['regions'] = regions
        json.dump(pal, open(os.path.join(out, 'palette.json'), 'w'), indent=1)
        swatch_png(pal, regions, os.path.join(out, 'palette.png'))
        study['palette'] = pal
        print_palette(pal)

    # ---- transcript
    if 'tx' in steps:
        if not has_audio:
            print('transcript: skipped, the file has no audio stream')
            study['words'] = None
        else:
            try:
                from faster_whisper import WhisperModel
            except ImportError:
                WhisperModel = None
                print('transcript: skipped, faster-whisper is not installed in this python')
            if WhisperModel:
                raw = subprocess.run([FF, '-v', 'error', '-ss', f'{start:.3f}', '-i', path, '-t', f'{span:.3f}', '-vn', '-ac', '1',
                                      '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
                audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
                print(f'transcript: faster-whisper {a.model} on {len(audio) / 16000:.1f} s ...')
                model = WhisperModel(a.model, device='cpu', compute_type='int8', cpu_threads=a.threads)
                lang = 'en' if a.model.endswith('.en') else None
                segs, _ = model.transcribe(audio, word_timestamps=True, condition_on_previous_text=False, language=lang)
                d = os.path.join(out, 'tx')
                os.makedirs(d, exist_ok=True)
                words, lines = [], []
                for sg in segs:
                    lines.append(f'[{start + sg.start:6.2f}-{start + sg.end:6.2f}] {sg.text.strip()}')
                    for wd in sg.words or []:
                        words.append(dict(text=wd.word.strip(), start=round(start + wd.start, 3), end=round(start + wd.end, 3)))
                json.dump(words, open(os.path.join(d, 'words.json'), 'w'), indent=1, ensure_ascii=False)
                open(os.path.join(d, 'transcript.txt'), 'w').write('\n'.join(lines) + '\n')
                talk = (words[-1]['end'] - words[0]['start']) if words else 0
                study['words'] = dict(count=len(words), per_second=round(len(words) / talk, 2) if talk else None)
                print(f'transcript: {len(words)} words, {study["words"]["per_second"]} words/s, in {d}')

    json.dump(study, open(study_path, 'w'), indent=1, ensure_ascii=False)
    print(f'wrote {study_path}. Now LOOK at every sheet and motion strip, then write {out}/STYLE.md')


def region_sample(img, box, n, t, out):
    import numpy as np
    crop = img.crop(box)
    os.makedirs(os.path.join(out, 'regions'), exist_ok=True)
    view = crop.copy()
    if view.width < 320:
        view = view.resize((320, max(1, int(320 * view.height / view.width))))
    view.save(os.path.join(out, 'regions', f'r_{n:02d}.jpg'), quality=90)
    px = np.asarray(crop).reshape(-1, 3).astype(np.float64)
    if len(px) > 60000:
        px = px[np.random.RandomState(5).choice(len(px), 60000, replace=False)]
    return dict(n=n, t=round(t, 2), box=list(box), median=hexof(np.median(px, 0)), colors=clusters(px, 3),
                file=f'regions/r_{n:02d}.jpg')


def print_palette(pal):
    print('palette (share of frame pixels):  ' + '  '.join(f'{c["hex"]} {c["share"] * 100:.0f}% {c["tag"]}' for c in pal['colors']))
    print(f'  light end {pal["light_end"]}   dark end {pal["dark_end"]}')
    if pal.get('accents'):
        print('  saturated: ' + '  '.join(f'{c["hex"]} {c["share"] * 100:.1f}%' for c in pal['accents']))
    for r in pal.get('regions', []):
        print(f'  region {r["n"]} @{r["t"]:.2f}s {r["box"]}: median {r["median"]}; '
              + '  '.join(f'{c["hex"]} {c["share"] * 100:.0f}%' for c in r['colors']))


if __name__ == '__main__':
    main()
