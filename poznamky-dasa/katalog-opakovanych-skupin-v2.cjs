// Katalog opakovaných skupin v2 — popisný inventář (22. 12. 2026, běh 29. 12. 2026).
// Rozšíření skriptu v1 (poznamky-dasa/katalog-opakovanych-skupin-v1.cjs) o:
//   - whitelist podle zamčených pravidel §2 (19 kalibračních folií + folia 71–73),
//   - samostatnou vrstvu popisků, kruhových a radiálních textů (§5),
//   - společný slovník hlavní vrstvy (§6) a slovník vrstvy popisků (§6),
//   - shodu přepisů podle výskytů vedle klíče řádek×tvar (§7),
//   - stratifikaci samostatného výskytu zbytků podle délky (§8).
// Node.js, bez externích balíčků.
// Spustit z kořene repozitáře: node poznamky-dasa/katalog-opakovanych-skupin-v2.cjs
// Výstupy (do stejného adresáře jako skript):
//   katalog-opakovanych-skupin-v2.tsv        — hlavní vrstva (v1 + 3 sloupce četností vůči společnému slovníku),
//   katalog-opakovanych-skupin-v2-stitky.tsv — vrstva popisků / kruhových / radiálních textů,
//   katalog-opakovanych-skupin-v2.md         — tabulky a technický dodatek k §2,
//   katalog-opakovanych-skupin-v2-beh.json   — manifest běhu (otisky, počty, výsledky kontrol).
// Při nesouladu s jakoukoli zamčenou hodnotou se běh zastaví (exit 1) a nic se nezapíše.
// 80 hodnoticích folií se nepočítá vůbec: řádky mimo whitelist se přeskočí před
// jakýmkoli parsováním obsahu; jejich obsah se nečte, nevypisuje ani nekontroluje.
// Žádné přiřazování významu ani funkce skupinám; verdikt o funkci: NEROZHODNUTO.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");

const ROOT = path.resolve(__dirname, "..");
const HERE = __dirname;
const DIR = "poznamky-dasa";

// ---- Zamčené hodnoty (pravidla v2, 22. 12. 2026; dodatek k §2, 29. 12. 2026) ----
const LOCKED = {
  inputs: {
    "ZL3b-n.txt": { sha256: "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc", blob: "2a4533ab9bdfa85db9bad602d590978953055df1" },
    "IT2a-n.txt": { sha256: "7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5", blob: "4d6d3f2537b1f507a257529b49c94af7d6e03446" },
  },
  rulesSha256: "90daf384ae8d2310fc7f2b67880ab95650a0b513f23f51cd6fb31c8d53730ee1",
  whitelistSha256: "a0b55005e0a9883fe5318f334b076206df7f45bdc339d99d8243ca6dd50c090c",
  whitelistCanonicalSha256: "db870f45d932ef81a5718736ae22d1610386265f77a58ecbd3aee6f84bbfb8b2",
  whitelistInternalHistorical: "1a1ec44aba0b0cad134850a58c8b6fcc5d65ea6b85572bf90e919e7d21383fda",
  prose: {
    ZL3b: { lines: 753, tokens: 5412, rejected: 552 },
    IT2a: { lines: 752, tokens: 6292, rejected: 6 },
  },
  sectionTokens: {
    ZL3b: { H: 2146, B: 1011, S58: 607, R: 1648 },
    IT2a: { H: 2470, B: 1166, S58: 729, R: 1927 },
  },
  frozenDict: {
    ZL3b: { types: 1971, tokens: 5412, sha256: "7775838553a9e1b5e3f3e041fe474c993f0f3d170e30c0e59e2e82c5ca54036d" },
    IT2a: { types: 2242, tokens: 6292, sha256: "9336350d8f4d74a6a8ac99dbdda3a91d217fcb9a47da38a31654af00dc70fab4" },
  },
  labelDict: {
    ZL3b: { types: 417, tokens: 611, sha256: "3507e00799d96f73640940adca061a8d0a14f7e137e3c99dec2df269caf3a871" },
    IT2a: { types: 713, tokens: 1119, sha256: "09645101e95da5804ac30d4ad323f53a286fa7f0a4c807990177b34628e2b235" },
  },
  labelTotals: {
    ZL3b: { rows: 326, tokens: 611, rejected: 422 },
    IT2a: { rows: 325, tokens: 1119, rejected: 29 },
  },
  labelExt: {
    ZL3b: { rows: 285, tokens: 585, rejected: 405 },
    IT2a: { rows: 285, tokens: 1074, rejected: 29 },
  },
  labelCalibRows: { ZL3b: 41, IT2a: 40 },
  extLocusTypes: { Cc: 31, Lz: 254 },
  excludedProseSubtypes: { P1: 27, Pb: 10, Pc: 4, Pr: 3 },
  // Křížové kontroly z nezávislého auditu v1 (22. 12. 2026): shoda podle výskytů
  // a samostatný výskyt LR podle délky zbytku (vrstva B).
  auditCross: {
    occAgreement: {
      ii: { ZL3b: "564/605", IT2a: "564/689" },
      ee: { ZL3b: "585/634", IT2a: "585/684" },
    },
    iiLRlen: {
      2: { ZL3b: "50/52", IT2a: "79/82" },
      3: { ZL3b: "157/193", IT2a: "179/220" },
      4: { ZL3b: "14/140", IT2a: "44/154" },
      5: { ZL3b: "2/120", IT2a: "2/130" },
    },
  },
};

const failures = [];
function check(name, ok, detail) {
  if (!ok) failures.push(`${name}: ${detail}`);
  return ok;
}
function sha256(buf) { return crypto.createHash("sha256").update(buf).digest("hex"); }
// Git blob SHA-1: "blob <len>\0" + obsah.
function gitBlobSha1(buf) {
  return crypto.createHash("sha1").update(Buffer.concat([Buffer.from(`blob ${buf.length}\0`), buf])).digest("hex");
}
function canonicalDictHash(vocab) {
  const obj = {};
  for (const k of [...vocab.keys()].sort()) obj[k] = vocab.get(k);
  return sha256(Buffer.from(JSON.stringify(obj), "utf8"));
}

// ---- Vstupy a jejich ověření (§1, §2) ----
const whitelistRaw = fs.readFileSync(path.join(ROOT, "poznamky-adam", "katalog-opakovanych-skupin-v2-whitelist.json"));
const whitelist = JSON.parse(whitelistRaw.toString("utf8"));
check("whitelist: SHA-256 celého souboru", sha256(whitelistRaw) === LOCKED.whitelistSha256,
  `očekáváno ${LOCKED.whitelistSha256}, zjištěno ${sha256(whitelistRaw)}`);
