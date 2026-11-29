# Audit report: Stage 2, group 1

Scope: 234 keys from `/tmp/claude-0/stage2/audit-g1-keys.json` (Straumann BL/BLT and TL NNC/RN/WN, JD lines, MegaGen AnyRidge/BlueDiamond/AnyOne, BioHorizons Internal and Tapered Pro Conical, Elos parts for those systems, SCS driver fits). Audited 2026-11-29.

## Method

- Judged each claim only against the source documents. Did not open data/entries, generators, build script, TODO/CONFLICTS notes, compat notes or git history.
- Quote check: own script, whitespace- and Unicode-normalized, searched on the cited page in both `.txt` and `.raw.txt`. All 372 quotes (primary, additional, implant-diameter) were found; 366 on the cited page, 6 cite a section with no page (Variobase IFU §9) and were found in the file. No quote failed this check.
- Article check: every article number in each `fit` claim was searched in the claim's sources and read in its row.
- Rendered and read 23 pages (110 dpi, plus 250 dpi crops of the Elos sheet): Straumann 702087 pp.42-47 and 50; Elos overview p.1; MegaGen AnyRidge pp.68-69; BioHorizons L02008 pp.13, 14, 17, 18, 39; L02092 pp.3, 4, 7, 11, 12; JDIcon US p.6 and JDIcon Plus US pp.3, 6.
- Read text pages in context for the rest: Straumann 702084 pp.6-9, catalog 452.200 pp.2, 7, Variobase IFU US p.6; all JD catalogs (spec tables, driver lists, footnotes); AnyOne US pp.4, 7, 16; BD tabloid p.2; AnyRidge pp.9, 11, 55; L02008 pp.3, 38; L02092 p.23; K182070 p.7.

## Totals

| Verdict | Count |
|---|---|
| PASS | 176 |
| CONCERN | 45 |
| FAIL | 13 |
| Total | 234 |

## FAILs

