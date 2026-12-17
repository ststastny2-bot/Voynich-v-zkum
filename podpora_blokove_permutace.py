#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Podpora blokove permutace X2 (dodatek c. 4, navrh) a shoda klicu
trojic po R4 — diagnostika pred vypoctem kontrastu #7.

Podnet: Karel, issue #8, komentar 7798054550 (17. 12. 2026, 07:02 UTC).
Pocita:
  1. Kolik testovacich trojic a radku je vymenitelnych pri blokove
     permutaci X2 na urovni radku (striktni cteni dodatku c. 3:
     radky se stejnym vektorem M na testovacich pozicich, stejny
     smer splitu, stejna skupina Currier, stejna sekce) a pri
     volnejsich ctenich (pro citlivost).
  2. Pocet trojic po R4 (kontrola souctu 20 557 / 24 783) a SHA-256
     serazeneho seznamu klicu trojic (lokus + poradi pri duplicite
     + slot + trojice) pro porovnani s Karlovou nezavislou
     implementaci.

R4 se aproximuje nahrazenim kodu @nnn; otaznikem "?" pred
parsovanim: segment s "?" parser klasifikuje jako barieru.
Kod uvnitr ligatury {...} barieruje celou skupinu (nahradi se
"?" cela skupina vcetne zavorek). Overeno souctem: ZL3b
20 557 trojic, IT2a 24 783 — shoda s Karlovou nezavislou
implementaci v #8.
"""
import collections
import hashlib
import json
import os
import re
import sys

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
from test_parser_oprava2 import parse_lines2  # noqa: E402

REF_RE = re.compile(r"@\d+;")
BRACE_REF_RE = re.compile(r"\{[^}]*@\d+;[^}]*\}")


def parse_with_r4(path):
    """Nacte soubor, nahradi @nnn; otaznikem (R4: cely token je
    bariera) a parsuje pravidly R1–R3."""
    with open(path, encoding="utf-8", errors="ignore") as fh:
        raw = fh.readlines()
    n_brace_refs = sum(len(BRACE_REF_RE.findall(ln)) for ln in raw)
    # R4 plati i pro kod uvnitr ligatury: cela skupina {...}
    # s kodem je bariera, proto se nejdriv nahradi celou skupinou.
    raw_r4 = [REF_RE.sub("?", BRACE_REF_RE.sub("?", ln)) for ln in raw]
    lines, stats = parse_lines2(raw_r4, use_r1=True, use_r3=True)
    return lines, stats, n_brace_refs


def triples_per_line(lines):
    """Trojice seskupene podle radku. Vraci dict:
    line_key -> {fnum, section, L, page, line_in_page,
                 triples: [(a, b, c, pos, locus, dup_order)]}.
    line_key = (page, line_in_page); dup_order = poradi radku
    mezi radky se stejnym lokusem (0-based)."""
    per_line = {}
    locus_seen = collections.Counter()
    for ln in lines:
        if not ln.get("prose"):
            continue
        dup = locus_seen[ln["locus"]]
        locus_seen[ln["locus"]] += 1
        key = (ln["page"], ln["line_in_page"])
        slots = ln["slots"]
        trs = []
        for i in range(len(slots) - 2):
            if (slots[i][0] == "word" and slots[i + 1][0] == "word"
                    and slots[i + 2][0] == "word"):
                trs.append({"a": slots[i][1], "b": slots[i + 1][1],
                            "c": slots[i + 2][1], "pos": i,
                            "locus": ln["locus"], "dup": dup})
        per_line[key] = {"fnum": ln["fnum"], "section": ln["section"],
                         "L": ln["L"], "page": ln["page"],
                         "line_in_page": ln["line_in_page"],
                         "triples": trs}
    return per_line


def x2(word):
    return word[-2:]


def support_report(name, per_line):
    """Podpora blokove permutace pro oba smery mod-4 splitu."""
    out = {"transcription": name}
    all_triples = sum(len(v["triples"]) for v in per_line.values())
    out["n_triples_R4"] = all_triples
    out["n_prose_lines_with_triples"] = sum(
        1 for v in per_line.values() if v["triples"])
    # Klice trojic pro shodu s Karlem.
    keys = []
    for key in sorted(per_line):
        v = per_line[key]
        for t in v["triples"]:
            keys.append(f"{t['locus']}|{t['dup']}|{t['pos']}|"
                        f"{t['a']} {t['b']} {t['c']}")
    keys.sort()
    out["triple_key_sha256"] = hashlib.sha256(
        "\n".join(keys).encode("utf-8")).hexdigest()
    out["n_triple_keys"] = len(keys)

    for direction in (0, 1):
        if direction == 0:
            train_mods, test_mods = {0, 1}, {2, 3}
        else:
            train_mods, test_mods = {2, 3}, {0, 1}
        train_m = collections.Counter()
        for v in per_line.values():
            if v["fnum"] % 4 in train_mods:
                for t in v["triples"]:
                    train_m[t["b"]] += 1
        # Testovaci trojice: testovaci folia + brana M >= 20 v treninku.
        test_lines = {}
        n_test_triples = 0
        for key, v in per_line.items():
            if v["fnum"] % 4 not in test_mods:
                continue
            tt = [t for t in v["triples"]
                  if train_m[t["b"]] >= 20]
            if tt:
                test_lines[key] = {"fnum": v["fnum"],
                                   "section": v["section"], "L": v["L"],
                                   "triples": tt}
                n_test_triples += len(tt)
        res = {"direction": direction,
               "n_test_lines": len(test_lines),
               "n_test_triples": n_test_triples}
        # Striktni skupiny: (vektor M, L, sekce).
        for label, keyfn in [
                ("strict_Mvec_L_section",
                 lambda v: (tuple(t["b"] for t in v["triples"]),
                            v["L"], v["section"])),
                ("Mvec_only",
                 lambda v: tuple(t["b"] for t in v["triples"])),
                ("length_L_section",
                 lambda v: (len(v["triples"]), v["L"], v["section"])),
        ]:
            groups = collections.defaultdict(list)
            for key, v in test_lines.items():
                groups[keyfn(v)].append(key)
            exch_lines = [k for g in groups.values() if len(g) >= 2
                          for k in g]
            exch_tr = sum(len(test_lines[k]["triples"])
                          for k in exch_lines)
            sizes = sorted((len(g) for g in groups.values()),
                           reverse=True)
            res[label] = {
                "n_groups": len(groups),
                "n_singleton_groups": sum(1 for s in sizes if s == 1),
                "max_group_size": sizes[0] if sizes else 0,
                "n_exchangeable_lines": len(exch_lines),
                "n_exchangeable_triples": exch_tr,
                "pct_exchangeable_triples": round(
                    100.0 * exch_tr / n_test_triples, 1)
                if n_test_triples else 0.0,
                "pct_exchangeable_lines": round(
                    100.0 * len(exch_lines) / len(test_lines), 1)
                if test_lines else 0.0,
            }
            # Koncovky vymenitelnych vs. nevymenitelnych trojic.
            exch_set = set(exch_lines)
            for subset, keys_sub in (("exchangeable", exch_set),
                                     ("immovable",
                                      set(test_lines) - exch_set)):
                cnt = collections.Counter()
                for k in keys_sub:
                    for t in test_lines[k]["triples"]:
                        cnt[x2(t["a"])] += 1
                res[label][f"triples_{subset}_by_X2"] = {
                    e: cnt.get(e, 0) for e in ("dy", "ey", "hy")}
        # Radky s vice trojicemi (prekryv) mezi testovacimi radky.
        multi = sum(1 for v in test_lines.values()
                    if len(v["triples"]) >= 2)
        res["n_test_lines_with_2plus_triples"] = multi
        out[f"direction_{direction}"] = res
    return out


def main():
    report = {}
    for name in ("ZL3b", "IT2a"):
        lines, stats, n_brace_refs = parse_with_r4(
            os.path.join(VOY, "data", name + "-n.txt"))
        per_line = triples_per_line(lines)
        rep = support_report(name, per_line)
        rep["n_brace_ref_groups_with_ref"] = n_brace_refs
        rep["n_prose_lines"] = stats["n_prose_lines"]
        report[name] = rep
        print(f"{name}: trojic po R4 (aprox.) = {rep['n_triples_R4']}, "
              f"SHA-256 klicu = {rep['triple_key_sha256'][:16]}..., "
              f"kody v ligaturach = {n_brace_refs}")
        for d in (0, 1):
            r = rep[f"direction_{d}"]
            s = r["strict_Mvec_L_section"]
            print(f"  smer {d}: testovacich trojic {r['n_test_triples']} "
                  f"na {r['n_test_lines']} radcich; striktne vymenitelnych "
                  f"trojic {s['n_exchangeable_triples']} "
                  f"({s['pct_exchangeable_triples']} %), radku "
                  f"{s['n_exchangeable_lines']} "
                  f"({s['pct_exchangeable_lines']} %); "
                  f"skupin {s['n_groups']}, max {s['max_group_size']}")
    out_path = os.path.join(VOY, "podpora-blokove-permutace.json")
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)
    print("Ulozeno:", out_path)


if __name__ == "__main__":
    main()
