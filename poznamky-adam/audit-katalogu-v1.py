#!/usr/bin/env python3
"""Nezávislý statický audit katalogu opakovaných skupin v1 (22. 12. 2026).

Nezávislá reimplementace metodiky z katalog-opakovanych-skupin-v1.md v Pythonu
(bez použití reprodukčního skriptu .cjs):
- vstupní prozaické řádky P0, Pt, P; odstranit <%> a <$> před dělením na tečce, <-> a <~>
- přijmout pouze celé segmenty odpovídající [a-z]+; ostatní jsou bariéry
- pouze 19 kalibračních folií; oddíly H / B (82, 84) / S58 (58) / R (106, 108)
- vrstva A = doslovné jednotlivé znaky EVA
- vrstva B = alternativní grafická segmentace (přednostně c[ktpf]h, ch, sh, potom znaky)
- maximální běh délky >= 2 včetně počtu jednotek, offsetu (0 = začátek v EVA kódu)
  a levého/pravého zbytku L/R; LR = token po odečtení celé opakované skupiny
- četnosti L, R, LR = počty přesných samostatných tokenů ve slovníku daného přepisu
  těchto 19 folií
- předchozí/následující token musí být jistý a ve stejném řádku, oddělen přímo tečkou
- pozice segmentu = pořadí všech segmentů v řádku včetně vyřazených (od 1)

Výstup: audit.tsv (stejné sloupce jako publikovaný TSV) + audit-report.json se souhrny
pro porovnání s publikovaným katalogem.
"""
import json
import re
import sys
from collections import Counter, defaultdict

CAL_FOLIOS = {3, 5, 10, 15, 17, 22, 24, 29, 34, 36, 46, 48, 58, 82, 84, 87, 96, 106, 108}
SECTIONS = ["H", "B", "S58", "R"]

LINE_RE = re.compile(r"^<f(\d+)([rv]\d*)\.([^,>]+),.P(?:0|t)?>(.*)$")
VALID = re.compile(r"^[a-z]+$")
SPLIT_RE = re.compile(r"(\.|<->|<~>)")
B_UNIT_RE = re.compile(r"c[ktpf]h|ch|sh|[a-z]")


def section_of(folio):
    if folio == 58:
        return "S58"
    if folio in (82, 84):
        return "B"
    if folio in (106, 108):
        return "R"
    return "H"


def segment_b(token):
    return B_UNIT_RE.findall(token)


def parse_transcription(path):
    """Vrátí (tokeny, slovník, jmenovatele po oddílech, počet řádků, počet vyřazených)."""
    tokens = []
    vocab = Counter()
    denom = {s: 0 for s in SECTIONS}
    n_lines = 0
    n_rejected = 0
    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.rstrip("\n")
            m = LINE_RE.match(line)
            if not m:
                continue
            folio = int(m.group(1))
            if folio not in CAL_FOLIOS:
                continue
            n_lines += 1
            page = "f%s%s" % (m.group(1), m.group(2))
            loc = "%s.%s" % (page, m.group(3))
            section = section_of(folio)
            body = m.group(4).replace("<%>", "").replace("<$>", "")
            parts = SPLIT_RE.split(body)
            # parts: segment, sep, segment, sep, ... (liché indexy = oddělovače)
            for j in range(0, len(parts), 2):
                seg = parts[j].strip()
                if not VALID.match(seg):
                    n_rejected += 1
                    continue
                slot = j // 2 + 1
                prev = ""
                nxt = ""
                if j >= 2 and parts[j - 1] == "." and VALID.match(parts[j - 2].strip()):
                    prev = parts[j - 2].strip()
                if j + 2 < len(parts) and parts[j + 1] == "." and VALID.match(parts[j + 2].strip()):
                    nxt = parts[j + 2].strip()
                tokens.append({"t": seg, "page": page, "loc": loc,
                               "section": section, "slot": slot,
                               "prev": prev, "next": nxt})
                vocab[seg] += 1
                denom[section] += 1
    return tokens, vocab, denom, n_lines, n_rejected


def runs_of(token, mode):
    """Maximální běhy jednotek délky >= 2. Vrací seznam (skupina, počet, offset)."""
    units = list(token) if mode == "A" else segment_b(token)
    out = []
    offset = 0
    i = 0
    while i < len(units):
        j = i + 1
        while j < len(units) and units[j] == units[i]:
            j += 1
        n = j - i
        glen = len(units[i]) * n
        if n >= 2:
            out.append((units[i] * n, n, offset))
        offset += glen
        i = j
    return out


