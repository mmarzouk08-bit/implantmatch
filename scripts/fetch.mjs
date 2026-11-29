#!/usr/bin/env node
// ImplantMatch fetch wrapper: the ONLY allowed way to retrieve web sources.
// Usage:
//   npm run fetch -- <url> [--note "why"]     download + log to data/fetch-log.json
//   npm run fetch -- --register-provided      hash + log every file the user dropped in /sources (origin provided-by-user)
// Every retrieval is logged (success or failure) with URL, timestamp and SHA-256 content hash.
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const LOG = process.env.IMPLANTMATCH_FETCH_LOG || path.join(ROOT, 'data', 'fetch-log.json'); // per-worker log during parallel research, merged afterwards
const FETCHED = path.join(ROOT, 'sources', 'fetched');
const PROVIDED = path.join(ROOT, 'sources');
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36';

const readLog = () => (fs.existsSync(LOG) ? JSON.parse(fs.readFileSync(LOG, 'utf8')) : { entries: [] });
const writeLog = (log) => fs.writeFileSync(LOG, JSON.stringify(log, null, 2) + '\n');
const sha256 = (buf) => createHash('sha256').update(buf).digest('hex');

function safeName(url) {
  const u = new URL(url);
  let base = decodeURIComponent(path.basename(u.pathname)) || 'index';
  base = base.replace(/[^A-Za-z0-9._-]+/g, '_').slice(0, 120);
  if (!/\.[a-z0-9]{2,5}$/i.test(base)) base += '.html';
  return base;
}

function fetchUrl(url, note) {
  fs.mkdirSync(FETCHED, { recursive: true });
  const tmp = path.join(FETCHED, '.tmp-download-' + process.pid);
  const hdr = path.join(FETCHED, '.tmp-headers-' + process.pid);
  const entry = { url, timestamp: new Date().toISOString(), origin: 'fetched', note: note || undefined };
  try {
    const out = execFileSync('curl', ['-sS', '-L', '--max-time', '120', '-A', UA, '-D', hdr, '-o', tmp,
      '-w', '%{http_code} %{url_effective} %{content_type}', url], { encoding: 'utf8' });
    const [status, finalUrl, contentType] = out.trim().split(' ');
    entry.httpStatus = Number(status);
    entry.finalUrl = finalUrl;
    entry.contentType = contentType || null;
    const headers = fs.readFileSync(hdr, 'utf8');
    const lm = [...headers.matchAll(/^last-modified:\s*(.+)$/gim)].pop();
    entry.lastModifiedHeader = lm ? lm[1].trim() : null;
    const buf = fs.readFileSync(tmp);
    entry.bytes = buf.length;
    entry.contentHash = 'sha256:' + sha256(buf);
    const head = buf.subarray(0, 4096).toString('latin1');
    const wantsPdf = /\.pdf($|\?)/i.test(url);
    const isChallenge = /Client Challenge|cf-chl|Just a moment\.\.\./i.test(head) && !head.startsWith('%PDF');
    if (isChallenge) { entry.httpStatus = entry.httpStatus || 0; }
    if (isChallenge || (wantsPdf && !head.startsWith('%PDF'))) {
      entry.ok = false;
      entry.error = isChallenge ? 'Blocked: bot-challenge page returned instead of document' : 'Expected PDF but received ' + (entry.contentType || 'non-PDF content');
    } else if (entry.httpStatus >= 200 && entry.httpStatus < 300 && buf.length > 0) {
      const name = entry.contentHash.slice(7, 19) + '-' + safeName(finalUrl || url);
      const dest = path.join(FETCHED, name);
      fs.renameSync(tmp, dest);
      entry.savedAs = path.relative(ROOT, dest);
      entry.ok = true;
    } else if (entry.ok !== false || !entry.error) {
      entry.ok = false;
      entry.error = `HTTP ${entry.httpStatus}`;
    }
  } catch (e) {
    entry.ok = false;
    entry.error = String(e.stderr || e.message).trim().slice(0, 300);
  } finally {
    for (const f of [tmp, hdr]) if (fs.existsSync(f)) fs.unlinkSync(f);
  }
  const log = readLog();
  log.entries.push(entry);
  writeLog(log);
  console.log(JSON.stringify(entry, null, 2));
  return entry;
}

function registerProvided() {
  const log = readLog();
  const files = fs.readdirSync(PROVIDED, { withFileTypes: true })
    .filter((d) => d.isFile() && !d.name.startsWith('.') && d.name !== 'README.md');
  let added = 0;
  for (const f of files) {
    const buf = fs.readFileSync(path.join(PROVIDED, f.name));
    const hash = 'sha256:' + sha256(buf);
    if (log.entries.some((e) => e.origin === 'provided-by-user' && e.filename === f.name && e.contentHash === hash)) continue;
    log.entries.push({ filename: f.name, savedAs: path.join('sources', f.name), timestamp: new Date().toISOString(),
      origin: 'provided-by-user', bytes: buf.length, contentHash: hash, ok: true });
    added++;
    console.log(`registered ${f.name} ${hash}`);
  }
  writeLog(log);
  console.log(`${added} provided file(s) newly registered.`);
}

const args = process.argv.slice(2);
if (args[0] === '--register-provided') registerProvided();
else if (args[0]) {
  const ni = args.indexOf('--note');
  const note = ni >= 0 ? args[ni + 1] : undefined;
  const e = fetchUrl(args[0], note);
  process.exit(e.ok ? 0 : 1);
} else {
  console.error('Usage: npm run fetch -- <url> [--note "..."]  |  npm run fetch -- --register-provided');
  process.exit(2);
}
