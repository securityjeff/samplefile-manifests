// Download sample files from SampleFile.com
// Usage: node node-download.js [format]
// Requires: node-fetch (npm install node-fetch)

const fetch = (...args) => import('node-fetch').then(({default: f}) => f(...args));
const fs = require('fs');
const crypto = require('crypto');

const BASE = 'https://samplefile.com/samples/api';

async function randomFile({ format, category, useCase } = {}) {
  const params = new URLSearchParams();
  if (format) params.set('format', format);
  if (category) params.set('category', category);
  if (useCase) params.set('use_case', useCase);
  const url = `${BASE}/random${params.size ? '?' + params : ''}`;
  const resp = await fetch(url);
  if (!resp.ok) throw new Error(`${resp.status} ${await resp.text()}`);
  return resp.json();
}

async function downloadFile(meta, destPath) {
  const resp = await fetch(meta.download_url);
  if (!resp.ok) throw new Error(`Download failed: ${resp.status}`);
  const buf = Buffer.from(await resp.arrayBuffer());
  const actual = crypto.createHash('sha256').update(buf).digest('hex');
  if (actual !== meta.sha256) throw new Error(`SHA256 mismatch for ${meta.name}`);
  const dest = destPath || meta.name;
  fs.writeFileSync(dest, buf);
  return dest;
}

async function main() {
  const format = process.argv[2] || 'pdf';
  console.log(`Fetching random ${format.toUpperCase()} file...`);
  const meta = await randomFile({ format });
  console.log(`  name:   ${meta.name}`);
  console.log(`  size:   ${meta.size_human}`);
  console.log(`  mime:   ${meta.mime_type}`);
  console.log(`  sha256: ${meta.sha256}`);
  const path = await downloadFile(meta);
  console.log(`  saved:  ${path}`);
  console.log('  ✓ SHA256 verified');
}

main().catch(err => { console.error(err.message); process.exit(1); });
