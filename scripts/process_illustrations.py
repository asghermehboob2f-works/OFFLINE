"""
Post-process raw generated line-art illustrations into print-ready 300 DPI PNGs.

Rules enforced:
- Preserve original natural aspect ratio (never stretch or crop).
- Convert to clean pure-white (#FFFFFF) background and crisp black (#000000) ink.
- Scale using high-quality LANCZOS resampling to fit US Letter 8.5" x 11.0"
  printable area (7.375" x 10.00" = 2212 x 3000 px at 300 DPI):
  - Portrait (w < h): width <= 2212 px, height <= 3000 px
  - Landscape (w > h): kept upright on disk (width <= 3000 px, height <= 2212 px)
    so individual files are naturally viewable upright; rotated 90 deg CCW during PDF layout.
  - Square (w == h): 2212 x 2212 px
- Embed 300 DPI metadata in PNG.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from PIL import Image, ImageFilter

DPI = 300
PRINT_W_PX = 2212  # 7.373 inches at 300 DPI (inside 0.625" gutter + 0.50" outer margins)
PRINT_H_PX = 3000  # 10.000 inches at 300 DPI (inside 0.50" top/bottom margins)


def build_ink_lut(
    black_point: int = 18,
    white_point: int = 205,
    gamma: float = 0.52,
) -> list[int]:
    """Build a refined fine-line grayscale LUT that thins heavy strokes while keeping crisp ink."""
    lut: list[int] = []
    span = max(1, white_point - black_point)
    for v in range(256):
        if v <= black_point:
            lut.append(0)
        elif v >= white_point:
            lut.append(255)
        else:
            t = (v - black_point) / span
            lut.append(int(round((t ** gamma) * 255)))
    return lut


INK_LUT = build_ink_lut()


def target_dimensions(w: int, h: int) -> tuple[int, int]:
    """Calculate 300 DPI target pixel dimensions preserving exact aspect ratio."""
    if w == h:
        return PRINT_W_PX, PRINT_W_PX
    if w < h:
        scale = min(PRINT_W_PX / w, PRINT_H_PX / h)
        return int(round(w * scale)), int(round(h * scale))
    # Landscape: upright target fits within 3000 x 2212 so rotating 90 deg fits 2212 x 3000
    scale = min(PRINT_H_PX / w, PRINT_W_PX / h)
    return int(round(w * scale)), int(round(h * scale))


def process_image(src: Path, dst: Path) -> tuple[tuple[int, int], tuple[int, int]]:
    """Process one raw illustration into a crisp, fine-line 300 DPI grayscale PNG."""
    with Image.open(src) as im:
        gray = im.convert("L")
        orig_size = gray.size
        new_size = target_dimensions(*orig_size)
        # Upscale raw grayscale first so anti-aliased edge falloff stays delicate and smooth
        upscaled = gray.resize(new_size, Image.Resampling.LANCZOS)
        thinned = upscaled.point(INK_LUT)
        final = thinned.filter(ImageFilter.UnsharpMask(radius=0.8, percent=115, threshold=5))
        dst.parent.mkdir(parents=True, exist_ok=True)
        final.save(dst, format="PNG", dpi=(DPI, DPI), optimize=True)
        return orig_size, new_size


def main() -> None:
    parser = argparse.ArgumentParser(description="Process raw illustrations to 300 DPI PNGs.")
    parser.add_argument("src", type=Path, help="Source image file")
    parser.add_argument("dst", type=Path, help="Destination PNG file")
    args = parser.parse_args()
    orig, new = process_image(args.src, args.dst)
    print(f"Processed {args.src.name}: {orig} -> {new} @ {DPI} DPI -> {args.dst}")


if __name__ == "__main__":
    main()
