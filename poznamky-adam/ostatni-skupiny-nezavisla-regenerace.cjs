// Nezávislá reprodukce mapy ostatních skupin mimo i/e (#12, 30. 12. 2026).
// Postup podle popisu v poznamky-dasa/ostatni-skupiny-v2.md; kód psán znovu,
// bez převzetí implementace z ostatní-skupiny-v2.cjs.
// Vstupy: pouze povolená folia (19 kalibračních + 71–73) ze dvou přepisů,
// publikované rámce jednoduchých variant a dva auditované katalogy v2.
// Žádný přístup k obsahu 80 folií.
// Použití: node poznamky-adam/ostatni-skupiny-nezavisla-regenerace.cjs <koren> <vystup>
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");

const ROOT = process.argv[2] || ".";
const OUT = process.argv[3] || ".";
const PREPISY = ["ZL3b", "IT2a"];
const POVOLENA = new Set([3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108,71,72,73]);
// Jednotky mimo i/e.
const VZACNE = ["a","d","h","l","m","o","r","s","ch"];

function sha256(buf) { return crypto.createHash("sha256").update(buf).digest("hex"); }
function ctiSOveřenim(relPath, ocekavanySha) {
  const buf = fs.readFileSync(path.join(ROOT, relPath));
  if (ocekavanySha && sha256(buf) !== ocekavanySha) throw new Error("SHA-256 nesouhlasí: " + relPath);
  return buf.toString("utf8");
}
function oddilZFolia(f) {
  if (f === 58) return "S58";
  if (f === 82 || f === 84) return "B";
  if (f === 106 || f === 108) return "R";
  if (f >= 71 && f <= 73) return "A";
  return "H";
}

// --- 1. Výskyty tokenů z přepisů (jen povolená folia) ---
// vyskyty: "vrstva\tprepis\ttoken" -> [{oddil, lokus, slot, typLokusu}]
const vyskyty = new Map();
const pokryti = {};
function pridejVyskyt(klic, zaznam) {
  let seznam = vyskyty.get(klic);
  if (!seznam) { seznam = []; vyskyty.set(klic, seznam); }
  seznam.push(zaznam);
}
const OCEKAVANE_POKRYTI = {
  "P\tZL3b": [5412, 753, 552],
  "P\tIT2a": [6292, 752, 6],
  "labels\tZL3b": [611, 326, 422],
  "labels\tIT2a": [1119, 325, 29],
};
const ZDROJE = [
  { soubor: "data/ZL3b-n.txt", sha: "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc" },
  { soubor: "data/IT2a-n.txt", sha: "7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5" },
];
for (let i = 0; i < 2; i++) {
  const text = ctiSOveřenim(ZDROJE[i].soubor, ZDROJE[i].sha);
  for (const radek of text.split(/\r?\n/)) {
    const cislo = Number(/^<f(\d+)/.exec(radek)?.[1]);
    if (!POVOLENA.has(cislo)) continue;
    let m = radek.match(/^<f(\d+)([rv]\d*)\.([^,>]+),.P(?:0|t)?>(.*)$/);
    let vrstva = "P", telo, typLokusu = "";
    if (m) { telo = m[4]; }
    else {
      m = radek.match(/^<f(\d+)([rv]\d*)\.([^,>]+),[@+*=~&!]?([LCR][a-z])>(.*)$/);
      if (!m) continue;
      vrstva = "labels"; telo = m[5]; typLokusu = m[4];
    }
    const klic = vrstva + "\t" + PREPISY[i];
    const pok = pokryti[klic] || (pokryti[klic] = [0, 0, 0]);
    pok[1]++; // řádky
    const oddil = oddilZFolia(cislo);
    const lokus = "f" + m[1] + m[2] + "." + m[3];
    const casti = telo.replace(/<%>|<\$>/g, "").split(/(\.|<->|<~>)/).map((s) => s.trim());
    for (let j = 0; j < casti.length; j += 2) {
      if (!/^[a-z]+$/.test(casti[j])) { pok[2]++; continue; } // vyřazené segmenty
      pok[0]++; // jisté tokeny
      pridejVyskyt(klic + "\t" + casti[j], { oddil, lokus, slot: j / 2 + 1, typLokusu });
    }
  }
}
for (const [klic, ocek] of Object.entries(OCEKAVANE_POKRYTI)) {
  if (JSON.stringify(pokryti[klic]) !== JSON.stringify(ocek)) {
    throw new Error("Pokrytí nesouhlasí: " + klic + " " + JSON.stringify(pokryti[klic]));
  }
}

// --- 2. Rámce jednoduchých variant, jen rozsah "all" a jednotky mimo i/e ---
const ramceText = ctiSOveřenim("poznamky-dasa/jednoduche-varianty-v2-frames.tsv", null);
const radkyRamcu = ramceText.trimEnd().split("\n");
if (radkyRamcu.length !== 8493) throw new Error("Špatný počet řádků rámců");
const ramce = radkyRamcu.slice(1).map((l) => l.split("\t"))
  .filter((sloupce) => sloupce[3] === "all" && VZACNE.includes(sloupce[4]));

