"""Create responsive, deployable image derivatives from the source plates."""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "assets" / "images" / "source"
OUT_DIR = ROOT / "assets" / "images" / "rendered"
WIDTHS = (640, 1200, 2000)


def dominant_colour(image: Image.Image) -> str:
    sample = image.copy()
    sample.thumbnail((96, 96))
    quantized = sample.convert("RGB").quantize(colors=6, method=Image.Quantize.MEDIANCUT)
    palette = quantized.getpalette() or []
    counts = sorted(quantized.getcolors() or [], reverse=True)
    if not counts:
        return "#173A59"
    _, index = counts[0]
    red, green, blue = palette[index * 3 : index * 3 + 3]
    return f"#{red:02x}{green:02x}{blue:02x}"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for stale in OUT_DIR.glob("*"):
        if stale.is_file():
            stale.unlink()

    manifest: dict[str, dict[str, object]] = {}

    for source in sorted(SOURCE_DIR.glob("*.jpg")):
        image = ImageOps.exif_transpose(Image.open(source)).convert("RGB")
        name = source.stem
        generated: list[dict[str, object]] = []

        for target_width in WIDTHS:
            if target_width > image.width and generated:
                continue
            ratio = min(1, target_width / image.width)
            width = round(image.width * ratio)
            height = round(image.height * ratio)
            resized = (
                image
                if ratio == 1
                else image.resize((width, height), Image.Resampling.LANCZOS)
            )
            webp_name = f"{name}-{target_width}.webp"
            resized.save(OUT_DIR / webp_name, "WEBP", quality=84, method=6)
            generated.append(
                {"width": width, "height": height, "webp": webp_name}
            )

        fallback_width = min(1200, image.width)
        fallback_ratio = fallback_width / image.width
        fallback = (
            image
            if fallback_ratio == 1
            else image.resize(
                (fallback_width, round(image.height * fallback_ratio)),
                Image.Resampling.LANCZOS,
            )
        )
        fallback_name = f"{name}-fallback.jpg"
        fallback.save(OUT_DIR / fallback_name, "JPEG", quality=86, optimize=True)

        manifest[name] = {
            "width": image.width,
            "height": image.height,
            "aspect_ratio": round(image.width / image.height, 4),
            "colour": dominant_colour(image),
            "variants": generated,
            "fallback": fallback_name,
            "alt": "",
            "credit": "",
        }
        print(f"{name}: {image.width}x{image.height}, {len(generated)} variants")

    (OUT_DIR / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {OUT_DIR / 'manifest.json'}")


if __name__ == "__main__":
    main()
