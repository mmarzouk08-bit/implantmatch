#!/usr/bin/env node
// npm run validate — enforces the ImplantMatch zero-fabrication rules on data/compat.json.
import fs from 'node:fs';
import path from 'node:path';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const read = (p) => fs.readFileSync(path.join(ROOT, p), 'utf8');
const errors = [], warnings = [];
const fail = (m) => errors.push(m), warn = (m) => warnings.push(m);

let data, log;
try { data = JSON.parse(process.env.COMPAT_FILE ? fs.readFileSync(process.env.COMPAT_FILE, 'utf8') : read('data/compat.json')); } catch (e) { console.error('compat.json unreadable: ' + e.message); process.exit(1); }
try { log = JSON.parse(read('data/fetch-log.json')); } catch { log = { entries: [] }; fail('data/fetch-log.json missing or invalid'); }

const REL = ['manufacturer-claimed', 'third-party', 'same-geometry-not-official'];
const CONF = ['verified', 'single-source-needs-review', 'unverified'];
const KINDS = ['driver', 'scan-body', 'ti-base', 'analog', 'other'];
const STATUS = ['current', 'discontinued-still-restored'];
const LEVEL = ['bone-level', 'tissue-level'];
const ID = /^[a-z0-9][a-z0-9._-]*$/;
const ids = new Set();
const checkId = (id, where) => {
  if (typeof id !== 'string' || !ID.test(id)) fail(`${where}: missing/invalid id "${id}"`);
  else if (ids.has(id)) fail(`${where}: duplicate id "${id}"`);
  else ids.add(id);
};

for (const k of ['meta', 'connections', 'systems', 'instruments', 'links', 'sources'])
  if (!(k in data)) fail(`top-level "${k}" missing`);
if (!data.meta?.version || !data.meta?.lastUpdated) fail('meta.version and meta.lastUpdated required');

// --- sources must be in fetch-log with matching hash
const okLog = (log.entries || []).filter((e) => e.ok);
const srcById = new Map();
for (const s of data.sources || []) {
  checkId(s.id, 'source');
  srcById.set(s.id, s);
  if (!s.title || !s.publisher) fail(`source ${s.id}: title and publisher required`);
  if (!s.documentVersionOrDate) fail(`source ${s.id}: documentVersionOrDate required`);
  if (!['fetched', 'provided-by-user'].includes(s.origin)) fail(`source ${s.id}: origin must be fetched|provided-by-user`);
  const ref = s.url || s.filename;
  if (!ref) { fail(`source ${s.id}: url or filename required`); continue; }
  const hit = okLog.find((e) => (e.url === ref || e.finalUrl === ref || e.filename === ref) && e.contentHash === s.contentHash);
  if (!hit) fail(`source ${s.id}: url/filename + contentHash not found in fetch-log.json (${ref})`);
}

// --- claim checks
let counts = { verified: 0, 'single-source-needs-review': 0, unverified: 0 }, needsInput = 0, total = 0;
const manuOfSystem = new Map((data.systems || []).map((s) => [s.id, s.manufacturer]));
function checkClaim(c, where, cross) {
  total++;
  if (!c || typeof c !== 'object') return fail(`${where}: claim object missing`);
  if (!REL.includes(c.relationship)) fail(`${where}: invalid relationship "${c.relationship}"`);
  if (!CONF.includes(c.confidence)) fail(`${where}: invalid confidence "${c.confidence}"`);
  else counts[c.confidence]++;
  if (typeof c.needsInput !== 'boolean') fail(`${where}: needsInput must be boolean`);
  if (typeof c.humanConfirmed !== 'boolean') fail(`${where}: humanConfirmed must be boolean`);
  if (c.needsInput) {
    needsInput++;
    if (c.confidence !== 'unverified') fail(`${where}: needsInput item must have confidence = unverified`);
  } else {
    if (!Array.isArray(c.sources) || c.sources.length === 0) fail(`${where}: claim without source`);
    if (!c.evidence?.quote || !c.evidence?.location) fail(`${where}: claim without evidence quote + location`);
  }
  if (c.evidence?.quote && c.evidence.quote.trim().split(/\s+/).length >= 25) fail(`${where}: evidence quote must be under 25 words`);
  for (const sid of c.sources || []) if (!srcById.has(sid)) fail(`${where}: unknown source id "${sid}"`);
  if (c.confidence === 'verified' && !c.humanConfirmed) fail(`${where}: confidence = verified without humanConfirmed`);
  if (c.humanConfirmed && (!c.confirmedBy || !c.confirmedDate)) fail(`${where}: humanConfirmed requires confirmedBy + confirmedDate`);
  if (cross && c.confidence === 'verified' && new Set(c.sources || []).size < 2) fail(`${where}: cross-manufacturer claim marked verified with fewer than two sources`);
  if (!c.reviewedDate) fail(`${where}: reviewedDate required`);
}

