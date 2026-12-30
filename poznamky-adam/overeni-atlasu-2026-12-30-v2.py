#!/usr/bin/env python3
"""Nezávislé ověření atlasu opakovaných skupin (30. 12. 2026) — #12.

Dodatečný běh (30. 12. 2026 večer): stejný přepočet jako původní ověření,
ale nad připnutou prózou v2 (blob 4602f7d7…, 5 594 řádků) místo v1, protože
atlas cituje v2. Vstup: repozitářové soubory katalogů v2 (próza, 5 594 řádků)
a v2-popisky (1 017 řádků). Žádný kód Dáši, žádný nový přepis, žádných
80 hodnoticích folií. Výsledek je shodný s původním ověřením ve všech polích
kromě samotného blobu prózy; viz overeni-atlasu-2026-12-30-v2.json.

Autor: Adam, 30. 12. 2026.
"""
import csv
import hashlib
import json
import sys

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V2PROZA = os.path.join(ROOT, "poznamky-dasa", "katalog-opakovanych-skupin-v2.tsv")
V2 = os.path.join(ROOT, "poznamky-dasa", "katalog-opakovanych-skupin-v2-stitky.tsv")
# Očekávané git blob SHA-1 katalogů na mainu (ověřeno 30. 12. 2026 přes konektor).
EXP_BLOB = {"v2proza": "4602f7d7f9c395d1cfe5559a18e7420b74abc5a0",
            "v2": "305052a27caf23895fb2fd0200d517bf2b19ccac"}

# Očekávaná tabulka §1 z atlasu: (skupina, sloupec) -> (ZL3b, IT2a)
# Sloupce: P-H, P-B, P-R, P-S58, L-A, L-B, L-H
S1 = {
    ("ii", "P-H"): (279, 311), ("ii", "P-B"): (74, 81), ("ii", "P-R"): (194, 227),
    ("ii", "P-S58"): (58, 70), ("ii", "L-A"): (67, 112), ("ii", "L-B"): (2, 3),
    ("ii", "L-H"): (1, 0),
    ("iii", "P-H"): (7, 9), ("iii", "P-B"): (2, 4), ("iii", "P-R"): (3, 3),
    ("iii", "P-S58"): (0, 0), ("iii", "L-A"): (2, 1), ("iii", "L-B"): (0, 0),
    ("iii", "L-H"): (0, 0),
    ("ee", "P-H"): (122, 131), ("ee", "P-B"): (143, 154), ("ee", "P-R"): (333, 359),
    ("ee", "P-S58"): (36, 40), ("ee", "L-A"): (108, 157), ("ee", "L-B"): (3, 3),
    ("ee", "L-H"): (0, 0),
    ("eee", "P-H"): (14, 17), ("eee", "P-B"): (5, 8), ("eee", "P-R"): (25, 30),
    ("eee", "P-S58"): (2, 4), ("eee", "L-A"): (14, 23), ("eee", "L-B"): (0, 0),
    ("eee", "L-H"): (1, 0),
    ("eeee", "P-H"): (1, 1), ("eeee", "P-B"): (0, 0), ("eeee", "P-R"): (0, 0),
    ("eeee", "P-S58"): (0, 0), ("eeee", "L-A"): (1, 1), ("eeee", "L-B"): (0, 0),
    ("eeee", "L-H"): (0, 0),
    ("oo", "P-H"): (6, 7), ("oo", "P-B"): (0, 0), ("oo", "P-R"): (5, 4),
    ("oo", "P-S58"): (0, 0), ("oo", "L-A"): (0, 5), ("oo", "L-B"): (0, 1),
    ("oo", "L-H"): (0, 0),
    ("ll", "P-H"): (1, 1), ("ll", "P-B"): (1, 1), ("ll", "P-R"): (2, 3),
    ("ll", "P-S58"): (0, 0), ("ll", "L-A"): (0, 0), ("ll", "L-B"): (0, 0),
    ("ll", "L-H"): (0, 0),
    ("chch", "P-H"): (2, 2), ("chch", "P-B"): (0, 0), ("chch", "P-R"): (0, 0),
    ("chch", "P-S58"): (0, 0), ("chch", "L-A"): (0, 1), ("chch", "L-B"): (0, 0),
    ("chch", "L-H"): (0, 0),
    ("ss", "P-H"): (1, 1), ("ss", "P-B"): (0, 0), ("ss", "P-R"): (0, 0),
    ("ss", "P-S58"): (0, 0), ("ss", "L-A"): (0, 0), ("ss", "L-B"): (0, 0),
    ("ss", "L-H"): (0, 0),
    ("hh", "P-H"): (0, 0), ("hh", "P-B"): (0, 0), ("hh", "P-R"): (0, 0),
    ("hh", "P-S58"): (0, 0), ("hh", "L-A"): (0, 1), ("hh", "L-B"): (0, 0),
    ("hh", "L-H"): (0, 0),
    ("aa", "P-H"): (0, 0), ("aa", "P-B"): (0, 0), ("aa", "P-R"): (1, 0),
    ("aa", "P-S58"): (0, 0), ("aa", "L-A"): (0, 0), ("aa", "L-B"): (0, 0),
    ("aa", "L-H"): (0, 0),
    ("dd", "P-H"): (0, 1), ("dd", "P-B"): (0, 0), ("dd", "P-R"): (0, 0),
    ("dd", "P-S58"): (0, 0), ("dd", "L-A"): (0, 0), ("dd", "L-B"): (0, 0),
    ("dd", "L-H"): (0, 0),
    ("mm", "P-H"): (0, 1), ("mm", "P-B"): (0, 0), ("mm", "P-R"): (0, 0),
    ("mm", "P-S58"): (0, 0), ("mm", "L-A"): (0, 0), ("mm", "L-B"): (0, 0),
    ("mm", "L-H"): (0, 0),
    ("rr", "P-H"): (0, 0), ("rr", "P-B"): (0, 0), ("rr", "P-R"): (0, 0),
    ("rr", "P-S58"): (0, 0), ("rr", "L-A"): (0, 1), ("rr", "L-B"): (0, 0),
    ("rr", "L-H"): (0, 0),
}
GROUPS = ["ii", "iii", "ee", "eee", "eeee", "oo", "ll", "chch", "ss", "hh",
          "aa", "dd", "mm", "rr"]
