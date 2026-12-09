"""Validate content references before the site build."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import content  # noqa: E402


MANIFEST = json.loads(
    (ROOT / "assets" / "images" / "rendered" / "manifest.json").read_text(
        encoding="utf-8"
    )
)


def main() -> None:
    problems: list[str] = []
    article_paths = {article["path"] for article in content.ARTICLES}
    extra_routes = {
        "/",
        "/crafts/",
        "/ethnic-groups/",
        "/regions/",
        "/objects/",
        "/guides/",
        "/collections/",
        "/sources/",
        "/about/",
        "/editorial-policy/",
        "/corrections/",
        "/search/",
    }
    known = article_paths | extra_routes

    def check_image(key: str, where: str) -> None:
        if key and key not in content.IMAGES:
            problems.append(f"missing IMAGES entry {key!r} at {where}")
        if key and key not in MANIFEST:
            problems.append(f"missing image file {key!r} at {where}")

    for article in content.ARTICLES:
        check_image(article["image"], article["path"])
        for block in article["blocks"]:
            if block["type"] == "figure":
                check_image(block["image"], article["path"])
            if block["type"] == "feature":
                check_image(block["image"], article["path"])
            html = block.get("html", "")
            for href in re.findall(r'href="([^"]+)"', html):
                if href.startswith("/") and href not in known:
                    problems.append(f"unknown href {href} in {article['path']}")
            for item in block.get("items", []):
                if isinstance(item, dict):
                    url = item.get("url", "")
                    if url.startswith("/") and url not in known:
                        problems.append(f"unknown card url {url} in {article['path']}")

        for item in article["related"]:
            if item["url"].startswith("/") and item["url"] not in known:
                problems.append(f"unknown related url {item['url']}")
        for key in article["sources"]:
            if key not in content.SOURCES:
                problems.append(f"unknown source {key} in {article['path']}")

    for item in content.REGION_DOSSiers + content.OBJECTS + content.MOTIFS + content.TRADITIONS:
        check_image(item.get("image", ""), item.get("url", ""))
        if item["url"].startswith("/") and item["url"] not in known:
            problems.append(f"unknown item url {item['url']}")
    for item in content.COLLECTIONS + content.GUIDES:
        if item["url"].startswith("/") and item["url"] not in known:
            problems.append(f"unknown item url {item['url']}")

    if problems:
        print(f"{len(problems)} problems")
        for problem in problems:
            print("-", problem)
        raise SystemExit(1)

    print(
        f"OK: {len(content.ARTICLES)} articles, "
        f"{len(content.IMAGES)} image records, {len(MANIFEST)} plates"
    )


if __name__ == "__main__":
    main()
