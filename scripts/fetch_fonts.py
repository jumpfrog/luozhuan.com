"""Download the two open-licensed typefaces used by the site.

Run once; the generated files are committed under static/fonts so the build
itself never needs network access.
"""

from __future__ import annotations

import re
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "static" / "fonts"
CSS_URL = (
    "https://fonts.googleapis.com/css2?"
    "family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..700"
    "&family=IBM+Plex+Sans:wght@400;500;600"
    "&display=swap"
)
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/124.0.0.0 Safari/537.36"
)


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    css = fetch(CSS_URL).decode("utf-8")
    blocks = re.findall(r"@font-face\s*\{.*?\}", css, flags=re.S)
    print(f"found {len(blocks)} font-face blocks")

    faces: list[dict[str, str]] = []
    for block in blocks:
        family = re.search(r"font-family:\s*'([^']+)'", block)
        style = re.search(r"font-style:\s*(\w+)", block)
        weight = re.search(r"font-weight:\s*([^;]+);", block)
        urls = re.findall(r"url\((https://[^)]+)\)", block)
        ranges = re.search(r"unicode-range:\s*([^;]+);", block)
        if not (family and style and weight and urls and ranges):
            continue
        if "U+0000-00FF" not in ranges.group(1):
            continue
        if "woff2" not in block:
            continue

        family_slug = family.group(1).lower().replace(" ", "-")
        style_slug = "italic" if style.group(1) == "italic" else "roman"
        weight_text = weight.group(1).strip().replace(" ", "-")
        filename = f"{family_slug}-{style_slug}-{weight_text}.woff2"
        data = fetch(urls[0])
        (OUT / filename).write_bytes(data)
        print(f"{filename:48} {len(data):>8,} bytes")
        faces.append(
            {
                "family": family.group(1),
                "style": style.group(1),
                "weight": weight.group(1).strip(),
                "file": filename,
            }
        )

    lines = [
        "/* Self-hosted Google Fonts. Fraunces and IBM Plex Sans are licensed",
        "   under the SIL Open Font License. */",
    ]
    for face in faces:
        lines.extend(
            [
                "@font-face {",
                f"  font-family: '{face['family']}';",
                f"  font-style: {face['style']};",
                f"  font-weight: {face['weight']};",
                "  font-display: swap;",
                f"  src: url('/assets/fonts/{face['file']}') format('woff2');",
                "}",
            ]
        )
    (OUT / "fonts.css").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT / 'fonts.css'}")


if __name__ == "__main__":
    main()
