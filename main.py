#!/usr/bin/env python3
"""make.fun news-image-20261127 entry (Python 3.13, standard library only).

The entry image is the entry.png beside this file; the program copies it to
/output/entry.png. The copy is byte-identical every run, so both grading
runs produce the same file.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(
    os.path.join(HERE, "entry.png"),
    os.path.join(OUT, "entry.png"),
)
