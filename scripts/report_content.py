"""Print the current content inventory."""

from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import content  # noqa: E402


def main() -> None:
    print("ARTICLES", len(content.ARTICLES))
    for article in content.ARTICLES:
        blocks = article["blocks"]
        words = 0
        for block in blocks:
            if block["type"] in {"p", "lead", "quote"}:
                words += len(block.get("text", "").split())
            elif block["type"] in {"bullets", "steps"}:
                words += len(" ".join(str(item) for item in block.get("items", [])).split())
        print(
            f"- {article['path']:56} {article['kind']:14} "
            f"{len(blocks):2} blocks ~{words:4} words  image={article.get('image')}"
        )

    print("\nCOLLECTIONS", len(content.COLLECTIONS))
    for item in content.COLLECTIONS:
        print(f"- {item['url']:50} {item['title']}")

    print("\nGUIDES", len(content.GUIDES))
    for item in content.GUIDES:
        print(f"- {item['url']:50} {item['title']}")

    print("\nETHNIC_GROUPS", len(content.ETHNIC_GROUPS))
    print(content.ETHNIC_GROUPS)

    print("\nREGION_DOSSiers", len(content.REGION_DOSSiers))
    for item in content.REGION_DOSSiers:
        print(f"- {item['url']:50} {item['title']}")

    print("\nOBJECTS", len(content.OBJECTS))
    for item in content.OBJECTS:
        print(f"- {item['url']:50} {item['title']}")

    print("\nMOTIFS", len(content.MOTIFS))
    for item in content.MOTIFS:
        print(f"- {item['url']:50} {item['title']}")

    print("\nTRADITIONS", len(content.TRADITIONS))
    for item in content.TRADITIONS:
        print(f"- {item.get('url', ''):50} {item['title']}")

    print("\nBLOCK TYPES IN FIRST ARTICLE")
    for block in content.ARTICLES[0]["blocks"][:6]:
        print(block)

    print("\nARTICLE KEYS")
    print(sorted(content.ARTICLES[0].keys()))


if __name__ == "__main__":
    main()