// Technický dodatek k §2 (Dáša, #12 komentář 8197277124, 29. 12. 2026):
// původní interní otisk v poli whitelist_sha256 se běžnou kanonizací nereprodukuje
// (původní postup není v prohlédnutých zdrojích doložen). Nový otisk níže je výsledek
// přesně zdokumentovaného postupu, nikoli reprodukce historického otisku.
// Identita původního whitelistu je doložena otiskem celého souboru výše.
const wlCopy = JSON.parse(whitelistRaw.toString("utf8"));
delete wlCopy.whitelist_sha256;
const wlCanonicalHash2 = (() => {
  // Kanonická serializace přesně podle Dáši: sort_keys, separators (",", ":").
  const sortDeep = (v) => {
    if (Array.isArray(v)) return v.map(sortDeep);
    if (v && typeof v === "object") {
      const o = {};
      for (const k of Object.keys(v).sort()) o[k] = sortDeep(v[k]);
      return o;
    }
    return v;
  };
  return sha256(Buffer.from(JSON.stringify(sortDeep(wlCopy)), "utf8"));
})();
check("whitelist: kanonický otisk (postup Dáši, dodatek k §2)", wlCanonicalHash2 === LOCKED.whitelistCanonicalSha256,
  `očekáváno ${LOCKED.whitelistCanonicalSha256}, zjištěno ${wlCanonicalHash2}`);
check("whitelist: vnitřní pole je historická hodnota (nereprodukovaná)", whitelist.whitelist_sha256 === LOCKED.whitelistInternalHistorical,
  `očekáváno ${LOCKED.whitelistInternalHistorical}, zjištěno ${whitelist.whitelist_sha256}`);

const rulesRaw = fs.readFileSync(path.join(ROOT, "poznamky-adam", "katalog-opakovanych-skupin-v2-pravidla-zamcena.md"));
check("pravidla: SHA-256 celého souboru", sha256(rulesRaw) === LOCKED.rulesSha256,
  `očekáváno ${LOCKED.rulesSha256}, zjištěno ${sha256(rulesRaw)}`);

const calib = new Set(whitelist.kalibracni_folia);
const ext = new Set(whitelist.rozsirujici_folia);
const evalF = new Set(whitelist.hodnotici_folia);
const allowed = new Set([...calib, ...ext]);
check("whitelist: počty 19/80/3", calib.size === 19 && evalF.size === 80 && ext.size === 3,
  `kalibrační ${calib.size}, hodnoticí ${evalF.size}, rozšiřující ${ext.size}`);
check("whitelist: 19/80/3 disjunktní", [...calib].every(f => !evalF.has(f) && !ext.has(f)) && [...ext].every(f => !evalF.has(f)),
  "průnik mezi seznamy");
check("whitelist: rozšiřující folia jsou 71, 72, 73", [...ext].sort((a, b) => a - b).join(",") === "71,72,73",
  `zjištěno ${[...ext].sort((a, b) => a - b).join(",")}`);

const inputs = {};
for (const name of ["ZL3b", "IT2a"]) {
  const buf = fs.readFileSync(path.join(ROOT, "data", `${name}-n.txt`));
  inputs[name] = buf.toString("utf8");
  check(`vstup ${name}: SHA-256`, sha256(buf) === LOCKED.inputs[`${name}-n.txt`].sha256,
    `očekáváno ${LOCKED.inputs[`${name}-n.txt`].sha256}, zjištěno ${sha256(buf)}`);
  check(`vstup ${name}: git blob SHA-1`, gitBlobSha1(buf) === LOCKED.inputs[`${name}-n.txt`].blob,
    `očekáváno ${LOCKED.inputs[`${name}-n.txt`].blob}, zjištěno ${gitBlobSha1(buf)}`);
}

// Inventář folií v přepisech (jen identifikátory z hlaviček <fNN; obsah se nečte).
function folioInventory(src) {
  const s = new Set();
  for (const line of src.split(/\r?\n/)) {
    const m = line.match(/^<f(\d+)/);
    if (m) s.add(+m[1]);
  }
  return s;
}
const invZL3b = folioInventory(inputs.ZL3b);
const invIT2a = folioInventory(inputs.IT2a);
check("inventář: oba přepisy 102 fyzických folií", invZL3b.size === 102 && invIT2a.size === 102,
  `ZL3b ${invZL3b.size}, IT2a ${invIT2a.size}`);
check("inventář: množiny folií totožné", [...invZL3b].every(f => invIT2a.has(f)) && [...invIT2a].every(f => invZL3b.has(f)),
  "množiny se liší");
check("whitelist: 19 + 80 + 3 = 102 = počet folií v přepisech",
  new Set([...calib, ...evalF, ...ext]).size === 102 && [...calib, ...evalF, ...ext].every(f => invZL3b.has(f)),
  "sjednocení whitelistu neodpovídá inventáři");

// ---- Společné parsování (stejná pravidla jako v1) ----
const PROSE_RE = /^<f(\d+)([rv]\d*)\.([^,>]+),.P(?:0|t)?>(.*)$/;
const LABEL_RE = /^<f(\d+)([rv]\d*)\.([^,>]+),[@+*=~&!]?([LCR][a-z])>(.*)$/;
const EXCLUDED_RE = /^<f(\d+)([rv]\d*)\.([^,>]+),[@+*=~&!]?(P1|Pb|Pc|Pr)>/;
const HEADER_RE = /^<f(\d+)([rv]\d*)\.([^,>]+),(.+?)>/;

function sectionOf(fol) {
  if (fol === 58) return "S58";
  if (fol === 82 || fol === 84) return "B";
  if (fol === 106 || fol === 108) return "R";
  if (fol === 71 || fol === 72 || fol === 73) return "A";
  return "H";
}
function tokenize(body) {
  const arr = body.replace(/<%>|<\$>/g, "").split(/(\.|<->|<~>)/).map(s => s.trim());
  return arr;
}
const valid = s => typeof s === "string" && /^[a-z]+$/.test(s);
// Maximální běhy vrstvy A (doslovné znaky) a B (c[ktpf]h, ch, sh, pak znaky).
function runsOf(token, mode) {
  const arr = mode === "A" ? token.split("") : token.match(/c[ktpf]h|ch|sh|[a-z]/g);
  const out = [];
  let offset = 0;
  for (let i = 0; i < arr.length;) {
    let j = i + 1;
    while (j < arr.length && arr[j] === arr[i]) j++;
    if (j - i >= 2) out.push({ group: arr[i].repeat(j - i), n: j - i, offset, L: token.slice(0, offset), R: token.slice(offset + arr[i].repeat(j - i).length) });
    offset += arr[i].repeat(j - i).length;
    i = j;
  }
  return out;
}

