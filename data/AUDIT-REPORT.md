# Independent evidence audit: implant compatibility claims

Audited: 2026-11-28. Worklist: `data/audit/claims.json` (generated 2026-11-28T22:49:09Z, 410 claims, 12 sources).

## Method

- **What I read:** `data/audit/claims.json` and the source files it lists (PDFs in `sources/fetched/` and `sources/`, plus their layout and raw text extracts in `sources/text/`). For the Straumann international Variobase IFU I used the plain-text export, which has no page numbers.
- **What I did not open:** `data/entries/`, `scripts/build-data.mjs`, `data/TODO-FOR-MAX.md`, `data/CONFLICTS.md`, the notes in `data/compat.json`, and git history.
- **Quote check:** I wrote my own script to check every quote. It covered 806 quotes in total: the main evidence, the additional evidence and the implant-diameter evidence. Whitespace was ignored and each quote was searched only on its cited page (or across the whole file for the page-less IFU export). All 806 were found; none were missing.
- **Context check:** I read each cited page's layout text in its table context. I rendered about 35 pages with `pdftoppm` and looked at 20 of them closely, wherever the meaning depended on layout:
  - Nobel catalog pp. 8, 28, 57, 59, 60, 71, 76, 82, 96, 102, 110, 116
  - Nobel/Elos scan body 2-pager p. 1
  - Elos product overview p. 1, at 200 dpi in crops, because of merged cells
  - ZimVie tooling chart pp. 1–2, with a 220 dpi crop of the p. 1 driver table
  - Certain catalog pp. 30 and 33
  - Straumann iEXCEL pp. 29 and 40
- **What each claim was checked for:** correct system or connection, platform row, part type, article numbers in that row or cell, each implant diameter against its own evidence, and whether the relationship label (`manufacturer-claimed` or `third-party`) is right. Claims sharing one table were checked together, but every key has its own verdict.

## Totals

| Verdict | Count |
|---|---|
| PASS | 381 |
| CONCERN | 25 |
| FAIL | 3 |
| needsInput (no evidence by design) | 1 |
| **Total** | **410** |

needsInput: `fit:inst-stmn-scanbody-tl@nt`.

## FAIL

| Key | Problem | Source, page |
|---|---|---|
| `fit:inst-zv-asc-driver@certain-34` | ASCDT24 and ASCDT30 are in the driver-tip column for "BellaTek Flex and Express Ti-Bases". The "GenTek Angulated Screw Channel Ti-Bases" column holds TASCT24/30 and ZFX02HLD21/28/36. The instrument ("GenTek ASC hexalobular driver") therefore mixes two products. The quote "ASCDT24 TASCT24" reads across two columns. | ZimVie Restorative Tooling Chart ZV3222, p. 1 |
| `fit:inst-zv-asc-driver@certain-41` | Same as above. | ZV3222, p. 1 |
| `fit:inst-zv-asc-driver@certain-50` | Same as above. | ZV3222, p. 1 |

## CONCERN

