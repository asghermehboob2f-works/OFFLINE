"""
Assemble OFFLINE. — A WORLD BEYOND THE LINES (VOLUME 01) print files:
1. Index Page PDF + 300 DPI PNG (US Letter 8.5" x 11.0")
2. Minimal Front & Back Cover Placeholders (8.5" x 11.0" + KDP full wrap template)
3. Print-ready Interior PDF:
   - Single-sided print layout (Index on p.1, blank verso on p.2, Illus 01..30 on odd recto pages
     with blank verso reverse sides to prevent marker show-through).
   - Automatically rotates landscape illustrations 90 deg CCW to fit portrait physical pages
     without stretching or cropping.
   - Outputs OFFLINE_Vol01_Interior.pdf when all 30 illustrations are present, or
     OFFLINE_Vol01_Interior_PARTIAL_<N>of30.pdf when building a partial preview.
"""

from __future__ import annotations

from pathlib import Path
from PIL import Image
import fitz  # PyMuPDF
from reportlab.lib.colors import HexColor
from reportlab.lib.units import inch
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(r"c:\Users\anony\OneDrive\Desktop\OFFLINE")
PRINT_DIR = ROOT / "illustrations_print"
OUT_DIR = ROOT / "output"
FONTS_DIR = Path(r"C:\Windows\Fonts")

PAGE_W = 8.5 * inch   # 612 pt
PAGE_H = 11.0 * inch  # 792 pt

# KDP-compliant margins for 8.5" x 11" (24-150 pages bracket, No Bleed)
MARGIN_GUTTER = 0.625 * inch   # >= 0.375" KDP min
MARGIN_OUTER = 0.500 * inch    # >= 0.250" KDP min
MARGIN_TOP = 0.500 * inch      # >= 0.250" KDP min
MARGIN_BOTTOM = 0.500 * inch   # >= 0.250" KDP min

PRINT_BOX_W = PAGE_W - MARGIN_GUTTER - MARGIN_OUTER  # 7.375" = 531 pt
PRINT_BOX_H = PAGE_H - MARGIN_TOP - MARGIN_BOTTOM    # 10.000" = 720 pt

BLACK = HexColor("#0D0D0D")
CHARCOAL = HexColor("#3A3A3A")
MUTED = HexColor("#6E6E6E")
RULE_GRAY = HexColor("#CCCCCC")
WHITE = HexColor("#FFFFFF")

SECTIONS = [
    (
        "THE FIRST SPARK — EASY",
        [
            (1, "THE GARDEN THAT GREW UPSTAIRS"),
            (2, "THE CLOCKWORK GREENHOUSE"),
            (3, "THE LIBRARY IN A TEACUP"),
            (4, "THE STAIRCASE TO NOWHERE"),
            (5, "THE MOONLIGHT BAKERY"),
            (6, "THE OCEAN IN A BOTTLE"),
            (7, "THE HOUSE OF FLOATING WINDOWS"),
            (8, "THE FOREST OF TINY DOORS"),
            (9, "THE COLLECTOR OF LOST STARS"),
            (10, "THE VILLAGE ABOVE THE CLOUDS"),
        ],
    ),
    (
        "BEYOND THE ORDINARY — MEDIUM",
        [
            (11, "THE UNDERWATER ARCHIVE"),
            (12, "THE CITY THAT GREW LIKE A FLOWER"),
            (13, "THE MECHANICAL GARDEN"),
            (14, "THE HOTEL BETWEEN DIMENSIONS"),
            (15, "THE DRAGON'S INNER UNIVERSE"),
            (16, "THE FORGOTTEN MUSEUM OF DREAMS"),
            (17, "THE RAILWAY THROUGH THE SKY"),
            (18, "THE GARDEN BENEATH THE GLASS"),
            (19, "THE CITY OF ENDLESS BRIDGES"),
            (20, "THE OBSERVATORY OF IMPOSSIBLE THINGS"),
        ],
    ),
    (
        "THE DEEP END — HARD",
        [
            (21, "THE INFINITE BOTANICAL MACHINE"),
            (22, "THE ARCHITECTURE OF A DREAM"),
            (23, "THE WORLD INSIDE A SNOW GLOBE"),
            (24, "THE CARTOGRAPHER'S IMPOSSIBLE MAP"),
            (25, "THE CATHEDRAL OF NATURE"),
            (26, "THE LABYRINTH OF FORGOTTEN WORLDS"),
            (27, "THE CELESTIAL GARDEN OF TIME"),
            (28, "THE DREAMER'S MECHANICAL KINGDOM"),
            (29, "THE UNIVERSE OF A THOUSAND DETAILS"),
            (30, "THE WORLD THAT EXISTS ONLY IN IMAGINATION"),
        ],
    ),
]