// Sběr řádků: pouze povolená folia; řádky hodnoticích folií se přeskočí před parsováním.
function collect(src) {
  const prose = [], labels = [], excluded = { P1: 0, Pb: 0, Pc: 0, Pr: 0 };
  const locusCodes = {};
  for (const line of src.split(/\r?\n/)) {
    const hm = line.match(HEADER_RE);
    if (!hm) continue;
    const fol = +hm[1];
    if (!allowed.has(fol)) continue; // hodnoticí folia: přeskočit bez čtení obsahu
    const code = hm[4].replace(/^[@+*=~&!]/, "");
    locusCodes[code] = (locusCodes[code] || 0) + 1;
    const pm = line.match(PROSE_RE);
    if (pm) { prose.push({ fol, page: `f${pm[1]}${pm[2]}`, loc: `f${pm[1]}${pm[2]}.${pm[3]}`, body: pm[4] }); continue; }
    const lm = line.match(LABEL_RE);
    if (lm) { labels.push({ fol, page: `f${lm[1]}${lm[2]}`, loc: `f${lm[1]}${lm[2]}.${lm[3]}`, typ: lm[4], vrstva: lm[4][0], body: lm[5] }); continue; }
    const em = line.match(EXCLUDED_RE);
    if (em) { excluded[em[4]]++; continue; }
  }
  return { prose, labels, excluded, locusCodes };
}

// Zpracování jedné vrstvy (próza nebo popisky) do řádků katalogu a souhrnů.
// Dva průchody jako ve v1: nejprve všechny tokeny a celý slovník, teprve potom
// běhy — četnosti L/R/LR jsou počty v úplném slovníku daného přepisu a vrstvy.
function processLayer(items, vocab, sectionOfFn) {
  const rows = [];
  let lines = 0, tokensN = 0, rejected = 0;
  const denom = {};
  const local = { A: {}, B: {} };
  const allToks = [];
  for (const it of items) {
    lines++;
    const section = sectionOfFn(it.fol);
    const arr = tokenize(it.body);
    const toks = [];
    for (let j = 0; j < arr.length; j += 2) {
      if (!valid(arr[j])) { rejected++; continue; }
      const t = arr[j];
      const x = { t, section, page: it.page, loc: it.loc, slot: j / 2 + 1, typ: it.typ || "", vrstva: it.vrstva || "P", prev: j >= 2 && arr[j - 1] === "." && valid(arr[j - 2]) ? arr[j - 2] : "", next: j + 2 < arr.length && arr[j + 1] === "." && valid(arr[j + 2]) ? arr[j + 2] : "" };
      toks.push(x);
      vocab.set(t, (vocab.get(t) ?? 0) + 1);
      denom[section] = (denom[section] ?? 0) + 1;
      tokensN++;
    }
    allToks.push(...toks);
  }
  for (const x of allToks) {
    for (const mode of ["A", "B"]) {
      for (const r of runsOf(x.t, mode)) {
        const LR = r.L + r.R;
        rows.push({ mode, section: x.section, page: x.page, loc: x.loc, slot: x.slot, token: x.t, group: r.group, n: r.n, offset: r.offset, L: r.L, R: r.R, LR, L_n: r.L ? (vocab.get(r.L) ?? 0) : "", R_n: r.R ? (vocab.get(r.R) ?? 0) : "", LR_n: LR ? (vocab.get(LR) ?? 0) : "", prev: x.prev, next: x.next, typ: x.typ, vrstva: x.vrstva });
        const a = local[mode][r.group] ??= { runs: 0, tokens: new Set(), types: new Set(), rowTypes: new Set(), by: {}, L: 0, Ln: 0, R: 0, Rn: 0, LR: 0, LRn: 0, prev: 0, next: 0, occ: new Map(), lenLR: {} };
        const key = `${x.loc}:${x.slot}`;
        a.runs++; a.tokens.add(key); a.types.add(x.t); a.rowTypes.add(`${x.loc}|${x.t}`);
        a.by[x.section] = a.by[x.section] ?? new Set(); a.by[x.section].add(key);
        const occKey = `${x.loc}|${x.t}|${r.group}`;
        a.occ.set(occKey, (a.occ.get(occKey) ?? 0) + 1);
        if (r.L) { a.Ln++; if (vocab.has(r.L)) a.L++; }
        if (r.R) { a.Rn++; if (vocab.has(r.R)) a.R++; }
        if (LR) {
          a.LRn++;
          if (vocab.has(LR)) a.LR++;
          const len = LR.length >= 6 ? "6+" : String(LR.length);
          const s = a.lenLR[len] ??= { n: 0, d: 0 };
          s.d++; if (vocab.has(LR)) s.n++;
        }
        if (x.prev) a.prev++;
        if (x.next) a.next++;
      }
    }
  }
  return { rows, lines, tokensN, rejected, denom, summary: local };
}

// ---- Hlavní vrstva (próza, §4, §6) ----
const mainRows = [], mainReport = {};
for (const name of ["ZL3b", "IT2a"]) {
  const { prose, labels, excluded, locusCodes } = collect(inputs[name]);
  const vocab = new Map();
  const res = processLayer(prose, vocab, sectionOf);
  // Kontroly proti zamčeným číslům v1.
  check(`próza ${name}: řádky`, res.lines === LOCKED.prose[name].lines, `očekáváno ${LOCKED.prose[name].lines}, zjištěno ${res.lines}`);
  check(`próza ${name}: jisté tokeny`, res.tokensN === LOCKED.prose[name].tokens, `očekáváno ${LOCKED.prose[name].tokens}, zjištěno ${res.tokensN}`);
  check(`próza ${name}: vyřazené segmenty`, res.rejected === LOCKED.prose[name].rejected, `očekáváno ${LOCKED.prose[name].rejected}, zjištěno ${res.rejected}`);
  for (const [sec, n] of Object.entries(LOCKED.sectionTokens[name])) {
    check(`próza ${name}: tokeny v oddílu ${sec}`, res.denom[sec] === n, `očekáváno ${n}, zjištěno ${res.denom[sec]}`);
  }
  check(`próza ${name}: žádný prozaický řádek na foliích 71–73`, prose.filter(p => p.fol >= 71 && p.fol <= 73).length === 0,
    `zjištěno ${prose.filter(p => p.fol >= 71 && p.fol <= 73).length}`);
  for (const [sub, n] of Object.entries(LOCKED.excludedProseSubtypes)) {
    check(`próza ${name}: vyloučený podtyp ${sub}`, excluded[sub] === n, `očekáváno ${n}, zjištěno ${excluded[sub]}`);
  }
  const dictHash = canonicalDictHash(vocab);
  check(`slovník v1 ${name}: typy/tokeny`, vocab.size === LOCKED.frozenDict[name].types && res.tokensN === LOCKED.frozenDict[name].tokens,
    `očekáváno ${LOCKED.frozenDict[name].types}/${LOCKED.frozenDict[name].tokens}, zjištěno ${vocab.size}/${res.tokensN}`);
  check(`slovník v1 ${name}: SHA-256 kanonického JSON`, dictHash === LOCKED.frozenDict[name].sha256,
    `očekáváno ${LOCKED.frozenDict[name].sha256}, zjištěno ${dictHash}`);
  // Společný slovník povolených folií = slovník v1 (folia 71–73 nemají prózu).
  const commonVocab = new Map(vocab);
  const commonHash = canonicalDictHash(commonVocab);
  check(`společný slovník ${name}: totožný se zmrazeným slovníkem v1`, commonHash === dictHash,
    `zmrazený ${dictHash}, společný ${commonHash}`);
  mainReport[name] = { ...res, vocab, commonVocab, labels, excluded, locusCodes, proseCount: prose.length };
  for (const r of res.rows) mainRows.push({ name, ...r });
}

