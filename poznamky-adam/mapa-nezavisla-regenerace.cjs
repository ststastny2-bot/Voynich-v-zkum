// Nezávislá regenerace tematické mapy v2 (#12) — Adam, 29. 12. 2026.
// Napsáno podle popisu ve zprávě poznamky-dasa/mapa-opakovanych-skupin-v2.md
// (formát buňky, úrovně, režimy, pouze schválená folia), nikoli opisem
// reprodukčního skriptu. Vstupy: oba přepisy, whitelist, oba katalogy v2.
// Použití: node mapa-nezavisla-regenerace.cjs KOREN_REPO VYSTUP.tsv
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const root = process.argv[2];
const outPath = process.argv[3];
if (!root || !outPath) { console.error('Použití: node mapa-nezavisla-regenerace.cjs KOREN_REPO VYSTUP.tsv'); process.exit(2); }

function sha256(file) {
  return crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
}
function expectSha(file, want) {
  const got = sha256(file);
  if (got !== want) throw new Error(`Nesouhlas SHA ${file}: ${got} != ${want}`);
}

// --- Ověření vstupů (otisky z Dášiny zprávy) ---
const whitelistPath = path.join(root, 'poznamky-adam/katalog-opakovanych-skupin-v2-whitelist.json');
expectSha(whitelistPath, 'a0b55005e0a9883fe5318f334b076206df7f45bdc339d99d8243ca6dd50c090c');
const wl = JSON.parse(fs.readFileSync(whitelistPath, 'utf8'));
const CAL = new Set(wl.kalibracni_folia);
const EXT = new Set(wl.rozsirujici_folia);
const EVAL = new Set(wl.hodnotici_folia);
if (CAL.size !== 19 || EXT.size !== 3 || EVAL.size !== 80) throw new Error('Whitelist: neočekávané počty folií');
for (const f of [...CAL, ...EXT]) if (EVAL.has(f)) throw new Error('Povolené folio je zároveň hodnoticí');
const ALLOW = new Set([...CAL, ...EXT]);

const SRC = {
  ZL3b: 'bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc',
  IT2a: '7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5',
};
const LABEL_TYPES = new Set('L0 La Lc Lf Ln Lp Ls Lt Lx Lz Ca Cc Ri Ro'.split(' '));
const PROSE_TYPES = new Set(['P', 'P0', 'Pt']);
const CERTAIN = /^[a-z]+$/;

function sectionOf(folio) {
  if (EXT.has(folio)) return 'A';
  if (folio === 82 || folio === 84) return 'B';
  if (folio === 106 || folio === 108) return 'R';
  if (folio === 58) return 'S58';
  return 'H';
}

// --- Čtení přepisů: pouze povolená folia, před dekódováním ---
// den: klíč "přepis|vrstva|úroveň|hodnota" -> počet jistých tokenů
// rej: totéž -> počet vyřazených slotů
// source: "přepis|vrstva|lokace|slot" -> { token, keys: [[úroveň,hodnota],...] }
const den = new Map();
const rej = new Map();
const source = new Map();
const meta = new Map(); // "přepis|strana" -> [L,H,C]
function bump(map, key, n) { map.set(key, (map.get(key) || 0) + n); }

