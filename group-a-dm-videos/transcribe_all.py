#!/usr/bin/env python3
"""Transcribe all DM videos with faster-whisper tiny (cached model).

Runs one video at a time, CPU only. Writes one .txt per video with
timestamped segments plus the plain transcript. Skips videos that already
have a transcript file.
"""
import os
import sys
from pathlib import Path

from faster_whisper import WhisperModel

A_DIR = Path("/home/hatch/workspace/linkedin-system/dm-videos")
B_DIR = Path("/home/hatch/workspace/runbyved-reference/dm-videos-non-linkedin")
OUT = Path("/home/hatch/workspace/linkedin-system/dm-videos/transcripts")
OUT.mkdir(parents=True, exist_ok=True)


def main():
    model = WhisperModel("tiny", device="cpu", compute_type="int8")
    videos = sorted(A_DIR.glob("*.mp4")) + sorted(B_DIR.glob("*.mp4"))
    for path in videos:
        label = path.stem
        out_path = OUT / f"{label}.txt"
        if out_path.exists():
            print(f"SKIP {label} (transcript exists)", flush=True)
            continue
        print(f"=== {label} ({path.name})", flush=True)
        try:
            segments, info = model.transcribe(
                str(path), beam_size=1, language="en", vad_filter=True
            )
            lines = [f"duration={info.duration:.1f}s language={info.language}"]
            full = []
            for seg in segments:
                lines.append(f"[{seg.start:.1f}-{seg.end:.1f}] {seg.text.strip()}")
                full.append(seg.text.strip())
            lines.append("")
            lines.append("FULL TEXT:")
            lines.append(" ".join(full))
            out_path.write_text("\n".join(lines), encoding="utf-8")
            print(f"--- {label}: OK ({len(full)} segments)", flush=True)
        except Exception as e:
            print(f"--- {label}: FAILED: {e}", flush=True)


if __name__ == "__main__":
    main()
