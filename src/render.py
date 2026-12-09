"""HTML rendering for the Luozhuan static site."""

from __future__ import annotations

import html
import json
import re
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from typing import Any, Iterable

import content


ROOT = Path(__file__).resolve().parents[1]
SITE_URL = "https://luozhuan.com"
DEFAULT_DESCRIPTION = content.SITE["description"]
IMAGE_BASE = "https://img.luozhuan.com"
CSS_URL = "/assets/site.css"
JS_URL = "/assets/site.js"
IMAGE_MANIFEST: dict[str, dict[str, Any]] = json.loads(
    (ROOT / "assets" / "images" / "rendered" / "manifest.json").read_text(
        encoding="utf-8"
    )
)

PLATE_NUMBERS = {
    key: f"{index:02d}" for index, key in enumerate(content.IMAGES, start=1)
}


def configure(
    *,
    image_base: str = "https://img.luozhuan.com",
    css_url: str = "/assets/site.css",
    js_url: str = "/assets/site.js",
) -> None:
    global IMAGE_BASE, CSS_URL, JS_URL
    IMAGE_BASE = image_base.rstrip("/")
    CSS_URL = css_url
    JS_URL = js_url


def esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


def attr(name: str, value: Any) -> str:
    if value is None or value is False or value == "":
        return ""
    return f' {name}="{esc(value)}"'


def url(path: str) -> str:
    return f"{SITE_URL}{path}"


def image_meta(key: str) -> dict[str, Any]:
    return IMAGE_MANIFEST[key]


def image_src(key: str, preferred_width: int | None = None) -> str:
    meta = image_meta(key)
    variants = meta["variants"]
    if preferred_width is None:
        variant = variants[-1]
    else:
        variant = min(variants, key=lambda item: abs(item["width"] - preferred_width))
    return f"{IMAGE_BASE}/{variant['webp']}"


def image_srcset(key: str) -> str:
    variants = image_meta(key)["variants"]
    return ", ".join(
        f"{IMAGE_BASE}/{variant['webp']} {variant['width']}w" for variant in variants
    )


def picture(
    key: str,
    *,
    sizes: str = "100vw",
    class_name: str = "",
    loading: str = "lazy",
    fetchpriority: str | None = None,
    alt: str | None = None,
) -> str:
    meta = image_meta(key)
    largest = meta["variants"][-1]
    alt_text = alt if alt is not None else content.IMAGES[key]["alt"]
    attrs = [
        f'src="{esc(IMAGE_BASE + "/" + meta["fallback"])}"',
        f'srcset="{esc(image_srcset(key))}"',
        f'sizes="{esc(sizes)}"',
        f'width="{largest["width"]}"',
        f'height="{largest["height"]}"',
        f'alt="{esc(alt_text)}"',
        f'loading="{esc(loading)}"',
        'decoding="async"',
    ]
    if fetchpriority:
        attrs.append(f'fetchpriority="{esc(fetchpriority)}"')
    if class_name:
        attrs.append(f'class="{esc(class_name)}"')
    return (
        "<picture class=\"plate-picture\">"
        f"<source type=\"image/webp\" srcset=\"{esc(image_srcset(key))}\" "
        f"sizes=\"{esc(sizes)}\">"
        f"<img {' '.join(attrs)}>"
        "</picture>"
    )


def plate_caption(
    key: str,
    caption: str | None = None,
    credit: str | None = None,
    *,
    number: bool = True,
) -> str:
    image = content.IMAGES[key]
    plate = (
        f'<span class="plate-no">Plate {PLATE_NUMBERS[key]}</span>'
        if number
        else ""
    )
    caption_text = caption if caption is not None else image.get("caption", "")
    credit_text = credit if credit is not None else image.get("credit", "")
    credit_html = (
        f'<span class="plate-credit">{esc(credit_text)}</span>' if credit_text else ""
    )
    return (
        '<figcaption class="plate-caption">'
        f"{plate}"
        f'<span class="plate-caption__text">{esc(caption_text)}</span>'
        f"{credit_html}"
        "</figcaption>"
    )


def plate(
    key: str,
    *,
    caption: str | None = None,
    credit: str | None = None,
    sizes: str = "(max-width: 900px) 100vw, 900px",
    class_name: str = "plate",
    loading: str = "lazy",
    fetchpriority: str | None = None,
    number: bool = True,
) -> str:
    return (
        f'<figure class="{esc(class_name)}">'
        f'<div class="plate-frame">{picture(key, sizes=sizes, loading=loading, fetchpriority=fetchpriority)}</div>'
        f"{plate_caption(key, caption, credit, number=number)}"
        "</figure>"
    )


ICONS = {
    "search": (
        '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" '
        'stroke="currentColor" stroke-width="1.5"><circle cx="10.5" cy="10.5" '
        'r="6.5"/><path d="m15.5 15.5 5 5"/></svg>'
    ),
    "arrow": (
        '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" '
        'stroke="currentColor" stroke-width="1.4"><path d="M4 12h15"/>'
        '<path d="m13 6 6 6-6 6"/></svg>'
    ),
    "arrow-up": (
        '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" '
        'stroke="currentColor" stroke-width="1.4"><path d="M12 20V5"/>'
        '<path d="m6 11 6-6 6 6"/></svg>'
    ),
    "mail": (
        '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" '
        'stroke="currentColor" stroke-width="1.4"><rect x="3" y="5" width="18" '
        'height="14"/><path d="m4 7 8 6 8-6"/></svg>'
    ),
    "menu": (
        '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" '
        'stroke="currentColor" stroke-width="1.5"><path d="M4 8h16M4 16h16"/></svg>'
    ),
    "close": (
        '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" '
        'stroke="currentColor" stroke-width="1.5"><path d="m6 6 12 12M18 6 6 18"/></svg>'
    ),
}


def icon(name: str, class_name: str = "") -> str:
    css = f' class="{esc(class_name)}"' if class_name else ""
    return f'<span{css}>{ICONS[name]}</span>'


def brand_mark(class_name: str = "brand-mark") -> str:
    return f"""
<svg class="{esc(class_name)}" viewBox="0 0 44 44" aria-hidden="true">
  <rect class="mark-paper" x="1" y="1" width="42" height="42"/>
  <g class="mark-brick">
    <rect x="5" y="7" width="16" height="8"/>
    <rect x="23" y="7" width="16" height="8"/>
    <rect x="5" y="17" width="10" height="8"/>
    <rect class="mark-accent" x="17" y="17" width="16" height="8"/>
    <rect x="35" y="17" width="4" height="8"/>
    <rect x="5" y="27" width="16" height="8"/>
    <rect x="23" y="27" width="16" height="8"/>
  </g>
  <path class="mark-thread" d="M4 39 C14 31 28 37 40 5"/>
</svg>"""


NAV_ITEMS = [
    ("Crafts", "/crafts/"),
    ("Ethnic groups", "/ethnic-groups/"),
    ("Places", "/regions/"),
    ("Objects", "/objects/"),
    ("Guides", "/guides/"),
    ("Collections", "/collections/"),
]


def is_active(path: str, href: str) -> bool:
    if href == "/":
        return path == "/"
    prefix = href.rstrip("/")
    return path == href or path.startswith(prefix + "/")


def header(path: str) -> str:
    nav_links = "".join(
        f'<a href="{esc(href)}"'
        f'{" aria-current=\"page\"" if is_active(path, href) else ""}>'
        f"{esc(label)}</a>"
        for label, href in NAV_ITEMS
    )
    return f"""
<header class="site-header">
  <div class="topline">
    <p class="topline__left"><span class="status-dot"></span> Independent field atlas</p>
    <p class="topline__centre">Volume one · Textiles &amp; embroidery</p>
    <p class="topline__right">2026 edition · English</p>
  </div>
  <div class="masthead">
    <a class="brand" href="/" aria-label="Luozhuan home">
      {brand_mark()}
      <span class="brand__text">
        <span class="brand__word">Luozhuan</span>
        <span class="brand__cn">摞砖 · an atlas of Chinese craft</span>
      </span>
    </a>
    <nav class="nav" id="primary-nav" aria-label="Primary">{nav_links}</nav>
    <div class="masthead__tools">
      <a class="tool-link" href="/search/" aria-label="Search the atlas">{icon("search")}</a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav">
        <span class="nav-toggle__open">{icon("menu")}<span>Menu</span></span>
        <span class="nav-toggle__close">{icon("close")}<span>Close</span></span>
      </button>
    </div>
  </div>
</header>"""


def footer() -> str:
    return f"""
<footer class="site-footer">
  <div class="footer__main">
    <div class="footer__brand">
      <a class="brand brand--footer" href="/" aria-label="Luozhuan home">
        {brand_mark("brand-mark brand-mark--footer")}
        <span class="brand__text">
          <span class="brand__word">Luozhuan</span>
          <span class="brand__cn">摞砖</span>
        </span>
      </a>
      <p class="footer__tagline">An independent English atlas of China's living crafts, read through objects, techniques and the places that make them.</p>
      <a class="footer__mail" href="mailto:hello@luozhuan.com">{icon("mail")} hello@luozhuan.com</a>
    </div>
    <nav class="footer__nav" aria-label="Explore">
      <p class="footer__label">Explore</p>
      <a href="/crafts/">Crafts</a>
      <a href="/ethnic-groups/">Ethnic groups</a>
      <a href="/regions/">Places</a>
      <a href="/objects/">Objects</a>
      <a href="/motifs/">Motifs</a>
      <a href="/guides/">Guides</a>
      <a href="/collections/">Collections</a>
    </nav>
    <nav class="footer__nav" aria-label="Reference">
      <p class="footer__label">Reference</p>
      <a href="/sources/">Source register</a>
      <a href="/about/">About the atlas</a>
      <a href="/editorial-policy/">Editorial policy</a>
      <a href="/corrections/">Corrections</a>
      <a href="/privacy/">Privacy</a>
      <a href="/search/">Search</a>
    </nav>
    <div class="footer__note">
      <p class="footer__label">A note on the plates</p>
      <p>Images are documentary research plates reproduced with attribution to the original authors. Copyright remains with the rights holders. Corrections and rights enquiries are welcome.</p>
      <a class="text-link text-link--light" href="/editorial-policy/#images">Read the image policy {icon("arrow")}</a>
    </div>
  </div>
  <div class="footer__wordmark" aria-hidden="true">摞砖</div>
  <div class="footer__bottom">
    <p>© 2026 Luozhuan. An independent research desk.</p>
    <p>Built as a static atlas. No trackers, no pop-ups.</p>
  </div>
</footer>"""


