# Audit report G1B

This audit covers 44 claims (keys in `/tmp/claude-0/stage2/audit-g1b-keys.json`). Every quote was checked against its cited page in the source text (whitespace-normalised, `.txt` and `.raw.txt`), and all 44 were found there. Tables were read on rendered PDF pages: JDPterygo p.3, Straumann 702087 p.44 and BlueDiamond EN p.98.

**Totals: 32 PASS, 11 CONCERN, 1 FAIL.** The machine-readable list is in `failures-g1b.json`.

## FAIL
- `sys:sys-jd-evos:0` — The JDPterygo catalogue says the Ø3.3 implant "is compatible with JDEvolution S" (p.3 graphic and p.4 text). But the spec table on p.3 gives the **Ø3.3 abutment interface as 3.4 mm**:
  - JDEvolution S has a 3.0 mm interface (JDEvolution S 3.25 US p.2).
  - JDEvolution Plus has a 3.4 mm interface.

  So the source contradicts itself, and the "also JDPterygo Ø3.3" alias could produce wrong "compatible" results. The stored quote is also cut to "3mm connection is compatible…". Hold this alias until the manufacturer confirms it.

## CONCERN
- **JDEvolution S claims that carry the alias in the line name (8):** `sys:sys-jd-evos:1`, `plat:sys-jd-evos/jd-evos`, and these fits on `jd-evos`: evsdpf, evos-scanbody, tibase, tibase-long, replica-cadcam, replica. Each one's evidence is fine for JDEvolution S itself. The problem is only the inherited Pterygo Ø3.3 alias.
- `plat:sys-jd-iconplus/jd-iconplus` — The diameter list (3.7/4.3/5.0) does not include the JDIcon Plus T sizes (Ø3.5–8.0). It is incomplete, not wrong. The T catalogue states the interface as 3.1, the same as JDIcon Plus, so the alias itself is supported.
- `fit:inst-mg-bd-scanabutment-nc@mg-bd-nc` and `…-rc@mg-bd-rc` — The NC/RC reading is correct: the BD p.98 drawing is labelled "BD NC" and "BD RC", and the N/R suffixes match. Two weaknesses:
  - The additional evidence from AnyOne Int p.90 cites **AROSANT/AROSART**, which are different reference numbers from the claimed AROSAN/AROSAR.
  - The primary quote is stitched from separate table cells.

## Verified points (PASS)
- **JD:**
  - JDNasal p.3: "JDNasal connection is compatible with JDEvolution Plus implant line". Verbatim.
  - JDPterygo p.4: "JDPterygo Ø 4mm connection is compatible with JDEvolution Plus". The table agrees (3.4 mm interface).
  - JDIcon Plus T p.3: "All the prosthetic components are the same as JDIcon Plus implant line". The interface is 3.1, the same as JDIcon Plus.
  - The JDEvolution Plus and JDIcon Plus part quotes are on their cited pages.
- **Straumann 702087:**
  - p.39 §3.2.1 covers Variobase for Crown and Crown AS: "Tighten … using either the SCS or AS Screwdriver".
  - p.50 lists 046.786–046.791.
  - p.44 (rendered) shows Variobase for Crown AS for NC (022.0084/0093), RC (022.0087/0096), NNC (048.876/879), RN (048.877/880) and WN (048.878/881). SC has none, and SC is not claimed.
  - p.24: Screw AS and Screwdriver AS are not compatible with SCS.
- **MegaGen BlueDiamond:** The C-type (p.98) and scan healing (p.99) tables are explicitly headed NC and RC.
- **"AnyRidge Octa 1" is BlueDiamond.** In the AnyOne catalogues, AnyRidge Octa 1 uses:
  - the same screws (AROAS16B/AROAS16, AROHS160x);
  - the same AROCSS…NT/RT and AROISHN/R reference numbers;
  - the same analogs (AROLAN NC Ø3.3, AROLAR RC Ø4.1) as the BD catalogue.
- **"AnyOne" means AnyOne Internal** in the C-type and scan healing rows. The C-type screw is AS20, which the same page lists as "AnyOne Internal (AS20)", and the scan healing screws and reference numbers carry the AOI prefix.
- **AnyOne External p.64:** The table labels Small (AEXESS…) and Regular (AEXESR…) under AnyOne External.