| Key | Problem | Source, page |
|---|---|---|
| `fit:inst-stmn-scanbody-tl@rt` | The catalog prints the label as "Scanbody NR/RT/WT". "NR" is not a TLX platform and is probably a typo for NT. RT and WT are printed, so the claim is supported, but the label is odd. | Straumann iEXCEL 450.036, p. 40 |
| `fit:inst-stmn-scanbody-tl@wt` | Same "NR/RT/WT" label typo. | iEXCEL, p. 40 |
| `fit:inst-nobel-cc-rp-scanbody@active-rp` | Nobel single-unit scan body 301933 is printed in both the RP row and the WP row. One of the two is a source error, so 301933 for RP is not certain. | Nobel scan body 2-pager GMT103986, p. 1 |
| `fit:inst-nobel-cc-rp-scanbody@parallel-cc-rp` | Same 301933 duplicate. | GMT103986, p. 1 |
| `fit:inst-nobel-cc-rp-scanbody@replace-cc-rp` | Same 301933 duplicate. | GMT103986, p. 1 |
| `fit:inst-zv-exhex-34-gentek-scanbody@exhex-34` | The 3.4 mm IOS scan body is printed as "ZFX-05Z-ZB-EX-31". Every other size uses its platform number (-41, -50, -60), so this is a possible source typo; confirm the article number. | ZimVie External Hex Ordering Info ZVINST0123, p. 6 |
| `fit:inst-zv-certain-60-encode@certain-60` | The Encode Emergence 6.0 mm D / 6.8 mm P items are printed as "IEEHA6683" and "IEEHA6685". These break the numbering pattern and are possible source typos. | Certain catalog ZVINST0020, p. 30 |
| `fit:inst-zv-certain-41-asc-tibase-ne@certain-41` | The GenTek catalog supports this claim cleanly. The Certain catalog's non-engaging ASC table is garbled: it shows ZFX11ZB-CE41AS13E in the 4.1 row and ZFX11ZB-CE41AS13N in the 5 mm row. | GenTek ZVINST0191 p. 4 vs Certain catalog p. 33 |
| `fit:inst-zv-certain-50-asc-tibase-ne@certain-50` | Same conflict: the Certain catalog's 5 mm non-engaging rows show ZFX11ZB-CE41AS13N and leave out ZFX11ZB-CE50ASZ03N. | GenTek p. 4 vs Certain catalog p. 33 |
| `fit:inst-zv-large-hex-driver@exhex-34` | The External Hex tooling chart prints "IHXL1.2D" where every other source has "IXL1.2D" (the claim lists IXL1.2D). The cited quote is only the generic torque line. | ZV3222, p. 2 (the ordering info, p. 10, has IXL1.2D) |
| `fit:inst-zv-large-hex-driver@exhex-41` | Same IHXL1.2D typo. | ZV3222, p. 2 |
| `fit:inst-zv-large-hex-driver@exhex-50` | Same IHXL1.2D typo. | ZV3222, p. 2 |
| `fit:inst-zv-large-hex-driver@exhex-60` | Same IHXL1.2D typo. | ZV3222, p. 2 |
| `fit:inst-elos-nobel-eh-np-io-scanbody@branemark-np` | Possibly discontinued. The Elos overview has no IO scan body ("-") for Brånemark. Its footnote says only the Xive, ZimVie External Hex and Nobel Conical Connection IO scan bodies are still available, and that all other systems were phased out. The Nobel catalog still lists IO 6A-A. | Elos overview 021.103 v29, p. 1 vs Nobel catalog p. 102 |
| `fit:inst-elos-nobel-eh-np-io-scanbody@speedy-groovy-np` | Same: IO 6A-A possibly phased out per Elos. | Elos p. 1 / Nobel p. 102 |
| `fit:inst-elos-nobel-eh-rp-io-scanbody@branemark-rp` | Same: IO 6A-B possibly phased out per Elos. | Elos p. 1 / Nobel p. 102 |
| `fit:inst-elos-nobel-eh-rp-io-scanbody@speedy-groovy-rp` | Same: IO 6A-B possibly phased out per Elos. | Elos p. 1 / Nobel p. 102 |
| `fit:inst-elos-nobel-eh-wp-io-scanbody@branemark-wp` | Same: IO 6A-C possibly phased out per Elos. | Elos p. 1 / Nobel p. 102 |
| `fit:inst-elos-nobel-eh-wp-io-scanbody@speedy-groovy-wp` | Same: IO 6A-C possibly phased out per Elos. | Elos p. 1 / Nobel p. 102 |
| `fit:inst-elos-nobel-tc-np-io-scanbody@replace-select-tapered-np` | Same: IO 2A-A (tri-channel) possibly phased out per Elos. | Elos p. 1 / Nobel p. 116 |
| `fit:inst-elos-nobel-tc-np-io-scanbody@replace-select-tc-np` | Same: IO 2A-A possibly phased out per Elos. | Elos p. 1 / Nobel p. 116 |
| `fit:inst-elos-nobel-tc-rp-io-scanbody@replace-select-tapered-rp` | Same: IO 2A-B possibly phased out per Elos. | Elos p. 1 / Nobel p. 116 |
| `fit:inst-elos-nobel-tc-rp-io-scanbody@replace-select-tc-rp` | Same: IO 2A-B possibly phased out per Elos. | Elos p. 1 / Nobel p. 116 |
| `fit:inst-elos-nobel-tc-wp-io-scanbody@replace-select-tapered-wp` | Same: IO 2A-C possibly phased out per Elos. | Elos p. 1 / Nobel p. 116 |
| `fit:inst-elos-nobel-tc-6.0-io-scanbody@replace-select-tapered-60` | Same: IO 2A-D possibly phased out per Elos. | Elos p. 1 / Nobel p. 116 |

## Per-source summary

- **Nobel Biocare Product Catalog 2024/2025 (GMT 102417):**
  - The connection and system pages (pp. 6–8, 12, 16, 20, 24, 28, 32, 36) all match their claims.
  - All diameter tables match: N1 p. 9, Brånemark p. 25, Speedy Groovy p. 28, Replace Select Tapered p. 33, Replace Select TC p. 37.
  - On the lab-component pages (82 Conical Connection, 102 External Hex, 116 Tri-channel, 60 N1) and the Universal Base pages (76, 96, 110, 59), every article number sits in the row for its claimed platform.
  - The burn-out coping column (38221/38222) was correctly left out of the Universal Base article lists.
  - The Required-tools pages (57, 71, 93, 107) fall inside the correct connection sections.
  - No failures.