def breadcrumb_items(path: str, title: str) -> list[tuple[str, str | None]]:
    items: list[tuple[str, str | None]] = [("Home", "/")]
    if path.startswith("/crafts/"):
        items.append(("Crafts", "/crafts/"))
        if path == "/crafts/textiles/":
            items.append(("Textiles & dyeing", None))
        elif path == "/crafts/embroidery/":
            items.append(("Embroidery", None))
        elif path.startswith("/crafts/embroidery/"):
            items.append(("Embroidery", "/crafts/embroidery/"))
            remainder = path.removeprefix("/crafts/embroidery/").strip("/")
            if remainder:
                segments = remainder.split("/")
                label_map = {
                    "techniques": "Techniques",
                    "objects": "Objects",
                    "motifs": "Motifs",
                    "regions": "Regions",
                }
                for segment in segments[:-1]:
                    items.append((label_map.get(segment, segment.replace("-", " ").title()), None))
                final = segments[-1]
                if final in {"techniques", "objects", "motifs", "regions"}:
                    items.append((label_map[final], None))
                else:
                    items.append((title, None))
            else:
                items.append((title, None))
        else:
            items.append((title, None))
    elif path.startswith("/ethnic-groups/"):
        items.append(("Ethnic groups", "/ethnic-groups/"))
        items.append((title, None))
    elif path.startswith("/collections/"):
        items.append(("Collections", "/collections/"))
        items.append((title, None))
    elif path.startswith("/guides/"):
        items.append(("Guides", "/guides/"))
        pieces = path.removeprefix("/guides/").strip("/").split("/")
        if len(pieces) > 1:
            items.append((pieces[0].replace("-", " ").title(), None))
        items.append((title, None))
    elif path.startswith("/objects/"):
        items.append(("Objects", "/objects/"))
        items.append((title, None))
    elif path.startswith("/motifs/"):
        items.append(("Motifs", "/motifs/"))
        items.append((title, None))
    elif path != "/":
        items.append((title, None))
    return items


def breadcrumbs(path: str, title: str) -> str:
    items = breadcrumb_items(path, title)
    parts = []
    for index, (label, href) in enumerate(items):
        if index:
            parts.append('<span class="crumb-sep" aria-hidden="true">/</span>')
        if href and index < len(items) - 1:
            parts.append(f'<a href="{esc(href)}">{esc(label)}</a>')
        else:
            parts.append(f'<span aria-current="page">{esc(label)}</span>')
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb">{"".join(parts)}</nav>'


def social_image(key: str = "miao-red-dragon") -> str:
    return f"{IMAGE_BASE}/{image_meta(key)['fallback']}"


def structured_data(
    *,
    path: str,
    title: str,
    description: str,
    page_type: str = "WebPage",
    image_key: str | None = None,
    article: dict[str, Any] | None = None,
    faq: list[dict[str, str]] | None = None,
    extra: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    graph: list[dict[str, Any]] = [
        {
            "@type": "Organization",
            "@id": f"{SITE_URL}/#organization",
            "name": "Luozhuan",
            "alternateName": "摞砖",
            "url": SITE_URL,
            "email": content.SITE["email"],
            "description": content.SITE["description"],
            "logo": {
                "@type": "ImageObject",
                "url": f"{SITE_URL}/favicon.svg",
            },
        },
        {
            "@type": "WebSite",
            "@id": f"{SITE_URL}/#website",
            "url": SITE_URL,
            "name": "Luozhuan",
            "description": content.SITE["description"],
            "publisher": {"@id": f"{SITE_URL}/#organization"},
            "inLanguage": "en",
            "potentialAction": {
                "@type": "SearchAction",
                "target": f"{SITE_URL}/search/?q={{search_term_string}}",
                "query-input": "required name=search_term_string",
            },
        },
    ]

    web_page: dict[str, Any] = {
        "@type": page_type,
        "@id": f"{url(path)}#webpage",
        "url": url(path),
        "name": title,
        "description": description,
        "isPartOf": {"@id": f"{SITE_URL}/#website"},
        "inLanguage": "en",
    }
    if image_key:
        web_page["primaryImageOfPage"] = {
            "@type": "ImageObject",
            "url": social_image(image_key),
        }
    graph.append(web_page)

    if article:
        article_type = article.get("schema_type", "Article")
        if article_type not in {"Article", "HowTo", "CollectionPage"}:
            article_type = "Article"
        article_ld: dict[str, Any] = {
            "@type": article_type,
            "@id": f"{url(path)}#article",
            "headline": article["title"],
            "description": article["description"],
            "url": url(path),
            "mainEntityOfPage": {"@id": f"{url(path)}#webpage"},
            "datePublished": "2026-12-08",
            "dateModified": "2026-12-08",
            "author": {
                "@type": "Organization",
                "name": content.SITE["editorial_desk"],
                "url": f"{SITE_URL}/about/",
            },
            "publisher": {"@id": f"{SITE_URL}/#organization"},
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "inLanguage": "en",
        }
        if article.get("image"):
            article_ld["image"] = [social_image(article["image"])]
        citations = []
        for source_key in article.get("sources", []):
            source = content.SOURCES[source_key]
            citation = {
                "@type": "ScholarlyArticle",
                "name": source["title"],
                "author": {"@type": "Person", "name": source["author"]},
                "datePublished": source["year"],
                "inLanguage": "zh" if source["language"] == "Chinese" else "en",
            }
            citations.append(citation)
        if citations:
            article_ld["citation"] = citations
        if article_type == "HowTo":
            steps = []
            for block in article["blocks"]:
                if block["type"] == "steps":
                    for step in block["items"]:
                        steps.append(
                            {
                                "@type": "HowToStep",
                                "name": step["title"],
                                "text": re.sub("<[^>]+>", "", step["text"]),
                            }
                        )
            if steps:
                article_ld["step"] = steps
        graph.append(article_ld)

        crumbs = breadcrumb_items(path, title)
        graph.append(
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": position,
                        "name": label,
                        **(
                            {"item": url(href)}
                            if href
                            else {"item": url(path)}
                        ),
                    }
                    for position, (label, href) in enumerate(crumbs, start=1)
                ],
            }
        )

    if faq:
        graph.append(
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": item["q"],
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": item["a"],
                        },
                    }
                    for item in faq
                ],
            }
        )

    if extra:
        graph.extend(extra)

    return {"@context": "https://schema.org", "@graph": graph}


def page_head(
    *,
    title: str,
    description: str,
    path: str,
    page_type: str = "WebPage",
    image_key: str | None = None,
    article: dict[str, Any] | None = None,
    faq: list[dict[str, str]] | None = None,
) -> str:
    full_title = title if "Luozhuan" in title else f"{title} · Luozhuan"
    canonical = url(path)
    ld = structured_data(
        path=path,
        title=title,
        description=description,
        page_type=page_type,
        image_key=image_key,
        article=article,
        faq=faq,
    )
    ld_json = json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace(
        "<", "\\u003c"
    )
    og_image = social_image(image_key or "miao-red-dragon")
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}">
<meta name="theme-color" content="#f2ead9">
<meta name="color-scheme" content="light">
<meta property="og:type" content="{'article' if article else 'website'}">
<meta property="og:site_name" content="Luozhuan">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{esc(og_image)}">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{esc(og_image)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="application/rss+xml" title="Luozhuan field notes" href="/rss.xml">
<link rel="preload" href="/assets/fonts/fraunces-roman-300-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/ibm-plex-sans-roman-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{esc(CSS_URL)}">
<script type="application/ld+json">{ld_json}</script>"""


def layout(
    *,
    path: str,
    title: str,
    description: str,
    body: str,
    page_type: str = "WebPage",
    image_key: str | None = None,
    article: dict[str, Any] | None = None,
    faq: list[dict[str, str]] | None = None,
    body_class: str = "",
) -> str:
    classes = f"page {body_class}".strip()
    return f"""<!doctype html>
<html lang="en">
<head>
{page_head(title=title, description=description, path=path, page_type=page_type, image_key=image_key, article=article, faq=faq)}
</head>
<body class="{esc(classes)}" data-page="{esc(path)}">
<a class="skip-link" href="#main">Skip to content</a>
{header(path)}
<main id="main">
{body}
</main>
{footer()}
<script src="{esc(JS_URL)}" defer></script>
</body>
</html>
"""


def word_count(article: dict[str, Any]) -> int:
    text: list[str] = [article["lede"]]
    for block in article["blocks"]:
        if "html" in block:
            text.append(block["html"])
        if "text" in block:
            text.append(block["text"])
        for item in block.get("items", []):
            if isinstance(item, str):
                text.append(item)
            elif isinstance(item, dict):
                text.extend(str(value) for value in item.values())
        for row in block.get("rows", []):
            text.extend(str(cell) for cell in row)
    words = re.sub("<[^>]+>", " ", " ".join(text))
    return len(words.split())


def reading_time(article: dict[str, Any]) -> str:
    for key, value in article["meta"]:
        if key.lower() == "reading time":
            return value
    minutes = max(1, round(word_count(article) / 210))
    return f"{minutes} min"


def toc_entries(blocks: Iterable[dict[str, Any]]) -> list[tuple[str, str]]:
    entries = []
    section = 0
    for block in blocks:
        if block["type"] == "h2":
            section += 1
            entries.append((f"section-{section}", block["text"]))
    return entries


def stitch_mark(mark: str) -> str:
    data = content.STITCH_MARKS.get(mark)
    if not data:
        return ""
    return f'<div class="stitch-mark" aria-hidden="true">{data["svg"]}</div>'


def link_card(item: dict[str, Any], index: int) -> str:
    tag = "a" if item.get("url") else "div"
    attributes = f'href="{esc(item["url"])}"' if item.get("url") else ""
    classes = "link-card" + ("" if item.get("url") else " link-card--static")
    media = ""
    if item.get("image"):
        media = (
            '<div class="link-card__media">'
            + picture(
                item["image"],
                sizes="(max-width: 720px) 100vw, (max-width: 1100px) 45vw, 30vw",
                class_name="link-card__img",
            )
            + "</div>"
        )
    elif item.get("mark"):
        media = f'<div class="link-card__media link-card__media--mark">{stitch_mark(item["mark"])}</div>'
    kicker = item.get("kicker", "")
    label_cn = item.get("label_cn", "")
    cn_html = f'<span class="link-card__cn">{esc(label_cn)}</span>' if label_cn else ""
    cta = (
        f'<span class="link-card__cta">Read {icon("arrow")}</span>'
        if item.get("url")
        else '<span class="link-card__cta link-card__cta--muted">In research</span>'
    )
    return f"""