def register_fonts() -> dict[str, str]:
    """Register local Futura / Bodoni TrueType fonts with clean fallbacks."""
    candidates = {
        "FuturaBold": FONTS_DIR / "Futura Md BT Bold.ttf",
        "FuturaMed": FONTS_DIR / "Futura Md BT Medium.ttf",
        "FuturaBook": FONTS_DIR / "Futura Bk BT Book.ttf",
        "FuturaItalic": FONTS_DIR / "Futura Bk BT Book Italic.ttf",
        "BodoniItalic": FONTS_DIR / "Bodoni Bk BT Book Italic.ttf",
    }
    loaded: dict[str, str] = {}
    for alias, path in candidates.items():
        if path.exists():
            pdfmetrics.registerFont(TTFont(alias, str(path)))
            loaded[alias] = alias
        else:
            loaded[alias] = "Helvetica-Bold" if "Bold" in alias else "Helvetica"
    return loaded


def draw_tracked_text(
    c: canvas.Canvas,
    text: str,
    x: float,
    y: float,
    font: str,
    size: float,
    tracking: float = 0.0,
    align: str = "left",
) -> None:
    """Draw text with custom letter-spacing (tracking in points)."""
    if tracking == 0.0:
        if align == "center":
            c.drawCentredString(x, y, text)
        elif align == "right":
            c.drawRightString(x, y, text)
        else:
            c.drawString(x, y, text)
        return

    widths = [pdfmetrics.stringWidth(ch, font, size) for ch in text]
    total_w = sum(widths) + tracking * max(0, len(text) - 1)
    if align == "center":
        cur_x = x - total_w / 2.0
    elif align == "right":
        cur_x = x - total_w
    else:
        cur_x = x

    c.setFont(font, size)
    for ch, w in zip(text, widths):
        c.drawString(cur_x, y, ch)
        cur_x += w + tracking


def render_index_page(c: canvas.Canvas, fonts: dict[str, str]) -> None:
    """Draw the single minimal editorial Index / Contents page on the current canvas page."""
    left_x = MARGIN_GUTTER + 0.35 * inch
    right_x = PAGE_W - MARGIN_OUTER - 0.35 * inch
    content_w = right_x - left_x

    # Pure white background
    c.setFillColor(WHITE)
    c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)

    # Top editorial masthead
    top_y = PAGE_H - MARGIN_TOP - 0.38 * inch
    c.setFillColor(BLACK)
    draw_tracked_text(c, "OFFLINE.", left_x, top_y, fonts["FuturaBold"], 11.5, tracking=1.8)
    c.setFillColor(MUTED)
    draw_tracked_text(
        c,
        "A WORLD BEYOND THE LINES  ·  VOLUME 01",
        right_x,
        top_y + 1,
        fonts["FuturaBook"],
        7.8,
        tracking=1.1,
        align="right",
    )

    c.setStrokeColor(BLACK)
    c.setLineWidth(0.75)
    c.line(left_x, top_y - 12, right_x, top_y - 12)

    # Contents heading
    heading_y = top_y - 46
    c.setFillColor(BLACK)
    draw_tracked_text(c, "CONTENTS", left_x, heading_y, fonts["FuturaBold"], 19.0, tracking=3.0)

    # Sections and 30 entries cleanly spaced to fit one page with generous breath
    cur_y = heading_y - 30
    row_step = 16.4
    section_gap = 18.0

    for sec_idx, (sec_title, items) in enumerate(SECTIONS):
        # Section rule & title
        c.setStrokeColor(RULE_GRAY)
        c.setLineWidth(0.5)
        c.line(left_x, cur_y + 11, right_x, cur_y + 11)

        c.setFillColor(CHARCOAL)
        draw_tracked_text(c, sec_title, left_x, cur_y - 3, fonts["FuturaBold"], 8.6, tracking=1.6)
        cur_y -= 20.0

        for num, title in items:
            num_str = f"{num:02d}."
            c.setFillColor(MUTED)
            c.setFont(fonts["FuturaMed"], 9.0)
            c.drawString(left_x + 2, cur_y, num_str)

            c.setFillColor(BLACK)
            draw_tracked_text(c, title, left_x + 28, cur_y, fonts["FuturaBook"], 9.2, tracking=0.7)
            cur_y -= row_step

        if sec_idx < len(SECTIONS) - 1:
            cur_y -= section_gap

    # Minimal footer mark (no promos, no lecture)
    footer_y = MARGIN_BOTTOM + 0.18 * inch
    c.setStrokeColor(RULE_GRAY)
    c.setLineWidth(0.5)
    c.line(left_x, footer_y + 14, right_x, footer_y + 14)
    c.setFillColor(MUTED)
    draw_tracked_text(
        c,
        "30 ORIGINAL ILLUSTRATIONS",
        left_x,
        footer_y,
        fonts["FuturaBook"],
        7.4,
        tracking=1.4,
    )
    draw_tracked_text(
        c,
        "OFFLINE.",
        right_x,
        footer_y,
        fonts["FuturaBold"],
        7.8,
        tracking=1.5,
        align="right",
    )