- `plat:sys-mg-anyone-int/mg-anyone-int`: AnyOne US catalog has the 'single prosthetic connection for all fixture sizes' line (p.4), but its own fixture table (p.7) gives connection diameter Ø3.1 for the Ø3.5 fixture vs Ø3.3 for Ø4.0-Ø6.0, and the lab-analog section (p.16) has a separate Small (magenta) analog LA350H 'for Ø3.5 fixture' vs LA400H for Ø4.0-Ø8.0. A single platform for all diameters is contradicted by the document.
- `plat:sys-bh-internal/bh-35`: L02008 p.39 (printed 38): 3.5mm connection = Ø3.8 body only for Tapered Internal. For Tapered Pro and Tapered Internal Plus a Ø3.8 body has the 3.0mm connection. The system covers all three lines, so diameter 3.8 -> 3.5 platform is wrong for Pro/Plus. Tapered Pro 4.2/4.6 and Plus 4.6 (3.5 platform) are missing.
- `plat:sys-bh-internal/bh-45`: L02008 p.39: 4.5mm connection = Ø4.6 only for Tapered Internal. In Tapered Pro and Tapered Internal Plus a Ø4.6 body has the 3.5mm connection (4.5mm = Pro Ø5.2, Plus Ø5.8). Diameter 4.6 -> 4.5 platform is wrong for two of the three lines in this system.
- `plat:sys-bh-internal/bh-57`: L02008 p.39: 5.7mm connection = Ø5.8 only for Tapered Internal (and Tissue Level). In Tapered Internal Plus a Ø5.8 body has the 4.5mm connection. Diameter 5.8 -> 5.7 platform is wrong for Tapered Plus, which this system includes.
- `fit:inst-jd-evo-scanbody@jd-evoplus`: JDEvolution and JDEvolution Plus are separate lines in the JD catalogs. The JDEvolution Plus US catalog prints its own codes with a ':' suffix and the line name (e.g. 'EVSBCEC: ScanBody Engaging JDEvolution Plus'), and the lines use different prosthetic screws (EVS vs 'EVS:' Prosthetic Screw JDEvolution Plus) and different named screwdrivers (JDEvolution catalog p.6-7: EVCAPSN: needs the 'JDEvolution Plus prosthetic screwdriver'). No document says the JDEvolution part EVSBCEC fits JDEvolution Plus; the claim merges two catalog entries under the JDEvolution code.
- `fit:inst-jd-evo-scanpost@jd-evoplus`: JDEvolution and JDEvolution Plus are separate lines in the JD catalogs. The JDEvolution Plus US catalog prints its own codes with a ':' suffix and the line name (e.g. 'EVSBCEC: ScanBody Engaging JDEvolution Plus'), and the lines use different prosthetic screws (EVS vs 'EVS:' Prosthetic Screw JDEvolution Plus) and different named screwdrivers (JDEvolution catalog p.6-7: EVCAPSN: needs the 'JDEvolution Plus prosthetic screwdriver'). No document says the JDEvolution part EVSCPC fits JDEvolution Plus; the claim merges two catalog entries under the JDEvolution code.
- `fit:inst-jd-evo-replica-cadcam@jd-evoplus`: JDEvolution and JDEvolution Plus are separate lines in the JD catalogs. The JDEvolution Plus US catalog prints its own codes with a ':' suffix and the line name (e.g. 'EVSBCEC: ScanBody Engaging JDEvolution Plus'), and the lines use different prosthetic screws (EVS vs 'EVS:' Prosthetic Screw JDEvolution Plus) and different named screwdrivers (JDEvolution catalog p.6-7: EVCAPSN: needs the 'JDEvolution Plus prosthetic screwdriver'). No document says the JDEvolution part EVANCN fits JDEvolution Plus; the claim merges two catalog entries under the JDEvolution code.
- `fit:inst-jd-evo-replica@jd-evoplus`: JDEvolution and JDEvolution Plus are separate lines in the JD catalogs. The JDEvolution Plus US catalog prints its own codes with a ':' suffix and the line name (e.g. 'EVSBCEC: ScanBody Engaging JDEvolution Plus'), and the lines use different prosthetic screws (EVS vs 'EVS:' Prosthetic Screw JDEvolution Plus) and different named screwdrivers (JDEvolution catalog p.6-7: EVCAPSN: needs the 'JDEvolution Plus prosthetic screwdriver'). No document says the JDEvolution part EVAN fits JDEvolution Plus; the claim merges two catalog entries under the JDEvolution code.
- `fit:inst-jd-evsdpf@jd-evoplus`: JDEvolution Plus US p.9 lists 'EVSDPF20: Prosthetic Driver for JDTorque L 20 JDEvolution Plus' (colon code). JD catalogs name two different drivers: the 'JDEvolution prosthetic screwdriver' and the 'JDEvolution Plus prosthetic screwdriver' (JDNeX p.5-6 footnotes; JDEvolution catalog p.6-7 EVCAPSN: note). The claim gives the JDEvolution code EVSDPF and says it fits JDEvolution Plus; the text says the Plus line uses its own driver.
- `fit:inst-jd-icon-scanbody@jd-iconplus`: JDIcon and JDIcon Plus are different connections: JDIcon US p.3 abutment interface 3.4 (conical + hex), JDIcon Plus US p.3 interface 3.1 (frictional Morse taper). JDIcon Plus p.6 lists 'ICSBCEC.' (dot-suffixed Plus code, like all Plus-specific items); JDIcon p.6 lists ICSBCEC. No document says one scan body fits both; merging them under ICSBCEC is not supported.
- `fit:inst-jd-icon-tibase@jd-iconplus`: Same code root, different products: JDIcon US p.6 'ICTIBC TiBase Engaging Ø4.5 ... JDIcon' vs JDIcon Plus US p.6 'ICTIBC. TiBase Engaging Ø4.25 ... JDIcon Plus'. Different diameters and different implant interface (3.4 vs 3.1). The instrument record (JDIcon / JDIcon Plus, art. ICTIBC...) claims one part fits both; the documents describe two different parts.
- `fit:inst-jd-nex-evsdpf@jd-nex`: JDNeX p.7 has its own implant-level drivers NESDPF20/25/35 'JDNeX'. EVSDPF20/25/35 appear at the end of the driver list with no line name, and pp.5-6 footnotes tie the 'JDEvolution prosthetic screwdriver' to Conical Abutment and JDIcon Plus Octa Abutment screws (** items), not to JDNeX implant-level screws (NES/NESL). The text does not say EVSDPF fits the JDNeX platform.
- `fit:inst-mg-aoi-rpanalog@mg-anyone-int`: AnyRidge catalog p.68 RP Analog table: CAOIAS3509 is in the row marked 'Only Ø3.5' (AnyOne Internal Ø3.5 fixture only); CAOIAR4009 is the other row. The claim puts both on one 'all diameters' platform, so CAOIAS3509 would be shown as fitting Ø4.0+ fixtures. AnyOne catalog p.7 and p.16 confirm Ø3.5 has its own connection size and analog.