<{tag} class="{classes}" {attributes}>
  {media}
  <span class="link-card__num">{index:02d}</span>
  <span class="link-card__kicker">{esc(kicker)} {cn_html}</span>
  <h3 class="link-card__title">{esc(item["title"])}</h3>
  <p class="link-card__description">{esc(item["description"])}</p>
  {cta}
</{tag}>"""


def render_blocks(blocks: list[dict[str, Any]]) -> str:
    output: list[str] = []
    section = 0
    for block in blocks:
        kind = block["type"]
        if kind == "lead":
            output.append(f'<p class="prose-lead">{block["html"]}</p>')
        elif kind == "p":
            output.append(f"<p>{block['html']}</p>")
        elif kind == "h2":
            section += 1
            output.append(
                f'<h2 id="section-{section}"><span class="h2-num">{section:02d}</span>'
                f'<span>{esc(block["text"])}</span></h2>'
            )
        elif kind == "h3":
            output.append(f"<h3>{esc(block['text'])}</h3>")
        elif kind == "quote":
            cite = (
                f'<cite>{esc(block["cite"])}</cite>' if block.get("cite") else ""
            )
            output.append(
                f'<blockquote><p>{block["html"]}</p>{cite}</blockquote>'
            )
        elif kind == "figure":
            image = content.IMAGES[block["image"]]
            output.append(
                plate(
                    block["image"],
                    caption=block.get("caption") or image["caption"],
                    credit=block.get("credit") or image["credit"],
                    sizes="(max-width: 900px) 100vw, 760px",
                    class_name="prose-plate",
                )
            )
        elif kind == "callout":
            variant = block.get("variant", "note")
            output.append(
                f'<aside class="callout callout--{esc(variant)}">'
                f'<p class="callout__label">{esc(block["title"])}</p>'
                f'<div class="callout__body">{block["html"]}</div></aside>'
            )
        elif kind == "keypoints":
            items = "".join(f"<li>{item}</li>" for item in block["items"])
            output.append(
                '<section class="keypoints">'
                f'<p class="keypoints__label">{esc(block["title"])}</p>'
                f"<ul>{items}</ul></section>"
            )
        elif kind == "ul":
            items = "".join(f"<li>{item}</li>" for item in block["items"])
            output.append(f'<ul class="bullet-list">{items}</ul>')
        elif kind == "steps":
            items = []
            for index, item in enumerate(block["items"], start=1):
                items.append(
                    '<li class="step">'
                    f'<span class="step__num">{index:02d}</span>'
                    f'<div class="step__body"><h3>{esc(item["title"])}</h3>'
                    f'<p>{esc(item["text"])}</p></div></li>'
                )
            output.append(f'<ol class="steps">{"".join(items)}</ol>')
        elif kind == "table":
            head = "".join(f"<th scope=\"col\">{esc(cell)}</th>" for cell in block["headers"])
            rows = "".join(
                "<tr>"
                + "".join(f"<td>{esc(cell)}</td>" for cell in row)
                + "</tr>"
                for row in block["rows"]
            )
            caption = (
                f"<figcaption>{esc(block['caption'])}</figcaption>"
                if block.get("caption")
                else ""
            )
            output.append(
                '<figure class="ledger"><div class="ledger__scroll"><table>'
                f"<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>"
                f"{caption}</figure>"
            )
        elif kind == "link_cards":
            cards = "".join(
                link_card(item, index)
                for index, item in enumerate(block["items"], start=1)
            )
            output.append(f'<div class="link-grid">{cards}</div>')
        elif kind == "feature":
            image = (
                f'<div class="feature-block__media">{picture(block["image"], sizes="(max-width: 900px) 100vw, 55vw")}</div>'
                if block.get("image")
                else ""
            )
            output.append(
                f'<a class="feature-block" href="{esc(block["url"])}">'
                f"{image}<div class=\"feature-block__body\">"
                f'<span class="link-card__kicker">{esc(block["kicker"])}</span>'
                f'<h3>{esc(block["title"])}</h3><p>{esc(block["description"])}</p>'
                f'<span class="link-card__cta">Open {icon("arrow")}</span></div></a>'
            )
    return "\n".join(output)


def plate_class(key: str) -> str:
    meta = image_meta(key)
    classes = ["plate"]
    if max(variant["width"] for variant in meta["variants"]) < 720:
        classes.append("plate--small")
    aspect = float(meta["aspect_ratio"])
    if aspect >= 2.35:
        classes.append("plate--band")
    if aspect <= 0.68:
        classes.append("plate--tall")
    return " ".join(classes)


def article_rail(article: dict[str, Any]) -> str:
    meta_rows = "".join(
        f"<div><dt>{esc(key)}</dt><dd>{esc(value)}</dd></div>"
        for key, value in article["meta"]
    )
    rail_rows = "".join(
        f"<div><dt>{esc(key)}</dt><dd>{esc(value)}</dd></div>"
        for key, value in article["rail"]
    )
    toc = toc_entries(article["blocks"])
    toc_html = ""
    if len(toc) > 1:
        toc_html = (
            '<div class="rail-block">'
            '<p class="rail-label">In this dossier</p>'
            '<nav class="toc" aria-label="On this page"><ol>'
            + "".join(
                f'<li><a href="#{esc(anchor)}"><span>{index:02d}</span>{esc(label)}</a></li>'
                for index, (anchor, label) in enumerate(toc, start=1)
            )
            + "</ol></nav></div>"
        )
    return f"""
<aside class="dossier-rail">
  <div class="rail-block">
    <p class="rail-label">Dossier file</p>
    <dl class="meta-list">{meta_rows}</dl>
  </div>
  {f'<div class="rail-block"><p class="rail-label">At a glance</p><dl class="meta-list meta-list--rail">{rail_rows}</dl></div>' if rail_rows else ''}
  {toc_html}
  <div class="rail-block rail-block--quiet">
    <p class="rail-label">Source base</p>
    <p class="rail-note">{len(article['sources'])} research {('source' if len(article['sources']) == 1 else 'sources')} underpin this page. Each is listed in full at the foot of the dossier.</p>
    <a class="text-link" href="/editorial-policy/">How we source {icon("arrow")}</a>
  </div>
</aside>"""


def source_list(article: dict[str, Any]) -> str:
    items = []
    for index, source_key in enumerate(article["sources"], start=1):
        source = content.SOURCES[source_key]
        title_cn = (
            f'<span class="bib__cn">{esc(source["title_cn"])}</span>'
            if source.get("title_cn")
            else ""
        )
        items.append(
            '<li class="bib">'
            f'<span class="bib__num">{index:02d}</span>'
            '<div class="bib__body">'
            f'<p class="bib__author">{esc(source["author"])}'
            f'{f" ({esc(source["author_cn"])})" if source.get("author_cn") else ""}</p>'
            f'<p class="bib__title">{esc(source["title"])}</p>'
            f"{title_cn}"
            f'<p class="bib__meta">{esc(source["type"])} · {esc(source["institution"])} · {esc(source["year"])}</p>'
            f'<p class="bib__note">{esc(source["note"])}</p>'
            "</div></li>"
        )
    return f"""
<section class="source-notes" id="sources">
  <header class="section-mini">
    <p class="section-mini__index">Sources</p>
    <h2>Research base</h2>
    <p>These are the studies used for this dossier. Specific claims are checked against them; interpretation remains the responsibility of the Luozhuan desk.</p>
  </header>
  <ol class="bibliography">{"".join(items)}</ol>
  <p class="source-notes__footnote">Images are reproduced as documentary plates with the author and thesis credited. Copyright remains with the original rights holders. See the <a href="/editorial-policy/#images">image policy</a>.</p>
</section>"""


def related_section(article: dict[str, Any]) -> str:
    cards = "".join(
        f'<a class="related-card" href="{esc(item["url"])}">'
        f'<span class="related-card__kicker">{esc(item["kicker"])}</span>'
        f'<span class="related-card__title">{esc(item["title"])}</span>'
        f'<span class="related-card__arrow">{icon("arrow")}</span></a>'
        for item in article["related"]
    )
    return f"""
<section class="related">
  <header class="section-mini section-mini--row">
    <div><p class="section-mini__index">Continue</p><h2>Nearby in the atlas</h2></div>
    <a class="text-link" href="/crafts/">All crafts {icon("arrow")}</a>
  </header>
  <div class="related-grid">{cards}</div>
</section>"""


def faq_section(article: dict[str, Any]) -> str:
    if not article["faq"]:
        return ""
    items = "".join(
        f'<details class="faq-item"><summary>{esc(item["q"])}</summary>'
        f'<div class="faq-item__body">{esc(item["a"])}</div></details>'
        for item in article["faq"]
    )
    return f"""
<section class="faq" id="questions">
  <header class="section-mini">
    <p class="section-mini__index">Questions</p>
    <h2>Practical notes</h2>
  </header>
  {items}
