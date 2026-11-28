# SOURCE-CHECKLIST — Stage 1

Status as of 2026-11-28 (Phase 0). Every "Found" row was retrieved with `npm run fetch` and is logged with its SHA-256 in `data/fetch-log.json` (hash prefix shown). "Date" is the document's own edition/creation date where it states one, else the PDF creation date.

**Gate:** data entry is blocked until every Not found / Blocked row below is marked `RESOLVED` (file dropped in `/sources/`) or `SKIPPED` by Max, and the line `SOURCE SET CONFIRMED BY MAX` is added at the bottom. `npm run validate` enforces this.

## Stage 1 scope (as read from the retrieved documents)

| System | Lines in Stage 1 | Notes |
|---|---|---|
| Straumann (Institut Straumann AG) | BLX, TLX (BLT removed from scope by Max, 2026-11-28) | The 2026 iEXCEL catalog also lists BLC and TLC. Not added unless Max asks. **Neodent is deferred to a later stage**: it has its own catalogs and connection (GM), so it separates cleanly. |
| Nobel Biocare | Conical connection (NobelActive, NobelParallel CC, NobelReplace CC), N1 (trioval conical), External hex (Brånemark System, NobelSpeedy Groovy), Tri-channel (Replace Select TC / Tapered) | Platform names taken from the 2024/2025 catalog (digital update). |
| ZimVie, Biomet 3i heritage lines | Certain internal connection (T3 PRO / T3 / OSSEOTITE Certain), External Hex (T3 / OSSEOTITE External Hex) | ZimVie is separate from Zimmer Biomet. ZimVie's own release says it was acquired by ARCHIMED (Z-10). TSV/TSX/Eztetic are Zimmer Dental heritage lines also sold by ZimVie, so they stay out of Stage 1. |

## Straumann

| ID | Document | Covers | Date / version | Status | Source / hash | Notes |
|---|---|---|---|---|---|---|
| S-01 | Straumann iEXCEL Product Catalog 2026, International edition (450.036) | BLX/TLX (+BLC/TLC) implants, Variobase, Scanbody, analogs, repositionable analogs, SCS screwdrivers | 2026 (file dated 03/06/2026) | Found | straumann.com …/450.036-en_low.pdf · `31af1d0b08b2` | Current. Primary source for BLX and TLX. |
| S-02 | Straumann Product Catalog 2022/2023, International edition (452.200) | Bone Level (BLT, NC/RC) and Tissue Level prosthetics, scanbodies, Variobase, analogs, SCS drivers | 2022/2023 | Found, not used (BLT out of scope) | straumann.com …/452.200-en_interactive.pdf · `012adb63911f` | Newest international catalog covering BLT on Straumann's official catalogs page (checked 2026-11-28). It is still a 2022/2023 edition, so all BLT data will carry a stale flag unless S-09 arrives. |
| S-03 | BLX catalog 2022/2023 (450.012) and TLX catalog 2022/2023 (450.020) | BLX, TLX | 2022/2023 | Found, superseded | `756f3c49bb13`, `f162a11a950f` | Superseded by S-01. Kept only to flag conflicts. |
| S-04 | Straumann Scanbody, Basic Information (450.037) | Scanbody use and compatibility | Jan 2024 | Found | `8ddf42a99ed5` | |
| S-05 | Step-by-step instructions on the intraoral scanbodies (702063) | Intraoral scanbodies | Oct 2023 | Found | `61aec0807898` | |
| S-06 | Straumann Scanbody, Basic Information, US (NAMLIT.1658) | Metal scanbody | Feb 2024 | Found | `b55e7ccbab5a` | |
| S-07 | Straumann Screw-retained Abutments, Basic Information (702880) | Abutment-level scanbodies/Variobase | Jul 2026 | Found | `a9f739f64ff2` | |
| S-08 | Straumann Dental Implant System, Basic information on surgical procedures (702084) | Platform/connection dimensions (BL/TL) | Jun 2026 | Found | `8233bb74534a` | Used only for platform numbers. |
| S-09 | A current (2025/2026) Straumann catalog that covers **BLT** (US or international) | BLT article numbers, Variobase/scanbody/analog/driver for NC/RC | — | Not found — SKIPPED (BLT removed from scope by Max 2026-11-28) | Routes tried: (1) Straumann international catalogs page via browser: only the 2022/2023 edition (S-02) is listed; (2) US catalog URL (USLIT-007 2021) returns 404; (3) web search: only third-party/scribd copies, which are invalid. | Needed so BLT data isn't built only on a 2022/2023 catalog. Most likely source: Straumann US eShop/rep, or a US price list/catalog PDF. |
| S-10 | Straumann Variobase Abutments IFU, doc 701593 (M12, 2026-04-29) and US version 707547 | Variobase indications/compatibility | 2026 | Blocked — RESOLVED (provided by Max 2026-11-28: sources/Straumann_Variobase_IFU_707547_E04_US.pdf [707547/E/04, 06/26] and sources/Straumann_Variobase_IFU_701593_M12_text-export.txt [701593/M/12, 04/26, text export of the PDF]) | Routes: (1) ifu.straumann.com eIFU portal: document visible in browser, but it's a JavaScript app that serves expiring signed links, so the fetch wrapper can't retrieve it; (2) Straumann download center: Cloudflare 403; (3) straumann.com literature search: only "Basic Information" brochures, no IFU PDFs. | Publicly viewable at ifu.straumann.com (search "Variobase", open REF 010.6097). |
| S-11 | Straumann Scanbody / CARES digital IFU (scanbody 065.0103, 036.3230 etc.) | Scanbody | — | Blocked — SKIPPED (Max could not find it on the eIFU portal, 2026-11-28) | Routes: (1) eIFU portal: "No documents found" for REF 065.0103, refers to CARES IFU; (2) Straumann Digital Solutions IFU page (straumann.com/en/landing/straumann-cares-ifu.html): paginated listing, only resin IFUs reachable; (3) straumann-group.com/cares-ifu: redirects to (2), 403 to the wrapper. | |
| S-12 | Straumann Repositionable Implant Analog IFU (065.0023/065.0024 etc.) | Analogs for printed models | — | Blocked — SKIPPED (Max could not find it on the eIFU portal, 2026-11-28) | Same three routes as S-10. | |
| S-13 | Straumann SCS screwdriver / prosthetic instruments IFU | Drivers | — | Blocked — SKIPPED (Max could not find it on the eIFU portal, 2026-11-28) | Same three routes as S-10. | |

