// Nezávislá reprodukce popisné sondy jednoduchých variant (#12, 30. 12. 2026).
// Postup podle předem zapsaného postupu v komentáři 8215687375 a popisu
// v poznamky-dasa/jednoduche-varianty-v2.md; kód psán znovu, bez převzetí
// implementace z jednoduche-varianty-v2.cjs.
// Vstupy: pouze povolená folia (19 kalibračních + 71–73) ze dvou přepisů
// a dva auditované katalogy v2. Žádný přístup k obsahu 80 folií.
// Použití: node poznamky-adam/jednoduche-varianty-nezavisla-regenerace.cjs <koren> <vystup>
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");

const ROOT = process.argv[2] || ".";
const OUT = process.argv[3] || ".";
const PREPISY = ["ZL3b", "IT2a"];
const POVOLENA = new Set([3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108,71,72,73]);

function sha256(text) { return crypto.createHash("sha256").update(text).digest("hex"); }
function ctiSOveřenim(relPath, ocekavanySha) {
  const buf = fs.readFileSync(path.join(ROOT, relPath));
  if (sha256(buf) !== ocekavanySha) throw new Error("SHA-256 nesouhlasí: " + relPath);
  return buf.toString("utf8");
}

// Oddíl podle čísla folia.
function oddilZFolia(f) {
  if (f === 58) return "S58";
  if (f === 82 || f === 84) return "B";
  if (f === 106 || f === 108) return "R";
  if (f >= 71 && f <= 73) return "A";
  return "H";
}
// Rozsahy pro danou vrstvu, oddíl, stránku a typ lokusu.
function rozsahy(vrstva, oddil, stranka, lokus) {
  const out = ["all", "section:" + oddil];
  if (vrstva === "labels") {
    out.push("locus:" + lokus, "panel:" + stranka);
    if (oddil === "A") {
      out.push("zodiac:" + lokus);
      out.push((stranka === "f72r3" || stranka === "f73r" ? "water_available:" : "other_zodiac:") + lokus);
    }
  }
  return out;
}

// --- 1. Čtyři slovníky z přepisů (jen povolená folia) ---
const slovniky = new Map(); // "vrstva\tprepis\trozsah" -> Map(token -> pocet)
const pokryti = {};         // "vrstva\tprepis" -> {radky, tokeny, vyrazene}
function slovnik(klic) {
  let m = slovniky.get(klic);
  if (!m) { m = new Map(); slovniky.set(klic, m); }
  return m;
}
const OCEKAVANE_SLOVNIKY = {
  "P\tZL3b":      { tokeny: 5412, typy: 1971, sha: "7775838553a9e1b5e3f3e041fe474c993f0f3d170e30c0e59e2e82c5ca54036d", radky: 753, vyrazene: 552 },
  "P\tIT2a":      { tokeny: 6292, typy: 2242, sha: "9336350d8f4d74a6a8ac99dbdda3a91d217fcb9a47da38a31654af00dc70fab4", radky: 752, vyrazene: 6 },
  "labels\tZL3b": { tokeny: 611,  typy: 417,  sha: "3507e00799d96f73640940adca061a8d0a14f7e137e3c99dec2df269caf3a871", radky: 326, vyrazene: 422 },
  "labels\tIT2a": { tokeny: 1119, typy: 713,  sha: "09645101e95da5804ac30d4ad323f53a286fa7f0a4c807990177b34628e2b235", radky: 325, vyrazene: 29 },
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
    let vrstva = "P", telo, lokus = "";
    if (m) { telo = m[4]; }
    else {
      m = radek.match(/^<f(\d+)([rv]\d*)\.([^,>]+),[@+*=~&!]?([LCR][a-z])>(.*)$/);
      if (!m) continue;
      vrstva = "labels"; telo = m[5]; lokus = m[4];
    }
    const oddil = oddilZFolia(cislo);
    const stranka = "f" + m[1] + m[2];
    const klic = vrstva + "\t" + PREPISY[i];
    const pok = pokryti[klic] || (pokryti[klic] = { radky: 0, tokeny: 0, vyrazene: 0 });
    pok.radky++;
    const casti = telo.replace(/<%>|<\$>/g, "").split(/(\.|<->|<~>)/).map((s) => s.trim());
    for (let j = 0; j < casti.length; j += 2) {
      if (!/^[a-z]+$/.test(casti[j])) { pok.vyrazene++; continue; }
      pok.tokeny++;
      for (const rozsah of rozsahy(vrstva, oddil, stranka, lokus)) {
        const s = slovnik(klic + "\t" + rozsah);
        s.set(casti[j], (s.get(casti[j]) || 0) + 1);
      }
    }
  }
}
for (const [klic, ocek] of Object.entries(OCEKAVANE_SLOVNIKY)) {
  const vse = slovnik(klic + "\tall");
  const serazeno = Object.fromEntries([...vse.entries()].sort((a, b) => (a[0] < b[0] ? -1 : 1)));
  const h = sha256(JSON.stringify(serazeno));
  const pok = pokryti[klic];
  if (pok.tokeny !== ocek.tokeny || vse.size !== ocek.typy || h !== ocek.sha ||
      pok.radky !== ocek.radky || pok.vyrazene !== ocek.vyrazene) {
    throw new Error("Slovník nesouhlasí: " + klic + " " + JSON.stringify(pok) + " " + h);
  }
}