def draw_front_cover(
    c: canvas.Canvas,
    fonts: dict[str, str],
    origin_x: float = 0.0,
    origin_y: float = 0.0,
    w: float = PAGE_W,
    h: float = PAGE_H,
) -> None:
    """Draw the minimal Front Cover placeholder inside the given trim rectangle."""
    cx = origin_x + w / 2.0

    # Clean white background
    c.setFillColor(WHITE)
    c.rect(origin_x, origin_y, w, h, stroke=0, fill=1)

    # Subtle minimal architectural hairline frame (keeps cover ultra-clean and premium)
    inset = 0.65 * inch
    c.setStrokeColor(HexColor("#E2E2E2"))
    c.setLineWidth(0.6)
    c.rect(origin_x + inset, origin_y + inset, w - 2 * inset, h - 2 * inset, stroke=1, fill=0)

    # 1. Brand Name — largest and most prominent element
    brand_y = origin_y + h * 0.60
    c.setFillColor(BLACK)
    draw_tracked_text(c, "OFFLINE.", cx, brand_y, fonts["FuturaBold"], 64.0, tracking=6.5, align="center")

    # Minimal short hairline accent
    c.setStrokeColor(BLACK)
    c.setLineWidth(1.2)
    c.line(cx - 1.15 * inch, brand_y - 28, cx + 1.15 * inch, brand_y - 28)

    # 2. Supporting Title — clean, subordinate
    title_y = brand_y - 62
    c.setFillColor(CHARCOAL)
    draw_tracked_text(
        c,
        "A WORLD BEYOND THE LINES",
        cx,
        title_y,
        fonts["FuturaMed"],
        13.5,
        tracking=2.8,
        align="center",
    )

    # 3. Edition Label — small and understated
    vol_y = title_y - 30
    c.setFillColor(MUTED)
    draw_tracked_text(c, "VOLUME 01", cx, vol_y, fonts["FuturaBook"], 9.0, tracking=3.2, align="center")

    # 4. Tagline — subtle and elegant at lower third
    tag_y = origin_y + h * 0.16
    c.setFillColor(CHARCOAL)
    draw_tracked_text(
        c,
        "A LITTLE LESS SCROLLING. A LOT MORE CREATING.",
        cx,
        tag_y,
        fonts["FuturaItalic"],
        9.0,
        tracking=1.8,
        align="center",
    )


