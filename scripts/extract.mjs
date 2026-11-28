#!/usr/bin/env node
// Extract text (with page markers) from a fetched or provided PDF so evidence quotes can be checked.
// Usage: npm run extract -- <path-to-pdf>   -> writes <pdf>.txt next to it in sources/text/
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const file = process.argv[2];
if (!file) { console.error('Usage: npm run extract -- <pdf>'); process.exit(2); }
const outDir = path.join(ROOT, 'sources', 'text');
fs.mkdirSync(outDir, { recursive: true });
const info = execFileSync('pdfinfo', [file], { encoding: 'utf8' });
const pages = Number((info.match(/Pages:\s+(\d+)/) || [])[1] || 0);
// Two renderings: -layout (keeps table rows together) and raw reading order (keeps multi-column prose together).
for (const [mode, args, suffix] of [['layout', ['-layout'], '.txt'], ['raw', [], '.raw.txt']]) {
  let txt = '';
  for (let p = 1; p <= pages; p++) {
    const t = execFileSync('pdftotext', [...args, '-f', String(p), '-l', String(p), file, '-'], { encoding: 'utf8', maxBuffer: 1 << 26 });
    txt += `\n=====[PAGE ${p}]=====\n` + t;
  }
  fs.writeFileSync(path.join(outDir, path.basename(file) + suffix), txt);
}
const out = path.join(outDir, path.basename(file) + '.txt');
console.log(`${out} (${pages} pages)`);
