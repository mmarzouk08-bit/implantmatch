# ImplantMatch

A public, mobile-first community reference for **dental implant digital-workflow instrument compatibility**: scan bodies, ti-bases, drivers and analogs for printed models. A dentist ticks the instruments they own, then looks up a walk-in patient's implant (manufacturer › line › platform).

> Community reference, not manufacturer-endorsed. Always confirm with the manufacturer before clinical use.

Static site. No backend, no analytics, no third-party scripts. All data lives in `data/compat.json`. Inventory is stored only in the visitor's browser (`localStorage`, with an in-memory fallback).

## Layout

```
site/                 static pages (index, lookup, instruments, print/, admin/gaps/) + assets/app.js, style.css
data/compat.json      the ONLY data the UI reads
data/schema.md        schema and claim rules
data/fetch-log.json   every retrieval: URL, timestamp, SHA-256 (written by the fetch wrapper)
data/SOURCE-CHECKLIST.md, TODO-FOR-MAX.md, CONFLICTS.md, AUDIT-REPORT.md, SPOT-CHECK.md
sources/              provided-by-user files (drop PDFs here); fetched/ and text/ are local-only (gitignored)
scripts/              fetch.mjs, extract.mjs, validate.mjs, build.mjs, serve.mjs
```

## Commands (Node 18+; also needs `curl`, plus `pdftotext`/`pdfinfo` from poppler for `extract`)

| Command | What it does |
|---|---|
| `npm run fetch -- <url> [--note "why"]` | **The only allowed way to retrieve a web source.** Downloads to `sources/fetched/` and logs URL, final URL, timestamp, HTTP status, Last-Modified and SHA-256 to `data/fetch-log.json`. Bot-challenge pages and non-PDF responses to `.pdf` URLs are logged as failures. |
| `npm run register-sources` | Hashes every file you dropped in `/sources/` and logs it with `origin: "provided-by-user"`. Cite those by filename + page. |
| `npm run extract -- <pdf>` | Writes page-marked text to `sources/text/` so evidence quotes can be checked. |
| `npm run validate` | Enforces the zero-fabrication rules (below). Exits non-zero on failure. |
| `npm run build` | Copies `site/` + `data/compat.json` into `dist/`. Source PDFs are never published. |
| `npm run dev` | Serves `dist/` at http://localhost:5173 (run `build` first). |

### What `validate` fails on
- any claim without sources + evidence quote/location (unless `needsInput`)
- `confidence: "verified"` without `humanConfirmed: true` (+ `confirmedBy`, `confirmedDate`)
- a source whose URL/filename + hash isn't in `fetch-log.json`
- a cross-manufacturer claim marked verified with fewer than two sources
- a `needsInput` item whose confidence isn't `unverified`
- **any data entries while `SOURCE-CHECKLIST.md` still has unresolved Not found / Blocked rows**, or before the line `SOURCE SET CONFIRMED BY MAX` is added
- missing/duplicate ids, invalid relationship/confidence/kind/status values, unknown platform references, evidence quotes of 25+ words

It warns (doesn't fail) with the count of `needsInput` items.

## How to update data

1. Retrieve the source with `npm run fetch -- <url>` (or drop the file in `/sources/` and run `npm run register-sources`).
2. Add the source to `sources[]` in `compat.json` with the **same URL (or filename) and contentHash** as the log entry.
3. Add or edit the claim: `relationship`, `confidence`, `sources[]`, `evidence {quote (<25 words, verbatim), location}`, `reviewedDate`, `needsInput`, `humanConfirmed: false`.
   - A single explicit manufacturer source for its own system: enter as `single-source-needs-review`. It becomes `verified` only when Max confirms it (the validator doesn't allow `verified` without human confirmation).
   - Cross-manufacturer: `verified` also needs two sources (manufacturer/official aftermarket + one independent).
   - Unknown numbers are `"FILL_ME"` with `needsInput: true`, `confidence: "unverified"`.
4. `npm run validate`.

### Confirming claims (Max only)
Open `/admin/gaps/` (not linked from the public nav). Tick a claim after checking its quote against the source, click **Generate patch**, and apply the generated `humanConfirmed`, `confirmedBy` and `confirmedDate` fields to `compat.json`. The public site shows a **confirmed match** only when `confidence = verified` and `humanConfirmed = true`. Everything else shows "Not yet confirmed, check manufacturer".

## Audit
After each stage, an independent reviewer (a separate agent with no access to the data-entry reasoning) re-opens every cited source, checks that the quote appears and supports the claim (platform, diameter, connection), and writes `data/AUDIT-REPORT.md`. Failures are downgraded to `unverified`. A random 20% sample goes to `data/SPOT-CHECK.md` for hand checking.

## Deploy to GitHub Pages
1. Push this repo to GitHub (default branch `main`).
2. Repo **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. `.github/workflows/pages.yml` runs `validate`, then `build`, and deploys `dist/`. A failing validate blocks the deploy.

## Copyright and trademarks
Manufacturer PDFs are fetched for verification but **not redistributed**: `sources/fetched/` is gitignored, while URLs and hashes are committed so anyone can re-fetch and verify. Evidence quotes are kept under 25 words. All product names belong to their owners and are used for identification only. No logos or copied images are used. Connection illustrations are original generic schematics.
