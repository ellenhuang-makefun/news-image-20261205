"""Entry point for the make.fun sandbox run.

Copies the pre-rendered front page (entry.png, made by
tools/make_image_v3.py) into the output directory. The front page
sums up 28 verified stories of Saturday 5 December 2026.
Standard library only, no network, no clock, no randomness,
so two runs write identical bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