## Nobel Biocare

| ID | Document | Covers | Date / version | Status | Source / hash | Notes |
|---|---|---|---|---|---|---|
| N-01 | Nobel Biocare Product Catalog 2024/2025, digital update (GMT 102417) | All connections: N1, CC, external hex, tri-channel; replicas, screwdrivers, position locators, Elos items | May 2026 | Found | nobelbiocare.com …/Product Catalog 2024_2025 digital update_GMT 102417.pdf · `1f511a5e37d2` | Found via the /productcatalog2024 redirect (the page itself is bot-challenged for the wrapper). Primary Nobel source. |
| N-02 | Conical connection implants & prosthetics, Product overview 25.1 GB (95092) | CC platforms and prosthetics | 2025 | Found | `153f2f7a554a` | |
| N-03 | Conical connection Product overview, US (88270.C r02) | CC, US | Apr 2024 | Found | `76c111774c85` | Older than N-02. Used to cross-check only. |
| N-04 | Universal Base Product overview 2025 (GMT 98798, 25.1) | Ti-bases (Universal Base) per platform | Dec 2025 | Found | `0cb9d94c4233` | |
| N-05 | N1 system Product summary, NA (88925 C r05) | N1 TCC | Nov 2023 | Found | `dcb91b4e2f99` | May be older than N-01. Flagged. |
| N-06 | Nobel Biocare / Elos Accurate scan body chart (Procera Scanbody 2-pager, GMT103986) | Scan bodies, analogs, Unigrip Plus driver | Jul 2026 | Found | `cd2d6e4f8d2e` | Newer than N-01. Lists Nobel scan body numbers (e.g. 301931) that aren't in N-01. Will be logged in CONFLICTS.md if they differ. |
| N-07 | Nobel IO Model Analog Guide (GMT 81801) | Analogs for printed models | Oct 2022 | Found, stale flag | `b62e6822fc75` | Older. Cross-check only. |
| N-08 | IFU6002 Compatibility Information (US, rev 05) | Which components fit which platforms | Aug 2026 | Found | `f550e23224fc` | Revs 02–04 also logged. Rev 05 is the latest found. |
| N-09 | IFU1091 Scan Body / Position Locator (US, rev 03) | Scan bodies | Mar 2026 | Found | `973ca5f891cb` | |
| N-10 | IFU1085 Screwdrivers: Omnigrip Mini, Omnigrip, Unigrip Plus (US, rev 02) | Drivers | Jan 2026 | Found | `4148093050ba` | |
| N-11 | IFU1023 Universal Bases and Universal Abutments (US, rev 09) | Ti-bases | Sep 2026 | Found | `6862894a925e` | Revs 00–08 also logged (superseded). |
| N-12 | Implant replica IFU | Analogs | — | Not needed (covered) | — | IFU6002's index lists no separate replica IFU. Replicas come from N-01/N-06. |