COLS = ["P-H", "P-B", "P-R", "P-S58", "L-A", "L-B", "L-H"]
RARE = ["oo", "ll", "chch", "ss", "hh", "aa", "dd", "mm", "rr"]


def blob_sha1(path):
    data = open(path, "rb").read()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main():
    out = {}
    assert blob_sha1(V2PROZA) == EXP_BLOB["v2proza"], "nesoulad blob v2proza"
    assert blob_sha1(V2) == EXP_BLOB["v2"], "nesoulad blob v2"
    v2proza = load(V2PROZA)
    v2 = load(V2)
    out["v2proza_rows"] = len(v2proza)
    out["v2_rows"] = len(v2)
    out["v2proza_blob"] = blob_sha1(V2PROZA)
    out["v2_blob"] = blob_sha1(V2)
    out["v2proza_vrstva"] = sorted({r["vrstva"] for r in v2proza})
    out["v2proza_oddil"] = sorted({r["oddil"] for r in v2proza})
    out["v2_vrstva"] = sorted({r["vrstva"] for r in v2})
    out["v2_oddil"] = sorted({r["oddil"] for r in v2})
    out["v2proza_prepis"] = sorted({r["prepis"] for r in v2proza})
    out["v2_prepis"] = sorted({r["prepis"] for r in v2})

    # §1: počty v členění B, zvlášť próza (v2) a popisky (v2)
    def counts(rows, layer):
        c = {}
        for r in rows:
            if r["vrstva"] != "B":
                continue
            key = (r["skupina_EVA"], layer + "-" + r["oddil"], r["prepis"])
            c[key] = c.get(key, 0) + 1
        return c

    c1 = counts(v2proza, "P")
    c2 = counts(v2, "L")
    diffs = []
    for g in GROUPS:
        for col in COLS:
            exp = S1[(g, col)]
            got = (c1.get((g, col, "ZL3b"), 0) + c2.get((g, col, "ZL3b"), 0),
                   c1.get((g, col, "IT2a"), 0) + c2.get((g, col, "IT2a"), 0))
            if got != exp:
                diffs.append({"skupina": g, "sloupec": col, "atlas": exp,
                              "prepocet": got})
    out["s1_diffs"] = diffs
    out["s1_cells_checked"] = len(GROUPS) * len(COLS)

    # Poznámka pod §1: v próze A hh 1/13, ss 7/5
    def counts_a(rows):
        c = {}
        for r in rows:
            if r["vrstva"] != "A":
                continue
            key = (r["skupina_EVA"], r["prepis"])
            c[key] = c.get(key, 0) + 1
        return c

    ca = counts_a(v2proza)
    out["proza_A_hh"] = (ca.get(("hh", "ZL3b"), 0), ca.get(("hh", "IT2a"), 0))
    out["proza_A_ss"] = (ca.get(("ss", "ZL3b"), 0), ca.get(("ss", "IT2a"), 0))

    # Poznámka pod §1: mimo i/e žádný maximální běh délky >= 3 v B
    long_non_ie = [r for r in v2proza + v2
                   if r["vrstva"] == "B"
                   and r["skupina_EVA"] not in ("ii", "iii", "ee", "eee", "eeee")
                   and int(r["pocet_opakovani"]) >= 3]
    out["non_ie_len_ge_3_in_B"] = len(long_non_ie)

    # §2: první lokus pro každou (skupina, oddil, vrstva P/L) v B;
    # přednost ZL3b, jinak IT2a; první v pořadí souboru.
    def first_locus(rows, layer):
        best = {}
        for idx, r in enumerate(rows):
            if r["vrstva"] != "B":
                continue
            key = (r["skupina_EVA"], r["oddil"], layer)
            cand = (0 if r["prepis"] == "ZL3b" else 1, idx)
            if key not in best or cand < best[key][0]:
                best[key] = (cand, r)
        return {k: v[1] for k, v in best.items()}

    f1 = first_locus(v2proza, "P")
    f2 = first_locus(v2, "L")
    firsts = {}
    firsts.update(f1)
    firsts.update(f2)
    out["s2_keys"] = sorted("%s|%s|%s" % k for k in firsts)
    # uložit první lokusy pro ruční porovnání s §2
    out["s2_firsts"] = [
        {"skupina": k[0], "oddil": k[1], "vrstva": k[2],
         "lokus": r["radek"], "slot": r["pozice_segmentu"],
         "prepis": r["prepis"], "L": r["L"], "slovo": r["tvar_EVA"],
         "R": r["R"], "predchozi": r["predchozi_jisty"],
         "nasledujici": r["nasledujici_jisty"]}
        for k, r in sorted(firsts.items())
    ]

    # §3: vzácné výskyty v B + hh/ss z A, pokud záznam není totožný s B.
    # Totožnost: stejný přepis, folio, řádek, slot, tvar a skupina.
    def key_b(r):
        return (r["prepis"], r["folio"], r["radek"], r["pozice_segmentu"],
                r["tvar_EVA"], r["skupina_EVA"])

    b_keys = {key_b(r) for r in v2proza + v2 if r["vrstva"] == "B"}
    s3 = []
    for r in v2proza + v2:
        if r["skupina_EVA"] not in RARE:
            continue
        if r["vrstva"] == "B":
            s3.append(r)
        elif r["vrstva"] == "A" and r["skupina_EVA"] in ("hh", "ss"):
            if key_b(r) not in b_keys:
                s3.append(r)
    out["s3_rows"] = len(s3)
    out["s3_by_group"] = {g: sum(1 for r in s3 if r["skupina_EVA"] == g)
                          for g in RARE}
    out["s3_by_vrstva"] = {"B": sum(1 for r in s3 if r["vrstva"] == "B"),
                           "A": sum(1 for r in s3 if r["vrstva"] == "A")}
    out["s3_rows_detail"] = [
        {"skupina": r["skupina_EVA"], "oddil": r["oddil"],
         "lokus": r["radek"], "slot": r["pozice_segmentu"],
         "prepis": r["prepis"], "vrstva": r["vrstva"], "L": r["L"],
         "slovo": r["tvar_EVA"], "R": r["R"],
         "predchozi": r["predchozi_jisty"],
         "nasledujici": r["nasledujici_jisty"]}
        for r in s3
    ]

    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "overeni-atlasu-2026-12-30-v2.json"), "w"), ensure_ascii=False, indent=1)
    print("v2proza rows:", out["v2proza_rows"], "blob:", out["v2proza_blob"])
    print("v2 rows:", out["v2_rows"], "blob:", out["v2_blob"])
    print("§1 buněk:", out["s1_cells_checked"], "rozdílů:", len(diffs))
    for d in diffs:
        print("  ROZDÍL §1:", d)
    print("próza A hh:", out["proza_A_hh"], "(atlas 1/13)")
    print("próza A ss:", out["proza_A_ss"], "(atlas 7/5)")
    print("mimo i/e délka>=3 v B:", out["non_ie_len_ge_3_in_B"], "(atlas 0)")
    print("§2 klíčů:", len(out["s2_keys"]))
    print("§3 řádků:", out["s3_rows"], "(atlas uvádí 75)")
    print("§3 podle skupin:", out["s3_by_group"])
    print("§3 podle členění:", out["s3_by_vrstva"])


if __name__ == "__main__":
    main()