def draw_back_cover(
    c: canvas.Canvas,
    fonts: dict[str, str],
    origin_x: float = 0.0,
    origin_y: float = 0.0,
    w: float = PAGE_W,
    h: float = PAGE_H,
    show_barcode_guide: bool = False,
) -> None:
    """Draw the minimal Back Cover placeholder inside the given trim rectangle."""
    cx = origin_x + w / 2.0

    c.setFillColor(WHITE)
    c.rect(origin_x, origin_y, w, h, stroke=0, fill=1)

    inset = 0.65 * inch
    c.setStrokeColor(HexColor("#E2E2E2"))
    c.setLineWidth(0.6)
    c.rect(origin_x + inset, origin_y + inset, w - 2 * inset, h - 2 * inset, stroke=1, fill=0)

    c.setFillColor(BLACK)
    draw_tracked_text(c, "OFFLINE.", cx, origin_y + h * 0.54, fonts["FuturaBold"], 22.0, tracking=3.2, align="center")

    c.setFillColor(MUTED)
    draw_tracked_text(
        c,
        "A LITTLE LESS SCROLLING. A LOT MORE CREATING.",
        cx,
        origin_y + h * 0.49,
        fonts["FuturaItalic"],
        8.5,
        tracking=1.5,
        align="center",
    )

    if show_barcode_guide:
        # KDP lower-right barcode box (2.0" x 1.2") inset cleanly inside the placeholder frame
        bx = origin_x + w - 2.85 * inch
        by = origin_y + 0.85 * inch
        c.setStrokeColor(HexColor("#CCCCCC"))
        c.setDash(3, 3)
        c.rect(bx, by, 2.0 * inch, 1.2 * inch, stroke=1, fill=0)
        c.setDash()
        c.setFillColor(MUTED)
        c.setFont(fonts["FuturaBook"], 7.0)
        c.drawCentredString(bx + 1.0 * inch, by + 0.56 * inch, "ISBN / BARCODE SAFE ZONE")


def place_illustration_page(c: canvas.Canvas, img_path: Path) -> None:
    """Place one 300 DPI illustration on a Recto portrait page without cropping or distortion."""
    with Image.open(img_path) as im:
        w_px, h_px = im.size
        is_landscape = w_px > h_px
        if is_landscape:
            # Rotate 90 deg CCW so reader turns book clockwise to colour upright
            oriented = im.rotate(90, expand=True)
        else:
            oriented = im.copy()

    ow, oh = oriented.size
    scale = min(PRINT_BOX_W / ow, PRINT_BOX_H / oh)
    draw_w = ow * scale
    draw_h = oh * scale

    # Center inside printable area (left = gutter on recto odd pages)
    x = MARGIN_GUTTER + (PRINT_BOX_W - draw_w) / 2.0
    y = MARGIN_BOTTOM + (PRINT_BOX_H - draw_h) / 2.0

    c.setFillColor(WHITE)
    c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
    c.drawImage(ImageReader(oriented), x, y, width=draw_w, height=draw_h, mask=None)


def export_pdf_page_png(pdf_path: Path, page_num: int, png_path: Path, dpi: int = 300) -> None:
    """Render a PDF page to a high-res PNG for visual inspection and standalone index delivery."""
    doc = fitz.open(pdf_path)
    page = doc[page_num]
    pix = page.get_pixmap(dpi=dpi, alpha=False)
    pix.save(str(png_path))
    doc.close()


def find_illustrations() -> list[tuple[int, str, Path | None]]:
    """Match all 30 planned illustrations against processed 300 DPI PNGs in illustrations_print/."""
    results: list[tuple[int, str, Path | None]] = []
    for _, items in SECTIONS:
        for num, title in items:
            matches = sorted(PRINT_DIR.glob(f"{num:02d}_*.png"))
            results.append((num, title, matches[0] if matches else None))
    return results


