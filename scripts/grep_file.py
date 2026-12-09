"""Print a window around matches: python grep_file.py path needle [before] [after]."""

from __future__ import annotations

import sys
from pathlib import Path


def main() -> None:
    path = Path(sys.argv[1])
    needle = sys.argv[2]
    before = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    after = int(sys.argv[4]) if len(sys.argv) > 4 else 900
    text = path.read_text(encoding="utf-8")
    start = 0
    while True:
        found = text.find(needle, start)
        if found < 0:
            break
        print(text[max(0, found - before) : found + after])
        print("\n---\n")
        start = found + len(needle)


if __name__ == "__main__":
    main()