- **Conical Connection product overview 25.1 (95092):** the platform-to-diameter rows on p. 2 match, for example NobelParallel CC NP = 3.75 mm. No issues.
- **Nobel/Elos scan body 2-pager (GMT103986):**
  - Rows match the catalog.
  - 301933 appears in both the RP and WP rows (see CONCERN). The WP claims sensibly use only 302256.
  - The footer says Elos Accurate parts are made by Elos Medtech and distributed by Nobel, so `third-party` is correct for them.
  - The footer also says 3Shape scan bodies are made by 3Shape, but the page does not mark which items those are. Nobel-branded scan bodies were kept as `manufacturer-claimed`.
- **Elos Accurate Product Overview (021.103 v29):**
  - Merged cells were checked on a 200 dpi render. SB-BCE41-1 spans the Certain 4.1, 5.0 and 6.0 rows. SB-STX35-1 spans TLX NT, RT and WT. SB-SBX45-1 spans BLX RB and WB.
  - The Print Model Analog (PMA) codes cited for each platform are in the correct rows.
  - Elos IO scan bodies for Nobel External Hex and Tri-channel are shown as unavailable (see CONCERN).
- **Straumann iEXCEL catalog (450.036):**
  - The BLX and TLX implant tables (pp. 6, 11) support every diameter claimed.
  - The analog, scan body and Variobase sections (pp. 29–34, 40–43) match their claims, with article numbers on their own rows. On merged-label groups on pp. 32–33, the cited WB articles are the vertically centred rows of the WB group.
  - The only issue is the "NR/RT/WT" scan body label (see CONCERN).
- **Straumann Variobase IFU, international (701593, text export):** the § 9 compatibility table supports both labelling rules: RB implants take parts labelled RB/WB, and WB implants take parts labelled WB or RB/WB. No claim puts a WB-only part on RB.
- **Straumann Variobase IFU, US (707547):** the p. 6 sentences on the SCS and AS screwdrivers are general (these claims have `meetsVerifiedBar` false) and are accurate.
- **ZimVie Certain catalog (ZVINST0020):** the color-coding (p. 30) and Encode tables are correct. The p. 33 non-engaging ASC table has source errors, and IEEHA6683/6685 look like typos (see CONCERN).
- **ZimVie GenTek 2025 catalog (ZVINST0191):** pp. 4, 12 and 18 are clean. Superscript footnote digits on p. 12 were correctly left out of the article numbers.
- **ZimVie External Hex ordering info (ZVINST0123) and catalog (ZVINST0110):** pp. 4, 6, 7 and 10 support the claims. The scan body number "-EX-31" is suspicious (see CONCERN).
- **ZimVie Digital Analogs data sheet (ZV1903):** the two side-by-side tables on p. 2 are unambiguous. No issues.
- **ZimVie Restorative Tooling Chart (ZV3222):**
  - The ASC driver article numbers are attributed to the wrong column (3 FAIL).
  - The square and large-hex driver columns are otherwise correct, apart from the IHXL1.2D typo on p. 2 (see CONCERN).

## Re-audit 2026-11-28 (changed claims)

### Method

- **Scope:** the 138 keys in `data/audit/recheck-keys.json` (new or changed claims). All other keys keep their earlier verdicts. I did not open `data/entries/`, `scripts/build-data.mjs`, `data/TODO-FOR-MAX.md`, `data/CONFLICTS.md`, the notes in `data/compat.json`, or git history.
- **Quote check:** my own script searched for 304 quotes (main evidence plus additional evidence) on their cited pages, ignoring whitespace. It found all 304.
- **Context check:** I rendered these pages and read them in their table context:
  - IFU6002 p. 20 (implant retrieval table)
  - Nobel catalog pp. 107, 110, 116, plus the p. 82 and p. 3 text
  - Nobel/Elos scan body 2-pager p. 1
  - Universal Base overview p. 3
  - Elos overview p. 1, including a 250 dpi crop of the Replace (NBR) rows
  - Straumann iEXCEL p. 40 and Metal Scanbody p. 4
  - ZimVie ZV3222 p. 1
- **Older tri-channel lines** (Replace Select Straight, NobelSpeedy Replace, NobelReplace Straight, NobelReplace Tapered):
  - In the IFU6002 p. 20 table, NP and RP rows list all four lines; for NobelReplace Tapered they name only the Groovy and PS versions. The WP row lists all four by plain name.
  - `meetsVerifiedBar=false` fit claims were failed only if the evidence was wrong, and none was. Generic or row-straddling IFU quotes are CONCERN.
  - `meetsVerifiedBar=true` platform claims with such quotes are FAIL.
  - The Nobel 2024/2025 catalog's implant-system index lists only Replace Select Tapered (PMC) and Replace Select TC as current tri-channel lines. That decides the four `sys:` claims.