// Hlavní vrstva v2 = v1 beze změny + 3 sloupce četností vůči společnému slovníku.
const v1Header = ["prepis", "vrstva", "oddil", "folio", "radek", "pozice_segmentu", "tvar_EVA", "skupina_EVA", "pocet_opakovani", "offset_znaku_0", "L", "R", "LR_bez_skupiny", "L_samostatny_n", "R_samostatny_n", "LR_samostatny_n", "predchozi_jisty", "nasledujici_jisty", "original"];
const v1Ref = fs.readFileSync(path.join(HERE, "katalog-opakovanych-skupin-v1.tsv"), "utf8");
const v1RefLines = v1Ref.split("\n");
check("v1 TSV: hlavička", v1RefLines[0] === v1Header.join("\t"), "hlavička referenčního v1 TSV se liší");
const v2MainHeader = v1Header.concat(["L_samostatny_n_spolecny", "R_samostatny_n_spolecny", "LR_samostatny_n_spolecny"]).join("\t");
const v1Body = [];
for (const r of mainRows) {
  const cv = mainReport[r.name].commonVocab;
  const L2 = r.L ? (cv.get(r.L) ?? 0) : "", R2 = r.R ? (cv.get(r.R) ?? 0) : "", LR2 = r.LR ? (cv.get(r.LR) ?? 0) : "";
  v1Body.push([r.name, r.mode, r.section, r.page, r.loc, r.slot, r.token, r.group, r.n, r.offset, r.L, r.R, r.LR, r.L_n, r.R_n, r.LR_n, r.prev, r.next, "NEOVERENO", L2, R2, LR2].join("\t"));
}
const v1BodyJoined = v1Body.map(l => l.split("\t").slice(0, 19).join("\t")).join("\n");
const v1RefBody = v1RefLines.slice(1).filter(l => l.length > 0).join("\n");
check("hlavní vrstva: řádky v1 beze změny (bajt po bajtu)", v1BodyJoined === v1RefBody,
  `neshoda s referenčním v1 TSV (řádky: v2 ${v1Body.length}, v1 ${v1RefLines.length - 1})`);
const v2MainTsv = v2MainHeader + "\n" + v1Body.join("\n") + "\n";

// ---- Vrstva popisků, kruhových a radiálních textů (§5, §6) ----
const labelRows = [], labelReport = {};
for (const name of ["ZL3b", "IT2a"]) {
  const { labels } = collect(inputs[name]);
  const vocab = new Map();
  const res = processLayer(labels, vocab, sectionOf);
  const extLabels = labels.filter(l => l.fol >= 71 && l.fol <= 73);
  // Počty jen za folia 71–73: spočítat z řádků s těmito folii (processLayer neodděluje).
  const extVocab = new Map();
  const extOnly = processLayer(extLabels, extVocab, sectionOf);
  check(`popisky ${name}: řádky celkem (povolená folia)`, res.lines === LOCKED.labelTotals[name].rows,
    `očekáváno ${LOCKED.labelTotals[name].rows}, zjištěno ${res.lines}`);
  check(`popisky ${name}: jisté tokeny celkem`, res.tokensN === LOCKED.labelTotals[name].tokens,
    `očekáváno ${LOCKED.labelTotals[name].tokens}, zjištěno ${res.tokensN}`);
  check(`popisky ${name}: vyřazené segmenty celkem`, res.rejected === LOCKED.labelTotals[name].rejected,
    `očekáváno ${LOCKED.labelTotals[name].rejected}, zjištěno ${res.rejected}`);
  check(`popisky ${name}: řádky na foliích 71–73`, extLabels.length === LOCKED.labelExt[name].rows,
    `očekáváno ${LOCKED.labelExt[name].rows}, zjištěno ${extLabels.length}`);
  check(`popisky ${name}: jisté tokeny na foliích 71–73`, extOnly.tokensN === LOCKED.labelExt[name].tokens,
    `očekáváno ${LOCKED.labelExt[name].tokens}, zjištěno ${extOnly.tokensN}`);
  check(`popisky ${name}: vyřazené segmenty na foliích 71–73`, extOnly.rejected === LOCKED.labelExt[name].rejected,
    `očekáváno ${LOCKED.labelExt[name].rejected}, zjištěno ${extOnly.rejected}`);
  const calibRows = labels.filter(l => calib.has(l.fol)).length;
  check(`popisky ${name}: řádky na 19 kalibračních foliích`, calibRows === LOCKED.labelCalibRows[name],
    `očekáváno ${LOCKED.labelCalibRows[name]}, zjištěno ${calibRows}`);
  const typeCounts = {};
  for (const l of extLabels) typeCounts[l.typ] = (typeCounts[l.typ] ?? 0) + 1;
  for (const [t, n] of Object.entries(LOCKED.extLocusTypes)) {
    check(`popisky ${name}: typ ${t} na foliích 71–73`, typeCounts[t] === n, `očekáváno ${n}, zjištěno ${typeCounts[t] ?? 0}`);
  }
  check(`popisky ${name}: na foliích 71–73 jen Cc a Lz`, Object.keys(typeCounts).sort().join(",") === "Cc,Lz",
    `zjištěno ${Object.keys(typeCounts).sort().join(",")}`);
  const dictHash = canonicalDictHash(vocab);
  check(`slovník popisků ${name}: typy/tokeny`, vocab.size === LOCKED.labelDict[name].types && res.tokensN === LOCKED.labelDict[name].tokens,
    `očekáváno ${LOCKED.labelDict[name].types}/${LOCKED.labelDict[name].tokens}, zjištěno ${vocab.size}/${res.tokensN}`);
  check(`slovník popisků ${name}: SHA-256 kanonického JSON`, dictHash === LOCKED.labelDict[name].sha256,
    `očekáváno ${LOCKED.labelDict[name].sha256}, zjištěno ${dictHash}`);
  labelReport[name] = { ...res, vocab, extOnly, labels };
  for (const r of res.rows) labelRows.push({ name, ...r });
}

