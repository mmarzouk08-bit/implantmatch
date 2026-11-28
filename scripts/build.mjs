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
console.log(`built dist/ from site/ + ${path.relative(ROOT, dataFile)}`);