// --- 3. Katalogy: všechny řádky mimo i/e mají přesně 2 prvky ---
const KATALOGY = [
  { soubor: "poznamky-dasa/katalog-opakovanych-skupin-v2.tsv", sha: "66779d34f42ab32f3920fab82830ef8628406cb80ced2f7993354d0e228f25bc" },
  { soubor: "poznamky-dasa/katalog-opakovanych-skupin-v2-stitky.tsv", sha: "3c2e0dd5f83a9fb5154d88726cb831d600eaf8dc97f58e0369f57a36e3195c54" },
];
let pocetRadkuMimoIE = 0;
for (const kat of KATALOGY) {
  const text = ctiSOveřenim(kat.soubor, kat.sha);
  const [hlavicka, ...radky] = text.trimEnd().split("\n");
  const sloupce = hlavicka.split("\t");
  for (const radek of radky) {
    const r = {};
    sloupce.forEach((name, idx) => { r[name] = radek.split("\t")[idx]; });
    const n = Number(r.pocet_opakovani);
    const u = r.skupina_EVA.slice(0, r.skupina_EVA.length / n);
    if (!VZACNE.includes(u)) continue;
    pocetRadkuMimoIE++;
    if (n !== 2) throw new Error("Nalezen běh mimo i/e délky ≠ 2: " + radek);
  }
}
if (pocetRadkuMimoIE !== 119) throw new Error("Špatný počet řádků mimo i/e: " + pocetRadkuMimoIE);

// --- 4. Lokusy a shody ---
const radkyLokusu = [];
const radkyShod = [];
function spolecneLokusy(seznamA, seznamB) {
  const mnozinaB = new Set(seznamB.map((q) => q.lokus));
  return [...new Set(seznamA.filter((q) => mnozinaB.has(q.lokus)).map((q) => q.lokus))];
}
for (const s of ramce) {
  const [vrstva, prepis, rezim, , jednotka, L, R] = s;
  const tvar1 = s[9], tvar2 = s[10], n1 = s[14], n2 = s[15];
  const seznam1 = vyskyty.get([vrstva, prepis, tvar1].join("\t")) || [];
  const seznam2 = vyskyty.get([vrstva, prepis, tvar2].join("\t")) || [];
  if (n1 !== "NA" && seznam1.length !== Number(n1)) throw new Error("Nesoulad četnosti tvaru 1: " + s.join("\t"));
  if (n2 !== "NA" && seznam2.length !== Number(n2)) throw new Error("Nesoulad četnosti tvaru 2: " + s.join("\t"));
  const pouzite1 = n1 === "NA" ? [] : seznam1;
  const pouzite2 = n2 === "NA" ? [] : seznam2;
  for (const [delka, seznam, tvar] of [[1, pouzite1, tvar1], [2, pouzite2, tvar2]]) {
    for (const q of seznam) {
      radkyLokusu.push([vrstva, prepis, rezim, jednotka, L, R, delka, tvar, q.oddil, q.lokus, q.slot, q.typLokusu].join("\t"));
    }
  }
  if (prepis === "ZL3b" && pouzite1.length && pouzite2.length) {
    const protějšek = ramce.find((y) =>
      y[0] === vrstva && y[1] === "IT2a" && y[2] === rezim && y[4] === jednotka &&
      y[5] === L && y[6] === R && Number(y[14]) > 0 && Number(y[15]) > 0);
    if (!protějšek) continue;
    const itSeznam1 = vyskyty.get([vrstva, "IT2a", tvar1].join("\t")) || [];
    const itSeznam2 = vyskyty.get([vrstva, "IT2a", tvar2].join("\t")) || [];
    const spol1 = spolecneLokusy(pouzite1, itSeznam1);
    const spol2 = spolecneLokusy(pouzite2, itSeznam2);
    const stejneOddily = [...new Set(pouzite2
      .filter((q) => spol2.includes(q.lokus) && pouzite1.some((p) => p.oddil === q.oddil && spol1.includes(p.lokus)))
      .map((q) => q.oddil))];
    radkyShod.push([vrstva, rezim, jednotka, tvar1, tvar2,
      pouzite1.length, pouzite2.length, itSeznam1.length, itSeznam2.length,
      spol1.join(","), spol2.join(","), stejneOddily.join(",")].join("\t"));
  }
}
const locsTsv = "text\tprepis\tsegmentace\tjednotka\tL\tR\tdelka\ttvar\toddil\tlokus\tslot\ttyp_lokusu\n" + radkyLokusu.sort().join("\n") + "\n";
const matchesTsv = "text\tsegmentace\tjednotka\ttvar1\ttvar2\tZ1\tZ2\tI1\tI2\tspolecne_lokusy_1\tspolecne_lokusy_2\tstejny_oddil\n" + radkyShod.sort().join("\n") + "\n";
fs.writeFileSync(path.join(OUT, "ostatni-skupiny-v2-locs.tsv"), locsTsv);
fs.writeFileSync(path.join(OUT, "ostatni-skupiny-v2-matches.tsv"), matchesTsv);
console.log(JSON.stringify({ pokryti, radkuMimoIE: pocetRadkuMimoIE }));