def build_all() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fonts = register_fonts()

    # 1. Standalone Index PDF + 300 DPI PNG
    index_pdf = OUT_DIR / "OFFLINE_Vol01_Index.pdf"
    c_idx = canvas.Canvas(str(index_pdf), pagesize=(PAGE_W, PAGE_H))
    c_idx.setTitle("OFFLINE. — A World Beyond The Lines (Volume 01) — Index")
    render_index_page(c_idx, fonts)
    c_idx.showPage()
    c_idx.save()
    export_pdf_page_png(index_pdf, 0, OUT_DIR / "OFFLINE_Vol01_Index_300dpi.png", dpi=300)

    # 2. Cover Placeholder (2-page 8.5x11 Front + Back)
    cover_pdf = OUT_DIR / "OFFLINE_Vol01_Cover_Placeholder.pdf"
    c_cov = canvas.Canvas(str(cover_pdf), pagesize=(PAGE_W, PAGE_H))
    c_cov.setTitle("OFFLINE. — A World Beyond The Lines (Volume 01) — Cover Placeholder")
    draw_front_cover(c_cov, fonts)
    c_cov.showPage()
    draw_back_cover(c_cov, fonts, show_barcode_guide=False)
    c_cov.showPage()
    c_cov.save()
    export_pdf_page_png(cover_pdf, 0, OUT_DIR / "preview_front_cover.png", dpi=150)
    export_pdf_page_png(cover_pdf, 1, OUT_DIR / "preview_back_cover.png", dpi=150)

    # 3. Full KDP Paperback Wrap Cover Placeholder (for 62-page white paper book)
    # 62 pages * 0.002252" = 0.1396" spine; bleed = 0.125" on top/bottom/outer edges
    bleed = 0.125 * inch
    spine_w = (62 * 0.002252) * inch
    wrap_w = bleed + PAGE_W + spine_w + PAGE_W + bleed
    wrap_h = bleed + PAGE_H + bleed
    wrap_pdf = OUT_DIR / "OFFLINE_Vol01_Cover_Wrap_Placeholder.pdf"
    c_wrap = canvas.Canvas(str(wrap_pdf), pagesize=(wrap_w, wrap_h))
    c_wrap.setTitle("OFFLINE. — KDP Wrap Cover Placeholder (62p)")
    c_wrap.setFillColor(WHITE)
    c_wrap.rect(0, 0, wrap_w, wrap_h, stroke=0, fill=1)
    # Back cover left, spine center, front cover right
    draw_back_cover(c_wrap, fonts, origin_x=bleed, origin_y=bleed, w=PAGE_W, h=PAGE_H, show_barcode_guide=True)
    draw_front_cover(c_wrap, fonts, origin_x=bleed + PAGE_W + spine_w, origin_y=bleed, w=PAGE_W, h=PAGE_H)
    # Faint spine fold guides in bleed margin only
    c_wrap.setStrokeColor(HexColor("#CCCCCC"))
    c_wrap.setLineWidth(0.5)
    for sx in (bleed + PAGE_W, bleed + PAGE_W + spine_w):
        c_wrap.line(sx, 0, sx, bleed * 0.7)
        c_wrap.line(sx, wrap_h - bleed * 0.7, sx, wrap_h)
    c_wrap.showPage()
    c_wrap.save()

    # 4. Interior PDF assembly (Single-sided duplex arrangement)
    items = find_illustrations()
    present = [(num, title, p) for num, title, p in items if p is not None]
    missing = [(num, title) for num, title, p in items if p is None]

    if len(present) == 30:
        interior_pdf = OUT_DIR / "OFFLINE_Vol01_Interior.pdf"
        seq_pdf = OUT_DIR / "OFFLINE_Vol01_Interior_Sequential_31p.pdf"
    else:
        interior_pdf = OUT_DIR / f"OFFLINE_Vol01_Interior_PARTIAL_{len(present)}of30.pdf"
        seq_pdf = OUT_DIR / f"OFFLINE_Vol01_Interior_Sequential_PARTIAL_{len(present)}of30.pdf"

    # Single-sided print PDF (Index p.1 + blank p.2 + each illustration on recto + blank verso)
    c_int = canvas.Canvas(str(interior_pdf), pagesize=(PAGE_W, PAGE_H))
    c_int.setTitle("OFFLINE. — A World Beyond The Lines (Volume 01) — Interior")
    render_index_page(c_int, fonts)
    c_int.showPage()
    c_int.setFillColor(WHITE)
    c_int.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
    c_int.showPage()  # Blank verso behind Index

    for _, _, img_path in present:
        place_illustration_page(c_int, img_path)
        c_int.showPage()
        c_int.setFillColor(WHITE)
        c_int.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
        c_int.showPage()  # Blank verso behind artwork
    c_int.save()

    # Sequential preview PDF (no blank reverse sides)
    c_seq = canvas.Canvas(str(seq_pdf), pagesize=(PAGE_W, PAGE_H))
    render_index_page(c_seq, fonts)
    c_seq.showPage()
    for _, _, img_path in present:
        place_illustration_page(c_seq, img_path)
        c_seq.showPage()
    c_seq.save()

    print(f"Built Index: {index_pdf}")
    print(f"Built Cover Placeholder: {cover_pdf}")
    print(f"Built Cover Wrap Placeholder: {wrap_pdf} ({wrap_w/inch:.3f}\" x {wrap_h/inch:.3f}\")")
    print(f"Built Interior ({len(present)}/30 illustrations): {interior_pdf}")
    if missing:
        print(f"Missing {len(missing)} illustrations: {[n for n, _ in missing]}")


if __name__ == "__main__":
    build_all()