### Totals

| Verdict | Count |
|---|---|
| PASS | 72 |
| CONCERN | 55 |
| FAIL | 11 |
| **Total** | **138** |

Changes from the first pass:
- `fit:inst-stmn-scanbody-tl@nt` now has evidence and passes.
- `@rt` and `@wt` now pass. The "NR/RT/WT" typo on iEXCEL p. 40 is outweighed by Metal Scanbody p. 4, which prints "NT/RT/WT 036.3230".
- `fit:inst-nobel-cc-rp-scanbody@*` now pass. UB overview p. 3 settles the 301933/301934 split: RP is 301933, WP is 301934.

### FAIL

| Key | Problem |
|---|---|
| `sys:sys-nobel-replace-select-straight:0` | Asserts a 'current product line', but the only evidence is the IFU6002 p.20 implant-retrieval table, which also lists legacy implants. The Nobel 2024/2025 catalog's implant-system index (p.3, p.7) lists only Replace Select Tapered (PMC) and Replace Select TC as current tri-channel lines. Tri-channel connection is supported; 'current' status is not. |
| `sys:sys-nobel-speedy-replace:0` | Asserts a 'current product line', but the only evidence is the IFU6002 p.20 implant-retrieval table, which also lists legacy implants. The Nobel 2024/2025 catalog's implant-system index (p.3, p.7) lists only Replace Select Tapered (PMC) and Replace Select TC as current tri-channel lines. Tri-channel connection is supported; 'current' status is not. |
| `plat:sys-nobel-speedy-replace/speedy-replace-wp` | meetsVerifiedBar is true but the quote ('NobelSpeedy® Replace') is too generic: it appears in the NP, RP and WP Internal Tri-Channel rows of IFU6002 p.20, so it does not establish WP. The WP row (Implant Retrieval Instrument CC RP & Tri-Channel WP 22 mm) does list the line; re-quote from that row. |
| `sys:sys-nobel-replace-straight:0` | Asserts a 'current product line', but the only evidence is the IFU6002 p.20 implant-retrieval table, which also lists legacy implants. The Nobel 2024/2025 catalog's implant-system index (p.3, p.7) lists only Replace Select Tapered (PMC) and Replace Select TC as current tri-channel lines. Tri-channel connection is supported; 'current' status is not. |
| `plat:sys-nobel-replace-straight/replace-straight-wp` | meetsVerifiedBar is true but the quote ('NobelReplace® Straight') is too generic: it appears in the NP, RP and WP Internal Tri-Channel rows of IFU6002 p.20, so it does not establish WP. The WP row (Implant Retrieval Instrument CC RP & Tri-Channel WP 22 mm) does list the line; re-quote from that row. |
| `sys:sys-nobel-replace-tapered:0` | Asserts a 'current product line', but the only evidence is the IFU6002 p.20 implant-retrieval table, which also lists legacy implants. The Nobel 2024/2025 catalog's implant-system index (p.3, p.7) lists only Replace Select Tapered (PMC) and Replace Select TC as current tri-channel lines. Tri-channel connection is supported; 'current' status is not. |
| `plat:sys-nobel-replace-tapered/replace-tapered-rp` | meetsVerifiedBar is true but the quote straddles two rows of IFU6002 p.20: 'NobelReplace® Tapered Groovy/PS' are the last entries of the Internal Tri-Channel NP row, and 'RP Replace Select™ TC' starts the RP row. Read in place, it does not put NobelReplace Tapered on RP. The RP row does end with Tapered Groovy/PS; re-quote from there. |
| `plat:sys-nobel-replace-tapered/replace-tapered-wp` | meetsVerifiedBar is true but the quote ('NobelReplace® Tapered') is too generic: it appears in the NP, RP and WP Internal Tri-Channel rows of IFU6002 p.20, so it does not establish WP. The WP row (Implant Retrieval Instrument CC RP & Tri-Channel WP 22 mm) does list the line; re-quote from that row. |
| `fit:inst-zv-asc-driver@certain-34` | ASCDT24/ASCDT30 sit in the tooling chart's 'BellaTek Flex and Express Ti-Bases' driver-tip column, not the 'GenTek Angulated Screw Channel Ti-Bases' column (TASCT24/30, ZFX02HLD21/28/36). The instrument record therefore mixes two products, and the quote 'ASCDT24 TASCT24' spans two columns. Re-confirmed on a 110 dpi render of ZV3222 p.1. |
| `fit:inst-zv-asc-driver@certain-41` | ASCDT24/ASCDT30 sit in the tooling chart's 'BellaTek Flex and Express Ti-Bases' driver-tip column, not the 'GenTek Angulated Screw Channel Ti-Bases' column (TASCT24/30, ZFX02HLD21/28/36). The instrument record therefore mixes two products, and the quote 'ASCDT24 TASCT24' spans two columns. Re-confirmed on a 110 dpi render of ZV3222 p.1. |
| `fit:inst-zv-asc-driver@certain-50` | ASCDT24/ASCDT30 sit in the tooling chart's 'BellaTek Flex and Express Ti-Bases' driver-tip column, not the 'GenTek Angulated Screw Channel Ti-Bases' column (TASCT24/30, ZFX02HLD21/28/36). The instrument record therefore mixes two products, and the quote 'ASCDT24 TASCT24' spans two columns. Re-confirmed on a 110 dpi render of ZV3222 p.1. |

