# OFFLINE. — A WORLD BEYOND THE LINES (VOLUME 01)

> *A LITTLE LESS SCROLLING. A LOT MORE CREATING.*

Production workspace for **OFFLINE. — A WORLD BEYOND THE LINES (Volume 01)**: an editorial, teen-to-adult colouring book featuring 30 original architectural, botanical, surreal, and mechanical black-and-white fine-line illustrations arranged across three progressive difficulty tiers.

---

## Repository Structure

```text
OFFLINE/
├── docs/
│   ├── production_plan.md     # Complete 30-page creative & orientation plan
│   ├── quality_control.md     # 100-point rubric scores & inspection ledger
│   ├── production_specs.md    # US Letter 8.5×11" KDP print, spine & disclosure specs
│   └── remaining_prompts.md   # Ready-to-run fine-line realistic prompts for pages 07–30
├── illustrations_raw/         # Raw generated illustration files
├── illustrations_print/       # 300 DPI fine-line grayscale PNGs (#FFFFFF / #000000)
├── output/                    # Index PDF/PNG, Cover Placeholders & Interior PDFs
└── scripts/
    ├── process_illustrations.py  # 300 DPI LANCZOS + fine-line ink curve processor
    └── build_book.py             # Automated Index, Cover Placeholder & Interior PDF builder
```

## Book Specifications
- **Trim Size:** US Letter `8.5" × 11.0"` (Portrait, No Bleed interior)
- **Margins:** `0.625"` Inside Gutter · `0.500"` Outside, Top & Bottom
- **Printable Area:** `7.375" × 10.000"` (`2212 × 3000 px` @ 300 DPI)
- **Layout:** Index (Page 1) + 30 individual artwork pages printed single-sided on odd rectos with blank reverse versos (`62 pages` final)
- **Orientations:** `13` Portrait (`3:4`), `11` Landscape (`4:3`, rotated `90° CCW` on portrait sheet), `6` Square (`1:1`)

## Current Progress
- **Completed & Approved (`23 / 30`):**
  - **Section 1 — Easy (`01–10`):** `100% Complete`
  - **Section 2 — Medium (`11–20`):** `100% Complete`
  - **Section 3 — Hard (`21–23`):** `3 / 10 Complete`
  - All 23 processed to 300 DPI fine-line PNGs; partial 23/30 preview PDFs built in `output/`
- **Pending Quota Reset (`7 / 30`):** `24, 25, 26, 27, 28, 29, 30` (prompts ready in `docs/remaining_prompts.md`)

## Build Commands

Process a raw illustration to 300 DPI fine-line print PNG:
```powershell
python scripts/process_illustrations.py illustrations_raw/<FILE>.jpg illustrations_print/<NN_TITLE>.png
```

Build Index, Cover Placeholders, and Interior PDFs:
```powershell
python scripts/build_book.py
```
*(Automatically generates the full 62-page `output/OFFLINE_Vol01_Interior.pdf` once all 30 PNGs exist in `illustrations_print/`.)*
