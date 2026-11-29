# Audit report, Stage 2 group 2, set A

Scope: 102 keys (Hiossen EK/ET, Neodent GM / GM Narrow / Zi, Implant Direct Legacy / InterActive / Simply Iconic, plus `sys:sys-stmn-blx:1` and `sys:sys-stmn-tlx:1` from K230108).

## Totals
| Result | Count |
|---|---|
| PASS | 97 |
| CONCERN | 5 |
| FAIL | 0 |

Method: a script checked every primary and additional quote against its cited page in the text and raw text files. All 102 primary quotes and every additional quote are verbatim on the cited page. Every article number is on the cited page, except on the two third-party SMARTbase-to-NobelActive fits, where the IFU has no part numbers and `checkArticles` is false with that reason. Table rows were then read on the rendered pages: Hiossen pp. 14, 48, 118, 119, 121, 122, 192; Neodent pp. 23-26, 46, 104, 121, 157; ID Legacy pp. 13, 14, 18, 27; InterActive pp. 6, 14, 17; Simply Iconic pp. 5, 12, 14. Images are in /tmp/claude-0/stage2/audit-img/g2A-*.

## CONCERN
- `sys:sys-stmn-blx:1`: the quote is correct (BLC uses TorcFit with RB/WB). However, K230108 Table 1 (p. 6) maps BLC Ø3.3/3.75 to RB and **Ø4.5/5.5/6.5 to WB**. The BLX platform list in the entry has Ø4.5 under RB, and the system note says "the BLX parts apply". A BLC Ø4.5 looked up by diameter would therefore land on RB, which is wrong. Ø3.3 (BLC) is not in the diameter list at all. This affects the `plat:sys-stmn-blx/*` keys (not in set A). Either keep BLC diameters separate or mark them.
- `sys:sys-stmn-tlx:1`: the same problem. K230108 Table 2 gives TLC Ø3.3 = NT/RT, Ø4.5 = RT/WT and Ø5.5/6.5 = WT. TLX in the entry has no WT at Ø4.5 and no Ø3.3. The "TLX parts apply" note hides this.
- `plat:sys-hi-et/hi-et-r`: on the rendered p. 48 the "Ultra-Wide" Ø6.0/7.0 implants are Hex 2.5. The entry treats them as part of the Regular platform, which is an inference: the catalog gives Ultra-Wide its own platform column. The note says so ("Max may want to confirm"), but the claim is still meetsVerifiedBar true.
- `fit:inst-id-ia-30-smartbase@active-np`: the claim is correctly ready:false and attributed to Implant Direct (2016 IFU). Its note, though, says the 3.0 abutments fit "NobelActive NP implants (Ø3.5-5.0)". In the IFU that Ø3.5-5.0 range covers NP and RP together; NobelActive NP alone is Ø3.5. The note also extends the IFU's "abutments" to the SMARTbase. It says it does this, but not that the SMARTbase may not have existed when the IFU was written.
- `fit:inst-id-ia-34-smartbase@active-rp`: has the same note problem (the "RP implants (Ø3.5-5.0)" range is misattributed), and the same extension from abutments to the SMARTbase.

## Observations (PASS, no action required)
- The 1.25 hex tool (ID, 8 keys) and the Hiossen 1.2 hex driver (3 keys) are supported by "Requires 1.25mmD Hex" / "Tighten with a 1.2 hex hand driver". The ID instrument note says honestly that the catalog does not say which driver the Tri-Grip SMARTbase / scan adapter screw takes.
- `sys:sys-id-legacy:1`, `:2` and `sys:sys-id-interactive:1` have generated "asserts" text that says status and connection, while their quotes are 2016 cross-brand compatibility statements. All three are ready:false, the notes are honest, and no part-level fits are built on them.
- The Hiossen CEREC scan post and Link Abutment fits (4 keys) are ready:false. The note honestly says the page does not name the system; ET is inferred from the M/R marks and the ETABSML/ETABSSL screws (read on rendered p. 122).

## Spot-verified PASS points
- Hiossen p. 118, read on the rendered page: the EK row is EKNSBSTH/EKNSBLTH; ET Mini (yellow) is ETNSBMSTH/ETNSBMLTH; ET Regular (green) is ETNSBRSTH/ETNSBRLTH.
- Hiossen p. 121, rendered: EK has EKDLA350 for Ø3.3/3.5 and EKDLA400 for Ø4.0 and up; ET has TSDLA300 for Ø3.2, TSDLA350 for Ø3.5 (both Mini) and TSDLA400 for Regular.
- Hiossen p. 119, rendered: the EK block is EKSHA*TH Ø4.0-6.0; the Mini block is TSSHA*MTH Ø4.0; the Regular block is TSSHA*RTH Ø4.5-6.0.
- Neodent p. 23, rendered: the GM Exact Ti-base codes (4 mm: 135.355-359/367-371/379-383/391-394; 6 mm: 135.361-365/373-377/385-389/395-398) all match the entry.
- Neodent p. 25: the AS base 135.327-344 is driven with the Angled Solution screwdriver, not the Neo screwdriver, and the entry note records this.
- ID Legacy p. 18 (catalog p. 33), rendered: the SMARTbase rows by platform (8730-81/82; 8735-80N/81/82; 8745-80N/82/82W; 8757-80N/82) and the scan adapters 87xx-09PT match.
- ID Legacy p. 13: analogs 8530-06D, 8035-06D, 8045-06D and 8057-06D ("For printed & stone models"). The 3.0 code prefix 8530 differs from the others, and this is correct per the page.
- InterActive p. 17 (catalog p. 15): SMARTbase 6530-81N/82N/81/82 (3.0) and 6534-81XN/82XN/81N/82N/82/82W (3.4) match.
- Simply Iconic p. 12 (catalog p. 11): the interface table lists the 6530-06D / 6530-09PT and 6534-06D / 6534-09PT pairs. SMARTbase is correctly not entered for Simply Iconic.
