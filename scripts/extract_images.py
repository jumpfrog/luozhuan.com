"""Extract the launch image set from the supplied thesis PDFs.

The PDFs are treated as research sources, not as a stock-photo library. Each
output is a tightly cropped documentary plate. The accompanying metadata lives
in src/content.py and must remain attached to the image in the interface.
"""

from __future__ import annotations

from pathlib import Path

import pymupdf
from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "论文" / "网站素材" / "刺绣"
OUT_DIR = ROOT / "assets" / "images" / "source"


# name: (known PDF stem fragment, page number, crop rectangle in PDF points)
# Rectangles are deliberately inset inside the printed figure area so captions,
# folios and the CNKI watermark do not travel into the website.
PLATES: dict[str, tuple[str, int, tuple[float, float, float, float]]] = {
    "miao-red-dragon": (
        "黔东南西江镇苗族刺绣图案的艺术研究_骆醒妹.pdf",
        50,
        (42, 48, 523, 355),
    ),
    "miao-family-panel": (
        "黔东南西江镇苗族刺绣图案的艺术研究_骆醒妹.pdf",
        46,
        (42, 48, 523, 385),
    ),
    "miao-flower-panel": (
        "黔东南西江镇苗族刺绣图案的艺术研究_骆醒妹.pdf",
        72,
        (72, 44, 458, 348),
    ),
    "huian-textile-stack": (
        "福建惠安女服饰刺绣纹样研究_张云帆.pdf",
        20,
        (134.1, 80.9, 476.0, 351.9),
    ),
    "huian-green-vest": (
        "福建惠安女服饰刺绣纹样研究_张云帆.pdf",
        43,
        (95.4, 363.2, 304.9, 556.2),
    ),
    "huian-green-vest-back": (
        "福建惠安女服饰刺绣纹样研究_张云帆.pdf",
        43,
        (305.4, 365.3, 505.8, 556.2),
    ),
    "huian-pale-set": (
        "福建惠安女服饰刺绣纹样研究_张云帆.pdf",
        54,
        (160.9, 105.3, 448.8, 193.2),
    ),
    "chaozhou-gold-dragon": (
        "潮绣图案艺术风格研究_施晓凤.pdf",
        37,
        (195.4, 76.9, 401.4, 275.3),
    ),
    "chaozhou-gold-phoenix": (
        "潮绣图案艺术风格研究_施晓凤.pdf",
        37,
        (162.8, 497.1, 454.9, 705.7),
    ),
    "chaozhou-red-figures": (
        "潮绣图案艺术风格研究_施晓凤.pdf",
        43,
        (82.1, 80.1, 285.3, 224.9),
    ),
    "chaozhou-red-disc": (
        "潮绣图案艺术风格研究_施晓凤.pdf",
        43,
        (311.8, 80.1, 514.6, 224.9),
    ),
    "chaozhou-festival-apron": (
        "潮绣图案艺术风格研究_施晓凤.pdf",
        48,
        (157.0, 509.2, 432.8, 693.4),
    ),
    "qiang-dark-floral": (
        "麻柳刺绣与羌族刺绣图案的比较研究_张乔.pdf",
        39,
        (150.6, 499.9, 337.1, 645.7),
    ),
    "xiangxi-dragon-detail": (
        "湘西苗族服饰刺绣纹样形式语言研究_周金娟.pdf",
        24,
        (197.8, 329.3, 265.3, 388.3),
    ),
    "xiangxi-collar": (
        "湘西苗族服饰刺绣纹样形式语言研究_周金娟.pdf",
        24,
        (365.6, 335.5, 461.4, 390.8),
    ),
    "xiangxi-flower-band": (
        "湘西苗族服饰刺绣纹样形式语言研究_周金娟.pdf",
        50,
        (288.0, 559.3, 481.0, 587.4),
    ),
    "bai-butterfly-spray": (
        "鹤庆白族刺绣图案活化设计研究_苏鸿燕.pdf",
        31,
        (174.2, 566.0, 238.3, 748.3),
    ),
    "bai-peony-spray": (
        "鹤庆白族刺绣图案活化设计研究_苏鸿燕.pdf",
        37,
        (192.9, 78.1, 249.2, 252.7),
    ),
}

# A few printed figures are placed small on the page but embedded at a much
# higher native resolution. Prefer the original image stream for those.
DIRECT_IMAGES: dict[str, tuple[str, int, int, int]] = {
    # name: (PDF filename, page number, image xref, rotation degrees)
    "bai-blue-peonies": (
        "鹤庆白族刺绣图案活化设计研究_苏鸿燕.pdf",
        90,
        1057,
        0,
    ),
}


def crop_plate(pdf_path: Path, page_number: int, rect: tuple[float, ...]) -> Image.Image:
    doc = pymupdf.open(pdf_path)
    page = doc[page_number - 1]
    pix = page.get_pixmap(dpi=320, clip=pymupdf.Rect(*rect), alpha=False)
    image = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    return ImageOps.autocontrast(image, cutoff=0.25)


def extract_embedded(
    pdf_path: Path, page_number: int, xref: int, rotation: int
) -> Image.Image:
    doc = pymupdf.open(pdf_path)
    page = doc[page_number - 1]
    image_bytes = page.get_images(full=True)
    xrefs = {item[0] for item in image_bytes}
    if xref not in xrefs:
        raise ValueError(f"xref {xref} not found on page {page_number}")
    info = doc.extract_image(xref)
    from io import BytesIO

    image = Image.open(BytesIO(info["image"])).convert("RGB")
    if rotation:
        image = image.rotate(rotation, expand=True)
    return image


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for stale in OUT_DIR.glob("*.jpg"):
        stale.unlink()

    for name, (filename, page_number, rect) in PLATES.items():
        pdf_path = SOURCE_DIR / filename
        if not pdf_path.exists():
            raise FileNotFoundError(pdf_path)
        image = crop_plate(pdf_path, page_number, rect)
        destination = OUT_DIR / f"{name}.jpg"
        image.save(destination, "JPEG", quality=94, subsampling=0)
        print(f"{destination.relative_to(ROOT)}  {image.width}x{image.height}")

    for name, (filename, page_number, xref, rotation) in DIRECT_IMAGES.items():
        pdf_path = SOURCE_DIR / filename
        image = extract_embedded(pdf_path, page_number, xref, rotation)
        destination = OUT_DIR / f"{name}.jpg"
        image.save(destination, "JPEG", quality=94, subsampling=0)
        print(f"{destination.relative_to(ROOT)}  {image.width}x{image.height}")


if __name__ == "__main__":
    main()
