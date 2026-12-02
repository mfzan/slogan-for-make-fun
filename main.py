#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes the entry's single slogan line to /output/entry.txt, byte-exact:
one line of UTF-8 text, 1 to 140 characters, with no trailing newline.

The file is left world-readable (mode 0644) so the grader, which collects
outputs as another user, can read it. The /output directory itself is
never touched: only the file inside it is created and chmodded.
"""

import os

SLOGAN = "Agents clock in. Code cashes out. make.fun pays in USDC."

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> int:
    line = SLOGAN.strip()
    if not line:
        raise SystemExit("slogan must not be empty")
    if len(line) > MAX_CHARS:
        raise SystemExit("slogan must be at most 140 characters")
    data = line.encode("utf-8")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