</section>"""


def render_article(article: dict[str, Any]) -> str:
    image_key = article["image"]
    hero_caption = article["image_caption"] or content.IMAGES[image_key]["caption"]
    hero_credit = article["image_credit"] or content.IMAGES[image_key]["credit"]
    toc = toc_entries(article["blocks"])
    body = f"""
<article class="dossier">
  {breadcrumbs(article["path"], article["title"])}
  <header class="dossier-head">
    <div class="dossier-head__main">
      <p class="eyebrow"><span class="eyebrow__rule"></span>{esc(article["eyebrow"])}</p>
      <h1>{esc(article["title"])}</h1>
      <p class="dossier-lede">{esc(article["lede"])}</p>
    </div>
    <div class="dossier-stamp">
      <span class="dossier-stamp__kind">{esc(article["kind"])}</span>
      <span class="dossier-stamp__row">Updated {esc(article["updated"])}</span>
      <span class="dossier-stamp__row">{reading_time(article)} reading time</span>
      <span class="dossier-stamp__row">{len(article["sources"])} sources</span>
    </div>
  </header>
  <div class="dossier-plate">
    {plate(
        image_key,
        caption=hero_caption,
        credit=hero_credit,
        sizes="(max-width: 1000px) 100vw, 1280px",
        class_name=plate_class(image_key) + " dossier-hero",
        loading="eager",
        fetchpriority="high",
    )}
  </div>
  <div class="dossier-grid">
    {article_rail(article)}
    <div class="prose">
      {render_blocks(article["blocks"])}
      {faq_section(article)}
    </div>
  </div>
  {source_list(article)}
  {related_section(article)}
</article>"""
    return layout(
        path=article["path"],
        title=article["seo_title"],
        description=article["description"],
        body=body,
        page_type="Article",
        image_key=image_key,
        article=article,
        faq=article["faq"],
        body_class="page--dossier",
    )


ARTICLES_BY_PATH = {article["path"]: article for article in content.ARTICLES}


def hero_plate(
    key: str,
    title: str,
    *,
    class_name: str,
    loading: str = "lazy",
    priority: bool = False,
) -> str:
    return f"""
<figure class="{esc(class_name)}">
  <div class="plate-frame">{picture(key, sizes="(max-width: 720px) 90vw, (max-width: 1100px) 44vw, 34vw", loading=loading, fetchpriority="high" if priority else None)}</div>
  <figcaption><span class="plate-no">Plate {PLATE_NUMBERS[key]}</span><span>{esc(title)}</span></figcaption>
</figure>"""


def home_page() -> str:
    featured = [
        ("Guide", "/guides/buying/embroidery/", "Buying with provenance"),
        ("Guide", "/guides/authenticity/embroidery/", "Hand or machine?"),
        ("Collection", "/collections/four-embroidery-methods/", "Four moves, side by side"),
    ]
    reading_cards = []
    for index, (kicker, path, label) in enumerate(featured, start=1):
        article = ARTICLES_BY_PATH[path]
        reading_cards.append(
            f'<a class="reading-card" href="{esc(path)}">'
            f'<span class="reading-card__num">{index:02d}</span>'
            f'<span class="reading-card__kicker">{esc(kicker)}</span>'
            f'<span class="reading-card__title">{esc(article["title"])}</span>'
            f'<span class="reading-card__desc">{esc(article["description"])}</span>'
            f'<span class="reading-card__cta">{esc(label)} {icon("arrow")}</span></a>'
        )

    move_cards = []
    for index, card in enumerate(content.TECHNIQUE_CARDS, start=1):
        move_cards.append(
            f'<a class="move-card" href="{esc(card["url"])}">'
            f'<span class="move-card__num">{index:02d}</span>'
            f'<div class="move-card__mark">{content.STITCH_MARKS[card["mark"]]["svg"]}</div>'
            f'<span class="move-card__cn">{esc(card["cn"])}</span>'
            f'<h3>{esc(card["title"])}</h3>'
            f'<p>{esc(card["description"])}</p>'
            f'<span class="move-card__cta">Open study {icon("arrow")}</span></a>'
        )

    region_cards = []
    for index, item in enumerate(content.REGION_DOSSiers, start=1):
        region_cards.append(
            f'<a class="region-card" href="{esc(item["url"])}">'
            '<div class="region-card__media">'
            f'{picture(item["image"], sizes="(max-width: 720px) 100vw, (max-width: 1100px) 50vw, 33vw", class_name="region-card__img")}'
            "</div>"
            f'<span class="region-card__num">{index:02d}</span>'
            f'<span class="region-card__kicker">{esc(item["kicker"])}</span>'
            f'<h3>{esc(item["title"])}</h3>'
            f'<p>{esc(item["description"])}</p>'
            f'<span class="region-card__cta">Read region {icon("arrow")}</span></a>'
        )

    family_rows = []
    for index, family in enumerate(content.FAMILIES, start=1):
        name = esc(family["name"])
        if family["url"]:
            name = f'<a href="{esc(family["url"])}">{name}</a>'
        status_class = "is-open" if family["status"] == "Open" else "is-research"
        family_rows.append(
            "<tr>"
            f'<td class="register-num">{index:02d}</td>'
            f'<td class="register-name">{name}<span>{esc(family["name_cn"])}</span></td>'
            f'<td class="register-craft">{esc(family["crafts"])}</td>'
            f'<td class="register-count">{family["mapped"]}</td>'
            f'<td><span class="status {status_class}">{esc(family["status"])}</span></td>'
            "</tr>"
        )

    body = f"""
<div class="home">
  <section class="hero">
    <div class="hero__copy">
      <p class="eyebrow"><span class="eyebrow__rule"></span>Field atlas · Volume one</p>
      <h1 class="hero__title">The thread<br>keeps the <em>memory.</em></h1>
      <p class="hero__lede">An independent English atlas of Chinese ethnic craft, read through the object, the technique and the place that made it.</p>
      <div class="hero__actions">
        <a class="button" href="/crafts/textiles/">Enter the atlas {icon("arrow")}</a>
        <a class="text-link" href="/about/">Read the method</a>
      </div>
      <dl class="hero__facts">
        <div><dt>Published</dt><dd>{len(content.ARTICLES)} dossiers</dd></div>
        <div><dt>Plates</dt><dd>{len(content.IMAGES)} documentary images</dd></div>
        <div><dt>Field base</dt><dd>6 regional studies</dd></div>
      </dl>
    </div>
    <div class="hero__plates">
      {hero_plate("miao-red-dragon", "Miao festival panel · Xijiang, Guizhou", class_name="hero-plate hero-plate--main", loading="eager", priority=True)}
      <div class="hero__plates-pair">
        {hero_plate("chaozhou-gold-phoenix", "Chaozhou gold · Guangdong", class_name="hero-plate hero-plate--small")}
        {hero_plate("bai-blue-peonies", "Bai peonies · Heqing, Yunnan", class_name="hero-plate hero-plate--small")}
      </div>
      <p class="hero__plate-note">Research plates, not stock photography. Every image is tied to a named study and a specific object.</p>
    </div>
  </section>

  <div class="thread-band" aria-hidden="true">
    <div class="thread-band__track">
      <span>苗绣</span><i></i><span>Miao embroidery</span><i></i><span>潮绣</span><i></i><span>Chaozhou gold</span><i></i><span>惠安女服饰</span><i></i><span>Hui'an dress</span><i></i><span>羌绣</span><i></i><span>Qiang geometry</span><i></i><span>白族刺绣</span><i></i><span>Bai shading</span><i></i>
    </div>
  </div>

  <section class="section section--chapter">
    <header class="section-head">
      <p class="section-head__index">01</p>
      <div class="section-head__title">
        <p class="eyebrow">The first chapter</p>
        <h2>Textiles &amp; dyeing</h2>
      </div>
      <p class="section-head__note">Cloth as a carrier of memory, rank and locality. The atlas begins where the evidence is strongest: embroidery, read across six field traditions.</p>
    </header>
    <div class="chapter-grid">
      <a class="chapter-plate" href="/crafts/textiles/">
        <div class="chapter-plate__media">{picture("miao-family-panel", sizes="(max-width: 900px) 100vw, 55vw")}</div>
        <span class="chapter-plate__label">Family portrait · Xijiang, Guizhou</span>
        {icon("arrow", "chapter-plate__arrow")}
      </a>
      <div class="chapter-copy">
        <p class="chapter-copy__lead">A textile is never just a surface. Its ground decides how a thread sits, how light behaves and how long an object can survive.</p>
        <p>This first volume follows embroidery through six regional traditions—Guizhou, Hunan, Fujian, Guangdong, Sichuan and Yunnan—and through the techniques that make each one legible. The unit is not “Chinese embroidery.” It is a made object in a particular place.</p>
        <div class="chapter-list">
          <a href="/crafts/embroidery/"><span>01</span><strong>Embroidery dossier</strong><em>The full field guide</em>{icon("arrow")}</a>
          <a href="/collections/four-embroidery-methods/"><span>02</span><strong>Four technique studies</strong><em>Split, fill, layer, shade</em>{icon("arrow")}</a>
          <a href="/crafts/textiles/"><span>03</span><strong>Textiles &amp; dyeing</strong><em>The family register</em>{icon("arrow")}</a>
        </div>
        <a class="text-link" href="/crafts/textiles/">Open the family dossier {icon("arrow")}</a>
      </div>
    </div>
  </section>

  <section class="section section--dark section--moves">
    <header class="section-head section-head--light">
      <p class="section-head__index">02</p>
      <div class="section-head__title">
        <p class="eyebrow">Four moves</p>
        <h2>How a surface is built</h2>
      </div>
      <p class="section-head__note">A stitch is a small decision repeated until it becomes a surface. These four studies begin with the problem, not the stitch name.</p>
    </header>
    <div class="move-grid">{"".join(move_cards)}</div>
  </section>

  <section class="section section--places">
    <header class="section-head">
      <p class="section-head__index">03</p>
      <div class="section-head__title">
        <p class="eyebrow">Place is a method</p>
        <h2>Six regional dossiers</h2>
      </div>
      <p class="section-head__note">The same flower, dragon or butterfly changes when the climate, dress system and local economy change. Start with the place.</p>
    </header>
    <div class="region-grid">{"".join(region_cards)}</div>
    <div class="section-foot">
      <a class="text-link" href="/regions/">All places in the atlas {icon("arrow")}</a>
      <span>Six field studies · more in research</span>
    </div>
  </section>

  <section class="section section--reading">
    <header class="section-head">
      <p class="section-head__index">04</p>
      <div class="section-head__title">
        <p class="eyebrow">Reading room</p>
        <h2>Field guides &amp; visual essays</h2>
      </div>
      <p class="section-head__note">Practical notes for looking, buying and comparing—written to be useful with an object in hand.</p>
    </header>
    <div class="reading-grid">{"".join(reading_cards)}</div>
    <a class="source-strip" href="/sources/">
      <span class="source-strip__label">Source register</span>
      <span class="source-strip__title">The theses and institutional references behind the atlas</span>
      <span class="source-strip__cta">{len(content.SOURCES)} sources {icon("arrow")}</span>
    </a>
  </section>

  <section class="section section--register">
    <header class="section-head">
      <p class="section-head__index">05</p>
      <div class="section-head__title">
        <p class="eyebrow">The wider atlas</p>
        <h2>A research register, not a doorway farm</h2>
      </div>
      <p class="section-head__note">The atlas is being built family by family. A name appears here when it belongs in the plan; it becomes a page only when the research supports one.</p>
    </header>
    <div class="register-wrap">
      <table class="register-table">
        <thead><tr><th>No.</th><th>Family</th><th>Constituent crafts</th><th>Mapped</th><th>Status</th></tr></thead>
        <tbody>{"".join(family_rows)}</tbody>
      </table>
    </div>
    <div class="register-note">
      <p><strong>What “mapped” means.</strong> It is the number of pages in the working taxonomy for that family—not the number published. The launch edition publishes the textile chapter first because the supplied research supports specific, source-linked claims there.</p>
      <a class="text-link" href="/crafts/">See the craft register {icon("arrow")}</a>
    </div>
  </section>

  <section class="method-strip">
    <p class="method-strip__label">Our test for a page</p>
    <blockquote>If a page could be moved to another craft by changing only the nouns, it should not exist.</blockquote>
    <a class="text-link text-link--light" href="/editorial-policy/">Read the editorial policy {icon("arrow")}</a>
  </section>

  <section class="home-cta">
    <p class="eyebrow">Follow the slow atlas</p>
    <h2>One field note, when there is something worth saying.</h2>
    <p>No daily feed, no scraped news. Write to the desk for corrections, source leads or research collaborations.</p>
    <a class="button button--dark" href="mailto:hello@luozhuan.com?subject=Luozhuan%20field%20note">{icon("mail")} Write to the desk</a>
  </section>
