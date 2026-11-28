#!/usr/bin/env node
// Builds the independent auditor's worklist: data/audit/claims.json.
// Every claim in compat.json is flattened with a stable key, what it asserts, its evidence, and where the cited source
// file lives locally (PDF + extracted text). Data-entry notes are deliberately left out so the auditor judges the
// evidence alone. Also writes data/SPOT-CHECK.md: a reproducible random 20% sample for Max to check by hand.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const data = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/compat.json'), 'utf8'));
const reg = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/entries/sources.json'), 'utf8'));
const log = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/fetch-log.json'), 'utf8')).entries;

const srcInfo = {};
for (const s of data.sources) {
  const r = reg.find((x) => x.id === s.id) || {};
  const le = log.filter((x) => x.ok && x.contentHash === s.contentHash).pop() || {};
  const local = le.savedAs ? le.savedAs : (s.filename ? `sources/${s.filename}` : null);
  srcInfo[s.id] = { title: s.title, url: s.url || null, filename: s.filename || null, contentHash: s.contentHash, localFile: local, textFile: r.textFile, rawTextFile: r.textFile && r.textFile.replace(/\.txt$/, '.raw.txt') };
}
const sys = Object.fromEntries(data.systems.map((s) => [s.id, s]));
const plat = (sid, pid) => sys[sid]?.platforms.find((p) => p.id === pid);
const strip = (c) => c && ({ relationship: c.relationship, confidence: c.confidence, meetsVerifiedBar: c.meetsVerifiedBar, needsInput: c.needsInput, sources: c.sources, evidence: c.evidence, additionalEvidence: c.additionalEvidence });
const claims = [];
for (const c of data.connections) if (c.claim) claims.push({ key: `conn:${c.id}`, asserts: `Connection "${c.name}" exists (type recorded as "${c.type}")`, claim: strip(c.claim) });
for (const s of data.systems) {
  s.claims.forEach((c, i) => claims.push({ key: `sys:${s.id}:${i}`, asserts: `${s.manufacturer} ${s.line} has product status "${s.productStatus}" and uses connection ${s.connectionId}`, claim: strip(c) }));
  for (const p of s.platforms) claims.push({ key: `plat:${s.id}/${p.id}`, asserts: `${s.manufacturer} ${s.line} has platform "${p.label}"` + (p.implantDiametersMm?.length ? ` with implant diameter(s) ${p.implantDiametersMm.join(', ')} mm` : ''), claim: strip(p.claim), implantDiameterEvidence: p.implantDiameterEvidence });
}
for (const i of data.instruments) for (const f of i.fitsPlatforms) {
  const s = sys[f.systemId]; const p = plat(f.systemId, f.platformId);
  claims.push({ key: `fit:${i.id}@${f.platformId}`, asserts: `${i.kind} "${i.name}" (${i.manufacturer}; art. ${i.articleNumber || 'n/a'}) fits ${s.manufacturer} ${s.line}, platform ${p?.label}`, instrument: { id: i.id, kind: i.kind, name: i.name, manufacturer: i.manufacturer, articleNumbers: i.articleNumbers }, systemId: f.systemId, platformId: f.platformId, claim: strip(f.claim) });
}
fs.mkdirSync(path.join(ROOT, 'data/audit'), { recursive: true });
fs.writeFileSync(path.join(ROOT, 'data/audit/claims.json'), JSON.stringify({ generated: new Date().toISOString(), sources: srcInfo, claims }, null, 1) + '\n');

// 20% spot check, seeded by the compat.json content so it is reproducible for a given dataset.
const seed = crypto.createHash('sha256').update(JSON.stringify(data.systems) + JSON.stringify(data.instruments)).digest();
let st = seed.readUInt32BE(0);
const rnd = () => ((st = (st * 1664525 + 1013904223) >>> 0) / 2 ** 32);
const pool = claims.filter((c) => !c.claim.needsInput);
const n = Math.ceil(pool.length * 0.2);
const idx = pool.map((_, k) => k);
for (let k = idx.length - 1; k > 0; k--) { const j = Math.floor(rnd() * (k + 1)); [idx[k], idx[j]] = [idx[j], idx[k]]; }
const sample = idx.slice(0, n).sort((a, b) => a - b).map((k) => pool[k]);
const md = [`# Spot check (random 20% sample)`, '', `Generated ${new Date().toISOString().slice(0, 10)} from compat.json (seed ${seed.toString('hex').slice(0, 12)}). ${n} of ${pool.length} evidenced claims.`, '',
  'For each row: open the source at the page, find the quote, and tick if it supports the claim exactly (platform, connection, part).', '',
  '| ✓ | Claim | Quote | Source, location |', '|---|---|---|---|',
  ...sample.map((c) => `| ☐ | ${c.asserts.replace(/\|/g, '/')} | “${c.claim.evidence.quote.replace(/\|/g, '/')}” | ${c.claim.sources.map((s) => srcInfo[s].url ? `[${srcInfo[s].title}](${srcInfo[s].url})` : srcInfo[s].filename).join('; ')}, ${c.claim.evidence.location} |`)];
fs.writeFileSync(path.join(ROOT, 'data/SPOT-CHECK.md'), md.join('\n') + '\n');
console.log(`audit worklist: ${claims.length} claims (data/audit/claims.json); spot check: ${n} rows (data/SPOT-CHECK.md)`);