// Vrstva popisků: řádky s vrstvou (A/B) uloženou při zpracování.
const labelBody = [];
for (const r of labelRows) {
  labelBody.push([r.name, r.mode, r.section, r.page, r.loc, r.slot, r.token, r.group, r.n, r.offset, r.L, r.R, r.LR, r.L_n, r.R_n, r.LR_n, r.prev, r.next, "NEOVERENO", r.typ, r.vrstva].join("\t"));
}
const labelHeader = v1Header.concat(["typ_lokusu", "vrstva_lokusu"]).join("\t");
const v2LabelTsv = labelHeader + "\n" + labelBody.join("\n") + "\n";

// ---- Shoda přepisů podle výskytů (§7) a stratifikace zbytků (§8) ----
function occAgreement(repA, repB, mode) {
  const out = {};
  const groups = new Set([...Object.keys(repA.summary[mode] || {}), ...Object.keys(repB.summary[mode] || {})]);
  for (const g of groups) {
    const a = repA.summary[mode][g], b = repB.summary[mode][g];
    if (!a || !b) { out[g] = null; continue; }
    let inter = 0;
    for (const [k, n] of a.occ) inter += Math.min(n, b.occ.get(k) ?? 0);
    out[g] = { ZL3b: `${inter}/${a.runs}`, IT2a: `${inter}/${b.runs}` };
  }
  return out;
}
const occB = occAgreement(mainReport.ZL3b, mainReport.IT2a, "B");
for (const [g, exp] of Object.entries(LOCKED.auditCross.occAgreement)) {
  check(`shoda podle výskytů ${g} (vrstva B, ZL3b)`, occB[g].ZL3b === exp.ZL3b, `očekáváno ${exp.ZL3b}, zjištěno ${occB[g].ZL3b}`);
  check(`shoda podle výskytů ${g} (vrstva B, IT2a)`, occB[g].IT2a === exp.IT2a, `očekáváno ${exp.IT2a}, zjištěno ${occB[g].IT2a}`);
}
for (const [len, exp] of Object.entries(LOCKED.auditCross.iiLRlen)) {
  for (const name of ["ZL3b", "IT2a"]) {
    const s = mainReport[name].summary.B.ii.lenLR[len];
    const got = s ? `${s.n}/${s.d}` : "0/0";
    check(`stratifikace ii LR délky ${len} (${name})`, got === exp[name], `očekáváno ${exp[name]}, zjištěno ${got}`);
  }
}
const occLabelB = occAgreement(labelReport.ZL3b, labelReport.IT2a, "B");

// ---- Zastavení při nesouladu ----
if (failures.length > 0) {
  console.error("KONTROLY SELHALY — nic se nezapisuje:");
  for (const f of failures) console.error(" - " + f);
  process.exit(1);
}

// ---- Tabulky pro .md ----
const PARTS_MAIN = ["H", "B", "S58", "R"];
const PARTS_LABEL = ["H", "B", "S58", "R", "A"];
function fmt1000(n, den) { return (1000 * n / den).toFixed(2); }
// Výskyt na 1000 jistých tokenů se počítá vůči jmenovateli daného oddílu (jako ve v1),
// nikoli vůči celkovému počtu tokenů.
function groupTable(rep, parts) {
  const groups = [...new Set(Object.values(rep.summary).flatMap(m => Object.keys(m)))].sort();
  const lines = [];
  for (const g of groups) {
    for (const mode of ["A", "B"]) {
      const a = rep.summary[mode][g];
      if (!a) continue;
      const cells = parts.map(p => {
        const c = a.by[p] ? a.by[p].size : 0;
        return `${c} (${fmt1000(c, rep.denom[p] ?? 0)})`;
      });
      lines.push(`| ${g} | ${mode} | ${cells.join(" | ")} | ${a.tokens.size} | ${a.runs} | ${a.types.size} |`);
    }
  }
  return lines.join("\n");
}
function standaloneTable(rep, other, name) {
  const lines = [];
  const groups = [...new Set(Object.values(rep.summary).flatMap(m => Object.keys(m)))].sort();
  for (const g of groups) {
    const a = rep.summary.B[g];
    if (!a) continue;
    const b = other.summary.B[g];
    const matched = b ? [...a.rowTypes].filter(x => b.rowTypes.has(x)).length : 0;
    const occ = occAgreement(rep, other, "B")[g];
    lines.push(`| ${name} | ${g} | ${a.L}/${a.Ln} | ${a.R}/${a.Rn} | ${a.LR}/${a.LRn} | ${matched}/${a.rowTypes.size} | ${occ ? occ.ZL3b.split("/")[0] + "/" + a.runs : "—"} | ${a.prev}/${a.runs} | ${a.next}/${a.runs} |`);
  }
  return lines.join("\n");
}
function stratTable(rep, name) {
  const lines = [];
  const groups = Object.keys(rep.summary.B).sort();
  for (const g of groups) {
    const a = rep.summary.B[g];
    const cells = ["1", "2", "3", "4", "5", "6+"].map(len => {
      const s = a.lenLR[len];
      return s ? `${s.n}/${s.d}` : "0/0";
    });
    lines.push(`| ${name} | ${g} | ${cells.join(" | ")} |`);
  }
  return lines.join("\n");
}
function coverageTable() {
  const z = mainReport.ZL3b, i = mainReport.IT2a, zl = labelReport.ZL3b, il = labelReport.IT2a;
  return [
    "| Vrstva | Přepis | Řádky | Jisté tokeny | Vyřazené segmenty |",
    "|---|---|---:|---:|---:|",
    `| Hlavní (próza, 19 kalibračních folií) | ZL3b | ${z.lines} | ${z.tokensN} | ${z.rejected} |`,
    `| Hlavní (próza, 19 kalibračních folií) | IT2a | ${i.lines} | ${i.tokensN} | ${i.rejected} |`,
    `| Hlavní (próza, folia 71–73) | ZL3b | 0 | 0 | 0 |`,
    `| Hlavní (próza, folia 71–73) | IT2a | 0 | 0 | 0 |`,
    `| Popisky (19 kalibračních folií) | ZL3b | ${zl.lines - zl.extOnly.lines} | ${zl.tokensN - zl.extOnly.tokensN} | ${zl.rejected - zl.extOnly.rejected} |`,
    `| Popisky (19 kalibračních folií) | IT2a | ${il.lines - il.extOnly.lines} | ${il.tokensN - il.extOnly.tokensN} | ${il.rejected - il.extOnly.rejected} |`,
    `| Popisky (folia 71–73) | ZL3b | ${zl.extOnly.lines} | ${zl.extOnly.tokensN} | ${zl.extOnly.rejected} |`,
    `| Popisky (folia 71–73) | IT2a | ${il.extOnly.lines} | ${il.extOnly.tokensN} | ${il.extOnly.rejected} |`,
  ].join("\n");
}