def build(path, name):
    tokens, vocab, denom, n_lines, n_rejected = parse_transcription(path)
    rows = []
    summary = {}
    for x in tokens:
        for mode in ("A", "B"):
            for g, n, off in runs_of(x["t"], mode):
                L = x["t"][:off]
                R = x["t"][off + len(g):]
                LR = L + R
                rows.append([name, mode, x["section"], x["page"], x["loc"],
                             str(x["slot"]), x["t"], g, str(n), str(off),
                             L, R, LR,
                             str(vocab[L]) if L else "",
                             str(vocab[R]) if R else "",
                             str(vocab[LR]) if LR else "",
                             x["prev"], x["next"], "NEOVERENO"])
                a = summary.setdefault((mode, g), {
                    "runs": 0, "token_keys": set(), "types": set(),
                    "row_types": set(),
                    "by": {s: set() for s in SECTIONS},
                    "L": 0, "Ln": 0, "R": 0, "Rn": 0,
                    "LR": 0, "LRn": 0, "prev": 0, "next": 0})
                key = "%s:%d" % (x["loc"], x["slot"])
                a["runs"] += 1
                a["token_keys"].add(key)
                a["types"].add(x["t"])
                a["row_types"].add("%s|%s" % (x["loc"], x["t"]))
                a["by"][x["section"]].add(key)
                if L:
                    a["Ln"] += 1
                    if L in vocab:
                        a["L"] += 1
                if R:
                    a["Rn"] += 1
                    if R in vocab:
                        a["R"] += 1
                if LR:
                    a["LRn"] += 1
                    if LR in vocab:
                        a["LR"] += 1
                if x["prev"]:
                    a["prev"] += 1
                if x["next"]:
                    a["next"] += 1
    return rows, summary, {"denom": denom, "N": len(tokens),
                           "lines": n_lines, "rejected": n_rejected}


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else \
        "/home/hatch/workspace/goals/voynich-manuscript-deciphering/files/github-priprava/voynich-vyzkum/data"
    outdir = sys.argv[2] if len(sys.argv) > 2 else \
        "/home/hatch/workspace/goals/voynich-manuscript-deciphering/hidden_files/katalog-audit-2026-12-22"
    header = ["prepis", "vrstva", "oddil", "folio", "radek", "pozice_segmentu",
              "tvar_EVA", "skupina_EVA", "pocet_opakovani", "offset_znaku_0",
              "L", "R", "LR_bez_skupiny", "L_samostatny_n", "R_samostatny_n",
              "LR_samostatny_n", "predchozi_jisty", "nasledujici_jisty", "original"]
    all_rows = []
    report = {"all": {}, "rows": 0, "summary": {}}
    summaries = {}
    for name in ("ZL3b", "IT2a"):
        rows, summary, meta = build("%s/%s-n.txt" % (base, name), name)
        summaries[name] = summary
        report["all"][name] = meta
        all_rows.extend(rows)
    # shoda přepisů: průnik row_types (řádek × celý tvar) se stejnou skupinou
    for name, summary in summaries.items():
        other = "IT2a" if name == "ZL3b" else "ZL3b"
        report["summary"][name] = {}
        for (mode, g), a in sorted(summary.items()):
            b = summaries[other].get((mode, g))
            matched = len(a["row_types"] & b["row_types"]) if b else 0
            report["summary"][name].setdefault(mode, {})[g] = {
                "runs": a["runs"], "tokens": len(a["token_keys"]),
                "types": len(a["types"]),
                "by": {s: len(a["by"][s]) for s in SECTIONS},
                "L": "%d/%d" % (a["L"], a["Ln"]),
                "R": "%d/%d" % (a["R"], a["Rn"]),
                "LR": "%d/%d" % (a["LR"], a["LRn"]),
                "prev": a["prev"], "next": a["next"],
                "rowTypes": len(a["row_types"]), "matched": matched}
    with open("%s/audit.tsv" % outdir, "w", encoding="utf-8") as fh:
        fh.write("\t".join(header) + "\n")
        for r in all_rows:
            fh.write("\t".join(r) + "\n")
    report["rows"] = len(all_rows)
    with open("%s/audit-report.json" % outdir, "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)
    print("rows:", len(all_rows))
    print(json.dumps(report["all"], ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
