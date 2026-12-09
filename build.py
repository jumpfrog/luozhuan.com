"""Build the Luozhuan static site into dist/.

Usage:
    python build.py
    python build.py --local-images     # preview with /images instead of the CDN
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
STATIC = ROOT / "static"
ASSETS = ROOT / "assets" / "images" / "rendered"
DIST = ROOT / "dist"

sys.path.insert(0, str(SRC))

import content  # noqa: E402
import render  # noqa: E402


BUILD_DATE = "2026-12-08"
RSS_DATE = format_datetime(
    datetime(2026, 12, 8, 9, 0, tzinfo=timezone.utc), usegmt=True
)


INDEX_META: list[dict[str, str]] = [
    {
        "url": "/",
        "title": "Luozhuan — An atlas of China's living crafts",
        "kind": "Home",
        "description": content.SITE["description"],
        "image": "miao-red-dragon",
        "text": (
            "Luozhuan is an independent English atlas of Chinese ethnic craft, "
            "read through objects, techniques and places. Volume one covers "
            "textiles and embroidery across six regional traditions."
        ),
    },
    {
        "url": "/crafts/",
        "title": "Crafts and material families",
        "kind": "Index",
        "description": "Ten material families, with the textile chapter open and the wider atlas in research.",
        "image": "huian-textile-stack",
        "text": "Craft families textiles dyeing metalwork woodwork ceramics paper print painting performance objects basketry lacquer instruments.",
    },
    {
        "url": "/ethnic-groups/",
        "title": "Ethnic groups",
        "kind": "Index",
        "description": "A working index of Chinese ethnic groups and cultural communities represented in the atlas.",
        "image": "miao-family-panel",
        "text": "Miao Qiang Bai Dai Dong Tujia Tibetan Yi Zhuang Yao Hui Manchu Mongol Hakka Tanka Hui'an ethnic groups.",
    },
    {
        "url": "/regions/",
        "title": "Places",
        "kind": "Index",
        "description": "Six field regions in the atlas: Guizhou, Hunan, Fujian, Guangdong, Sichuan and Yunnan.",
        "image": "huian-green-vest",
        "text": "Xijiang Qiandongnan Guizhou western Hunan Hui'an Fujian Chaozhou Guangdong Qiang Sichuan Heqing Bai Yunnan.",
    },
    {
        "url": "/objects/",
        "title": "Objects",
        "kind": "Index",
        "description": "Object studies in Chinese ethnic craft: collars, sleeve panels and the logic of use.",
        "image": "xiangxi-collar",
        "text": "embroidered collar sleeve panel garment edge headwear silver crown chest neck architecture ritual.",
    },
    {
        "url": "/motifs/",
        "title": "Motifs",
        "kind": "Index",
        "description": "Motif studies in Chinese ethnic embroidery, read through composition and source.",
        "image": "miao-family-panel",
        "text": "Butterfly Mother phoenix dragon peony lotus geometry cloud motif symbol meaning.",
    },
    {
        "url": "/guides/",
        "title": "Guides",
        "kind": "Index",
        "description": "Practical guides to reading and buying Chinese ethnic embroidery.",
        "image": "huian-textile-stack",
        "text": "hand machine embroidery authenticity buying provenance materials condition repair.",
    },
    {
        "url": "/collections/",
        "title": "Collections",
        "kind": "Index",
        "description": "Visual essays that connect techniques, motifs and regional dossiers.",
        "image": "miao-flower-panel",
        "text": "visual essays four embroidery methods butterfly dragon motif study.",
    },
    {
        "url": "/sources/",
        "title": "Source register",
        "kind": "Reference",
        "description": "The academic theses and institutional references behind the Luozhuan atlas.",
        "image": "miao-flower-panel",
        "text": "bibliography sources theses Luo Xingmei Zhang Yunfan Shi Xiaofeng Zhang Qiao Su Hongyan Zhou Jinjuan.",
    },
    {
        "url": "/about/",
        "title": "About the atlas",
        "kind": "Reference",
        "description": "What Luozhuan is, how it works and what it refuses to publish.",
        "image": "miao-red-dragon",
        "text": "about method independent research desk source first no invented masters no thin pages.",
    },
    {
        "url": "/editorial-policy/",
        "title": "Editorial policy",
        "kind": "Reference",
        "description": "Sourcing, image rights, AI use, corrections and advertising independence.",
        "image": "huian-pale-set",
        "text": "editorial policy sourcing translation image rights AI corrections advertising independence.",
    },
    {
        "url": "/corrections/",
        "title": "Corrections",
        "kind": "Reference",
        "description": "How to submit a correction and the log of substantive corrections.",
        "image": "huian-textile-stack",
        "text": "corrections errors fact checking contact.",
    },
    {
        "url": "/privacy/",
        "title": "Privacy",
        "kind": "Reference",
        "description": "Luozhuan's privacy policy for a static, tracker-free launch site.",
        "image": "huian-pale-set",
        "text": "privacy cookies analytics advertising Cloudflare data.",
    },
    {
        "url": "/search/",
        "title": "Search",
        "kind": "Reference",
        "description": "Search every published dossier, index and reference page.",
        "image": "miao-red-dragon",
        "text": "search find dossier place technique.",
    },
]


def digest(data: str | bytes) -> str:
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()[:10]


def write(path: Path, data: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data, encoding="utf-8")


def output_path(route: str) -> Path:
    if route == "/":
        return DIST / "index.html"
    if route.endswith(".html"):
        return DIST / route.lstrip("/")
    return DIST / route.strip("/") / "index.html"


def search_record(
    *,
    url_path: str,
    title: str,
    kind: str,
    description: str,
    image: str,
    text: str,
) -> dict[str, str]:
    return {
        "title": title,
        "url": url_path,
        "kind": kind,
        "description": description,
        "image": image,
        "image_url": render.image_src(image, 640),
        "text": re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", text)).strip()[:2400],
    }


def build_search_index() -> list[dict[str, str]]:
    records = [
        search_record(
            url_path=item["url"],
            title=item["title"],
            kind=item["kind"],
            description=item["description"],
            image=item["image"],
            text=item["text"],
        )
        for item in INDEX_META
    ]
    for article in content.ARTICLES:
        text_parts = [article["lede"]]
        for block in article["blocks"]:
            if "html" in block:
                text_parts.append(block["html"])
            if "text" in block:
                text_parts.append(block["text"])
            for item in block.get("items", []):
                if isinstance(item, str):
                    text_parts.append(item)
                elif isinstance(item, dict):
                    text_parts.extend(str(value) for value in item.values())
            for row in block.get("rows", []):
                text_parts.extend(str(cell) for cell in row)
        records.append(
            search_record(
                url_path=article["path"],
                title=article["title"],
                kind=article["kind"],
                description=article["description"],
                image=article["image"],
                text=" ".join(text_parts),
            )
        )
    return records


def sitemap(pages: dict[str, str]) -> str:
    priorities = {
        "/": "1.0",
        "/crafts/": "0.9",
        "/ethnic-groups/": "0.8",
        "/regions/": "0.8",
        "/objects/": "0.7",
        "/motifs/": "0.7",
        "/guides/": "0.8",
        "/collections/": "0.8",
        "/sources/": "0.6",
        "/about/": "0.5",
        "/editorial-policy/": "0.4",
        "/corrections/": "0.3",
        "/privacy/": "0.3",
        "/search/": "0.3",
    }
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for route in sorted(pages):
        if route == "/404.html":
            continue
        priority = priorities.get(route, "0.7")
        lines.extend(
            [
                "  <url>",
                f"    <loc>{render.url(route)}</loc>",
                f"    <lastmod>{BUILD_DATE}</lastmod>",
                f"    <priority>{priority}</priority>",
                "  </url>",
            ]
        )
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def rss_feed() -> str:
    items = []
    for article in content.ARTICLES:
        description = (
            f"<p>{render.esc(article['description'])}</p>"
            f"<p><a href=\"{render.url(article['path'])}\">Read the dossier</a></p>"
        )
        items.append(
            "    <item>\n"
            f"      <title>{render.esc(article['title'])}</title>\n"
            f"      <link>{render.url(article['path'])}</link>\n"
            f"      <guid isPermaLink=\"true\">{render.url(article['path'])}</guid>\n"
            f"      <pubDate>{RSS_DATE}</pubDate>\n"
            f"      <category>{render.esc(article['kind'])}</category>\n"
            f"      <description>{render.esc(description)}</description>\n"
            "    </item>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
        "  <channel>\n"
        "    <title>Luozhuan field notes</title>\n"
        f"    <link>{render.SITE_URL}/</link>\n"
        f"    <atom:link href=\"{render.SITE_URL}/rss.xml\" rel=\"self\" type=\"application/rss+xml\"/>\n"
        "    <description>An independent English atlas of China's living crafts.</description>\n"
        "    <language>en</language>\n"
        f"    <lastBuildDate>{RSS_DATE}</lastBuildDate>\n"
        + "\n".join(items)
        + "\n  </channel>\n</rss>\n"
    )


HEADERS = """/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: SAMEORIGIN
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), camera=(), microphone=()

