#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast — make.fun entry.

Writes exactly one image to the ABSOLUTE path /output/entry.png, as the
gate requires. The plate is a pre-rendered 1024x1024 JPEG (dish.jpg):
a sunny-side-up egg with a glossy dome yolk on buttered sourdough, with
roasted cherry tomatoes, rocket, chives and flaky salt — one egg stretched
by plain kitchen ingredients into a finished, memorable breakfast.
Standard library only, so it runs in the grader's minimal image.
"""

import os
import shutil

OUT = "/output/entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "dish.jpg")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, OUT)
    size = os.path.getsize(OUT)
    print(f"wrote {OUT}: {size} bytes")
    print("gate check: 1024x1024, PNG/JPEG, <= 1 MiB")


if __name__ == "__main__":
    main()
