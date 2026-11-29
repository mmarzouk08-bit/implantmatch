#!/usr/bin/env node
// Builds data/compat.json from hand-authored data/entries/*.json.
// Every evidence quote, section heading and article number is checked against the extracted text of the cited
// source page (sources/text/<file>.txt, produced by `npm run extract`). Any miss aborts the build: no unverifiable claim
// can reach compat.json.
//
// Entry claim shorthand:  { src, page, section, quote, rel?, conf?, ready?, note?, extraSrc?: [{src,page,quote,section}] }
import fs from 'node:fs';
import path from 'node:path';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const TODAY = new Date().toISOString().slice(0, 10);
const norm = (s) => s.replace(/[­]/g, '').replace(/\s+/g, ' ').trim();
const errors = [];

const reg = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/entries/sources.json'), 'utf8'));
const log = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/fetch-log.json'), 'utf8')).entries;
const pageCache = new Map();
function pages(srcId) {
  if (pageCache.has(srcId)) return pageCache.get(srcId);
  const s = reg.find((x) => x.id === srcId);
  if (!s) { errors.push(`unknown source ${srcId}`); return null; }
  const files = [s.textFile, s.textFile.replace(/\.txt$/, '.raw.txt')].filter((f) => fs.existsSync(path.join(ROOT, f)));
  let map = {};
  for (const f of files) {
    const txt = fs.readFileSync(path.join(ROOT, f), 'utf8');
    if (txt.includes('=====[PAGE ')) {
      txt.split(/=====\[PAGE (\d+)\]=====/).forEach((chunk, i, arr) => { if (i % 2 === 1) map[arr[i]] = (map[arr[i]] ? map[arr[i]] + ' ¦ ' : '') + norm(arr[i + 1] || ''); });
    } else map.section = norm(txt); // text export without page markers: cite by section
  }
  pageCache.set(srcId, map);
  return map;
}
function check(srcId, page, needle, what, where) {
  const p = pages(srcId); if (!p) return;
  const hay = p[String(page)];
  if (hay == null) return errors.push(`${where}: ${srcId} has no page ${page}`);
  if (!hay.includes(norm(needle))) errors.push(`${where}: ${what} not found on ${srcId} p.${page}: "${needle}"`);
}
function claim(c, where, articleNumbers = []) {
  if (c.needsInput) return { relationship: c.rel || 'manufacturer-claimed', confidence: 'unverified', sources: [], evidence: null, reviewedDate: TODAY, needsInput: true, gap: c.gap, humanConfirmed: false, confirmedBy: null, confirmedDate: null };
  const all = [c, ...(c.extraSrc || [])];
  for (const e of all) {
    if (norm(e.quote).split(' ').length >= 25) errors.push(`${where}: quote must be < 25 words`);
    check(e.src, e.page, e.quote, 'quote', where);
    if (e.section) check(e.src, e.page, e.section, 'section heading', where);
  }
  for (const a of articleNumbers) check(c.src, c.page, a, `article ${a}`, where);
  const loc = (e) => `${e.page === 'section' ? '' : 'p. ' + e.page}${e.section ? (e.page === 'section' ? '' : ', ') + '§ ' + e.section : ''}`;
  return {
    relationship: c.rel || 'manufacturer-claimed',
    confidence: c.conf || 'single-source-needs-review',
    meetsVerifiedBar: c.ready !== false,
    sources: [...new Set(all.map((e) => e.src))],
    evidence: { quote: norm(c.quote), location: loc(c) },
    additionalEvidence: (c.extraSrc || []).map((e) => ({ source: e.src, quote: norm(e.quote), location: loc(e) })),
    note: c.note || undefined,
    reviewedDate: TODAY, needsInput: false, humanConfirmed: false, confirmedBy: null, confirmedDate: null,
  };
}

