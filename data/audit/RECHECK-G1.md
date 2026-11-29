# Re-audit G1: 42 rewritten claims

Keys from `/tmp/claude-0/stage2/recheck-g1.json`, claims from `data/audit/claims.json`. Results are machine-readable in `failures-g1-recheck.json`.

**Totals: 34 PASS, 8 CONCERN, 0 FAIL.**

All 42 primary quotes, the additional quotes and the implant-diameter quotes appear word for word on the stated page of the extracted text. Every article number, including each "." / ":" suffix, appears exactly once as a whole token in its own catalog.

## 1. BioHorizons Internal (bh-30/35/45/57): 4 CONCERN
I rendered L02008 p.39 (printed page 38) and read it column by column:
- Tapered Internal: 3.0 = Ø3.0, Ø3.4 | 3.5 = Ø3.8 | 4.5 = Ø4.6 | 5.7 = Ø5.8
- Tapered Internal Plus: 3.0 = Ø3.8 | 3.5 = Ø4.6 | 4.5 = Ø5.8
- Tapered Pro: 3.0 = Ø3.8 | 3.5 = Ø4.2, Ø4.6 | 4.5 = Ø5.2

All four platform notes match this table exactly. No body diameters are claimed, and the row quotes are correct.

**Concern (must fix, outside the keyed claims):** the `sys-bh-internal` `notes` field gives the colors as "3.0 (yellow), 3.5 (green), 4.5 (blue), 5.7 (gray)". Both the rendered p.39 and the catalog's own legend ("3.0mm platform (Gray) … 3.5mm (Yellow) … 4.5mm (Green) … 5.7mm (Blue)") give 3.0 gray, 3.5 yellow, 4.5 green and 5.7 blue. The catalog tells users to match parts by color, so this wrong note could lead someone to pick the wrong part.

## 2. MegaGen AnyOne Internal: 2 CONCERN, rest PASS
- AO catalog p.7 (rendered): the Ø3.5 fixture has a Ø3.1 connection. Every Ø4.0 to Ø8.0 fixture has Ø3.3, in the Regular, Deep and Special 7mm tables. p.16 lists the magenta LA350H analog for Ø3.5 and the blue LA400H for Ø4.0 to Ø8.0. The split is correct.
- AnyRidge US p.68 (rendered at 300 dpi): the AnyOne Internal RP Analog block has two rows. "Only Ø3.5" is CAOIAS3509 and "-" is CAOIAR4009; both have profile Ø4.0 and height 9. The assignments are correct. Note that CAOIAR4009 being for "all other sizes" is read from the "-" row, which is the only other AnyOne Internal row.
- Concern: the `conn:` and `sys:` claims still quote "single prosthetic connection for all fixture sizes" (p.4). That line is contradicted by p.7 and by the split itself.

## 3. JDIcon / JDIcon Plus, JDEvolution / JDEvolution Plus: 2 CONCERN, rest PASS
- Rendered JDIcon Plus p.6 and JDEvolution Plus p.7: the codes are printed with the "." suffix (ICSBCEC., ICTIBC., ICANC. …) and the ":" suffix (EVSBCEC:, EVSCPC:, EVINTEC: …) and carry the line name. Each fit cites its own line's catalog.
- No instrument is shared between jd-evo and jd-evoplus, or between jd-icon and jd-iconplus. The only multi-line instrument is the EVSDPF driver (item 4).
- Concern: jd-evo and jd-evoplus share `conn-jd-evo` and have identical platform labels, so the printed parts card shows them as one platform section. The parts are tagged "Listed only for …", which is not a wrong fit, but the sys claim's quote does not support a shared connection, and the label should name JDEvolution Plus.

## 4. EVSDPF driver: all PASS
The plain codes EVSDPF15/20/25/35/60 ("Prosthetic Driver for JDTorque") are listed in JDEvolution p.8, JDEvolution S Ø3.25 US p.5 (and JDEvolution S p.6), JDIcon US p.7, JDIcon Plus US p.7 (printed without the "." suffix) and JDIcon Ultra S p.5. JDEvolution Plus lists its own EVSDPFxx: codes (p.9), and those are kept separate. The JDNeX entry is gone.
