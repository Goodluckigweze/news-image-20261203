#!/usr/bin/env python3
"""make.fun entry: The World Today — 3 December 2026 (news-image-20261203).

Deterministic, no network: copies the image this repository holds
(entry.png) to the grader output directory as entry.png.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
DEST = os.path.join(OUT, "entry.png")
with open(SRC, "rb") as f:
    data = f.read()
with open(DEST, "wb") as f:
    f.write(data)
os.chmod(DEST, 0o644)
print("Wrote " + DEST + " (" + str(len(data)) + " bytes)")
