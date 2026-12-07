# OFFLINE. — A WORLD BEYOND THE LINES (VOLUME 01)
## Phase 8: Print, Technical & Publishing Production Specifications

### 1. Book Structure & Duplex Pagination (Single-Sided Artwork)
To prevent marker and pen bleed-through between illustrations while keeping the creative sequence clean and free of filler pages:

- **Physical Trim Size:** US Letter — `8.50" × 11.00"` (Portrait, **No Bleed** interior)
- **Final Page Count (Complete 30 Illustrations):** **62 pages** (31 physical sheets)
  - **Page 1 (Recto):** Index / Contents (`THE FIRST SPARK — EASY`, `BEYOND THE ORDINARY — MEDIUM`, `THE DEEP END — HARD`)
  - **Page 2 (Verso):** Blank reverse sheet (prevents show-through behind Index)
  - **Pages 3, 5, 7, ..., 61 (Odd Rectos):** Illustrations `01` through `30` (artwork only — zero titles, page numbers, logos, or watermarks)
  - **Pages 4, 6, 8, ..., 62 (Even Versos):** Blank reverse sheets behind each illustration
- **Sequential Screen Review PDF:** `output/OFFLINE_Vol01_Interior_Sequential_31p.pdf` (`31` pages: Index + 30 consecutive artwork pages)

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
- **AI-Generated Content Disclosure (Mandatory on KDP):** All 30 illustrations were created using an AI image generation model (`gemini-3.1-flash-image`) and post-processed programmatically to 300 DPI fine-line print files. Under Amazon KDP's Content Guidelines, you **must disclose** these illustrations as **AI-generated images** in the Content Details questionnaire during title setup (disclosure is internal to KDP and does not appear on the store listing).
- **Human Authorship & Branding:** Creative direction, 30-concept worldbuilding, layout engineering, typographic design (`OFFLINE.` index & cover placeholders), and print assembly scripts are original works in this workspace; copyright registration rules for AI-generated visual elements vary by jurisdiction (e.g., U.S. Copyright Office generally limits copyright protection to human-authored selection/arrangement and original human-created elements rather than raw AI-generated image components).
- **Font Licensing:** The Index and Cover Placeholder PDFs embed local Windows system fonts (`Futura Md BT`, `Futura Bk BT`). Confirm commercial font licensing or substitute open-license geometric sans fonts (e.g., *Jost*, *Montserrat*, or *Plus Jakarta Sans*) before commercial print distribution of the final cover/index.

### 5. Print Deliverables Checklist
- `output/OFFLINE_Vol01_Interior.pdf` — Complete 62-page single-sided print interior (`8.5" × 11.0"`)
- `output/OFFLINE_Vol01_Interior_Sequential_31p.pdf` — 31-page sequential reference PDF
- `output/OFFLINE_Vol01_Index.pdf` & `output/OFFLINE_Vol01_Index_300dpi.png` — Standalone index layout/artwork
- `output/OFFLINE_Vol01_Cover_Placeholder.pdf` — Minimal Front & Back cover placeholders (`8.5" × 11.0"`)
- `output/OFFLINE_Vol01_Cover_Wrap_Placeholder.pdf` — KDP full paperback wrap placeholder (`17.390" × 11.250"`)
- `illustrations_print/01_*.png` through `30_*.png` — All 30 individual high-resolution 300 DPI files