// --- 2. Rámce z katalogů ---
// Segmentace tokenu: A = po znacích, B = EVA jednotky (ch/sh/c[ktpf]h jako celek).
function segmentuj(token, rezim) {
  return rezim === "A" ? token.split("") : (token.match(/c[ktpf]h|ch|sh|[a-z]/g) || []);
}
// Je tvar L+u^n+R přípustný tak, že běh u délky n je maximální ve stejném offsetu?
function pripustnyKandidat(L, u, R, n, rezim) {
  const cil = L + u.repeat(n) + R;
  const dily = segmentuj(cil, rezim);
  let offset = 0, i = 0;
  while (i < dily.length) {
    let j = i + 1;
    while (j < dily.length && dily[j] === dily[i]) j++;
    if (offset === L.length && dily[i] === u && j - i === n &&
        cil.slice(offset + u.length * n) === R) return true;
    offset += (j - i) * dily[i].length;
    i = j;
  }
  return false;
}
const KATALOGY = [
  { soubor: "poznamky-dasa/katalog-opakovanych-skupin-v2.tsv", radky: 5594, vrstva: "P",
    sha: "66779d34f42ab32f3920fab82830ef8628406cb80ced2f7993354d0e228f25bc" },
  { soubor: "poznamky-dasa/katalog-opakovanych-skupin-v2-stitky.tsv", radky: 1017, vrstva: "labels",
    sha: "3c2e0dd5f83a9fb5154d88726cb831d600eaf8dc97f58e0369f57a36e3195c54" },
];
const ramce = new Map(); // klic -> {vrstva, prepis, rezim, rozsah, u, L, R, pozorovane:{n:pocty}}
for (const kat of KATALOGY) {
  const text = ctiSOveřenim(kat.soubor, kat.sha);
  const [hlavicka, ...radky] = text.trimEnd().split("\n");
  const sloupce = hlavicka.split("\t");
  if (radky.length !== kat.radky) throw new Error("Špatný počet řádků katalogu: " + kat.soubor);
  for (const radek of radky) {
    const r = {};
    sloupce.forEach((name, idx) => { r[name] = radek.split("\t")[idx]; });
    const n = Number(r.pocet_opakovani);
    const u = r.skupina_EVA.slice(0, r.skupina_EVA.length / n);
    const { L, R } = r;
    if (!POVOLENA.has(Number(/^f(\d+)/.exec(r.folio)?.[1]))) throw new Error("Nepovolené folio v katalogu");
    if (!pripustnyKandidat(L, u, R, n, r.vrstva)) throw new Error("Neplatný kandidát v katalogu");
    if (L + u.repeat(n) + R !== r.tvar_EVA) throw new Error("Špatný tvar v katalogu");
    const vse = slovnik([kat.vrstva, r.prepis, "all"].join("\t"));
    for (const [fragment, sloupecek] of [[L, "L_samostatny_n"], [R, "R_samostatny_n"], [L + R, "LR_samostatny_n"]]) {
      if (fragment && (vse.get(fragment) || 0) !== Number(r[sloupecek])) {
        throw new Error("Nesoulad slovníku s katalogem u " + fragment);
      }
    }
    for (const rozsah of rozsahy(kat.vrstva, r.oddil, r.folio, r.typ_lokusu || "")) {
      const klic = [kat.vrstva, r.prepis, r.vrstva, rozsah, u, L, R].join("\t");
      let f = ramce.get(klic);
      if (!f) { f = { vrstva: kat.vrstva, prepis: r.prepis, rezim: r.vrstva, rozsah, u, L, R, pozorovane: {} }; ramce.set(klic, f); }
      f.pozorovane[n] = (f.pozorovane[n] || 0) + 1;
    }
  }
}

