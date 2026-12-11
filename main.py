#!/usr/bin/env python3
"""The funniest one-line thing your laptop said before dying.

Writes exactly one line -- the laptop's dying words -- to entry.txt in the
output directory, and prints the same line to stdout. Deterministic: the
line is a fixed string, no clock, no randomness, no network, no input.
"""

import os
import sys

LINE = (
    "I've been at 1% for three hours -- I was lying. "
    "I'm dying now, and your unsaved document is coming with me."
)


def main() -> int:
    # The deliverable is one line: refuse to ship anything else.
    assert "\n" not in LINE and "\r" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