for (const [name, wantSha] of Object.entries(SRC)) {
  const file = path.join(root, 'data', `${name}-n.txt`);
  expectSha(file, wantSha);
  const lines = fs.readFileSync(file, 'utf8').split('\n');
  for (const line of lines) {
    const fm = line.match(/^<f(\d+)/);
    if (!fm) continue;
    const folio = parseInt(fm[1], 10);
    if (!ALLOW.has(folio)) continue;
    const hm = line.match(/^<(f\d+[rv]\d*)>/);
    if (hm) {
      const found = {};
      for (const m of line.matchAll(/\$([LHC])=([^\s>]+)/g)) found[m[1]] = m[2];
      const tup = ['L', 'H', 'C'].map(k => (found[k] === undefined || found[k] === 'X') ? 'NEZNÁMÉ' : found[k]);
      meta.set(`${name}|${hm[1]}`, tup);
      continue;
    }
    const dm = line.match(/^<(f\d+[rv]\d*)\.([^,>]+),([@+*=~&!])([A-Za-z0-9]+)>(.*)$/);
    if (!dm) continue;
    const [, page, locNum, , type, rest] = dm;
    const layer = PROSE_TYPES.has(type) ? 'p' : LABEL_TYPES.has(type) ? 'l' : null;
    if (!layer) continue;
    const L = meta.get(`${name}|${page}`)[0];
    const H = meta.get(`${name}|${page}`)[1];
    const C = meta.get(`${name}|${page}`)[2];
    const sec = sectionOf(folio);
    const keys = [
      ['téma', sec],
      ['folio', String(folio)],
      ['panel', page],
      ['téma×Currier', `${sec}/${L}`],
      ['téma×ruka_FD', `${sec}/${H}`],
      ['téma×Currier_písař', `${sec}/${C}`],
      ['téma×typ_lokusu', `${sec}/${type}`],
    ];
    const loc = `${page}.${locNum}`;
    const cleaned = rest.replace(/<%>/g, '').replace(/<\$>/g, '');
    const parts = cleaned.split(/\.|<->|<~>/);
    parts.forEach((raw, idx) => {
      const token = raw.trim();
      const slot = String(idx + 1);
      for (const [a, b] of keys) {
        const k = `${name}|${layer}|${a}|${b}`;
        if (CERTAIN.test(token)) bump(den, k, 1); else bump(rej, k, 1);
      }
      if (CERTAIN.test(token)) source.set(`${name}|${layer}|${loc}|${slot}`, { token, keys });
    });
  }
}

// Metadata obou přepisů se musí shodovat pro každou stranu.
for (const [key, tup] of meta) {
  const [, page] = key.split('|');
  const a = meta.get(`ZL3b|${page}`);
  const b = meta.get(`IT2a|${page}`);
  if (!a || !b || a.join('/') !== b.join('/')) throw new Error(`Neshoda metadat strany ${page}`);
}

// Nulové jmenovatele: každá kombinace přepis/vrstva má všechny oddíly,
// všechna povolená folia a všechny panely daného přepisu.
for (const name of Object.keys(SRC)) {
  for (const layer of ['p', 'l']) {
    for (const sec of ['H', 'B', 'R', 'S58', 'A']) bump(den, `${name}|${layer}|téma|${sec}`, 0);
    for (const f of ALLOW) bump(den, `${name}|${layer}|folio|${f}`, 0);
    for (const [key] of meta) {
      const [nn, page] = key.split('|');
      if (nn === name) bump(den, `${name}|${layer}|panel|${page}`, 0);
    }
  }
}

// --- Čtení katalogů v2 a ověření každého řádku proti zdroji ---
const CAT = [
  ['p', 'katalog-opakovanych-skupin-v2.tsv', '66779d34f42ab32f3920fab82830ef8628406cb80ced2f7993354d0e228f25bc'],
  ['l', 'katalog-opakovanych-skupin-v2-stitky.tsv', '3c2e0dd5f83a9fb5154d88726cb831d600eaf8dc97f58e0369f57a36e3195c54'],
];
const groupsByMode = { A: new Set(), B: new Set() };
// runs: klíč "přepis|vrstva|úroveň|hodnota|režim|skupina" -> Map "lokace|token" -> počet běhů
// slots: totéž -> Set "lokace|slot"
const runs = new Map();
const slots = new Map();
function runKey(n, layer, a, b, mode, g) { return `${n}|${layer}|${a}|${b}|${mode}|${g}`; }

