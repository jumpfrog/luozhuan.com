"""Report block schema coverage and article metadata."""

from __future__ import annotations

import collections
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import content  # noqa: E402


def main() -> None:
    seen: dict[str, set[str]] = collections.defaultdict(set)
    for article in content.ARTICLES:
        for block in article["blocks"]:
            seen[block["type"]].update(block.keys())
    print("BLOCK SCHEMAS")
    for kind, keys in sorted(seen.items()):
        print(f"{kind:14} {sorted(keys)}")

    print("\nARTICLE METADATA")
    for article in content.ARTICLES:
        print(
            json.dumps(
                {
                    "path": article["path"],
                    "title": article["title"],
                    "kind": article["kind"],
                    "parent": article["parent"],
                    "faq": len(article["faq"]),
                    "sources": article["sources"],
                    "related": article["related"],
                    "schema": article["schema_type"],
                },
                ensure_ascii=False,
            )
        )

    print("\nFAMILIES")
    for family in content.FAMILIES:
        print(json.dumps(family, ensure_ascii=False))

    print("\nARTICLE BLOCK TYPES")
    for article in content.ARTICLES:
        kinds = collections.Counter(block["type"] for block in article["blocks"])
        print(f"{article['path']:56} {dict(kinds)}")


if __name__ == "__main__":
    main()