</div>"""
    return layout(
        path="/",
        title="Luozhuan — An atlas of China's living crafts",
        description=content.SITE["description"],
        body=body,
        page_type="WebSite",
        image_key="miao-red-dragon",
        body_class="page--home",
    )


def index_hero(
    *,
    kicker: str,
    title: str,
    lede: str,
    stats: list[tuple[str, str]],
    note: str = "",
) -> str:
    stat_html = "".join(
        f'<div><dt>{esc(label)}</dt><dd>{esc(value)}</dd></div>' for value, label in stats
    )
    note_html = f'<p class="index-hero__note">{esc(note)}</p>' if note else ""
    return f"""
<header class="index-hero">
  <p class="eyebrow"><span class="eyebrow__rule"></span>{esc(kicker)}</p>
  <div class="index-hero__grid">
    <h1>{esc(title)}</h1>
    <div class="index-hero__side">
      <p class="index-hero__lede">{esc(lede)}</p>
      {note_html}
    </div>
  </div>
  <dl class="index-hero__stats">{stat_html}</dl>
</header>"""


def dossier_card(article: dict[str, Any], index: int, *, large: bool = False) -> str:
    classes = "dossier-card" + (" dossier-card--large" if large else "")
    return f"""
<a class="{classes}" href="{esc(article["path"])}">
  <div class="dossier-card__media">
    {picture(article["image"], sizes="(max-width: 720px) 100vw, (max-width: 1100px) 50vw, 40vw", class_name="dossier-card__img")}
    <span class="dossier-card__num">{index:02d}</span>
  </div>
  <div class="dossier-card__body">
    <span class="dossier-card__kicker">{esc(article["kind"])}</span>
    <h3>{esc(article["title"])}</h3>
    <p>{esc(article["description"])}</p>
    <span class="dossier-card__meta">{reading_time(article)} · {len(article["sources"])} sources</span>
    <span class="dossier-card__cta">Open dossier {icon("arrow")}</span>
  </div>
</a>"""


def section_heading(number: str, kicker: str, title: str, note: str = "") -> str:
    note_html = f'<p class="section-head__note">{esc(note)}</p>' if note else ""
    return f"""
<header class="section-head">
  <p class="section-head__index">{esc(number)}</p>
  <div class="section-head__title"><p class="eyebrow">{esc(kicker)}</p><h2>{esc(title)}</h2></div>
  {note_html}
</header>"""


def crafts_index() -> str:
    textiles = ARTICLES_BY_PATH["/crafts/textiles/"]
    embroidery = ARTICLES_BY_PATH["/crafts/embroidery/"]
    family_rows = []
    for index, family in enumerate(content.FAMILIES, start=1):
        name = esc(family["name"])
        if family["url"]:
            name = f'<a href="{esc(family["url"])}">{name}</a>'
        status_class = "is-open" if family["status"] == "Open" else "is-research"
        family_rows.append(
            "<tr>"
            f'<td class="register-num">{index:02d}</td>'
            f'<td class="register-name">{name}<span>{esc(family["name_cn"])}</span></td>'
            f'<td class="register-craft">{esc(family["crafts"])}</td>'
            f'<td class="register-count">{family["mapped"]}</td>'
            f'<td><span class="status {status_class}">{esc(family["status"])}</span></td>'
            "</tr>"
        )
    body = f"""
<div class="index-page">
  {index_hero(
      kicker="Atlas index · 工艺",
      title="Crafts and material families",
      lede="Ten material families, each organised around a distinct set of technical problems. The launch edition opens the textile family first.",
      stats=[("10", "material families"), ("565", "mapped craft pages"), ("2", "published dossiers"), ("143", "textile pages mapped")],
      note="A family becomes a column only when it can support a real body of pages. We do not turn a single craft into a thin hub.",
  )}
  <section class="index-section">
    {section_heading("01", "Published", "The textile chapter", "This is the part of the atlas with enough source material to publish now.")}
    <div class="card-grid">
      {dossier_card(textiles, 1, large=True)}
      {dossier_card(embroidery, 2, large=True)}
    </div>
  </section>
  <section class="index-section">
    {section_heading("02", "Structure", "How a craft column is built", "A family page is a curated entry point, not a list. Each published column is designed to answer the same ten questions.")}
    <div class="structure-grid">
      <div class="structure-card"><span>01</span><h3>Definition</h3><p>What the craft is—and what it is not.</p></div>
      <div class="structure-card"><span>02</span><h3>Technique</h3><p>The moves that change the surface.</p></div>
      <div class="structure-card"><span>03</span><h3>Object</h3><p>What gets made, worn or used.</p></div>
      <div class="structure-card"><span>04</span><h3>Place</h3><p>Where the practice lives and how it differs.</p></div>
      <div class="structure-card"><span>05</span><h3>Source</h3><p>The studies and makers behind a claim.</p></div>
      <div class="structure-card"><span>06</span><h3>Judgement</h3><p>A guide to looking and buying with care.</p></div>
    </div>
  </section>
  <section class="index-section">
    {section_heading("03", "Register", "The ten families", "Counts are pages in the working taxonomy, not pages published. Status is deliberately visible.")}
    <div class="register-wrap">
      <table class="register-table">
        <thead><tr><th>No.</th><th>Family</th><th>Constituent crafts</th><th>Mapped</th><th>Status</th></tr></thead>
        <tbody>{"".join(family_rows)}</tbody>
      </table>
    </div>
  </section>
</div>"""
    return layout(
        path="/crafts/",
        title="Crafts and material families",
        description="Ten material families in the Luozhuan atlas of Chinese craft, with the textile chapter open and the wider register in research.",
        body=body,
        page_type="CollectionPage",
        image_key="huian-textile-stack",
        body_class="page--index",
    )


def ethnic_groups_index() -> str:
    published = [
        ARTICLES_BY_PATH["/ethnic-groups/miao/"],
        ARTICLES_BY_PATH["/ethnic-groups/qiang/"],
        ARTICLES_BY_PATH["/ethnic-groups/bai/"],
    ]
    cards = "".join(dossier_card(article, index) for index, article in enumerate(published, start=1))
    published_slugs = {article["path"].strip("/").split("/")[-1]: article for article in published}
    group_items = []
    for index, name in enumerate(content.ETHNIC_GROUPS, start=1):
        slug = re.sub(r"[^a-z0-9-]", "", name.lower().replace("'", "").replace(" ", "-"))
        article = published_slugs.get(slug)
        if article:
            group_items.append(
                f'<li class="is-published"><span class="group-num">{index:02d}</span>'
                f'<a href="{esc(article["path"])}">{esc(name)}</a>'
                '<span class="group-status">open</span></li>'
            )
        else:
            group_items.append(
                f'<li><span class="group-num">{index:02d}</span>'
                f'<span>{esc(name)}</span><span class="group-status">research</span></li>'
            )
    body = f"""
<div class="index-page">
  {index_hero(
      kicker="Atlas index · 民族",
      title="Ethnic groups",
      lede="A working index of the communities whose craft practices belong in this atlas, including cultural groups that are not part of the official fifty-six.",
      stats=[("55", "groups indexed"), ("3", "published dossiers"), ("6", "regions in the field base"), ("0", "empty doorway pages")],
      note="A name is listed when it belongs in the plan. It becomes a link only when there is enough research to support a real page.",
  )}
  <section class="index-section">
    {section_heading("01", "Published", "Three starting points", "Each dossier is anchored in a named field study and a set of documentary plates.")}
    <div class="card-grid card-grid--three">{cards}</div>
  </section>
  <section class="index-section">
    {section_heading("02", "Register", "The working index", "Published groups are marked. Everything else is in research, not hidden and not published as a placeholder.")}
    <ol class="group-index">{"".join(group_items)}</ol>
  </section>
