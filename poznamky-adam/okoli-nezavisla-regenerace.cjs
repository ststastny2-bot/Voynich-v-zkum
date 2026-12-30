// Nezávislá regenerace čtyř tabulek okolí opakovaných skupin (#12, krok 3).
// Vstup: výhradně dva auditované katalogy v2 (5594 + 1017 řádků).
// Postup podle popisu v poznamky-dasa/okoli-skupin-v2.md; kód psán znovu,
// bez převzetí implementace z okoli-skupin-v2.cjs.
// Použití: node poznamky-adam/okoli-nezavisla-regenerace.cjs <koren-repozitare> <vystupni-adresar>
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");

const ROOT = process.argv[2] || ".";
const OUT = process.argv[3] || ".";
const KATALOGY = [
  { file: "poznamky-dasa/katalog-opakovanych-skupin-v2.tsv", rows: 5594, kind: "P",
    sha: "66779d34f42ab32f3920fab82830ef8628406cb80ced2f7993354d0e228f25bc" },
  { file: "poznamky-dasa/katalog-opakovanych-skupin-v2-stitky.tsv", rows: 1017, kind: "labels",
    sha: "3c2e0dd5f83a9fb5154d88726cb831d600eaf8dc97f58e0369f57a36e3195c54" },
];
const SKUPINY = ["aa","dd","ee","hh","ii","ll","mm","oo","rr","ss","eee","iii","chch","eeee"];
const KALIBRACNI = new Set([3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108]);
const ROZSIRENI = new Set([71,72,73]);

function nactiKatalog(spec) {
  const raw = fs.readFileSync(path.join(ROOT, spec.file));
  const skutecnySha = crypto.createHash("sha256").update(raw).digest("hex");
  if (skutecnySha !== spec.sha) throw new Error("SHA-256 nesouhlasí: " + spec.file);
  const lines = raw.toString("utf8").trimEnd().split("\n");
  const hlavicka = lines[0].split("\t");
  const datove = lines.slice(1);
  if (datove.length !== spec.rows) throw new Error("Špatný počet řádků: " + spec.file);
  return datove.map((line) => {
    const cells = line.split("\t");
    if (cells.length !== hlavicka.length) throw new Error("Špatný počet sloupců: " + line);
    const row = {};
    hlavicka.forEach((name, i) => { row[name] = cells[i]; });
    if (!SKUPINY.includes(row.skupina_EVA)) throw new Error("Neznámá skupina: " + row.skupina_EVA);
    const cisloFolia = Number(/^f(\d+)/.exec(row.folio)[1]);
    const povoleno = KALIBRACNI.has(cisloFolia) || (spec.kind === "labels" && ROZSIRENI.has(cisloFolia));
    if (!povoleno) throw new Error("Nepovolené folio: " + row.folio);
    if (row.L + row.skupina_EVA + row.R !== row.tvar_EVA) throw new Error("Špatný rozklad: " + line);
    if (row.L + row.R !== row.LR_bez_skupiny) throw new Error("Špatné LR: " + line);
    row.kind = spec.kind;
    return row;
  });
}

function rozsahy(row) {
  const out = ["all", "section:" + row.oddil];
  if (row.kind === "labels") {
    out.push("locus:" + row.typ_lokusu);
    if (row.oddil === "A") {
      out.push("panel:" + row.folio, "zodiac:" + row.typ_lokusu);
      out.push((row.folio === "f72r3" || row.folio === "f73r" ? "water_available:" : "other_zodiac:") + row.typ_lokusu);
    }
  }
  return out;
}

const CASTI = [
  { jmeno: "L", sloupec: "L", pocet: "L_samostatny_n" },
  { jmeno: "R", sloupec: "R", pocet: "R_samostatny_n" },
  { jmeno: "LR", sloupec: "LR_bez_skupiny", pocet: "LR_samostatny_n" },
];

const souhrn = new Map();   // klic -> {behy, tvary:Set, pozice:[4], casti:[[nalezeno,neprazdne]x3]}
const delky = new Map();    // klic -> {behy, nalezeno}
const zbytky = new Map();   // klic -> {behy, tvary:Set, samostatny}
const ramce = new Map();    // klic -> Map(skupina -> pocet)

function pridej(map, key, vychozi) {
  let zaznam = map.get(key);
  if (!zaznam) { zaznam = vychozi(); map.set(key, zaznam); }
  return zaznam;
}

