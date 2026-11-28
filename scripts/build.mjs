#!/usr/bin/env node
// Copies site/ to dist/ and data/compat.json to dist/data/compat.json. Source PDFs are never published.
import fs from 'node:fs';
import path from 'node:path';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const dist = path.join(ROOT, 'dist');
const dataFile = process.env.COMPAT_FILE ? path.resolve(process.env.COMPAT_FILE) : path.join(ROOT, 'data', 'compat.json');
fs.rmSync(dist, { recursive: true, force: true });
fs.cpSync(path.join(ROOT, 'site'), dist, { recursive: true });
fs.mkdirSync(path.join(dist, 'data'), { recursive: true });
fs.copyFileSync(dataFile, path.join(dist, 'data', 'compat.json'));
fs.writeFileSync(path.join(dist, '.nojekyll'), '');
// Cache-busting: append a content hash to app.js/style.css references so browsers never mix new data with an old script.
import crypto from 'node:crypto';
const hash = (f) => crypto.createHash('sha256').update(fs.readFileSync(path.join(dist, 'assets', f))).digest('hex').slice(0, 10);
const ver = { 'app.js': hash('app.js'), 'style.css': hash('style.css') };
const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).forEach((e) => {
  const fp = path.join(d, e.name);
  if (e.isDirectory()) return walk(fp);
  if (!fp.endsWith('.html')) return;
  fs.writeFileSync(fp, fs.readFileSync(fp, 'utf8').replace(/assets\/(app\.js|style\.css)"/g, (m, f) => `assets/${f}?v=${ver[f]}"`));
});
walk(dist);
console.log(`built dist/ from site/ + ${path.relative(ROOT, dataFile)}`);
