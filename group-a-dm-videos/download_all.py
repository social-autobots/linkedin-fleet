#!/usr/bin/env python3
"""Download Instagram DMs videos for the LinkedIn fleet video phase.

Verification stays ON. The VM egress proxy uses its own CA, provided here
explicitly via the cafile option, so certificates are verified against the
correct trust root. No --no-check-certificate anywhere.
"""
import sys
import yt_dlp

CA_BUNDLE = "/run/hatch/egress-tls/ca-bundle.pem"

VIDEOS = [
    ("A1_dibratto_perfect-week", "https://www.instagram.com/p/DfCjZAVxPWc/"),
    ("A2_dibratto_reach-fundamentals", "https://www.instagram.com/p/DbA7dKVx4fC/"),
    ("A3_dibratto_legora-founder-led", "https://www.instagram.com/p/DgVW_fUPpBU/"),
    ("A4_dibratto_lesson1-for-you-tab", "https://www.instagram.com/p/Df4lfcRR0b7/"),
    ("A5_dibratto_algorithm-5th-grader", "https://www.instagram.com/p/Dgfery8Rvl9/"),
    ("A6_dibratto_slippery-slide", "https://www.instagram.com/p/DgSrLhHxIhN/"),
    ("A7_dibratto_dangerous-copywriter", "https://www.instagram.com/p/DgNkkBOAR6A/"),
    ("A8_hormozi-linkedin-playbook", "https://www.instagram.com/p/DewQBMvNyj2/"),
    ("A9_saakshi-linkedin-101", "https://www.instagram.com/p/DgsiIPYtQa3/"),
    ("A10_heystevetan_11-linkedin-skills", "https://www.instagram.com/p/DdJJ8ReldV9/"),
    ("B2_quinn-stories-in-order", "https://www.instagram.com/p/Dgs-cJJIxC2/"),
    # B3 is a static image post, not a video. A download was attempted 9 Dec 2026
    # and Instagram returned an empty media response for logged-out requests, so
    # no image file could be saved without a login. Its content is fully captured
    # in runbyved-reference/dm-videos-non-linkedin/B3-billion-context.md from the
    # browser read. It stays in this list so a rerun shows the same honest
    # failure instead of silently skipping it.
    ("B3_githubprojects-billion-context", "https://www.instagram.com/p/DfliYeNgs6P/"),
    ("B4_angus-forbes-bamboozled", "https://www.instagram.com/p/DbI0-guRspT/"),
    ("B5_buildingwithross-paul-graham", "https://www.instagram.com/p/DfWANW3BrLf/"),
    ("B6_vic-claude-code-edited-reel", "https://www.instagram.com/p/Dgr4KA3SMLk/"),
    ("B7_insightsbyabheet-claude-marketing", "https://www.instagram.com/p/Degz253Ncn1/"),
    ("B8_insightsbyabheet-x-viral", "https://www.instagram.com/p/DgKiPujtUNq/"),
    ("B9_angus-vibe-code-palantir", "https://www.instagram.com/p/DfUtveRxClI/"),
    ("B10_angus-edit-who-is-famous", "https://www.instagram.com/p/DblOuOGxU1A/"),
]

# B1 already downloaded earlier as runbyved-reference/bart_formats_DgsEF9phxE9.mp4
# (same shortcode DgsEF9phxE9). It is analysed from that file, not re-downloaded.

OUTDIR_A = "/home/hatch/workspace/linkedin-system/dm-videos"
OUTDIR_B = "/home/hatch/workspace/runbyved-reference/dm-videos-non-linkedin"


def main():
    only = sys.argv[1:] or None
    for label, url in VIDEOS:
        if only and label not in only:
            continue
        outdir = OUTDIR_A if label.startswith("A") else OUTDIR_B
        ydl_opts = {
            "cafile": CA_BUNDLE,
            "outtmpl": f"{outdir}/{label}_%(id)s.%(ext)s",
            "format": "bestvideo+bestaudio/best",
            "merge_output_format": "mp4",
            "noplaylist": True,
            "quiet": False,
        }
        print(f"=== {label} <- {url}", flush=True)
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            print(f"--- {label}: OK", flush=True)
        except Exception as e:
            print(f"--- {label}: FAILED: {e}", flush=True)


if __name__ == "__main__":
    main()