## CONCERNs

- `conn:conn-jd-evo`: JDEvolution p.2 says 'Dual system conical connection internal hexagonal'; recorded type 'internal-hex' drops the conical part (JDIcon, also 'dual system conical ... hexagonal', is recorded as conical-hex). Same connection id is also used for JDEvolution Plus, which uses different screws/drivers (see FAILs).
- `conn:conn-mg-anyone-int`: Quote is the marketing line 'single prosthetic connection for all fixture sizes'; the same catalog (p.7, p.16) shows the Ø3.5 fixture with a Ø3.1 connection and its own analog. Connection exists, but 'single' is overstated.
- `conn:conn-bh-internal`: Primary quote (K182070 p.7) is from the sentence about Zimmer Screw-Vent/Tapered Screw-Vent 'internal hex-connection mating platform diameters'; BioHorizons' own catalog (L02008 p.3) calls it a 'conical connection'. Type internal-hex is plausible but the evidence is indirect.
- `sys:sys-stmn-tl-nnc:0`: Quote says NNC implants use NNC prosthetic components; it does not say the connection is the BL CrossFit connection. 702084 p.9 says 'The CrossFit connection is available for Straumann Bone Level Implants only' and treats NNC as its own connection (§1.3.2). Mapping NNC to conn-stmn-crossfit could suggest NC/RC parts interchange with NNC.
- `sys:sys-jd-evoplus:0`: Quote only shows the line exists (diameter table); it says nothing about the connection. Also JDEvolution Plus shares conn-jd-evo with JDEvolution although it uses different screws/drivers.
- `sys:sys-jd-evo:0`: Quote only shows the line exists; connection not addressed in the quote (p.2 does say 'dual system conical connection internal hexagonal').
- `sys:sys-jd-evos:0`: Quote ('Single prosthetic connection ...') does not name the connection type; p.1 'hexagonal connection' would.
- `plat:sys-jd-evos/jd-evos`: Diameters list only 3.25 mm (US). Its own added evidence (src-jd-evos p.2) shows the Ø3.2 version with the same 3.0 interface; system name says Ø3.2/3.25 but Ø3.2 is not listed.
- `sys:sys-jd-icon:0`: Quote only shows the line exists; connection not addressed.
- `sys:sys-jd-iconplus:0`: Quote only shows the line exists; connection not addressed.
- `sys:sys-jd-iconultras:0`: Quote is truncated ('...are availa') and only shows the line exists; connection not addressed.
- `sys:sys-jd-nex:0`: Quote is a slogan ('eXtend your possibilities'); status/connection not supported by the quote (p.2 '16° Conical Connection' would be).
- `sys:sys-jd-octa:0`: Quote ('designed for the one-stage surgery') does not address the connection.
- `sys:sys-mg-anyridge:0`: Quote is a fragment '(Same in all fixtures)'; connection type not in the quote. Catalog is dated 2025-04 (oldest MegaGen source).
- `sys:sys-mg-bd:0`: Quote is the brochure title only; status/connection not supported by the quote.
- `sys:sys-mg-anyone-int:0`: Same issue as the AnyOne Internal platform FAIL: catalog shows Ø3.5 fixture with a different connection size.
- `sys:sys-mg-anyone-ext:0`: Status/connection evidence is an RP analog row from the AnyRidge catalog; it shows the platforms exist but says nothing about an external hex. (AnyOne External catalog p.3 'External Hex type implant' is the better quote.)
- `sys:sys-bh-internal:0`: Quote only names 'Tapered Internal Plus Implant System'. The system merges Tapered Internal, Tapered Internal Plus and Tapered Pro, which map body diameters to different platforms (see FAILs on bh-35/45/57).
- `plat:sys-bh-internal/bh-30`: Diameters 3.0/3.4 -> 3.0mm platform are right for Tapered Internal, but in Tapered Pro and Tapered Internal Plus the 3.0mm platform is the Ø3.8 body (L02008 p.39), which is not listed (and Ø3.8 is mapped to 3.5 elsewhere).
- `sys:sys-bh-proconical:0`: Quote ('uses only two prosthetic') is about platforms, not the connection; K240187 p.6 supports the connection in the conn claim.
- `fit:inst-stmn-scs-driver@sc`: IFU (US p.6) says Variobase for Crown and Bridge/Bar are inserted with 'a Straumann SCS screwdriver' - generic, not platform-specific. Handpiece articles 046.410/046.411/046.412 are not in any cited source (702087 p.50 lists only 046.400-046.402; they appear in catalog 452.200, not cited).
- `fit:inst-stmn-scs-driver@nc`: IFU (US p.6) says Variobase for Crown and Bridge/Bar are inserted with 'a Straumann SCS screwdriver' - generic, not platform-specific. Handpiece articles 046.410/046.411/046.412 are not in any cited source (702087 p.50 lists only 046.400-046.402; they appear in catalog 452.200, not cited).
- `fit:inst-stmn-scs-driver@rc`: IFU (US p.6) says Variobase for Crown and Bridge/Bar are inserted with 'a Straumann SCS screwdriver' - generic, not platform-specific. Handpiece articles 046.410/046.411/046.412 are not in any cited source (702087 p.50 lists only 046.400-046.402; they appear in catalog 452.200, not cited).
- `fit:inst-stmn-scs-driver@nnc`: IFU (US p.6) says Variobase for Crown and Bridge/Bar are inserted with 'a Straumann SCS screwdriver' - generic, not platform-specific. Handpiece articles 046.410/046.411/046.412 are not in any cited source (702087 p.50 lists only 046.400-046.402; they appear in catalog 452.200, not cited).
- `fit:inst-stmn-scs-driver@rn`: IFU (US p.6) says Variobase for Crown and Bridge/Bar are inserted with 'a Straumann SCS screwdriver' - generic, not platform-specific. Handpiece articles 046.410/046.411/046.412 are not in any cited source (702087 p.50 lists only 046.400-046.402; they appear in catalog 452.200, not cited).
- `fit:inst-stmn-scs-driver@wn`: IFU (US p.6) says Variobase for Crown and Bridge/Bar are inserted with 'a Straumann SCS screwdriver' - generic, not platform-specific. Handpiece articles 046.410/046.411/046.412 are not in any cited source (702087 p.50 lists only 046.400-046.402; they appear in catalog 452.200, not cited).
- `fit:inst-elos-mg-anyridge-scan-body@mg-anyridge`: Elos p.1 lists AnyRidge (MAR) with Platform '3.5' only. MegaGen says one internal hex for all AnyRidge fixtures, but Elos does not say SB-MAR35-1 covers all diameters. Mapping to 'all diameters' is an inference. Also note the IO column is shaded 'phased out' on this sheet (not this part).
- `fit:inst-elos-mg-anyridge-analog@mg-anyridge`: Same as scan body: Elos lists AnyRidge platform '3.5' only; fit to all AnyRidge diameters is inferred, not stated.
- `fit:inst-jd-evo-scanbody@jd-evo`: Supported by the JDEvolution catalog, but the instrument record is named and coded as one part for JDEvolution and JDEvolution Plus; the Plus catalog lists a separate colon-coded part (see FAIL on @jd-evoplus).
- `fit:inst-jd-evo-scanpost@jd-evo`: As above: supported for JDEvolution; shared JDEvolution/JDEvolution Plus record is not supported.
- `fit:inst-jd-evo-replica-cadcam@jd-evo`: As above: supported for JDEvolution; shared JDEvolution/JDEvolution Plus record is not supported.
- `fit:inst-jd-evo-replica@jd-evo`: As above: supported for JDEvolution; shared JDEvolution/JDEvolution Plus record is not supported.
- `fit:inst-jd-evoplus-interface@jd-evoplus`: Supported, but the catalog prints the codes as 'EVINTEC:' / 'EVINTNEC:'; in JD catalogs the suffix marks a distinct code (e.g. JDEvolution p.4 'EV37080' vs 'EV37080.' SLA). Article numbers should keep the suffix.
- `fit:inst-jd-evsdpf@jd-evo`: Supported for JDEvolution (p.8 driver list), but the record is shared with JDEvolution Plus, which uses its own 'JDEvolution Plus prosthetic screwdriver'. Catalog does not say which screws EVSDPF drives.
- `fit:inst-jd-evsdpf@jd-evos`: EVSDPF is listed in the JDEvolution S driver section without a line name and the catalog does not say which screws it drives (no ESS-specific driver note). Plausible but not stated.
- `fit:inst-jd-evsdpf@jd-icon`: EVSDPF is listed in the JDIcon driver section without a line name; the catalog does not tie it to the ICS prosthetic screw. Plausible but not stated.
- `fit:inst-jd-evsdpf@jd-iconplus`: EVSDPF is listed in the JDIcon Plus driver section without a line name; the catalog does not tie it to the ICS. screw. Plausible but not stated.
- `fit:inst-jd-evsdpf@jd-iconultras`: EVSDPF is listed in the JDIcon Ultra S driver section without a line name; the catalog does not tie it to the ISS screw. Plausible but not stated.
- `fit:inst-jd-icon-scanbody@jd-icon`: Supported for JDIcon (p.6), but the record claims one part for JDIcon and JDIcon Plus; the Plus catalog lists a dot-coded part for a different interface (see FAIL).
- `fit:inst-jd-icon-tibase@jd-icon`: Supported for JDIcon (Ø4.5), but the record claims one part for JDIcon and JDIcon Plus; the Plus 'ICTIBC.' is Ø4.25 for a 3.1 interface (see FAIL).
- `fit:inst-jd-iconplus-tibase-long@jd-iconplus`: Supported, but codes are printed with a trailing '.' ('ICTIBNC.') which marks JDIcon Plus codes; article numbers drop it.
- `fit:inst-jd-iconplus-tibase-extra@jd-iconplus`: Supported, but codes are printed with a trailing '.' ('ICEXTIBC.'); article numbers drop it.
- `fit:inst-jd-iconplus-replica-cadcam@jd-iconplus`: Supported, but code is printed 'ICANC.'; article number drops the trailing '.'.
- `fit:inst-bh-hexdriver@bh-pc-n`: Cited quote (p.4) is about hand-tightening SmartShape healers, not abutment screws, and has a typo (0.50"). Article numbers are only on p.23 of the same catalog ('For installation and removal of cover screws, healing caps and abutment screws'), which is not cited.
- `fit:inst-bh-hexdriver@bh-pc-r`: Same as narrow: cited quote is about healers; driver article numbers are on L02092 p.23, not cited.

## Patterns

1. **Merged lines that the documents keep apart.** The worst problems come from one instrument or one platform record covering lines that the catalogs treat as different.
   - JDIcon vs JDIcon Plus: different interface (3.4 vs 3.1) and connection (conical-hex vs Morse taper); same code root lists Ø4.5 vs Ø4.25 ti-bases.
   - JDEvolution vs JDEvolution Plus: Plus codes carry a ':' suffix, and the lines use different screws and different named screwdrivers.
   - BioHorizons Tapered Internal / Internal Plus / Pro: the same body diameter maps to different platforms per line (L02008 p.39), so one diameter list per platform is wrong for two of three lines.
   - AnyOne Internal: "single connection" marketing line, but Ø3.5 has a Ø3.1 connection and its own analog.
2. **JD code suffixes matter.** JD prints '.' or ':' after many codes. Inside one catalog 'EV37080' and 'EV37080.' are different products (SLA variant). Article numbers in the data drop these suffixes.
3. **Generic driver statements.** SCS (Straumann), EVSDPF (JD) and .050" hex (BioHorizons conical) fits rest on generic wording or driver lists with no screw named. JDNeX shows such lists can carry drivers meant for abutment-level screws.
4. **Weak quotes on `sys:` claims.** Many system claims quote a line that only shows the product exists (title, slogan, diameter table) and say nothing about the connection they assert.
5. **Layout reads were right.** Every Straumann 702087 table cell (SC/NC/RC/NNC/RN/WN), every Elos row/column and every BioHorizons and MegaGen table row checked against the rendered page matched the claim. No wrong-column or wrong-row errors were found.
6. **Third-party scope.** Elos labels Straumann rows "Bone Level" (not BLT) and AnyRidge as platform "3.5". Fits to BLT and to all AnyRidge diameters are inferences from the OEM naming. The Elos sheet is the RoW edition.

## Note on a key outside group 1

The coordinator asked for a re-read of `fit:inst-zv-exhex-34-gentek-scanbody@exhex-34`. It is not in the group 1 key list, so it is not in the totals or the JSON. Findings: the new AccessGUDID quote is present in the record (DI 04251881769081, brand "GenTek Scanbody, External Hex, 3.4mmD", model ZFX05Z-ZB-EX-34, company Zfx GmbH, in commercial distribution). The record names no implant system. The additional evidence (ZimVie external hex ordering brochure p.6) lists the 3.4 mm IOS Scan Body as ZFX-05Z-ZB-EX-**31**, not -34. The article number in the claim and the brochure disagree. Verdict if it were in scope: CONCERN (part exists, but the OEM brochure gives a different code for the 3.4 mm scan body, and GUDID does not link it to the ZimVie External Hex platform).
