# Audit report, Stage 2 group 2, set B (MIS, Astra Tech EV lines, Ankylos)

Keys: 210 (/tmp/claude-0/stage2/audit-g2B-keys.json). Independent auditor; no repo data edited.

## Totals
- PASS: 205
- CONCERN: 5
- FAIL: 0

## Method
- Every quote checked verbatim against its source text (.txt and .raw.txt, whitespace/BOM normalised) on the cited page; every instrument article number checked on the cited page(s). All 210 pass except one page-text miss (ak-pma, below), which the rendered page clears. (Note: the MIS US catalogs' text layer has U+FEFF characters inside cells; naive matching reports false NOTFOUNDs.)
- Tables read on rendered pages (/tmp/claude-0/stage2/audit-img/g2B-*.png): MIS conical US catalog pp.85-88, MIS internal-hex US catalog p.88, EV Prosthetics catalog pp.4, 54, 74-76 (plus text of pp.23, 25, 31), Ankylos 2024 catalog pp.8, 11, 39, 58, 73.
- No third-party fits in this set. One ready:false key (fit:inst-mis-cn-tbf15@mis-v3-np) has an honest conflict note: PASS.

## CONCERNs
- fit:inst-ak-pma@ak-cx: the text layer does not have "6802 0098 Printed Model Analog - Ankylos C/X" on p.8 (it does on pp.12/38/74), so an automated quote check fails. Read on the rendered p.8: the row is there (transfer column). The claim is correct. A page-text tool will keep flagging it.
- fit:inst-ak-hex10@ak-cx and fit:inst-ak-hex10@ak-plus: the quote "Order no. 3103 3400 3103 3410 3103 3415" is mostly handle numbers (3103 3410/3415 are Handles for Screwdriver, not part of the instrument). Read on the rendered p.58: 3103 3400 = Hexagon Screwdriver 1 mm and 3103 3455/3456 = Screwdriver Insert 1.0 mm hexagon. The claim is fine, but the quote should name the instrument's own rows.
- fit:inst-ak-analog-c@ak-plus: the fit is inferred from the manual rule ("only ... components with the C/ marking"), which is about restorations. The part is a conventional stone-model analog ("Balance C/ Implant Analog A" on rendered p.8), not a printed-model analog. The note says both things honestly. A UI label should make clear this is not a printed-model analog.
- sys:sys-ak-plus:0: the status "discontinued-still-restored" is inferred from Ankylos plus being absent from the 2024 catalog. The quote only gives the C/-only restriction. The inference is stated in the entry note, but no source says "discontinued".

## Spot-verified PASS points
- MIS conical: read on rendered p.85/86. CN- parts are "MIS LYNX*/C1", CS- parts are "MIS LYNX*/C1/V3*", CW- parts are "MIS LYNX*/C1" and VN- parts are "V3*". The fits follow this exactly: there is no CN- part on V3 (except the ready:false CN-TBF15) and no CW- part on V3 (V3 Ø5 is SP, per p.44). CN-TBF30 ("Not available in the USA", C1 only) is correctly not entered.
- CN-TBF15: the US p.86 row says "C1/V3*" and the international p.95 says "MIS LYNX/C1". C1 is ready; V3 is held back with an honest note; MIS LYNX is not entered.
- MIS internal hex: read on rendered p.88. MN/MD/MW TB001, TB002, TBC15, FTB15, TBC30, FTB30 and IN060 platforms match. MN-IN060/MD-IN060 have no WP, and no WP incisor key exists. Platform diameters were checked against the implant pages (SEVEN/M4 WP Ø5/Ø6; SEVEN XD WP Ø5).
- MIS drivers: the "Prosthetic Screws and Drivers" pages (conical p.54, internal hex p.46) show MN-S0160/MD-S0220 with the 0.05" hex drivers MT-RDM30/RDS30/RDL30/RDE30/SM005/LM005. The ti-base tables mark the screws for NP/VN/SP/WP.
- EV: read on rendered p.4. PrimeTaper Ø5.4 = L (no XL); OmniTaper 3.0/3.4/3.8/4.5/5.5 = XS/S/M/L/XL. XL parts (35247, 34597, 68012092/93, 68020087) are marked "* Not applicable for PrimeTaper EV Implant" (pp.23, 25, 31), and no pt-xl key exists. All TitaniumBase, IO FLO, FLO and PMA article numbers match the index pp.74-76. The hex driver article numbers 25771, 25772, 68015207, 68015205 and 68015206 match rendered p.54.
- Ankylos: read on rendered p.11 (C/) and p.39 (/X). TitaniumBase C/ 3102 2642/2652 and ScanBase C/ 2644/2654 are on the C/ page. TitaniumBase /X 2646/2656 and ScanBase /X 2648/2658 are on the /X page. The /X and C/X parts are correctly not entered for Ankylos plus.

Minor observation (not scored): the EV fit quotes come from the catalog index (pp.74-76), which maps article to connection size but not to implant line. Line coverage rests on the p.4 compatibility chart and the PrimeTaper footnotes, which together support the fits.
