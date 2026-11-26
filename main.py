#!/usr/bin/env python3
"""Entry for make.fun: The Internet in One Word.

Writes a single word to the grader's output folder. The word is
fixed, written exactly as it appears below, and is never computed
or fetched at run time. It is one word and nothing else.
Deterministic: the same bytes on every run, with no network.
"""

import os

WORD = "doomscroll"


def main() -> int:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, WORD.encode("utf-8"))
    finally:
        os.close(fd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