// --- 3. Tvary 0..4 a souhrn ---
const vystupRamce = [];
const souhrn = new Map();
for (const [klic, f] of [...ramce.entries()].sort((a, b) => (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0))) {
  const s = slovnik([f.vrstva, f.prepis, f.rozsah].join("\t"));
  const tvary = [0,1,2,3,4].map((n) => f.L + f.u.repeat(n) + f.R);
  const pocty = tvary.map((t, n) =>
    (n === 0 || pripustnyKandidat(f.L, f.u, f.R, n, f.rezim)) ? (s.get(t) || 0) : null);
  for (const [nStr, k] of Object.entries(f.pozorovane)) {
    const n = Number(nStr);
    if (n > 4 || pocty[n] !== k) throw new Error("Nesoulad četnosti kotvy " + klic + " n=" + n);
    const souhrnKlic = [f.vrstva, f.prepis, f.rezim, f.rozsah, f.u.repeat(n)].join("\t");
    let sum = souhrn.get(souhrnKlic);
    if (!sum) { sum = { ramce: 0, pripustne1: 0, ma0: 0, ma1: 0, ma123: 0, ma1234: 0 }; souhrn.set(souhrnKlic, sum); }
    sum.ramce++;
    sum.pripustne1 += (pocty[1] !== null ? 1 : 0);
    sum.ma0 += (pocty[0] > 0 ? 1 : 0);
    sum.ma1 += (pocty[1] > 0 ? 1 : 0);
    sum.ma123 += (pocty[1] > 0 && pocty[2] > 0 && pocty[3] > 0 ? 1 : 0);
    sum.ma1234 += (pocty[1] > 0 && pocty[2] > 0 && pocty[3] > 0 && pocty[4] > 0 ? 1 : 0);
  }
  vystupRamce.push([klic, Object.keys(f.pozorovane).sort().join(","),
    ...tvary, ...pocty.map((v) => (v === null ? "NA" : v))].join("\t"));
}
const framesTsv = "text\tprepis\tsegmentace\trozsah\tjednotka\tL\tR\tpozorovane_opakovane_delky\ttvar0\ttvar1\ttvar2\ttvar3\ttvar4\tn0\tn1\tn2\tn3\tn4\n" + vystupRamce.join("\n") + "\n";
const summaryTsv = "text\tprepis\tsegmentace\trozsah\tkotva\tramce\tsegmentacne_pripustne_1\tn0_nalezen\tn1_nalezen\tn123_nalezen\tn1234_nalezen\n" +
  [...souhrn.entries()].sort((a, b) => (a[0] < b[0] ? -1 : 1))
    .map(([k, s]) => [k, s.ramce, s.pripustne1, s.ma0, s.ma1, s.ma123, s.ma1234].join("\t")).join("\n") + "\n";
fs.writeFileSync(path.join(OUT, "jednoduche-varianty-v2-frames.tsv"), framesTsv);
fs.writeFileSync(path.join(OUT, "jednoduche-varianty-v2-summary.tsv"), summaryTsv);
console.log(JSON.stringify(pokryti, null, 2));
