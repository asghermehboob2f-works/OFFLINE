# OFFLINE. — A WORLD BEYOND THE LINES (VOLUME 01)
## Phase 8: Print, Technical & Publishing Production Specifications

### 1. Book Structure & Duplex Pagination (Single-Sided Artwork)
To prevent marker and pen bleed-through between illustrations while keeping the creative sequence clean and free of filler pages:

- **Physical Trim Size:** US Letter — `8.50" × 11.00"` (Portrait, **No Bleed** interior)
- **Target Final Page Count (Full 30 Illustrations):** **62 pages** (31 physical sheets)
  - **Page 1 (Recto):** Index / Contents (`THE FIRST SPARK — EASY`, `BEYOND THE ORDINARY — MEDIUM`, `THE DEEP END — HARD`)
  - **Page 2 (Verso):** Blank reverse sheet (prevents show-through behind Index)
  - **Pages 3, 5, 7, ..., 61 (Odd Rectos):** Illustrations `01` through `30` (artwork only — zero titles, page numbers, logos, or watermarks)
  - **Pages 4, 6, 8, ..., 62 (Even Versos):** Blank reverse sheets behind each illustration
- **Current Partial Preview Count:** **22 pages** (Index + 10 completed illustrations: `01–06, 10, 11, 13, 21`, each with blank reverse)

### 2. Margin & Resolution Verification (Amazon KDP Paperback)
- **Interior PDF Page Size:** `8.500" × 11.000"` (`612 × 792 pt`, No Bleed)
- **Inside (Gutter) Margin:** `0.625"` (exceeds KDP `0.375"` minimum for 24–150 pages)
- **Outside, Top & Bottom Margins:** `0.500"` (exceeds KDP `0.250"` no-bleed minimum)
- **Printable Artwork Box:** `7.375" × 10.000"` (`2212 × 3000 px` @ 300 DPI)
- **Individual Illustration Files (`illustrations_print/`):**
  - Format: 8-bit Grayscale PNG (`L`), embedded `300 × 300 DPI`, pure white `#FFFFFF` background & crisp black `#000000` ink
  - Portrait (`3:4`): `2212 × 2962 px` (`7.373" × 9.873"`)
  - Landscape (`4:3`): Stored upright at `2962 × 2212 px` (`9.873" × 7.373"`); placed rotated `90° CCW` on the portrait physical page (`7.373" × 9.873"`, reader turns book clockwise to colour)
  - Square (`1:1`): `2212 × 2212 px` (`7.373" × 7.373"`), centered in printable box

### 3. Cover Placeholder & Wrap Specifications (Amazon KDP)
- **Paper Type Assumption:** Black-and-white interior on **White Paper** (`0.002252"` thickness per page)
- **Calculated Spine Width (62 pages):** `62 × 0.002252" = 0.1396"` (~`0.140"`)
  - *Note:* KDP prohibits spine text on books under 79–80 pages; keep the spine blank/solid on final cover artwork.
- **Full Wrap Cover Dimensions (with `0.125"` outer bleed):**
  - Width: `0.125 + 8.500 + 0.1396 + 8.500 + 0.125 = 17.390"`
  - Height: `0.125 + 11.000 + 0.125 = 11.250"`
- **Barcode Safe Zone:** Lower-right of back cover (`2.0" × 1.2"`, inset from trim edge).
- **Platform Pre-Flight:** Always verify the final 62-page interior and final cover wrap inside the Amazon KDP Print Previewer (and/or IngramSpark template generator) before publishing, confirming PDF/X-1a or flattened PDF compliance and embedded fonts (`Futura Md BT` / `Futura Bk BT`).

### 4. Licensing, Copyright & AI-Generated Content Disclosure
- **AI-Generated Content Disclosure (Mandatory on KDP):** All 10 completed illustrations (and the remaining 20 once generated) were created using an AI image generation model (`gemini-3.1-flash-image`) and post-processed programmatically. Under Amazon KDP's Content Guidelines, you **must disclose** these illustrations as **AI-generated images** in the Content Details questionnaire during title setup (disclosure is internal to KDP and does not appear on the store listing).
- **Human Authorship & Branding:** Creative direction, 30-concept worldbuilding, layout engineering, typographic design (`OFFLINE.` index & cover placeholders), and print assembly scripts are original works in this workspace; copyright registration rules for AI-generated visual elements vary by jurisdiction (e.g., U.S. Copyright Office generally limits copyright protection to human-authored selection/arrangement and original human-created elements rather than raw AI-generated image components).
- **Font Licensing:** The Index and Cover Placeholder PDFs embed local Windows system fonts (`Futura Md BT`, `Futura Bk BT`). Confirm commercial font licensing or substitute open-license geometric sans fonts (e.g., *Jost*, *Montserrat*, or *Plus Jakarta Sans*) before commercial print distribution of the final cover/index.

### 5. Resuming the Remaining 20 Illustrations
Once the image-generation quota resets (reported ~4h56m from `2026-12-05T15:43 UTC`):
1. Generate the remaining 20 raw images in batches of 3–4 (numbers `07, 08, 09, 12, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 25, 26, 27, 28, 29, 30`) per `docs/production_plan.md`.
2. Process each into `illustrations_print/` using `python scripts/process_illustrations.py <raw> illustrations_print/<NN>_<TITLE>.png`.
3. Inspect and score each in `docs/quality_control.md` (minimum `85/100`).
4. Run `python scripts/build_book.py` — once all 30 PNGs exist in `illustrations_print/`, it will automatically generate the complete 62-page `output/OFFLINE_Vol01_Interior.pdf` and 31-page `output/OFFLINE_Vol01_Interior_Sequential_31p.pdf`.