let celkemBehu = 0;
for (const spec of KATALOGY) {
  for (const row of nactiKatalog(spec)) {
    celkemBehu++;
    for (const rozsah of rozsahy(row)) {
      const zaklad = [row.kind, row.prepis, row.vrstva, rozsah, row.skupina_EVA];
      const s = pridej(souhrn, zaklad.join("\t"), () => ({ beby: 0, tvary: new Set(), pozice: [0,0,0,0], casti: [[0,0],[0,0],[0,0]] }));
      s.beby++;
      s.tvary.add(row.tvar_EVA);
      const pozice = (!row.L && !row.R) ? 3 : (!row.L ? 0 : (!row.R ? 2 : 1));
      s.pozice[pozice]++;
      for (let j = 0; j < 3; j++) {
        const c = CASTI[j];
        const fragment = row[c.sloupec];
        if (!fragment) continue;
        const n = Number(row[c.pocet]);
        if (!Number.isInteger(n) || n < 0) throw new Error("Špatná četnost: " + row[c.pocet]);
        s.casti[j][1]++;
        if (n > 0) s.casti[j][0]++;
        const delka = fragment.length >= 6 ? "6+" : String(fragment.length);
        const pasmo = n === 0 ? "0" : n === 1 ? "1" : n <= 4 ? "2-4" : "5+";
        for (const p of ["all", pasmo]) {
          const d = pridej(delky, [...zaklad, c.jmeno, delka, p].join("\t"), () => ({ beby: 0, nalezeno: 0 }));
          d.beby++;
          if (n > 0) d.nalezeno++;
        }
        const z = pridej(zbytky, [...zaklad, c.jmeno, fragment].join("\t"), () => ({ beby: 0, tvary: new Set(), samostatny: n }));
        if (z.samostatny !== n) throw new Error("Nekonzistentní slovník u zbytku: " + fragment);
        z.beby++;
        z.tvary.add(row.tvar_EVA);
      }
      const ram = pridej(ramce, [row.kind, row.prepis, row.vrstva, rozsah, row.L, row.R].join("\t"), () => new Map());
      ram.set(row.skupina_EVA, (ram.get(row.skupina_EVA) || 0) + 1);
    }
  }
}

function serad(map) {
  return [...map.entries()].sort((a, b) => (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0));
}
function tsv(hlavicka, radky) { return hlavicka + "\n" + radky.join("\n") + "\n"; }

const sumTsv = tsv(
  "text\tprepis\tsegmentace\trozsah\tskupina\tbehy\ttvary\tzacatek\tvnitrni\tkonec\tcely\tL_nalezeno\tL_neprazdne\tR_nalezeno\tR_neprazdne\tLR_nalezeno\tLR_neprazdne",
  serad(souhrn).map(([k, s]) => [k, s.beby, s.tvary.size, ...s.pozice, ...s.casti.flat()].join("\t")));
const lenTsv = tsv(
  "text\tprepis\tsegmentace\trozsah\tskupina\tcast\tdelka_EVA\tcetnost_samostatneho_tokenu\tbehy\tnalezeno",
  serad(delky).map(([k, d]) => [k, d.beby, d.nalezeno].join("\t")));
const conTsv = tsv(
  "text\tprepis\tsegmentace\trozsah\tskupina\tcast\tfragment\tbehy\trozdilne_tvary\tsamostatny_token_n",
  serad(zbytky).map(([k, z]) => [k, z.beby, z.tvary.size, z.samostatny].join("\t")));
const pairTsv = tsv(
  "text\tprepis\tsegmentace\trozsah\tL\tR\tskupiny_a_pocty",
  serad(ramce).filter(([, m]) => m.size > 1).map(([k, m]) =>
    [k, [...m.entries()].sort((a, b) => (a[0] < b[0] ? -1 : 1)).map(([g, n]) => g + ":" + n).join(",")].join("\t")));

fs.writeFileSync(path.join(OUT, "okoli-skupin-v2-sum.tsv"), sumTsv);
fs.writeFileSync(path.join(OUT, "okoli-skupin-v2-len.tsv"), lenTsv);
fs.writeFileSync(path.join(OUT, "okoli-skupin-v2-con.tsv"), conTsv);
fs.writeFileSync(path.join(OUT, "okoli-skupin-v2-pair.tsv"), pairTsv);
console.log("Behy celkem:", celkemBehu);