const out = { meta: {}, connections: [], systems: [], instruments: [], links: [], sources: [] };
const files = fs.readdirSync(path.join(ROOT, 'data/entries')).filter((f) => f.endsWith('.json') && f !== 'sources.json' && f !== 'meta.json').sort();
out.meta = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/entries/meta.json'), 'utf8'));
out.meta.lastUpdated = TODAY;
const usedSrc = new Set();
const usedSrcEarly = usedSrc;
for (const f of files) {
  const e = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/entries', f), 'utf8'));
  for (const c of e.connections || []) out.connections.push({ ...c, claim: c.claim ? claim(c.claim, `connection ${c.id}`) : undefined });
  for (const s of e.systems || []) {
    out.systems.push({
      id: s.id, manufacturer: s.manufacturer, line: s.line, productStatus: s.productStatus, level: s.level, connectionId: s.connectionId, notes: s.notes,
      platforms: s.platforms.map((p) => {
        const diam = (p.implantDiameters || []).map((d) => { check(d.src, d.page, d.quote, `implant diameter ${d.mm}`, `platform ${s.id}/${p.id}`); usedSrcEarly.add(d.src); return { mm: d.mm, source: d.src, quote: norm(d.quote), location: 'p. ' + d.page }; });
        return { id: p.id, label: p.label, diameterMm: p.diameterMm ?? 'FILL_ME', implantDiametersMm: diam.map((d) => d.mm), implantDiameterEvidence: diam, claim: claim(p.claim, `platform ${s.id}/${p.id}`) };
      }),
      claims: (s.claims || []).map((c, i) => claim(c, `system ${s.id} claim ${i}`)),
    });
  }
  for (const i of e.instruments || []) {
    out.instruments.push({
      id: i.id, kind: i.kind, name: i.name, manufacturer: i.manufacturer, articleNumbers: i.articleNumbers || [], articleNumber: (i.articleNumbers || []).join(', '), note: i.note,
      fitsConnectionIds: i.fitsConnectionIds || [],
      fitsPlatforms: i.fits.map((f, k) => ({ systemId: f.sys, platformId: f.plat, claim: claim(f, `instrument ${i.id} fit ${k}`, f.checkArticles === false ? [] : (i.articleNumbers || [])) })),
    });
  }
  for (const l of e.links || []) out.links.push({ id: l.id, from: l.from, to: l.to, platforms: l.platforms, claim: claim(l.claim, `link ${l.id}`) });
}
// collect cited sources
const walk = (o) => { if (o && typeof o === 'object') { if (Array.isArray(o.sources)) o.sources.forEach((s) => usedSrc.add(s)); if (o.source) usedSrc.add(o.source); Object.values(o).forEach(walk); } };
walk(out.systems); walk(out.instruments); walk(out.links); walk(out.connections);
for (const id of [...usedSrc].sort()) {
  const s = reg.find((x) => x.id === id);
  const le = log.filter((x) => x.ok && ((s.url && x.url === s.url) || (s.filename && x.filename === s.filename))).pop();
  if (!le) { errors.push(`source ${id} not in fetch-log`); continue; }
  out.sources.push({ id, title: s.title, publisher: s.publisher, url: s.url, filename: s.filename, documentVersionOrDate: s.documentVersionOrDate, contentHash: le.contentHash, accessed: le.timestamp.slice(0, 10), origin: le.origin, staleFlag: s.staleFlag });
}
// Independent audit: claims the auditor failed are downgraded to unverified (keys as in scripts/audit-prepare.mjs).
const failFile = path.join(ROOT, 'data/audit/failures.json');
if (fs.existsSync(failFile)) {
  const fails = new Map(JSON.parse(fs.readFileSync(failFile, 'utf8')).failures.map((f) => [f.key, f.reason]));
  const hit = new Set();
  const down = (key, c) => { if (c && fails.has(key)) { Object.assign(c, { confidence: 'unverified', meetsVerifiedBar: false, auditFailed: fails.get(key) }); hit.add(key); } };
  for (const c of out.connections) down(`conn:${c.id}`, c.claim);
  for (const s of out.systems) { s.claims.forEach((c, i) => down(`sys:${s.id}:${i}`, c)); s.platforms.forEach((p) => down(`plat:${s.id}/${p.id}`, p.claim)); }
  for (const i of out.instruments) i.fitsPlatforms.forEach((f) => down(`fit:${i.id}@${f.platformId}`, f.claim));
  for (const k of fails.keys()) if (!hit.has(k)) errors.push(`audit failure key matches no claim: ${k}`);
  console.log(`audit: ${hit.size} claim(s) downgraded to unverified`);
}
// Max's confirmations (exported from /admin/gaps/ "Download my answers", saved as data/confirmations.json).
// Only Max sets these. A confirmation is tied to the exact quote it was given for: if the quote changed since, it is not applied.
const confFile = path.join(ROOT, 'data/confirmations.json');
if (fs.existsSync(confFile)) {
  const conf = JSON.parse(fs.readFileSync(confFile, 'utf8')).confirmations || [];
  const byKey = new Map();
  for (const c of out.connections) if (c.claim) byKey.set(`conn:${c.id}`, c.claim);
  for (const s of out.systems) { s.claims.forEach((c, i) => byKey.set(`sys:${s.id}:${i}`, c)); s.platforms.forEach((p) => byKey.set(`plat:${s.id}/${p.id}`, p.claim)); }
  for (const i of out.instruments) i.fitsPlatforms.forEach((f) => byKey.set(`fit:${i.id}@${f.platformId}`, f.claim));
  let ok = 0, rej = 0, stale = 0;
  for (const x of conf) {
    const c = byKey.get(x.key);
    if (!c) { errors.push(`confirmation key matches no claim: ${x.key}`); continue; }
    if ((x.quote || null) !== (c.evidence?.quote || null)) { stale++; console.warn(`confirmation not applied (quote changed since Max checked it): ${x.key}`); continue; }
    if (x.decision === 'confirmed') {
      Object.assign(c, { humanConfirmed: true, confirmedBy: (x.by || 'Max') + (x.via ? ` (${x.via})` : ''), confirmedDate: x.date });
      if (c.meetsVerifiedBar && !c.auditFailed) c.confidence = 'verified';
      ok++;
    } else if (x.decision === 'rejected') {
      Object.assign(c, { humanConfirmed: false, confidence: 'unverified', meetsVerifiedBar: false, humanRejected: { by: x.by || 'Max', date: x.date, note: x.note || null } });
      rej++;
    }
  }
  console.log(`confirmations: ${ok} confirmed, ${rej} rejected, ${stale} stale (not applied)`);
}
if (errors.length) { console.error(errors.map((e) => 'BUILD-DATA FAIL ' + e).join('\n')); console.error(`\n${errors.length} error(s); compat.json NOT written`); process.exit(1); }
fs.writeFileSync(path.join(ROOT, 'data/compat.json'), JSON.stringify(out, null, 2) + '\n');
console.log(`compat.json written: ${out.systems.length} systems, ${out.instruments.length} instruments, ${out.links.length} links, ${out.sources.length} sources`);