## ZimVie (Biomet 3i heritage lines)

| ID | Document | Covers | Date / version | Status | Source / hash | Notes |
|---|---|---|---|---|---|---|
| Z-01 | Certain Implant System Product Catalog, US (ZVINST0020) | Certain platforms, analogs, drivers, prosthetics | Oct 2026 | Found | `ce5be8f08e45` | |
| Z-02 | External Hex Implant System Product Catalog (ZVINST0110) | External hex platforms, prosthetics | Jan 2026 | Found | `fbecea1273b6` | |
| Z-03 | External Hex Ordering Information (ZVINST0123) | External hex | May 2026 | Found | `2b7a37546120` | |
| Z-04 | Restorative Tooling Chart, Certain and External Hex (ZV3222) | Drivers per connection | Mar 2026 | Found | `dafc09366338` | |
| Z-05 | Digital analogs for Certain & External Hex: data sheet (ZV1903) + lab manual (ZVINST0208) | Analogs for printed models | Feb 2024 / Nov 2025 | Found | `786a76a185ee`, `223fd06dc4ca` | |
| Z-06 | GenTek Genuine Restorative Components Catalog 2025 (ZVINST0191) | Scan bodies, ti-bases for Certain (and TSV/TSX/Eztetic) | Dec 2025 | Found | `ffe3015e6445` | Certain scan bodies and ti-bases are in GenTek, not in Z-01. |
| Z-07 | T3/OSSEOTITE Restorative Manual (ZVINST0102) | Restorative procedures | Dec 2025 | Found | `d1c7797af549` | |
| Z-08 | Certain Restorative brochure (ZV3244) | Certain prosthetics | Jun 2026 | Found | `73549357f0de` | |
| Z-09 | ZimVie Restorative Products IFU (P-IIS086GR), which Z-01 cites as the IFU for restorative products | Restorative indications/compatibility | — | Blocked — RESOLVED (provided by Max 2026-11-28: sources/ZimVie_Restorative_IFU_P-IIS086GR_RevJ_EN-GB.pdf, Rev J, PDF dated Aug 2025; EN-GB edition, US edition may differ) | Routes: (1) labeling.zimvie.com eIFU portal: JavaScript app with expiring signed links, as with Straumann; (2) ifu.biomet3i.com: redirects to (1); (3) zimvie.com Instructions for Use page: links only to (1). | Publicly viewable at labeling.zimvie.com (North America › search P-IIS086GR). |
| Z-10 | ZimVie media release: completion of acquisition by ARCHIMED | Brand ownership | 2025 release (page fetched 2026-11-28) | Found | `c6748db9f9c4` | Used only for the ownership/naming note. |

## Third-party (aftermarket) and independent corroboration

| ID | Document | Covers | Date / version | Status | Source / hash | Notes |
|---|---|---|---|---|---|---|
| T-01 | Elos Accurate Product Overview (021.103 ver 29) | Elos scan bodies/analogs for Nobel, Straumann, ZimVie (Certain, Ex Hex) | May 2026 | Found | elosmedtech.com …/ProductOverview_row_021.103_ver-29_-1.pdf · `9cd17c5d8848` | Aftermarket vendor document. Elos items are also listed inside Nobel's own catalog (N-01, N-06). |
| T-02 | Independent corroboration for each cross-manufacturer claim (e.g. FDA 510(k) summaries on accessdata.fda.gov) | Second source for "verified" | per claim | Searched per claim during data entry | — | Not a gate item. Without a second source, a cross-manufacturer claim stays `single-source-needs-review`. |

## Unresolved items (need Max: drop file in /sources/ or reply "skip")

- ~~S-09~~ skipped: BLT out of scope (Max, 2026-11-28)
- ~~S-10~~ resolved: Variobase IFUs provided by Max
- ~~S-11, S-12, S-13~~ skipped (not findable on the portal, Max 2026-11-28)
- ~~Z-09~~ resolved: provided by Max (Rev J, EN-GB)

<!-- When resolved, append: SOURCE SET CONFIRMED BY MAX (date) -->

SOURCE SET CONFIRMED BY MAX (2026-11-28, "go" in thread)