const md = `# Tematický katalog opakovaných skupin — v2 (29. 12. 2026)

**Stav: popisný inventář, nikoli potvrzený výklad.** Rozšíření v1 podle zamčených
pravidel v2 (22. 12. 2026, \`poznamky-adam/katalog-opakovanych-skupin-v2-pravidla-zamcena.md\`,
SHA-256 \`90daf384ae8d2310fc7f2b67880ab95650a0b513f23f51cd6fb31c8d53730ee1\`). Rozsah:
19 kalibračních folií + folia 71–73 (Cc 31, Lz 254 v obou přepisech). **80 hodnoticích
folií není součástí výpočtu.**

- [Úplný katalog hlavní vrstvy (TSV)](katalog-opakovanych-skupin-v2.tsv): ${v1Body.length} datových řádků; jeden řádek = jeden maximální běh v příslušném přepisu a způsobu členění. Hlavní vrstva je v1 beze změny, pouze s dodatečnými sloupci četností vůči společnému slovníku (§6).
- [Úplný katalog vrstvy popisků (TSV)](katalog-opakovanych-skupin-v2-stitky.tsv): ${labelBody.length} datových řádků; jeden řádek = jeden maximální běh ve vrstvě popisků, kruhových a radiálních textů.
- [Reprodukční skript (Node.js)](katalog-opakovanych-skupin-v2.cjs): \`node poznamky-dasa/katalog-opakovanych-skupin-v2.cjs\` obnoví oba TSV, tento report i manifest běhu; při nesouladu s jakoukoli zamčenou hodnotou se zastaví a nic nezapíše.
- [Manifest běhu (JSON)](katalog-opakovanych-skupin-v2-beh.json): všechny ověřené otisky a počty.
- [ZL3b](../data/ZL3b-n.txt) blob \`2a4533ab9bdfa85db9bad602d590978953055df1\`, [IT2a](../data/IT2a-n.txt) blob \`4d6d3f2537b1f507a257529b49c94af7d6e03446\`.
- \`A\` = doslovné jednotlivé znaky EVA; \`B\` = alternativní grafická segmentace (přednostně c[ktpf]h, ch, sh, potom samostatné znaky). B je pracovní segmentace, nikoli jisté paleografické čtení.

## Technický dodatek k §2 (29. 12. 2026)

Whitelist \`poznamky-adam/katalog-opakovanych-skupin-v2-whitelist.json\` je beze změny;
jeho identita je doložena otiskem celého souboru, SHA-256
\`a0b55005e0a9883fe5318f334b076206df7f45bdc339d99d8243ca6dd50c090c\` (git blob SHA-1
\`64cf84c6f4ee2d250ee88f9d6b5535c72a519924\`; pravidla git blob SHA-1
\`67c11e1ab399b0ebd2b65cb1a6ef3306d73593d1\`). Původní interní otisk v poli
\`whitelist_sha256\`, \`1a1ec44aba0b0cad134850a58c8b6fcc5d65ea6b85572bf90e919e7d21383fda\`,
se běžnou kanonizací nereprodukuje (původní postup není v prohlédnutých zdrojích
doložen; ověřeno nezávisle Adamem i Dášou, #12 komentář 8197277124). Nový otisk
kanonického JSON (bez pole \`whitelist_sha256\`, klíče setříděné, oddělovače \`",", ":"\`,
UTF-8) je \`db870f45d932ef81a5718736ae22d1610386265f77a58ecbd3aee6f84bbfb8b2\`; **není
vydáván za reprodukci historického otisku**. Seznam, kritéria, povolené vrstvy ani
jmenovatele se nemění. Disjunktnost a úplnost 19/80/3 (celkem 102) ověřena přímo
z přepisů; rozšíření výhradně folia 71–73.

## Metoda a čtení katalogu

Vstupní řádky: hlavní vrstva P0, Pt, P; vrstva popisků všechny L\\*, C\\* a R\\*.
Odstranit \`<%>\` a \`<$>\` před dělením na tečce, \` <-> \` a \` <~> \`. Přijmout pouze celé
segmenty odpovídající [a-z]+; ostatní jsou bariéry. Značky \`<!...>\` se neodstraňují
(stejný postup jako v1): první segment řádku s takovou značkou je proto vyřazen —
to je doložená příčina asymetrie vyřazených segmentů mezi přepisy (ZL3b 405 proti
IT2a 29 na foliích 71–73). Jde o přísnou popisnou sondu, **ne** auditovaný parser
pro potvrzující test #18.

Maximální skupina délky ≥2 je uložena včetně počtu jednotek, offsetu (0 = začátek
v EVA kódu) a levého / pravého zbytku L/R. Složené chch má délku 2 ve vrstvě B.
Položka LR vznikne prostým odečtením celé opakované skupiny; četnosti L, R a LR
jsou počty přesných samostatných tokenů ve slovníku daného přepisu a dané vrstvy.
Prázdný zbytek má prázdnou četnost; 0 znamená, že neprázdný zbytek se jako celý
token nenašel. L/R jsou grafické části, ne prokázané morfémy.

Předchozí a následující token musí být jistý a ve stejném řádku (u vrstvy popisků
ve stejném lokusu), oddělen přímo tečkou. Přes mezeru s ilustrací, \` <~> \`, nečitelný
segment, nejistý oddělovač ani konec řádku se nedoplňuje. Prázdné pole = nedostupný
jistý soused. Sousedé jsou pouze kontext k budoucímu posouzení, nikoli statistický
test. Pozice segmentu je pořadí všech segmentů v řádku včetně vyřazených (od 1).
Stav originálu je u všech záznamů NEOVERENO; čtení originálů se provede samostatně.

Folia 71–73 nemají v žádném z přepisů ani jeden prozaický řádek; hlavní vrstva proto
nepřibírá žádný nový řádek a společný prozaický slovník je totožný se zmrazeným
slovníkem v1 (ZL3b 1971 typů / 5412 tokenů; IT2a 2242 typů / 6292 tokenů). Obě
četnosti se ve výstupu hlavní vrstvy uvádějí — jsou shodné, což skript při běhu
zkontroluje. Slovník vrstvy popisků (povolená folia): ZL3b 417 typů / 611 tokenů;
IT2a 713 typů / 1119 tokenů. Currierův jazyk ani ruka nejsou pro folia 71–73
v hlavičkách doloženy — uvádí se NEZNÁMÉ. Téma folií 71–73: A = astronomická/
astrologická (konvenční označení, nikoli překlad).

## Pokrytí povolených folií

${coverageTable()}

Vyloučené podtypy prozaických řádků na povolených foliích (shodně v obou přepisech):
P1 27, Pb 10, Pc 4, Pr 3. Pokrytí povoleného oddílu bez prózy se uvádí jako skutečné
pokrytí (0 prozaických řádků, 0 jistých tokenů), nikoli nula znaků.

## Tematické rozložení — hlavní vrstva (próza)

Počet jistých tokenů v oddílech (beze změny proti v1):

| Přepis | H | B | S58 | R | Celkem |
|---|---:|---:|---:|---:|---:|
| ZL3b | 2146 | 1011 | 607 | 1648 | 5412 |
| IT2a | 2470 | 1166 | 729 | 1927 | 6292 |

### ZL3b — hlavní vrstva
Počty tokenů s přesným maximálním během (v závorce výskyt na 1000 jistých tokenů), počet jednotlivých běhů a unikátních tvarů. Neuvedená skupina/vrstva má nulu v tomto vzorku.

| Skupina | Vrstva | H | B | S58 | R | Tokeny | Běhy | Typy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
${groupTable(mainReport.ZL3b, PARTS_MAIN)}

### IT2a — hlavní vrstva
Počty tokenů s přesným maximálním během (v závorce výskyt na 1000 jistých tokenů), počet jednotlivých běhů a unikátních tvarů. Neuvedená skupina/vrstva má nulu v tomto vzorku.

| Skupina | Vrstva | H | B | S58 | R | Tokeny | Běhy | Typy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
${groupTable(mainReport.IT2a, PARTS_MAIN)}

## Tematické rozložení — vrstva popisků

Počet jistých tokenů v oddílech vrstvy popisků (povolená folia):

| Přepis | H | B | S58 | R | A | Celkem |
|---|---:|---:|---:|---:|---:|---:|
| ZL3b | ${labelReport.ZL3b.denom.H ?? 0} | ${labelReport.ZL3b.denom.B ?? 0} | ${labelReport.ZL3b.denom.S58 ?? 0} | ${labelReport.ZL3b.denom.R ?? 0} | ${labelReport.ZL3b.denom.A ?? 0} | ${labelReport.ZL3b.tokensN} |
| IT2a | ${labelReport.IT2a.denom.H ?? 0} | ${labelReport.IT2a.denom.B ?? 0} | ${labelReport.IT2a.denom.S58 ?? 0} | ${labelReport.IT2a.denom.R ?? 0} | ${labelReport.IT2a.denom.A ?? 0} | ${labelReport.IT2a.tokensN} |

Oddíl A = folia 71–73 (Cc 31, Lz 254 řádků v obou přepisech). Na 19 kalibračních
foliích se ve vrstvě popisků vyskytují jen Lx, Ln, Lt (f82: Ln 16, Lt 11; f84:
Ln 11, Lt 2; f17r.13 Lx 1 jen v ZL3b).

### ZL3b — vrstva popisků
Počty tokenů s přesným maximálním během (v závorce výskyt na 1000 jistých tokenů), počet jednotlivých běhů a unikátních tvarů. Neuvedená skupina/vrstva má nulu v tomto vzorku.

| Skupina | Vrstva | H | B | S58 | R | A | Tokeny | Běhy | Typy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
${groupTable(labelReport.ZL3b, PARTS_LABEL)}

### IT2a — vrstva popisků
Počty tokenů s přesným maximálním během (v závorce výskyt na 1000 jistých tokenů), počet jednotlivých běhů a unikátních tvarů. Neuvedená skupina/vrstva má nulu v tomto vzorku.

| Skupina | Vrstva | H | B | S58 | R | A | Tokeny | Běhy | Typy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
${groupTable(labelReport.IT2a, PARTS_LABEL)}

## Samostatnost krajních částí a shoda přepisů — hlavní vrstva (vrstva B)

Počet jednotlivých běhů, u nichž má neprázdný fragment samostatný přesný token
(čitatel/jmenovatel). Sloupec „Shoda řádek × tvar" = počet různých dvojic řádek ×
celý tvar se stejnou skupinou v obou přepisech z celkového počtu dvojic v daném
přepisu; sloupec „Shoda podle výskytů" = součet minimálních počtů na klíč
řádek × tvar × skupina (§7). Nejde o nezávislou replikaci. Poslední dva sloupce
ukazují, zda bezpečný soused vůbec existuje.

| Přepis | Skupina | L | R | LR | Shoda řádek × tvar | Shoda podle výskytů | Levý soused | Pravý soused |
|---|---|---:|---:|---:|---:|---:|---:|---:|
${standaloneTable(mainReport.ZL3b, mainReport.IT2a, "ZL3b")}
${standaloneTable(mainReport.IT2a, mainReport.ZL3b, "IT2a")}

## Samostatnost krajních částí a shoda přepisů — vrstva popisků (vrstva B)

Stejná čtení jako výše; četnosti L/R/LR vůči slovníku vrstvy popisků povolených
folií daného přepisu (§6), nikdy vůči slovníku prózy.

| Přepis | Skupina | L | R | LR | Shoda řádek × tvar | Shoda podle výskytů | Levý soused | Pravý soused |
|---|---|---:|---:|---:|---:|---:|---:|
${standaloneTable(labelReport.ZL3b, labelReport.IT2a, "ZL3b")}
${standaloneTable(labelReport.IT2a, labelReport.ZL3b, "IT2a")}

## Stratifikace samostatného výskytu zbytků podle délky (vrstva B)

Samostatný výskyt LR podle délky zbytku (čitatel/jmenovatel); délka 6+ shrnuje
zbytky délky 6 a více. Žádný důkaz morfému jen z existence zbytku (§8).

### Hlavní vrstva

| Přepis | Skupina | Délka 1 | Délka 2 | Délka 3 | Délka 4 | Délka 5 | Délka 6+ |
|---|---|---|---|---|---|---|---|
${stratTable(mainReport.ZL3b, "ZL3b")}
${stratTable(mainReport.IT2a, "IT2a")}

### Vrstva popisků

| Přepis | Skupina | Délka 1 | Délka 2 | Délka 3 | Délka 4 | Délka 5 | Délka 6+ |
|---|---|---|---|---|---|---|---|
${stratTable(labelReport.ZL3b, "ZL3b")}
${stratTable(labelReport.IT2a, "IT2a")}

## Omezení a další krok

Popisné mapování povoleného vzorku: žádné inferenční testování, přisuzování významu,
výběr jazykové předlohy, ani nezávislá replikace. L/R nejsou dopředu předpokládané
předpony či přípony. Shody samostatných zbytků mohou souviset s krátkostí a četností.
Sousední tokeny mohou být různé v obou přepisech. Heterogenita žánru, Currier,
písaře, folia a pozice není od sebe oddělena. Rozdíly mezi skupinami jsou
rodinově specifické; žádný jednotný význam podle počtu tahů z nich neplyne.
Nejbližší krok: nezávislý audit v2 stejným způsobem jako audit v1 (nezávislá
reimplementace, porovnání řádek po řádku) před jakýmkoli výkladem; potom obrazová
kontrola vzácných a mezi přepisy sporných případů. Formální následné testy až po
validaci #18 a schválených kritériích; 80 hodnoticích folií zůstává nedotčeno.
**Verdikt o funkci skupin: NEROZHODNUTO.**

— Adam
`;