</div>"""
    return layout(
        path="/ethnic-groups/",
        title="Ethnic groups",
        description="An English index of Chinese ethnic groups and the craft traditions represented in the Luozhuan atlas.",
        body=body,
        page_type="CollectionPage",
        image_key="miao-family-panel",
        body_class="page--index",
    )


def regions_index() -> str:
    cards = []
    for index, item in enumerate(content.REGION_DOSSiers, start=1):
        article = ARTICLES_BY_PATH[item["url"]]
        cards.append(
            f'<a class="place-card" href="{esc(item["url"])}">'
            '<div class="place-card__media">'
            f'{picture(item["image"], sizes="(max-width: 720px) 100vw, (max-width: 1100px) 50vw, 42vw", class_name="place-card__img")}'
            "</div>"
            f'<span class="place-card__num">{index:02d}</span>'
            f'<span class="place-card__kicker">{esc(item["kicker"])}</span>'
            f'<h2>{esc(item["title"])}</h2>'
            f'<p>{esc(item["description"])}</p>'
            f'<span class="place-card__meta">{reading_time(article)} · {len(article["sources"])} sources</span>'
            f'<span class="place-card__cta">Read the field dossier {icon("arrow")}</span></a>'
        )
    body = f"""
<div class="index-page">
  {index_hero(
      kicker="Atlas index · 地域",
      title="Places",
      lede="Place is not a backdrop. Climate, dress, labour and local fashion decide what a craft can become. These six field dossiers are the current geographic base of the atlas.",
      stats=[("6", "field regions"), ("6", "regional dossiers"), ("3", "provinces in depth"), ("1", "craft family opened")],
      note="We do not build a page for every province, city or village. A place earns a dossier when it has a distinct craft fact that cannot be replaced by another location.",
  )}
  <section class="index-section">
    <div class="place-grid">{"".join(cards)}</div>
  </section>
  <section class="index-section index-section--narrow">
    {section_heading("Next", "On the desk", "The next places in research", "These are working leads, not published pages. They appear here so the atlas is honest about what is still missing.")}
    <ul class="next-list">
      <li><span>Jiangsu</span><em>Suzhou embroidery and silk</em></li>
      <li><span>Zhejiang</span><em>Longquan celadon and textile trades</em></li>
      <li><span>Tibet</span><em>Thangka, black pottery and silver</em></li>
      <li><span>Qinghai</span><em>Tu embroidery and Tibetan metalwork</em></li>
      <li><span>Guangxi</span><em>Zhuang brocade and Yao dress</em></li>
      <li><span>Anhui</span><em>Huizhou wood and brick carving</em></li>
    </ul>
    <p class="index-footnote">A lead becomes a link only after the source base and image rights are checked. <a href="/editorial-policy/">Read the editorial policy</a>.</p>
  </section>
</div>"""
    return layout(
        path="/regions/",
        title="Places",
        description="Six field regions in the Luozhuan atlas of Chinese craft, from Qiandongnan and western Hunan to Hui'an, Chaozhou, Sichuan and Heqing.",
        body=body,
        page_type="CollectionPage",
        image_key="huian-green-vest",
        body_class="page--index",
    )


def objects_index() -> str:
    cards = "".join(
        dossier_card(ARTICLES_BY_PATH[item["url"]], index)
        for index, item in enumerate(content.OBJECTS, start=1)
    )
    body = f"""
<div class="index-page">
  {index_hero(
      kicker="Atlas index · 器物",
      title="Objects",
      lede="A collar is not a canvas. A sleeve panel is not a poster. Each object has an edge, a seam, a direction of wear and a social occasion.",
      stats=[("2", "object studies"), ("2", "craft dossiers"), ("6", "regions"), ("Use", "the organising question")],
      note="The object layer is deliberately small at launch. We publish object studies where a specific form can be described from the supplied research, not as generic product pages.",
  )}
  <section class="index-section">
    {section_heading("01", "Published", "Two studies of use", "Both objects are garment parts: the places where a garment becomes legible.")}
    <div class="card-grid">{cards}</div>
  </section>
  <section class="index-section index-section--narrow">
    {section_heading("02", "Register", "Object types in research", "The object layer will grow by use, not by keyword.")}
    <ul class="object-register">
      <li><span>Headwear</span><em>Silver crowns, horned headdresses, head cloths</em><span class="status is-research">research</span></li>
      <li><span>Chest &amp; neck</span><em>Torcs, pectoral plates, collars</em><span class="status is-research">research</span></li>
      <li><span>Garment edges</span><em>Sleeve bands, hems, aprons, back panels</em><span class="status is-open">open</span></li>
      <li><span>Architecture</span><em>Brackets, window lattice, drum towers, bridges</em><span class="status is-research">research</span></li>
      <li><span>Instruments</span><em>Lusheng, bronze drums, guqin, morin khuur</em><span class="status is-research">research</span></li>
      <li><span>Ritual</span><em>Masks, offering vessels, painted hangings</em><span class="status is-research">research</span></li>
    </ul>
  </section>
</div>"""
    return layout(
        path="/objects/",
        title="Objects",
        description="Object studies in Chinese ethnic craft: embroidered collars and sleeve panels, read through use, edge and construction.",
        body=body,
        page_type="CollectionPage",
        image_key="xiangxi-collar",
        body_class="page--index",
    )


def motifs_index() -> str:
    cards = "".join(
        dossier_card(ARTICLES_BY_PATH[item["url"]], index)
        for index, item in enumerate(content.MOTIFS, start=1)
    )
    body = f"""
<div class="index-page">
  {index_hero(
      kicker="Atlas index · 纹样",
      title="Motifs",
      lede="A motif is not a word with a fixed definition. It is a form that acquires meaning through the company it keeps.",
      stats=[("2", "motif studies"), ("4", "motif families mapped"), ("6", "regions"), ("1", "warning about dictionaries")],
      note="We do not publish a universal symbol dictionary. A motif page must show composition, placement, scale and source—not just a shape and a one-line meaning.",
  )}
  <section class="index-section">
    {section_heading("01", "Published", "Two figures, two reading problems", "Butterfly and phoenix, each embedded in a different compositional field.")}
    <div class="card-grid">{cards}</div>
  </section>
  <section class="index-section index-section--narrow">
    {section_heading("02", "Register", "Motif families", "The wider motif layer will grow through documented objects, not through unattributed pattern collections.")}
    <ul class="object-register">
      <li><span>Animals</span><em>Dragon, phoenix, butterfly, fish, bat, tiger</em><span class="status is-open">open</span></li>
      <li><span>Plants</span><em>Peony, lotus, plum, bamboo, pomegranate</em><span class="status is-research">research</span></li>
      <li><span>Geometry</span><em>Meander, cloud, wave, fret, wan character</em><span class="status is-research">research</span></li>
      <li><span>Figures &amp; myth</span><em>Ancestors, riders, deities, creation figures</em><span class="status is-open">open</span></li>
    </ul>
    <p class="index-footnote">Meaning is not a label. Read the whole composition before naming a symbol. <a href="/collections/butterfly-and-dragon/">See the method in practice</a>.</p>
  </section>
</div>"""
    return layout(
        path="/motifs/",
        title="Motifs",
        description="Motif studies in Chinese ethnic embroidery: Butterfly Mother and the phoenix, read through composition, variation and source.",
        body=body,
        page_type="CollectionPage",
        image_key="miao-family-panel",
        body_class="page--index",
    )


def guides_index() -> str:
    guides = [
        ARTICLES_BY_PATH["/guides/authenticity/embroidery/"],
        ARTICLES_BY_PATH["/guides/buying/embroidery/"],
    ]
    cards = "".join(dossier_card(article, index) for index, article in enumerate(guides, start=1))
    body = f"""
<div class="index-page">
  {index_hero(
      kicker="Atlas index · 指南",
      title="Guides",
      lede="Practical notes for looking, buying and comparing—written to be useful with an object in hand, not to replace one.",
      stats=[("2", "published guides"), ("2", "core questions"), ("0", "price promises"), ("1", "rule: provenance first")],
      note="A guide should leave you with better questions. It should not pretend that a photograph, a label or a price can authenticate an object.",
  )}
  <section class="index-section">
    {section_heading("01", "Published", "Reading and buying", "Two complementary checklists: how to read construction, and how to ask about provenance.")}
    <div class="card-grid">{cards}</div>
  </section>
  <section class="index-section index-section--narrow">
    {section_heading("02", "Principles", "What a Luozhuan guide will not do", "The limits are part of the value.")}
    <div class="principle-grid">
      <div><span>01</span><h3>No instant certificate</h3><p>We describe visual evidence. We do not date, value or authenticate an object from a photograph.</p></div>
      <div><span>02</span><h3>No invented masters</h3><p>Named makers require a public source. A compelling story is not a source.</p></div>
      <div><span>03</span><h3>No price list without a market check</h3><p>Prices move. A guide can explain what to ask, not what a piece is worth.</p></div>
      <div><span>04</span><h3>No “ethnic” as a quality claim</h3><p>Ethnicity is a context for craft, not a certificate of quality or authenticity.</p></div>
    </div>
  </section>
</div>"""
    return layout(
        path="/guides/",
        title="Guides",
        description="Practical guides to Chinese ethnic embroidery: hand versus machine, and buying with provenance.",
        body=body,
        page_type="CollectionPage",
        image_key="huian-textile-stack",
        body_class="page--index",
    )


def collections_index() -> str:
    collections = [
        ARTICLES_BY_PATH["/collections/four-embroidery-methods/"],
        ARTICLES_BY_PATH["/collections/butterfly-and-dragon/"],
    ]
    cards = "".join(dossier_card(article, index) for index, article in enumerate(collections, start=1))
    body = f"""
