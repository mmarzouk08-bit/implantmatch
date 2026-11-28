# TODO for Max

Updated 2026-11-28 (end of Stage 1: Straumann BLX/TLX, Nobel Biocare, ZimVie Certain/External Hex).

Phase 0 is closed (all source documents found, provided or skipped; see `SOURCE-CHECKLIST.md`).

## How to answer
- For a **confirmation**: open `/admin/gaps/`, tick the claims you have checked against the quote, click **Generate patch**, and send me the patch (or apply it yourself).
- For a **FILL_ME**: reply with the value and where it comes from (document + page, or "my own clinical knowledge", which will be recorded as such and stays not-confirmed until a document backs it).
- "skip" is always a valid answer.

## Priority list

| # | Priority | Gap | What I need from you |
|---|---|---|---|
| 1 | **High** | **Nothing is confirmed yet.** 0 of 410 claims have `humanConfirmed`. Until you confirm, the public site shows every item as "Not yet confirmed, check manufacturer". | Review in `/admin/gaps/`. Suggest starting with analogs and scan bodies for the systems you see most. |
| 2 | High | ZimVie Certain and External Hex: which implant diameters restore on which platform (incl. platform-switched 4/3, 5/4, 6/5). The catalog table can't be quoted reliably as text. | Fill the template below, or confirm the mapping from Certain catalog p.4 / External Hex catalog p.4 yourself. |
| 3 | Done | ~~Straumann TLX NT scanbody~~: fits NT/RT/WT (Max + Straumann Metal Scanbody documents). | — |
| 4 | Done | ~~Nobel CC WP scan body~~: 301934 (Max + Universal Base overview p.3). | — |
| 5 | Medium | 102 claims don't meet your "verified" bar yet. Most are **drivers** (source lists the driver for the connection, not per platform), plus Elos parts with only one source, and N1 "Universal abutment engaging" which I read as the N1 ti-base. | Confirm or reject in `/admin/gaps/` (they are flagged "does not meet verified bar"). |
| 6 | Medium | **Elos ScanBody22 and Hybrid Bases** for BLX (SB-SBX45-1), TLX (SB-STX35-1), Certain 4.1–6.0 (SB-BCE41-1) and ZimVie External Hex (IO 7A-A / 7A-B): the Elos overview prints these in merged cells, so which platforms each covers is unclear. Not entered. Elos Hybrid Base (HBE/HBN) ti-bases not entered for any system yet. | A per-platform Elos list (US) if you have one, or OK to leave for later. |
| 7 | Medium | Elos print-model analogs for Straumann and ZimVie have **one source** (the Elos RoW overview). Cross-manufacturer "verified" needs a second, independent source. | Know of a second source (distributor sheet, 510(k))? Otherwise they stay single-source. |
| 8 | Partly done | Older Nobel tri-channel lines (Replace Select Straight, NobelSpeedy Replace, NobelReplace Straight, NobelReplace Tapered) added from IFU6002 p.20. Their part fits are inferred from the shared tri-channel platform, so they don't meet the verified bar on their own. Straumann Bone Level / Tissue Level: next stage. | Confirm the tri-channel inference is OK for older lines. |
| 9 | Skipped | ~~Unigrip Plus article number~~ (Max: not needed). | — |
| 10 | Low | Elos IO scan bodies for Nobel **tri-channel and external hex** may be discontinued (Elos says phased out 2025; Nobel 2026 still lists them) (C-04). | Can you still order IO 2A-x / IO 6A-x? |
| 11 | Low | ZimVie External Hex 3.4 GenTek scan body: Max says ZFX-05Z-ZB-EX-34; the only document prints -31 (C-06). | A link or PDF that shows -34, if you have one. |
| 12 | Low | Connection geometry for Straumann TorcFit and ZimVie Certain is left "unspecified" (sources name the connection but don't describe it). | Only if you want it shown; it doesn't affect matching. |
| 13 | Setup | **GitHub repo** for the public site (GitHub Pages). | Create an empty repo and tell me its name. |

## FILL_ME templates

Implant diameters per platform (gap 2). Copy, fill and send back; each value needs a source and page:

```json
{ "system": "sys-zv-certain", "platform": "certain-41",
  "implantDiametersMm": ["FILL_ME"], "source": "FILL_ME (document + page)" }
```

Single-claim confirmation (any gap): use `/admin/gaps/` → Generate patch. It writes:

```json
{ "humanConfirmed": true, "confirmedBy": "Max", "confirmedDate": "YYYY-MM-DD" }
```