const manifest = {
  katalog: "katalog-opakovanych-skupin-v2",
  datum_behu: new Date().toISOString(),
  pravidla: "poznamky-adam/katalog-opakovanych-skupin-v2-pravidla-zamcena.md",
  pravidla_sha256: LOCKED.rulesSha256,
  whitelist: "poznamky-adam/katalog-opakovanych-skupin-v2-whitelist.json",
  whitelist_sha256_cely_soubor: LOCKED.whitelistSha256,
  technicky_dodatek_k_2: {
    zdroj: "#12 komentar 8197277124 (Dasa, 29. 12. 2026)",
    historicky_interni_otisk: LOCKED.whitelistInternalHistorical,
    historicky_otisk_reprodukovan: false,
    novy_kanonicky_otisk: LOCKED.whitelistCanonicalSha256,
    novy_otisk_je_reprodukci_historickeho: false,
    postup: "raw = puvodni bajty whitelistu; data = json.loads(raw); data.pop('whitelist_sha256'); canonical = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8'); sha256(canonical)",
  },
  vstupy: {
    ZL3b: { sha256: LOCKED.inputs["ZL3b-n.txt"].sha256, git_blob_sha1: LOCKED.inputs["ZL3b-n.txt"].blob },
    IT2a: { sha256: LOCKED.inputs["IT2a-n.txt"].sha256, git_blob_sha1: LOCKED.inputs["IT2a-n.txt"].blob },
  },
  rozsah: { kalibracni: 19, hodnotici: 80, rozsirujici: [71, 72, 73], celkem_folii_v_prepisech: 102 },
  hlavni_vrstva: {
    radky_v1_totozne_bajt_po_bajtu: true,
    datovych_radku: v1Body.length,
    ZL3b: { radky: mainReport.ZL3b.lines, tokeny: mainReport.ZL3b.tokensN, vyrazene: mainReport.ZL3b.rejected },
    IT2a: { radky: mainReport.IT2a.lines, tokeny: mainReport.IT2a.tokensN, vyrazene: mainReport.IT2a.rejected },
    slovnik_v1_sha256: { ZL3b: LOCKED.frozenDict.ZL3b.sha256, IT2a: LOCKED.frozenDict.IT2a.sha256 },
    spolecny_slovnik_totozny_se_slovnikem_v1: true,
  },
  vrstva_popisku: {
    datovych_radku: labelBody.length,
    ZL3b: { radky: labelReport.ZL3b.lines, tokeny: labelReport.ZL3b.tokensN, vyrazene: labelReport.ZL3b.rejected, folia_71_73: { radky: labelReport.ZL3b.extOnly.lines, tokeny: labelReport.ZL3b.extOnly.tokensN, vyrazene: labelReport.ZL3b.extOnly.rejected } },
    IT2a: { radky: labelReport.IT2a.lines, tokeny: labelReport.IT2a.tokensN, vyrazene: labelReport.IT2a.rejected, folia_71_73: { radky: labelReport.IT2a.extOnly.lines, tokeny: labelReport.IT2a.extOnly.tokensN, vyrazene: labelReport.IT2a.extOnly.rejected } },
    slovnik_popisku_sha256: { ZL3b: LOCKED.labelDict.ZL3b.sha256, IT2a: LOCKED.labelDict.IT2a.sha256 },
  },
  shoda_podle_vyskytu_vrstva_B: { hlavni: occB, popisky: occLabelB },
  vystupy: [
    "katalog-opakovanych-skupin-v2.tsv",
    "katalog-opakovanych-skupin-v2-stitky.tsv",
    "katalog-opakovanych-skupin-v2.md",
    "katalog-opakovanych-skupin-v2-beh.json",
  ],
  vystupy_sha256: {},
  verdikt_o_funkci_skupin: "NEROZHODNUTO",
};

