# OFFLINE. — A WORLD BEYOND THE LINES (VOLUME 01)

> *A LITTLE LESS SCROLLING. A LOT MORE CREATING.*

Complete production repository for **OFFLINE. — A WORLD BEYOND THE LINES (Volume 01)**: an editorial, teen-to-adult colouring book featuring **30 original** architectural, botanical, surreal, and mechanical black-and-white fine-line illustrations arranged across three progressive difficulty tiers.

---

## Repository Structure

```text
OFFLINE/
├── docs/
│   ├── production_plan.md     # Complete 30-page creative & orientation plan
│   ├── quality_control.md     # 100-point rubric scores (all 30 pages approved, 89–99/100)
│   ├── production_specs.md    # US Letter 8.5×11" KDP print, spine & disclosure specs
│   └── prompt_archive.md      # Archival fine-line prompt specifications
├── illustrations_raw/         # Raw generated illustration files (01–30)
├── illustrations_print/       # 300 DPI fine-line grayscale PNGs (#FFFFFF / #000000, 01–30)
├── output/
│   ├── OFFLINE_Vol01_Interior.pdf                 # 62-page single-sided print interior
│   ├── OFFLINE_Vol01_Interior_Sequential_31p.pdf  # 31-page sequential review PDF
│   ├── OFFLINE_Vol01_Index.pdf                    # Standalone Index page PDF
│   ├── OFFLINE_Vol01_Index_300dpi.png             # Standalone Index 300 DPI PNG
│   ├── OFFLINE_Vol01_Cover_Placeholder.pdf        # Minimal Front & Back Cover placeholders
│   └── OFFLINE_Vol01_Cover_Wrap_Placeholder.pdf   # Full 62p KDP wrap template (17.390" × 11.250")
└── scripts/
    ├── process_illustrations.py  # 300 DPI LANCZOS + fine-line ink curve processor
    └── build_book.py             # Automated Index, Cover Placeholder & Interior PDF builder
```

## Book Specifications
- **Trim Size:** US Letter `8.5" × 11.0"` (Portrait, No Bleed interior)
- **Margins:** `0.625"` Inside Gutter · `0.500"` Outside, Top & Bottom
- **Printable Area:** `7.375" × 10.000"` (`2212 × 3000 px` @ 300 DPI)
- **Layout:** Index (Page 1) + 30 individual artwork pages printed single-sided on odd rectos with blank reverse versos (`62 pages` total)
- **Orientations:** `13` Portrait (`3:4`), `11` Landscape (`4:3`, rotated `90° CCW` on portrait sheet), `6` Square (`1:1`)

## Completion Status
- **All 30 / 30 Illustrations Complete & Approved:**
  - **THE FIRST SPARK — EASY (`01–10`):** `10 / 10` Complete
  - **BEYOND THE ORDINARY — MEDIUM (`11–20`):** `10 / 10` Complete
  - **THE DEEP END — HARD (`21–30`):** `10 / 10` Complete

## Build Commands

Process a raw illustration to 300 DPI fine-line print PNG:
```powershell
python scripts/process_illustrations.py illustrations_raw/<FILE>.jpg illustrations_print/<NN_TITLE>.png
```

Rebuild all PDFs and 300 DPI Index PNG:
```powershell
python scripts/build_book.py
```