const connIds = new Set();
for (const c of data.connections || []) { checkId(c.id, 'connection'); connIds.add(c.id); if (!c.name || !c.type) fail(`connection ${c.id}: name and type required`); }
const platKey = new Set();
for (const s of data.systems || []) {
  checkId(s.id, 'system');
  if (!STATUS.includes(s.productStatus)) fail(`system ${s.id}: invalid productStatus`);
  if (!LEVEL.includes(s.level)) fail(`system ${s.id}: invalid level`);
  if (!connIds.has(s.connectionId)) fail(`system ${s.id}: unknown connectionId`);
  for (const p of s.platforms || []) {
    checkId(p.id, `system ${s.id} platform`);
    platKey.add(`${s.id}|${p.id}`);
    if (p.diameterMm !== 'FILL_ME' && typeof p.diameterMm !== 'number') fail(`platform ${p.id}: diameterMm must be a number or "FILL_ME"`);
    checkClaim(p.claim, `platform ${s.id}/${p.id}`, false);
  }
  for (const [i, c] of (s.claims || []).entries()) checkClaim(c, `system ${s.id} claim[${i}]`, false);
}
for (const ins of data.instruments || []) {
  checkId(ins.id, 'instrument');
  if (!KINDS.includes(ins.kind)) fail(`instrument ${ins.id}: invalid kind`);
  for (const cid of ins.fitsConnectionIds || []) if (!connIds.has(cid)) fail(`instrument ${ins.id}: unknown connection ${cid}`);
  for (const [i, f] of (ins.fitsPlatforms || []).entries()) {
    if (!platKey.has(`${f.systemId}|${f.platformId}`)) fail(`instrument ${ins.id} fit[${i}]: unknown system/platform ${f.systemId}/${f.platformId}`);
    const cross = manuOfSystem.get(f.systemId) && manuOfSystem.get(f.systemId) !== ins.manufacturer;
    checkClaim(f.claim, `instrument ${ins.id} fit[${i}]`, cross);
  }
}
for (const l of data.links || []) {
  checkId(l.id, 'link');
  if (!manuOfSystem.has(l.from) || !manuOfSystem.has(l.to)) fail(`link ${l.id}: unknown from/to system`);
  if (!Array.isArray(l.platforms) || !l.platforms.length) fail(`link ${l.id}: per-platform mapping required (never brand to brand)`);
  for (const p of l.platforms || []) if (!platKey.has(`${l.from}|${p.from}`) || !platKey.has(`${l.to}|${p.to}`)) fail(`link ${l.id}: unknown platform pair ${p.from}->${p.to}`);
  checkClaim(l.claim, `link ${l.id}`, manuOfSystem.get(l.from) !== manuOfSystem.get(l.to));
}

// --- source gate: no data entries while SOURCE-CHECKLIST has unresolved Not found / Blocked
const entryCount = (data.systems?.length || 0) + (data.instruments?.length || 0) + (data.links?.length || 0);
let checklist = '';
try { checklist = read('data/SOURCE-CHECKLIST.md'); } catch { fail('data/SOURCE-CHECKLIST.md missing'); }
const unresolved = checklist.split('\n').filter((l) => /^\|/.test(l) && /\b(Not found|Blocked)\b/.test(l) && !/\b(SKIPPED|RESOLVED)\b/i.test(l));
const gateOpen = /^SOURCE SET CONFIRMED BY MAX\b/m.test(checklist);
if (entryCount > 0 && (unresolved.length > 0 || !gateOpen))
  fail(`${entryCount} data entries present but source gate is closed (${unresolved.length} unresolved Not found/Blocked rows; confirmation marker ${gateOpen ? 'present' : 'absent'})`);

if (needsInput) warn(`${needsInput} needsInput item(s)`);
console.log(`Entries: ${data.systems?.length || 0} systems, ${data.instruments?.length || 0} instruments, ${data.links?.length || 0} links, ${data.sources?.length || 0} sources; ${total} claims`);
console.log(`Confidence: verified ${counts.verified}, single-source ${counts['single-source-needs-review']}, unverified ${counts.unverified}`);
console.log(`Source gate: ${unresolved.length} unresolved checklist row(s); confirmed=${gateOpen}`);
for (const w of warnings) console.warn('WARN  ' + w);
for (const e of errors) console.error('FAIL  ' + e);
console.log(errors.length ? `\nvalidate: FAILED (${errors.length})` : '\nvalidate: OK');
process.exit(errors.length ? 1 : 0);