/assets/*
  Cache-Control: public, max-age=31536000, immutable

/favicon.svg
  Cache-Control: public, max-age=604800

/*.xml
  Cache-Control: public, max-age=3600
"""


REDIRECTS = """/feed/ /rss.xml 301
/rss/ /rss.xml 301
"""


def main() -> None:
    global DIST

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--local-images",
        action="store_true",
        help="Use /images and copy the rendered plates into dist for preview.",
    )
    parser.add_argument(
        "--out",
        default=str(DIST),
        help="Output directory (default: ./dist).",
    )
    args = parser.parse_args()

    out_dir = Path(args.out).resolve()
    if out_dir.exists():
        if out_dir.parent != ROOT and ROOT not in out_dir.parents:
            raise SystemExit(f"Refusing to clean output outside the project: {out_dir}")
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    DIST = out_dir

    styles = (STATIC / "styles.css").read_text(encoding="utf-8")
    fonts = (STATIC / "fonts" / "fonts.css").read_text(encoding="utf-8")
    css = fonts + "\n\n" + styles
    css_hash = digest(css)
    js = (STATIC / "site.js").read_text(encoding="utf-8")
    js_hash = digest(js)

    css_url = f"/assets/site.{css_hash}.css"
    js_url = f"/assets/site.{js_hash}.js"
    write(out_dir / css_url.lstrip("/"), css)
    write(out_dir / js_url.lstrip("/"), js)

    fonts_out = out_dir / "assets" / "fonts"
    fonts_out.mkdir(parents=True, exist_ok=True)
    for font in (STATIC / "fonts").glob("*.woff2"):
        shutil.copy2(font, fonts_out / font.name)
    for licence in (STATIC / "fonts").glob("OFL-*.txt"):
        shutil.copy2(licence, fonts_out / licence.name)

    image_base = os.environ.get(
        "LUOZHUAN_IMAGE_BASE",
        "/images" if args.local_images else "https://img.luozhuan.com",
    )
    render.configure(image_base=image_base, css_url=css_url, js_url=js_url)

    pages: dict[str, str] = {
        "/": render.home_page(),
        "/crafts/": render.crafts_index(),
        "/ethnic-groups/": render.ethnic_groups_index(),
        "/regions/": render.regions_index(),
        "/objects/": render.objects_index(),
        "/motifs/": render.motifs_index(),
        "/guides/": render.guides_index(),
        "/collections/": render.collections_index(),
        "/sources/": render.sources_page(),
        "/about/": render.about_page(),
        "/editorial-policy/": render.editorial_policy_page(),
        "/corrections/": render.corrections_page(),
        "/privacy/": render.privacy_page(),
        "/search/": render.search_page(),
        "/404.html": render.not_found_page(),
    }
    for article in content.ARTICLES:
        pages[article["path"]] = render.render_article(article)

    for route, html in pages.items():
        write(output_path(route), html)

    write(
        out_dir / "search-index.json",
        json.dumps(build_search_index(), ensure_ascii=False, separators=(",", ":")),
    )
    write(out_dir / "sitemap.xml", sitemap(pages))
    write(out_dir / "rss.xml", rss_feed())
    write(out_dir / "robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {render.SITE_URL}/sitemap.xml\n")
    write(out_dir / "_headers", HEADERS)
    write(out_dir / "_redirects", REDIRECTS)
    write(out_dir / ".nojekyll", "")

    shutil.copy2(STATIC / "favicon.svg", out_dir / "favicon.svg")
    write(
        out_dir / "site.webmanifest",
        json.dumps(
            {
                "name": "Luozhuan",
                "short_name": "Luozhuan",
                "description": content.SITE["description"],
                "start_url": "/",
                "display": "standalone",
                "background_color": "#f2ead9",
                "theme_color": "#173a59",
                "icons": [
                    {
                        "src": "/favicon.svg",
                        "sizes": "any",
                        "type": "image/svg+xml",
                    }
                ],
            },
            indent=2,
        )
        + "\n",
    )

    if args.local_images:
        images_out = out_dir / "images"
        shutil.copytree(ASSETS, images_out)

    total = sum(1 for _ in out_dir.rglob("*") if _.is_file())
    print(f"Built {len(pages)} pages and {total} files into {out_dir}")
    print(f"CSS {css_url} · JS {js_url} · images {image_base}")


if __name__ == "__main__":
    main()
