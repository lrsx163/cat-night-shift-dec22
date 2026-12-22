"""Mochi on the night shift.

Gate: /output/entry.png must be 1024x1024 and at most 1 MiB.
Copies the committed 1024x1024 entry.png to /output/entry.png using only
the Python standard library, so the grader needs no image libraries.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.png"
    shutil.copyfile(source, target)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
