# /sources

- `fetched/` — documents retrieved with `npm run fetch -- <url>` (not committed; see data/fetch-log.json for URL + SHA-256).
- `text/` — page-marked text extracted with `npm run extract -- <pdf>` for quote checking (not committed).
- Files you drop directly in this folder count as **provided-by-user** sources. Run `npm run register-sources` to hash and log them, then cite them by filename + page.
