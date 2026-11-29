# Audit Stage 2 group 2, set C (Glidewell, Southern Implants, Blue Sky Bio, ACE)

Keys: 194 (audit-g2C-keys.json). **PASS 182 / CONCERN 11 / FAIL 1**

Method: a script checked every main and additional quote against the cited source text (.txt and .raw.txt, page-split; section headings checked for HTML). Every article number was checked against its cited page unless checkArticles=false. Result: all main quotes are verbatim on the cited page, and all article numbers are on their pages. The only mechanical misses were the 6 Glidewell analog extra quotes ending in "pa-", which is a line-break hyphen ("pa-/tient's"). Those quotes are verbatim, and the misses are an artefact of the matcher. Table rows were read on rendered pages (audit-img/C-*.png): Glidewell catalog p.10, Glidewell manual p.9, and CAT-2063 pp.19, 27, 32, 33, 34, 35, 44.

## FAIL
- `sys:sys-ace-imark:0`: the status "discontinued-still-restored" is unsupported. The quote is only the 510(k) trade name, yet the claim is marked meetsVerifiedBar=true. The note's claims (ACE is now ACE Southern/Henry Schein; no implants sold today) have no source. "Still-restored" suggests parts are available, which nothing supports.

## CONCERN
- `sys:sys-ace-imark:1`: asserts the same unsupported status. It is third-party and not verified, so it is not a FAIL, but it should drop with :0.
- `fit:inst-bsb-conus-30-dess-sb@bsb-conus-30`, `fit:inst-bsb-conus-3540-dess-sb@bsb-conus-3540`, `fit:inst-bsb-conus-4550-dess-sb@bsb-conus-4550`: the same Conus store page says "For increased accuracy only abutment level plastic scan bodies should be used. Implant level scan posts should not be used." The DESS entries do not record this warning. The listing does support the fit, but the note should carry the warning.
- `fit:inst-bsb-conus-opticstb@bsb-conus-30`, `@bsb-conus-3540`, `@bsb-conus-4550`: OPTICSTB is an abutment-level scan body that sits on the SKY-Base, and it is a single part for all three platforms. Modelling it as fitting the implant platform is indirect. The note says this honestly, but on a compatibility site it could be read as an implant-level scan body.
- `plat:sys-bsb-ih/bsb-ih-35`, `plat:sys-bsb-ih/bsb-ih-45`, `fit:inst-bsb-ih-35-analog@bsb-ih-35`, `fit:inst-bsb-ih-45-analog@bsb-ih-45`: the store "Analogs" page lists "3.5/4.5 Implant Level Analog, scannable" (BIH35/BIH45) without naming a line. The tie to BIO | Internal Hex comes only from the page-footer compatibility sentence and the BIH code prefix. The platform note says "Platform named on the analog listing" and should say the line assignment is inferred.

## Spot-verified PASS points
- Glidewell catalog p.10 (rendered): scan bodies PRA0054/55/56/64/57 map to Ø3.0, Ø3.5/4.3, Ø5.0, Ø6.0 and Ø7.0. Analogs PRC0035/36/37/38/62/39 are listed per diameter, and the separate Ø3.5 and Ø4.3 analogs on the shared platform are correctly noted.
- Glidewell manual p.9 (rendered): PRC0054-0057 sit under "Glidewell HT Drivers / Unigrip", not the IH .050 hex drivers.
- CAT-2063 p.27 (rendered): DCR5 uses scan flag SFT-DC4 with LAD-DCR5, and TIB-DCR5 / SIB-DCR5-55C1.5/55C3 are present, so `fit:inst-sft-dc4@si-dcr5` is correct.
- CAT-2063 p.33 (rendered): the Provata Wide page's SI-BASE row does show "SI M-P45" with SIB-M-PM codes. `fit:inst-si-sib-m-p45@si-pro-w` is correctly ready:false with an honest note.
- CAT-2063 p.34 (rendered): the SP1 Standard SI-BASE row's library is labelled "SI SP-PM", but the codes are the standard SIB-SP/SIB-NSP ones. The note discloses the mismatch, so PASS.
- CAT-2063 p.44 (rendered): the 1.22 mm drivers are tagged External Hex, Deep Conical and SP1, and the universal 1.22/1.27 driver also carries the Internal Hex tag. The Provata and SP1 universal-driver fits are ready:false with honest notes. The 1.22 driver is not claimed for Internal Hex, which is correct.
- Blue Sky Bio to NobelActive NP and to Implant Direct Legacy fits: all are rel third-party and ready:false. The notes name Blue Sky Bio as the claimant, and the Legacy platform mapping is stated as inferred.