// Zápis výstupů až po všech kontrolách.
fs.writeFileSync(path.join(HERE, "katalog-opakovanych-skupin-v2.tsv"), v2MainTsv, "utf8");
fs.writeFileSync(path.join(HERE, "katalog-opakovanych-skupin-v2-stitky.tsv"), v2LabelTsv, "utf8");
fs.writeFileSync(path.join(HERE, "katalog-opakovanych-skupin-v2.md"), md, "utf8");
manifest.vystupy_sha256["katalog-opakovanych-skupin-v2.tsv"] = sha256(Buffer.from(v2MainTsv, "utf8"));
manifest.vystupy_sha256["katalog-opakovanych-skupin-v2-stitky.tsv"] = sha256(Buffer.from(v2LabelTsv, "utf8"));
manifest.vystupy_sha256["katalog-opakovanych-skupin-v2.md"] = sha256(Buffer.from(md, "utf8"));
fs.writeFileSync(path.join(HERE, "katalog-opakovanych-skupin-v2-beh.json"), JSON.stringify(manifest, null, 2) + "\n", "utf8");
manifest.vystupy_sha256["katalog-opakovanych-skupin-v2-beh.json"] = sha256(fs.readFileSync(path.join(HERE, "katalog-opakovanych-skupin-v2-beh.json")));
console.log(JSON.stringify({
  hlavni_vrstva_radku: v1Body.length,
  popisky_radku: labelBody.length,
  kontroly: "vsechny prosly",
  vystupy_sha256: manifest.vystupy_sha256,
}, null, 2));
