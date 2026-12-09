"""Print a line range from a text file: python peek.py path start end."""

from __future__ import annotations

import sys
from pathlib import Path


def main() -> None:
    path = Path(sys.argv[1])
    start = int(sys.argv[2])
    end = int(sys.argv[3])
    lines = path.read_text(encoding="utf-8").splitlines()
    for number in range(max(start, 1), min(end, len(lines)) + 1):
        print(f"{number:5} {lines[number - 1]}")


if __name__ == "__main__":
    main()