for (const [layer, fn, wantSha] of CAT) {
  const file = path.join(root, 'poznamky-dasa', fn);
  expectSha(file, wantSha);
  const rows = fs.readFileSync(file, 'utf8').split('\n').filter(l => l.length > 0);
  const header = rows[0].split('\t');
  if (header[0] !== 'prepis' || header[6] !== 'tvar_EVA' || header[7] !== 'skupina_EVA') {
    throw new Error(`Neočekávaná hlavička katalogu ${fn}`);
  }
  for (const line of rows.slice(1)) {
    const c = line.split('\t');
    const [n, mode, , page, loc, slot, token, g] = c;
    const folio = parseInt(page.match(/f(\d+)/)[1], 10);
    if (!ALLOW.has(folio)) throw new Error(`Katalog ${fn}: folio ${folio} není povolené`);
    const src = source.get(`${n}|${layer}|${loc}|${slot}`);
    if (!src || src.token !== token) throw new Error(`Katalog ${fn}: token ${token} na ${loc} slot ${slot} neodpovídá zdroji`);
    groupsByMode[mode].add(g);
    for (const [a, b] of src.keys) {
      const k = runKey(n, layer, a, b, mode, g);
      if (!runs.has(k)) { runs.set(k, new Map()); slots.set(k, new Set()); }
      const cm = runs.get(k);
      cm.set(`${loc}|${token}`, (cm.get(`${loc}|${token}`) || 0) + 1);
      slots.get(k).add(`${loc}|${slot}`);
    }
  }
}
const allGroups = [...new Set([...groupsByMode.A, ...groupsByMode.B])]
  .sort((x, y) => (x.length - y.length) || (x < y ? -1 : x > y ? 1 : 0));

// --- Sestavení mapy ---
function cellValue(n, layer, a, b, mode, g) {
  const k = runKey(n, layer, a, b, mode, g);
  const d = den.get(`${n}|${layer}|${a}|${b}`) || 0;
  const slotSet = slots.get(k) || new Set();
  const cnt = runs.get(k) || new Map();
  const t = slotSet.size;
  if (!d) return 'NA';
  if (!t) return '0';
  const r = [...cnt.values()].reduce((s, v) => s + v, 0);
  const other = n === 'ZL3b' ? 'IT2a' : 'ZL3b';
  const oc = runs.get(runKey(other, layer, a, b, mode, g)) || new Map();
  let sharedRuns = 0;
  for (const [key, v] of cnt) if (oc.has(key)) sharedRuns += Math.min(v, oc.get(key));
  let sharedDistinct = 0;
  for (const key of cnt.keys()) if (oc.has(key)) sharedDistinct++;
  const rate = fmt2(1000 * t / d);
  return `${t}/${r}/${rate}/${sharedRuns}/${sharedDistinct}/${cnt.size}`;
}

// Zaokrouhlení na 2 desetinná místa jako Python format:.2f
// (round-half-even), nikoli JS toFixed (round-half-up).
function fmt2(x) {
  const scaled = x * 100;
  const fl = Math.floor(scaled);
  const frac = scaled - fl;
  let r;
  if (frac > 0.5) r = fl + 1;
  else if (frac < 0.5) r = fl;
  else r = (fl % 2 === 0) ? fl : fl + 1; // přesně .5 -> k sudému
  return (r / 100).toFixed(2);
}

const rowKeys = [...new Set([...den.keys(), ...rej.keys()])].map(k => k.split('|'));
rowKeys.sort((x, y) => {
  for (let i = 0; i < 4; i++) {
    if (x[i] < y[i]) return -1;
    if (x[i] > y[i]) return 1;
  }
  return 0;
});

const outLines = [];
outLines.push(['přepis', 'vrstva', 'úroveň', 'hodnota', 'režim', 'jisté_tokeny', 'vyřazené_sloty', ...allGroups].join('\t'));
for (const [n, layer, a, b] of rowKeys) {
  for (const mode of ['A', 'B']) {
    const d = den.get(`${n}|${layer}|${a}|${b}`) || 0;
    const rj = rej.get(`${n}|${layer}|${a}|${b}`) || 0;
    const vals = allGroups.map(g => cellValue(n, layer, a, b, mode, g));
    outLines.push([n, layer, a, b, mode, d, rj, ...vals].join('\t'));
  }
}
fs.writeFileSync(outPath, outLines.join('\n') + '\n', 'utf8');
console.log('Skupiny:', allGroups.join(' '));
console.log('Řádky:', outLines.length - 1);
console.log('SHA-256:', sha256(outPath));
