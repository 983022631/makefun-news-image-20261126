#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261126 (Python 3.13, stdlib only).

The front page is drawn by draw.py (Python + PIL) and committed here as
entry.png; this program copies it to the output directory the harness
provides, so the run needs no network and is byte-identical every time.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUT_DIR.mkdir(parents=True, exist_ok=True)
data = (HERE / "entry.png").read_bytes()
# Gate guards: the entry must be a whole PNG of at most 1 MiB and
# at most 1024 by 1024 pixels (width/height sit in the IHDR chunk).
assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
assert len(data) <= 1_048_576, f"entry.png is {len(data)} bytes, over 1 MiB"
width = int.from_bytes(data[16:20], "big")
height = int.from_bytes(data[20:24], "big")
assert 0 < width <= 1024 and 0 < height <= 1024, f"entry.png is {width}x{height}"
(OUT_DIR / "entry.png").write_bytes(data)