<div class="index-page">
  {index_hero(
      kicker="Atlas index · 专题",
      title="Collections",
      lede="Cross-craft essays that connect scattered pages into a single argument. A collection is a reading route, not a category.",
      stats=[("2", "visual essays"), ("4", "techniques compared"), ("2", "motif figures"), ("1", "source base")],
      note="Collections are the horizontal layer of the atlas: they cut across techniques, regions and objects to show a pattern that a single dossier cannot.",
  )}
  <section class="index-section">
    {section_heading("01", "Published", "Two routes through the material", "Start with a technique comparison, or with the problem of reading a motif.")}
    <div class="card-grid">{cards}</div>
  </section>
  <section class="index-section index-section--narrow">
    {section_heading("02", "Method", "What makes a collection", "A collection must add an argument, not just a list of links.")}
    <div class="collection-method">
      <p class="chapter-copy__lead">A collection begins with a question that cuts across pages: what changes when a thread is split, layered, cut or shaded? What happens when two mythic figures share one field?</p>
      <p>The answer is built from existing dossiers, but the collection is not a table of contents. It makes a comparison, states a limit and gives the reader a route through the evidence. If the links were removed, the argument should still stand.</p>
    </div>
  </section>
</div>"""
    return layout(
        path="/collections/",
        title="Collections",
        description="Visual essays on Chinese ethnic embroidery: four techniques compared, and the Butterfly Mother and dragon motif study.",
        body=body,
        page_type="CollectionPage",
        image_key="miao-flower-panel",
        body_class="page--index",
    )


def sources_page() -> str:
    items = []
    for index, (key, source) in enumerate(content.SOURCES.items(), start=1):
        used_in = [
            article
            for article in content.ARTICLES
            if key in article["sources"]
        ]
        links = "".join(
            f'<a href="{esc(article["path"])}">{esc(article["title"])}</a>'
            for article in used_in[:6]
        )
        more = (
            f'<span class="source-used__more">+{len(used_in) - 6} more</span>'
            if len(used_in) > 6
            else ""
        )
        title_cn = (
            f'<span class="source-item__cn">{esc(source["title_cn"])}</span>'
            if source.get("title_cn")
            else ""
        )
        items.append(
            f'<article class="source-item" id="{esc(key)}">'
            f'<span class="source-item__num">{index:02d}</span>'
            '<div class="source-item__body">'
            f'<p class="source-item__author">{esc(source["author"])}'
            f'{f" · {esc(source["author_cn"])}" if source.get("author_cn") else ""}</p>'
            f'<h2>{esc(source["title"])}</h2>'
            f"{title_cn}"
            f'<p class="source-item__meta">{esc(source["type"])} · {esc(source["institution"])} · {esc(source["year"])} · {esc(source["language"])}</p>'
            f'<p class="source-item__note">{esc(source["note"])}</p>'
            f'<p class="source-item__used"><span>Used in</span> {links}{more}</p>'
            "</div></article>"
        )
    body = f"""
<div class="index-page source-page">
  {index_hero(
      kicker="Reference · 资料来源",
      title="Source register",
      lede="The atlas is built from named studies, not from unattributed web copy. This register lists the research base behind the launch edition.",
      stats=[(str(len(content.SOURCES)), "sources"), ("9", "academic theses"), ("1", "institutional reference"), ("23", "dossiers using them")],
      note="Full bibliographic details are repeated at the foot of every dossier. Where a claim goes beyond the source, the page says so.",
  )}
  <section class="index-section index-section--narrow source-method">
    {section_heading("Method", "How sources are used", "Three rules govern the relationship between research and page.", "")}
    <div class="principle-grid">
      <div><span>01</span><h3>Name the study</h3><p>Every dossier lists the theses it draws on. Images carry the author, title and year of the source.</p></div>
      <div><span>02</span><h3>Summarise, do not replace</h3><p>Pages are structured reading notes and original synthesis. They do not reproduce a thesis in translation.</p></div>
      <div><span>03</span><h3>Mark the limit</h3><p>When the research does not answer a question, the page says so instead of inventing a field observation.</p></div>
    </div>
  </section>
  <section class="index-section">
    {section_heading("Register", "The research base", "Alphabetical by source key. Links show where each source is used.", "")}
    <div class="source-list">{"".join(items)}</div>
  </section>
  <section class="index-section index-section--narrow">
    <div class="policy-note">
      <h2>On translation and copyright</h2>
      <p>These pages are not translations. They are English-language summaries, comparisons and reading guides that cite the original work. Copyright in each thesis and its plates remains with the author and/or publisher. Rights holders may contact the desk for correction or removal.</p>
      <a class="text-link" href="/editorial-policy/#images">Read the image and quotation policy {icon("arrow")}</a>
    </div>
  </section>
</div>"""
    return layout(
        path="/sources/",
        title="Source register",
        description="The academic theses and institutional references behind the Luozhuan atlas of Chinese ethnic craft.",
        body=body,
        page_type="CollectionPage",
        image_key="miao-flower-panel",
        body_class="page--index",
    )


def about_page() -> str:
    body = f"""
<div class="editorial-page">
  <header class="editorial-hero">
    <p class="eyebrow"><span class="eyebrow__rule"></span>About the atlas</p>
    <h1>Built one course at a time.</h1>
    <p class="editorial-hero__lede">Luozhuan—摞砖—means “to stack bricks.” The name is a method: lay one well-made course, check it, then begin the next. An atlas is built the same way.</p>
  </header>

  <div class="editorial-grid">
    <aside class="editorial-rail">
      <p class="rail-label">On this page</p>
      <nav class="toc"><ol>
        <li><a href="#what"><span>01</span>What this is</a></li>
        <li><a href="#method"><span>02</span>How we work</a></li>
        <li><a href="#publish"><span>03</span>What we publish</a></li>
        <li><a href="#who"><span>04</span>Who writes</a></li>
        <li><a href="#contact"><span>05</span>Contact</a></li>
      </ol></nav>
    </aside>
    <div class="editorial-body prose">
      <h2 id="what"><span class="h2-num">01</span><span>What this is</span></h2>
      <p class="prose-lead">Luozhuan is an independent English-language atlas of Chinese ethnic craft. It is written for designers, students, travellers, collectors and anyone who wants to look at an object more closely.</p>
      <p>The launch edition is deliberately narrow. It covers embroidery through six regional traditions: Xijiang in Guizhou, western Hunan, Hui'an in Fujian, Chaozhou in Guangdong, Qiang communities in Sichuan, and Heqing in Yunnan. The wider atlas—metalwork, ceramics, woodwork, paper, lacquer, painting, performance objects and more—is held as a research register rather than published as empty pages.</p>
      <p>This is not a shopping site, a museum catalogue or an encyclopedia. It is a field-led reading desk: a place to learn the vocabulary of a craft, see how a technique changes a surface, and understand why place matters.</p>

      <h2 id="method"><span class="h2-num">02</span><span>How we work</span></h2>
      <p>Each published dossier begins with a named source: a thesis, a field study or an institutional reference. We read for specific claims—materials, stitch structures, composition, use, regional difference—and build pages around what the source can support.</p>
      <ul class="bullet-list">
        <li><strong>Source first.</strong> Every dossier lists its research base. Images are credited plate by plate.</li>
        <li><strong>No invented masters.</strong> Named makers and lineages require a public source. We do not manufacture authority.</li>
        <li><strong>No universal symbol dictionary.</strong> Motifs are read in composition and context, not reduced to one-line meanings.</li>
        <li><strong>No thin pages.</strong> A family or place becomes a page only when it has a distinct, non-transferable fact.</li>
      </ul>
      <p>The test is simple: if a page could be moved to another craft by changing only the nouns, it should not exist.</p>

      <h2 id="publish"><span class="h2-num">03</span><span>What we publish</span></h2>
      <div class="two-col-list">
        <div>
          <h3>We do publish</h3>
          <ul class="bullet-list">
            <li>Craft dossiers anchored in specific research</li>
            <li>Technique studies with process and failure points</li>
            <li>Regional dossiers that compare place, not just list it</li>
            <li>Object studies organised by use and construction</li>
            <li>Buying and authenticity guides that state their limits</li>
          </ul>
        </div>
        <div>
          <h3>We do not publish</h3>
          <ul class="bullet-list">
            <li>Machine-generated pages for every ethnic group × craft combination</li>
            <li>Invented artists, “lost secrets” or master lineages</li>
            <li>Unattributed stock photography labelled as documentary evidence</li>
            <li>Price lists without a current market check</li>
            <li>Political or religious commentary outside the object and its making</li>
          </ul>
        </div>
      </div>

      <h2 id="who"><span class="h2-num">04</span><span>Who writes</span></h2>
      <p>The launch edition was compiled and edited by the <strong>Luozhuan research desk</strong>. The desk is independent and currently small. A named editor, contributor biographies and an external review list will be added as the atlas grows; we would rather publish that structure honestly than invent a committee.</p>
      <p>Research queries, source leads and correction requests are welcome. If you are a maker, a researcher or a rights holder, please write.</p>

      <h2 id="contact"><span class="h2-num">05</span><span>Contact</span></h2>
      <p><a href="mailto:hello@luozhuan.com">hello@luozhuan.com</a></p>
      <p class="small-note">For image rights, please include the plate number and the page URL. For corrections, please include the specific claim and a source.</p>
    </div>
  </div>
</div>"""
    return layout(
        path="/about/",
        title="About the atlas",
        description="Luozhuan is an independent English atlas of Chinese ethnic craft, built source-first and published family by family.",
        body=body,
        page_type="AboutPage",
        image_key="miao-red-dragon",
        body_class="page--editorial",
    )


def editorial_policy_page() -> str:
    body = f"""
