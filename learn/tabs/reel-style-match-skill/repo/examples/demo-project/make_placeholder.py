#!/usr/bin/env python3
"""Make the demo project's placeholder media with ffmpeg. Nothing is downloaded and nobody is filmed:

  assets/aroll.mp4      the "edited" footage: a 1080x1920, 30 fps test pattern as long as the cut reel, with a colour
                        shift on the jump cut so the cut is easy to spot in snapshots and compare sheets
  assets/voice.wav      the voice track: silence of the same length (a real project has the speaker's voice here)
  assets/sfx/tick.wav   a soft 60 ms tick, the one sound cue the demo's beats use

Run once (setup_skill.py runs it for you):  python3 make_placeholder.py   (--force makes them again)
"""
import json
import os
import shutil
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)
FPS = 30


def run(args):
    r = subprocess.run(args, capture_output=True, text=True)
    return r.returncode == 0, (r.stderr or '')[-400:]


def main():
    force = '--force' in sys.argv[1:]
    ff = shutil.which('ffmpeg')
    if not ff:
        sys.exit('ffmpeg is not installed (Mac: brew install ffmpeg; Windows: winget install Gyan.FFmpeg; '
                 'Linux: sudo apt install ffmpeg)')
    segs = json.load(open('segments.json'))
    dur = max(s['frame'] / FPS + s['src_out'] - s['src_in'] for s in segs)
    cuts = sorted(s['frame'] / FPS for s in segs if s['frame'] > 0)
    os.makedirs('assets/sfx', exist_ok=True)

    if force or not os.path.exists('assets/aroll.mp4'):
        shift = '0' if not cuts else f'if(gte(t,{cuts[0]:.3f}),150,0)'     # hue shift after the first cut
        src = f'testsrc2=size=1080x1920:rate={FPS}:duration={dur:.3f}'
        vf = f"hue=h='{shift}',eq=brightness=-0.12:saturation=0.55"
        base = [ff, '-v', 'error', '-y', '-f', 'lavfi', '-i', src, '-vf', vf, '-pix_fmt', 'yuv420p', '-g', str(FPS)]
        ok, err = run(base + ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-movflags', '+faststart',
                              'assets/aroll.mp4'])
        if not ok:                                          # an ffmpeg build without libx264
            ok, err = run(base + ['-c:v', 'mpeg4', '-q:v', '4', 'assets/aroll.mp4'])
        if not ok:
            sys.exit('ffmpeg could not make assets/aroll.mp4: ' + err)
        print(f'made assets/aroll.mp4 ({dur:.2f} s, test pattern, jump cut at {", ".join(f"{c:.2f}" for c in cuts) or "none"} s)')

    if force or not os.path.exists('assets/voice.wav'):
        ok, err = run([ff, '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono', '-t', f'{dur:.3f}',
                       '-c:a', 'pcm_s16le', 'assets/voice.wav'])
        if not ok:
            sys.exit('ffmpeg could not make assets/voice.wav: ' + err)
        print(f'made assets/voice.wav ({dur:.2f} s of silence)')

    if force or not os.path.exists('assets/sfx/tick.wav'):
        ok, err = run([ff, '-v', 'error', '-y', '-f', 'lavfi', '-i', 'sine=frequency=1400:sample_rate=48000:duration=0.06',
                       '-af', 'afade=t=out:st=0.008:d=0.052,volume=0.5', '-c:a', 'pcm_s16le', 'assets/sfx/tick.wav'])
        if not ok:
            sys.exit('ffmpeg could not make assets/sfx/tick.wav: ' + err)
        print('made assets/sfx/tick.wav')


if __name__ == '__main__':
    main()