### CONCERN

| Key | Problem |
|---|---|
| `plat:sys-nobel-replace-tapered/replace-tapered-np` | Supported (Tapered Groovy/PS are in the NP row of IFU6002 p.20), but the quote runs into the RP row's first entry. |
| `fit:inst-elos-nobel-tc-np-io-scanbody@replace-select-straight-np` | Elos overview p.1 has no IO scan body ('-', shaded) for Replace/tri-channel, and its footnote says these were phased out. Nobel catalog p.116 still lists IO 2A-*. |
| `fit:inst-elos-nobel-tc-np-io-scanbody@speedy-replace-np` | Elos overview p.1 has no IO scan body ('-', shaded) for Replace/tri-channel, and its footnote says these were phased out. Nobel catalog p.116 still lists IO 2A-*. |
| `fit:inst-elos-nobel-tc-np-io-scanbody@replace-straight-np` | Elos overview p.1 has no IO scan body ('-', shaded) for Replace/tri-channel, and its footnote says these were phased out. Nobel catalog p.116 still lists IO 2A-*. |
| `fit:inst-elos-nobel-tc-np-io-scanbody@replace-tapered-np` | Elos overview p.1 has no IO scan body ('-', shaded) for Replace/tri-channel, and its footnote says these were phased out. Nobel catalog p.116 still lists IO 2A-*. |
| `fit:inst-nobel-tc-rp-replica@replace-tapered-rp` | The IFU6002 p.20 quote straddles the NP row's Tapered Groovy/PS and the start of the RP row. The RP row does list Tapered Groovy/PS, so the fact holds. |
| `fit:inst-elos-nobel-tc-rp-analog@replace-tapered-rp` | The IFU6002 p.20 quote straddles the NP row's Tapered Groovy/PS and the start of the RP row. The RP row does list Tapered Groovy/PS, so the fact holds. |
| `fit:inst-elos-nobel-tc-rp-io-scanbody@replace-select-straight-rp` | Elos overview p.1 has no IO scan body ('-', shaded) for Replace/tri-channel, and its footnote says these were phased out. Nobel catalog p.116 still lists IO 2A-*. |
| `fit:inst-elos-nobel-tc-rp-io-scanbody@speedy-replace-rp` | Elos overview p.1 has no IO scan body ('-', shaded) for Replace/tri-channel, and its footnote says these were phased out. Nobel catalog p.116 still lists IO 2A-*. |
| `fit:inst-elos-nobel-tc-rp-io-scanbody@replace-straight-rp` | Elos overview p.1 has no IO scan body ('-', shaded) for Replace/tri-channel, and its footnote says these were phased out. Nobel catalog p.116 still lists IO 2A-*. |
| `fit:inst-elos-nobel-tc-rp-io-scanbody@replace-tapered-rp` | Elos overview p.1 has no IO scan body ('-', shaded) for Replace/tri-channel, and its footnote says these were phased out. Nobel catalog p.116 still lists IO 2A-*; The IFU6002 p.20 quote straddles the NP row's Tapered Groovy/PS and the start of the RP row. The RP row does list Tapered Groovy/PS, so the fact holds. |
| `fit:inst-elos-nobel-tc-rp-scanbody22@replace-tapered-rp` | The IFU6002 p.20 quote straddles the NP row's Tapered Groovy/PS and the start of the RP row. The RP row does list Tapered Groovy/PS, so the fact holds. |
| `fit:inst-nobel-tc-rp-desktop-locator@replace-tapered-rp` | The IFU6002 p.20 quote straddles the NP row's Tapered Groovy/PS and the start of the RP row. The RP row does list Tapered Groovy/PS, so the fact holds. |
| `fit:inst-nobel-tc-wp-replica@speedy-replace-wp` | The IFU6002 p.20 quote 'NobelSpeedy® Replace' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-tc-wp-replica@replace-straight-wp` | The IFU6002 p.20 quote 'NobelReplace® Straight' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-tc-wp-replica@replace-tapered-wp` | The IFU6002 p.20 quote 'NobelReplace® Tapered' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-elos-nobel-tc-wp-analog@speedy-replace-wp` | The IFU6002 p.20 quote 'NobelSpeedy® Replace' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-elos-nobel-tc-wp-analog@replace-straight-wp` | The IFU6002 p.20 quote 'NobelReplace® Straight' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-elos-nobel-tc-wp-analog@replace-tapered-wp` | The IFU6002 p.20 quote 'NobelReplace® Tapered' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-elos-nobel-tc-wp-io-scanbody@replace-select-straight-wp` | Elos overview p.1 has no IO scan body ('-', shaded) for Replace/tri-channel, and its footnote says these were phased out. Nobel catalog p.116 still lists IO 2A-*. |
| `fit:inst-elos-nobel-tc-wp-io-scanbody@speedy-replace-wp` | Elos overview p.1 has no IO scan body ('-', shaded) for Replace/tri-channel, and its footnote says these were phased out. Nobel catalog p.116 still lists IO 2A-*; The IFU6002 p.20 quote 'NobelSpeedy® Replace' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-elos-nobel-tc-wp-io-scanbody@replace-straight-wp` | Elos overview p.1 has no IO scan body ('-', shaded) for Replace/tri-channel, and its footnote says these were phased out. Nobel catalog p.116 still lists IO 2A-*; The IFU6002 p.20 quote 'NobelReplace® Straight' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-elos-nobel-tc-wp-io-scanbody@replace-tapered-wp` | Elos overview p.1 has no IO scan body ('-', shaded) for Replace/tri-channel, and its footnote says these were phased out. Nobel catalog p.116 still lists IO 2A-*; The IFU6002 p.20 quote 'NobelReplace® Tapered' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-elos-nobel-tc-wp-scanbody22@speedy-replace-wp` | The IFU6002 p.20 quote 'NobelSpeedy® Replace' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-elos-nobel-tc-wp-scanbody22@replace-straight-wp` | The IFU6002 p.20 quote 'NobelReplace® Straight' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-elos-nobel-tc-wp-scanbody22@replace-tapered-wp` | The IFU6002 p.20 quote 'NobelReplace® Tapered' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-tc-wp-desktop-locator@speedy-replace-wp` | The IFU6002 p.20 quote 'NobelSpeedy® Replace' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-tc-wp-desktop-locator@replace-straight-wp` | The IFU6002 p.20 quote 'NobelReplace® Straight' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-tc-wp-desktop-locator@replace-tapered-wp` | The IFU6002 p.20 quote 'NobelReplace® Tapered' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-tc-rp-ub-eng@replace-tapered-rp` | The IFU6002 p.20 quote straddles the NP row's Tapered Groovy/PS and the start of the RP row. The RP row does list Tapered Groovy/PS, so the fact holds. |
| `fit:inst-nobel-tc-rp-ub-noneng@replace-tapered-rp` | The IFU6002 p.20 quote straddles the NP row's Tapered Groovy/PS and the start of the RP row. The RP row does list Tapered Groovy/PS, so the fact holds. |
| `fit:inst-nobel-tc-wp-ub-eng@speedy-replace-wp` | The IFU6002 p.20 quote 'NobelSpeedy® Replace' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-tc-wp-ub-eng@replace-straight-wp` | The IFU6002 p.20 quote 'NobelReplace® Straight' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-tc-wp-ub-eng@replace-tapered-wp` | The IFU6002 p.20 quote 'NobelReplace® Tapered' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-tc-wp-ub-noneng@speedy-replace-wp` | The IFU6002 p.20 quote 'NobelSpeedy® Replace' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-tc-wp-ub-noneng@replace-straight-wp` | The IFU6002 p.20 quote 'NobelReplace® Straight' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-tc-wp-ub-noneng@replace-tapered-wp` | The IFU6002 p.20 quote 'NobelReplace® Tapered' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-unigrip-tc@replace-tapered-rp` | The IFU6002 p.20 quote straddles the NP row's Tapered Groovy/PS and the start of the RP row. The RP row does list Tapered Groovy/PS, so the fact holds. |
| `fit:inst-nobel-unigrip-tc@speedy-replace-wp` | The IFU6002 p.20 quote 'NobelSpeedy® Replace' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-unigrip-tc@replace-straight-wp` | The IFU6002 p.20 quote 'NobelReplace® Straight' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-unigrip-tc@replace-tapered-wp` | The IFU6002 p.20 quote 'NobelReplace® Tapered' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-nobel-cc-wp-scanbody@active-wp` | The asserted article is 301934, but the primary quote's WP row on 2-pager p.1 prints 301933 (the RP number, a source typo). 301934 for WP is supported only by UB overview p.3, which puts 301934 under WP. 302256 comes from the 2-pager alone. |
| `fit:inst-nobel-cc-wp-scanbody@parallel-cc-wp` | The asserted article is 301934, but the primary quote's WP row on 2-pager p.1 prints 301933 (the RP number, a source typo). 301934 for WP is supported only by UB overview p.3, which puts 301934 under WP. 302256 comes from the 2-pager alone. |
| `fit:inst-elos-io-driver@replace-select-straight-np` | The catalog additional evidence cites p.82 (Conical connection section), not tri-channel p.116, which lists the same IOS drivers. The driver serves the IO 2A scan bodies, which Elos shows as phased out. |
| `fit:inst-elos-io-driver@speedy-replace-np` | The catalog additional evidence cites p.82 (Conical connection section), not tri-channel p.116, which lists the same IOS drivers. The driver serves the IO 2A scan bodies, which Elos shows as phased out. |
| `fit:inst-elos-io-driver@replace-straight-np` | The catalog additional evidence cites p.82 (Conical connection section), not tri-channel p.116, which lists the same IOS drivers. The driver serves the IO 2A scan bodies, which Elos shows as phased out. |
| `fit:inst-elos-io-driver@replace-tapered-np` | The catalog additional evidence cites p.82 (Conical connection section), not tri-channel p.116, which lists the same IOS drivers. The driver serves the IO 2A scan bodies, which Elos shows as phased out. |
| `fit:inst-elos-io-driver@replace-select-straight-rp` | The catalog additional evidence cites p.82 (Conical connection section), not tri-channel p.116, which lists the same IOS drivers. The driver serves the IO 2A scan bodies, which Elos shows as phased out. |
| `fit:inst-elos-io-driver@speedy-replace-rp` | The catalog additional evidence cites p.82 (Conical connection section), not tri-channel p.116, which lists the same IOS drivers. The driver serves the IO 2A scan bodies, which Elos shows as phased out. |
| `fit:inst-elos-io-driver@replace-straight-rp` | The catalog additional evidence cites p.82 (Conical connection section), not tri-channel p.116, which lists the same IOS drivers. The driver serves the IO 2A scan bodies, which Elos shows as phased out. |
| `fit:inst-elos-io-driver@replace-tapered-rp` | The catalog additional evidence cites p.82 (Conical connection section), not tri-channel p.116, which lists the same IOS drivers. The driver serves the IO 2A scan bodies, which Elos shows as phased out; The IFU6002 p.20 quote straddles the NP row's Tapered Groovy/PS and the start of the RP row. The RP row does list Tapered Groovy/PS, so the fact holds. |
| `fit:inst-elos-io-driver@replace-select-straight-wp` | The catalog additional evidence cites p.82 (Conical connection section), not tri-channel p.116, which lists the same IOS drivers. The driver serves the IO 2A scan bodies, which Elos shows as phased out. |
| `fit:inst-elos-io-driver@speedy-replace-wp` | The catalog additional evidence cites p.82 (Conical connection section), not tri-channel p.116, which lists the same IOS drivers. The driver serves the IO 2A scan bodies, which Elos shows as phased out; The IFU6002 p.20 quote 'NobelSpeedy® Replace' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-elos-io-driver@replace-straight-wp` | The catalog additional evidence cites p.82 (Conical connection section), not tri-channel p.116, which lists the same IOS drivers. The driver serves the IO 2A scan bodies, which Elos shows as phased out; The IFU6002 p.20 quote 'NobelReplace® Straight' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |
| `fit:inst-elos-io-driver@replace-tapered-wp` | The catalog additional evidence cites p.82 (Conical connection section), not tri-channel p.116, which lists the same IOS drivers. The driver serves the IO 2A scan bodies, which Elos shows as phased out; The IFU6002 p.20 quote 'NobelReplace® Tapered' is generic (it appears in all platform rows), though the WP tri-channel row does list the line. |

## Re-audit 3, 2026-11-28

**Scope.** The 93 claim keys in `data/audit/recheck-keys.json` (new, changed, or previously failed). The auditor worked only from `data/audit/claims.json` and the source files it references. Entries, generators, the build script, conflict/TODO notes, earlier sections of this report and git history were not read.

**Method.**
- A script checked every evidence quote (primary, `additionalEvidence`, `implantDiameterEvidence`) against the cited page of the extracted text (`textFile`/`rawTextFile`, whitespace-normalized). All quotes were found on the cited page.
- Pages where meaning depends on layout were rendered with `pdftoppm` and read in place:
  - Elos overview p.1 (also at 300 dpi for merged cells, the phased-out legend and the IO footnote)
  - ZimVie Certain catalog p.4, 30 and 33
  - ZimVie tooling chart p.1
  - GenTek catalog p.7
  - Nobel IFU6002 p.20
- Other pages were checked from the layout-preserving text: GenTek p.4/12/18, digital analogs p.2, External Hex ordering p.2–4, restorative manual p.8, Nobel catalog p.5–7, iEXCEL p.6/11, BLX brochure, K181703 p.5 and the Variobase IFU §9.
- Platform-switched Certain implants were judged from the p.4 drawings and colour codes. 4/3 mmP has a 3.4 seat (purple), 5/4 mmP a 4.1 seat (blue) and 6/5 mmP a 5.0 seat (yellow).
- Elos merged cells were confirmed on the page:
  - SB-SBX45-1 and HBE-SBX45-1 span BLX RB and WB.
  - SB-STX35-1 spans TLX NT, RT and WT.
  - SB-BCE41-1 spans Certain 4.1, 5.0 and 6.0.
  - IO 7A-B spans External Hex 4.1, 5.0 and 6.0.
  - None of the claimed cells uses the yellow "phased out" fill. The IO footnote names ZimVie External Hex as a current IO system.
- All 23 Elos claims are labelled `third-party`. The connection types (conical-torx, trioval-conical, conical, external-hex, tri-channel, internal-hex) match their quotes.

**Totals.** 93 audited: **0 FAIL**, **10 CONCERN**, 83 PASS. All 8 earlier failures were among the recheck keys. Each was re-entered with `meetsVerifiedBar=false` and a revised assertion, and none fails now. `data/audit/failures.json` therefore has no entries.

| Key | Verdict | Finding |
|---|---|---|
| sys:sys-nobel-replace-select-straight:0 | CONCERN | The tri-channel connection is supported by IFU6002 p.20 ("Internal Tri-Channel NP Replace Select™ TC Replace Select™ Straight…"). The status "discontinued-still-restored" is not stated anywhere. The line is missing from the catalog 2024/25 implant index (p.5–7), which is indirect evidence of discontinuation, and an implant-retrieval table does not show that restorative parts are still supplied. Not a FAIL because meetsVerifiedBar is false. |
| sys:sys-nobel-speedy-replace:0 | CONCERN | Same as above. |
| sys:sys-nobel-replace-straight:0 | CONCERN | Same as above. |
| sys:sys-nobel-replace-tapered:0 | CONCERN | Same as above. The quote is the end of the NP row ("NobelReplace® Tapered Groovy NobelReplace® Tapered PS"), which supports tri-channel only. |
| plat:sys-nobel-speedy-replace/speedy-replace-wp | CONCERN | The quote "NobelSpeedy® Replace" appears in the NP, RP and WP rows. The WP row (Implant Retrieval Instrument CC RP & Tri-Channel WP 22 mm) does list it, so the claim is correct. Re-quote from the WP row. meetsVerifiedBar is false. |
| plat:sys-nobel-replace-straight/replace-straight-wp | CONCERN | The quote "NobelReplace® Straight" is generic in the same way. The WP row lists it. meetsVerifiedBar is false. |
| plat:sys-nobel-replace-tapered/replace-tapered-wp | CONCERN | The quote "NobelReplace® Tapered" is generic in the same way. The WP row lists it. meetsVerifiedBar is false. |
| plat:sys-nobel-replace-tapered/replace-tapered-rp | CONCERN | The quote runs across the NP row's last entries and the start of the RP row. The RP row itself ends "NobelReplace® Tapered Groovy / NobelReplace® Tapered PS", so the claim is correct. Re-quote from the RP row. meetsVerifiedBar is false. |
| fit:inst-zv-certain-41-asc-tibase-ne@certain-41 | CONCERN | GenTek p.4 supports the claim ("0.3 ZFX11ZB-CE41ASZ03N", 4.1 row). The Certain catalog p.33 non-engaging table misprints the 4.1/1.3 row as "ZFX11ZB-CE41AS13E", which is the engaging part number. The sources conflict; the claim follows the GenTek source, which is internally consistent. |
| fit:inst-zv-certain-50-asc-tibase-ne@certain-50 | CONCERN | GenTek p.4 supports the claim ("0.3 ZFX11ZB-CE50ASZ03N", 5.0 row). The Certain catalog p.33 non-engaging table misprints the 5 mm/0.3 row as "ZFX11ZB-CE41AS13N". The sources conflict. |