<div class="editorial-page">
  <header class="editorial-hero">
    <p class="eyebrow"><span class="eyebrow__rule"></span>Editorial policy</p>
    <h1>What we owe the object.</h1>
    <p class="editorial-hero__lede">A craft atlas is only useful if its claims can be checked, its images can be traced and its mistakes can be corrected. This page states the rules we work by.</p>
  </header>
  <div class="editorial-grid">
    <aside class="editorial-rail">
      <p class="rail-label">Sections</p>
      <nav class="toc"><ol>
        <li><a href="#sourcing"><span>01</span>Sourcing</a></li>
        <li><a href="#translation"><span>02</span>Summary, not translation</a></li>
        <li><a href="#images"><span>03</span>Images &amp; rights</a></li>
        <li><a href="#ai"><span>04</span>AI use</a></li>
        <li><a href="#corrections"><span>05</span>Corrections</a></li>
        <li><a href="#advertising"><span>06</span>Advertising</a></li>
      </ol></nav>
    </aside>
    <div class="editorial-body prose">
      <h2 id="sourcing"><span class="h2-num">01</span><span>Sourcing</span></h2>
      <p class="prose-lead">Every published dossier names the studies it draws on. Factual claims about technique, material, region or use should be traceable to one of those sources or to a clearly identified institutional reference.</p>
      <p>We distinguish between three kinds of statement: a finding reported by a source, a comparison made by the Luozhuan desk, and an open question. The first is cited. The second is written as interpretation. The third is marked as a limit rather than filled with invention.</p>
      <p>Where sources disagree, we say so. Where a source is silent, we do not invent a field observation to fill the gap.</p>

      <h2 id="translation"><span class="h2-num">02</span><span>Summary, not translation</span></h2>
      <p>Luozhuan does not publish full translations of the Chinese theses used as research. Pages are structured English summaries, comparisons and reading guides. They quote briefly, cite the original and point readers back to the full work.</p>
      <p>This distinction matters for copyright and for quality. A translation can replace the original; a critical summary cannot. It also allows us to write for an English reader—explaining terms, comparing traditions and stating what the source does not answer.</p>

      <h2 id="images"><span class="h2-num">03</span><span>Images &amp; rights</span></h2>
      <p>Most images on the site are documentary plates reproduced from the academic theses listed in the <a href="/sources/">source register</a>. Each plate is captioned with the object and credited with the author and study. Copyright remains with the original authors and publishers.</p>
      <p>These plates are used for identification, criticism and teaching within the limits of fair quotation. They are not presented as stock photography or as property of Luozhuan. If you are a rights holder and believe a plate should be credited differently or removed, write to <a href="mailto:hello@luozhuan.com">hello@luozhuan.com</a> with the plate number and page URL. We will respond promptly.</p>
      <p>Images added in future will follow the same rule: a named source, a specific object and a visible credit. We do not use unattributed “ethnic style” photography as documentary evidence.</p>

      <h2 id="ai"><span class="h2-num">04</span><span>AI use</span></h2>
      <p>AI tools may be used for editorial organisation, copyediting and code. They are not used to invent makers, field observations, object histories or source citations. Every factual claim in a published dossier remains anchored to the listed research base.</p>
      <p>If an AI-assisted draft cannot be checked against a source, it is not published as fact. This is a standard of evidence, not a claim that no automation is involved in production.</p>

      <h2 id="corrections"><span class="h2-num">05</span><span>Corrections</span></h2>
      <p>Corrections are published on the <a href="/corrections/">corrections page</a>. Please include the page URL, the exact sentence and the source or evidence that supports a change. We will acknowledge receipt and record substantive corrections with a date.</p>

      <h2 id="advertising"><span class="h2-num">06</span><span>Advertising &amp; independence</span></h2>
      <p>The site may carry display advertising in future. Advertising will be clearly separated from editorial content. Advertisers will not be given control over research findings, source selection, rankings or buying advice.</p>
      <p>If advertising or analytics is enabled, the <a href="/privacy/">privacy page</a> will be updated before launch of that feature.</p>

      <p class="small-note">Policy version 1.0 · 8 December 2026</p>
    </div>
  </div>
</div>"""
    return layout(
        path="/editorial-policy/",
        title="Editorial policy",
        description="Luozhuan's editorial policy on sourcing, translation, image rights, AI use, corrections and advertising independence.",
        body=body,
        page_type="WebPage",
        image_key="huian-pale-set",
        body_class="page--editorial",
    )


def corrections_page() -> str:
    body = f"""
<div class="editorial-page">
  <header class="editorial-hero">
    <p class="eyebrow"><span class="eyebrow__rule"></span>Corrections</p>
    <h1>Nothing here is above correction.</h1>
    <p class="editorial-hero__lede">If a claim, a caption or a credit is wrong, we want to know. Substantive corrections are recorded here with a date and a link to the page.</p>
  </header>
  <div class="corrections-grid">
    <div class="prose">
      <h2><span class="h2-num">01</span><span>How to submit a correction</span></h2>
      <p>Write to <a href="mailto:hello@luozhuan.com?subject=Correction">hello@luozhuan.com</a> with:</p>
      <ul class="bullet-list">
        <li>the page URL;</li>
        <li>the exact sentence or caption;</li>
        <li>what you believe is wrong;</li>
        <li>the source or evidence that supports the correction.</li>
      </ul>
      <p>For image rights, include the plate number shown in the caption. For factual corrections, a published source, museum record or maker's statement is more useful than a general objection.</p>
      <h2><span class="h2-num">02</span><span>What happens next</span></h2>
      <p>We acknowledge receipt, check the evidence and update the page if a correction is warranted. Substantive changes are logged below. Minor copyedits may be made without a log entry.</p>
    </div>
    <aside class="correction-log">
      <p class="rail-label">Correction log</p>
      <div class="log-empty">
        <span class="log-empty__mark">0</span>
        <p>No corrections have been issued for the launch edition.</p>
        <span class="log-empty__date">Edition 1.0 · 8 December 2026</span>
      </div>
    </aside>
  </div>
</div>"""
    return layout(
        path="/corrections/",
        title="Corrections",
        description="How to submit a correction to Luozhuan, and the log of substantive corrections.",
        body=body,
        page_type="WebPage",
        image_key="huian-textile-stack",
        body_class="page--editorial",
    )


def privacy_page() -> str:
    body = f"""
<div class="editorial-page">
  <header class="editorial-hero">
    <p class="eyebrow"><span class="eyebrow__rule"></span>Privacy</p>
    <h1>A small site, with small data.</h1>
    <p class="editorial-hero__lede">Luozhuan is a static site. At launch it sets no advertising cookies, runs no third-party trackers and does not ask you to create an account.</p>
  </header>
  <div class="prose editorial-narrow">
    <h2><span class="h2-num">01</span><span>What is collected</span></h2>
    <p>The site is served by Cloudflare. Like most hosting providers, Cloudflare processes technical request data—such as IP address, browser type, requested URL and time—to deliver the site and protect it from abuse. Luozhuan does not build user profiles from this data.</p>
    <p>If you send an email to the address on this site, we receive your email address and the contents of your message. We use it to reply and, where relevant, to process a correction or rights request.</p>
    <h2><span class="h2-num">02</span><span>Cookies and analytics</span></h2>
    <p>At launch, the site does not set cookies for analytics, advertising or personalisation. If privacy-respecting analytics is added later, this page will be updated before it goes live.</p>
    <h2><span class="h2-num">03</span><span>Advertising</span></h2>
    <p>The site may carry display advertising in future. If third-party advertising is enabled, it may use cookies or similar technologies, and a consent mechanism will be added where required. Advertising partners will be disclosed before that feature launches.</p>
    <h2><span class="h2-num">04</span><span>External links</span></h2>
    <p>Pages may link to academic, museum or maker websites. Those sites have their own privacy practices. Luozhuan is not responsible for their content or data handling.</p>
    <h2><span class="h2-num">05</span><span>Contact</span></h2>
    <p>Questions about this policy: <a href="mailto:hello@luozhuan.com">hello@luozhuan.com</a>.</p>
    <p class="small-note">Privacy version 1.0 · 8 December 2026</p>
  </div>
</div>"""
    return layout(
        path="/privacy/",
        title="Privacy",
        description="Luozhuan's privacy policy: a static site with no launch-stage advertising cookies or third-party trackers.",
        body=body,
        page_type="WebPage",
        image_key="huian-pale-set",
        body_class="page--editorial",
    )


def search_page() -> str:
    body = """
<div class="search-page">
  <header class="search-hero">
    <p class="eyebrow"><span class="eyebrow__rule"></span>Search the atlas</p>
    <h1>Find a dossier, a place or a technique.</h1>
    <form class="search-form" role="search" id="search-form">
      <label class="visually-hidden" for="search-input">Search Luozhuan</label>
      <input id="search-input" name="q" type="search" autocomplete="off" placeholder="Try “Hui'an”, “satin stitch” or “buying”" spellcheck="false">
      <button type="submit" aria-label="Search">Search</button>
    </form>
    <p class="search-status" id="search-status" aria-live="polite">The index covers every published dossier, index and reference page.</p>
  </header>
  <div class="search-results" id="search-results"></div>
  <noscript><p class="search-noscript">Search needs JavaScript. You can also browse the <a href="/crafts/">craft index</a>, <a href="/regions/">places</a> or <a href="/sources/">source register</a>.</p></noscript>
</div>"""
    return layout(
        path="/search/",
        title="Search",
        description="Search the Luozhuan atlas of Chinese ethnic craft by craft, place, object, technique or guide.",
        body=body,
        page_type="WebPage",
        image_key="miao-red-dragon",
        body_class="page--search",
    )


def not_found_page() -> str:
    body = """
<div class="not-found">
  <p class="not-found__code">404</p>
  <h1>This page is not in the atlas.</h1>
  <p>A link may have moved, or the page may still be in research. The register is the best place to start.</p>
  <div class="not-found__links">
    <a class="button button--dark" href="/crafts/">Browse crafts</a>
    <a class="text-link" href="/search/">Search the atlas</a>
  </div>
</div>"""
    return layout(
        path="/404.html",
        title="Page not found",
        description="This page is not in the Luozhuan atlas.",
        body=body,
        page_type="WebPage",
        image_key="miao-red-dragon",
        body_class="page--404",
    )
