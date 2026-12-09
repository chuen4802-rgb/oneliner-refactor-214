"""Deterministic one-liner entry writer.

This program does exactly one thing: it writes a single commit message
line to entry.txt. There is no randomness, no network access, and no
other output. The line is fixed at import time and checked against the
competition's 1-140 character limit before anything is written.
The output file has no trailing newline, so the entry is exactly one line.
"""

import os
import stat

LINE = "refactor: rename one variable (214 files changed, 0 tests broken, 3 developers emotionally damaged)"

assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
