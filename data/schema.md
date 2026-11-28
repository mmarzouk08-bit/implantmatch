# compat.json schema (ImplantMatch)

Top level: `meta`, `connections`, `systems`, `instruments`, `links`, `sources`.

Every **claim object** (a link, an instrument fit, a platform number) carries:

| field | type | notes |
|---|---|---|
| relationship | `manufacturer-claimed` \| `third-party` \| `same-geometry-not-official` | |
| confidence | `verified` \| `single-source-needs-review` \| `unverified` | `verified` requires humanConfirmed = true (validator) |
| sources | string[] | ids from `sources[]` |
| evidence | `{ quote, location }` | verbatim quote < 25 words + page/section |
| reviewedDate | YYYY-MM-DD | |
| needsInput | bool | true ⇒ confidence must be `unverified` |
| humanConfirmed | bool | default false. Only Max sets it. |
| confirmedBy, confirmedDate | string \| null | set only by Max |

```jsonc
{
  "meta": { "version": "0.0.0", "lastUpdated": "YYYY-MM-DD", "stage": 1 },
  "connections": [{ "id": "conn-...", "name": "...", "type": "internal-hex|conical|conical-hex|conical-torx|trioval-conical|tri-channel|octagon|external-hex|other", "illustration": "svg/conn-....svg" }],
  "systems": [{
    "id": "sys-...", "manufacturer": "...", "line": "...",
    "productStatus": "current|discontinued-still-restored", "level": "bone-level|tissue-level",
    "connectionId": "conn-...",
    "platforms": [{ "id": "plat-...", "label": "RB", "diameterMm": 3.8 | "FILL_ME", "claim": { /* claim object */ } }],
    "claims": [ /* claim objects about the system itself (status, connection) */ ]
  }],
  "instruments": [{
    "id": "inst-...", "kind": "driver|scan-body|ti-base|analog|other", "name": "...", "manufacturer": "...", "articleNumber": "...",
    "fitsConnectionIds": ["conn-..."],
    "fitsPlatforms": [{ "systemId": "sys-...", "platformId": "plat-...", "claim": { /* claim object */ } }]
  }],
  "links": [{ "id": "link-...", "from": "sys-...", "to": "sys-...", "platforms": [{ "from": "plat-...", "to": "plat-..." }], "claim": { /* claim object */ } }],
  "sources": [{ "id": "src-...", "title": "...", "publisher": "...", "url": "..." , "filename": "...", "documentVersionOrDate": "...", "contentHash": "sha256:...", "accessed": "YYYY-MM-DD", "origin": "fetched|provided-by-user", "staleFlag": "optional note" }]
}
```
A claim is **cross-manufacturer** when the instrument's (or link target's) manufacturer differs from the system's manufacturer.
