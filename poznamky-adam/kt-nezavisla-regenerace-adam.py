#!/usr/bin/env python3
"""Nezávislá regenerace kontroly l/ol x k/t na 19 kalibračních foliích.

Napsáno z kritérií poznamky-dasa/kt-prefix-kriteria-2026-12-30.md,
bez čtení Dášina skriptu kt_prefix_calib.py (pouze kritéria + její JSON
pro závěrečné porovnání). 80 hodnoticích folií se neotevírá ani neparsuje.
"""
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = Path(__file__).with_name("kt-nezavisla-regenerace-adam.json")

EXPECTED_SHA = {
    "whitelist": "a0b55005e0a9883fe5318f334b076206df7f45bdc339d99d8243ca6dd50c090c",
    "ZL3b": "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc",
    "IT2a": "7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5",
}
EXPECTED_COUNTS = {"ZL3b": (753, 5412), "IT2a": (752, 6292)}

BEGINNINGS = ["", "qo", "o", "y", "l", "ol"]
CENTRES = ["k", "t"]
ENDINGS = ["ar", "or", "al", "ol", "ain", "aiin", "am", "y"]

# Každý tvar musí mít právě jeden rozklad (prefix, střed, koncovka).
FORMS = {}
for b in BEGINNINGS:
    for c in CENTRES:
        for e in ENDINGS:
            word = b + c + e
            assert word not in FORMS, f"nejednoznačný tvar {word!r}"
            FORMS[word] = (b, c, e)
assert len(FORMS) == 96


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_whitelist():
    p = REPO / "poznamky-adam/katalog-opakovanych-skupin-v2-whitelist.json"
    assert sha256(p) == EXPECTED_SHA["whitelist"], "SHA whitelistu nesouhlasí"
    wl = json.loads(p.read_text())
    calib = set(wl["kalibracni_folia"])
    assert len(calib) == 19
    assert calib.isdisjoint(wl["hodnotici_folia"])
    assert calib.isdisjoint(wl["rozsirujici_folia"])
    return calib


def parse_prose_lines(path, allowed_folia):
    """Vrátí (počet řádků, počet jistých tokenů, seznam tokenů s foliem).

    Prozaický řádek: hlavička <f<číslo><r/v>... ,<typ>> kde typ je P, P0
    nebo Pt. Tělo: odstranit doslovně <%> a <$>, dělit po . nebo <-> nebo <~>,
    přijmout jen segmenty [a-z]+.
    """
    rows = 0
    ntokens = 0
    found = []  # (folio, token)
    header = re.compile(r"^<f(\d+)[rv][^,>]*,([^>]*)>(.*)$")
    for raw in Path(path).read_text().splitlines():
        m = header.match(raw)
        if not m:
            continue
        folio = int(m.group(1))
        if folio not in allowed_folia:
            continue
        typ = re.sub(r"^[^A-Za-z]+", "", m.group(2)).strip()
        if typ not in ("P", "P0", "Pt"):
            continue
        rows += 1
        body = m.group(3).replace("<%>", "").replace("<$>", "")
        for piece in re.split(r"\.|<->|<~>", body):
            piece = piece.strip()
            if re.fullmatch(r"[a-z]+", piece):
                ntokens += 1
                found.append((folio, piece))
    return rows, ntokens, found


def analyse(name, allowed_folia):
    path = REPO / "data" / f"{name}-n.txt"
    assert sha256(path) == EXPECTED_SHA[name], f"SHA {name} nesouhlasí"
    rows, ntokens, found = parse_prose_lines(path, allowed_folia)
    exp_rows, exp_tokens = EXPECTED_COUNTS[name]
    assert (rows, ntokens) == (exp_rows, exp_tokens), (
        name, "řádky/tokeny", (rows, ntokens), "očekáváno", (exp_rows, exp_tokens))

    cells = Counter()          # (prefix, střed, koncovka) -> počet
    per_prefix = defaultdict(lambda: [0, 0])  # prefix -> [k, t]
    table2x2 = [0, 0, 0, 0]    # [l/ol+k, l/ol+t, ostatní+k, ostatní+t]
    per_folio = defaultdict(lambda: [0, 0, 0, 0])
    strata = defaultdict(lambda: [0, 0, 0, 0])  # (folio, koncovka) -> 2x2
    for folio, tok in found:
        if tok not in FORMS:
            continue
        b, c, e = FORMS[tok]
        cells[(b, c, e)] += 1
        per_prefix[b][0 if c == "k" else 1] += 1
        col = 0 if c == "k" else 1
        row = 0 if b in ("l", "ol") else 1
        idx = row * 2 + col
        table2x2[idx] += 1
        per_folio[folio][idx] += 1
        strata[(folio, e)][idx] += 1

    a, b, c, d = table2x2
    or_total = (a * d) / (b * c) if b * c else None

    mh_num = mh_den = 0.0
    informative = {}
    informative_folia = set()
    for (folio, e), (sa, sb, sc, sd) in sorted(strata.items()):
        n = sa + sb + sc + sd
        if min(sa + sb, sc + sd, sa + sc, sb + sd) == 0:
            continue
        mh_num += sa * sd / n
        mh_den += sb * sc / n
        informative[f"f{folio}:{e}"] = [sa, sb, sc, sd]
        informative_folia.add(folio)
    or_mh = mh_num / mh_den if mh_den else None

    return {
        "transcription": name,
        "sha256": EXPECTED_SHA[name],
        "lines": rows,
        "certain_tokens": ntokens,
        "observed_types": len(cells),
        "family_tokens": sum(cells.values()),
        "cells_96": {b + c + e: cells[(b, c, e)] for (b, c, e) in
                     sorted(cells, key=lambda t: (t[0], t[1], t[2]))} | {
            b + c + e: 0 for b in BEGINNINGS for c in CENTRES for e in ENDINGS
            if (b, c, e) not in cells},
        "per_prefix_k_t": {p: per_prefix[p] for p in BEGINNINGS},
        "table_2x2_lol_vs_other_x_k_t": table2x2,
        "odds_ratio_total": or_total,
        "mh_odds_ratio": or_mh,
        "mh_numerator": mh_num,
        "mh_denominator": mh_den,
        "informative_strata_count": len(informative),
        "informative_folia": sorted(informative_folia),
        "informative_strata": informative,
        "strata_all": {f"f{fo}:{e}": v for (fo, e), v in sorted(strata.items())},
        "per_folio_2x2": {str(fo): v for fo, v in sorted(per_folio.items())},
    }


def verdict(results):
    def enough(r):
        return r["table_2x2_lol_vs_other_x_k_t"][1] >= 5 and len(r["informative_folia"]) >= 5
    support = all(enough(r) and r["odds_ratio_total"] is not None
                  and r["mh_odds_ratio"] is not None
                  and min(r["odds_ratio_total"], r["mh_odds_ratio"]) >= 2
                  for r in results)
    opposite = all(enough(r) and r["odds_ratio_total"] is not None
                   and r["mh_odds_ratio"] is not None
                   and max(r["odds_ratio_total"], r["mh_odds_ratio"]) <= 1
                   for r in results)
    if support:
        return "descriptive support, not confirmation"
    if opposite:
        return "descriptive opposite"
    return "inconclusive"


def main():
    allowed = load_whitelist()
    results = [analyse("ZL3b", allowed), analyse("IT2a", allowed)]
    out = {
        "scope": "19 calibration folia only; independent reproduction from criteria kt-prefix-kriteria-2026-12-30.md; descriptive",
        "calibration_folia": sorted(allowed),
        "verdict": verdict(results),
        "results": results,
    }
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    for r in results:
        print(r["transcription"], "řádky:", r["lines"], "tokeny:", r["certain_tokens"],
              "typy:", r["observed_types"], "tokeny rodiny:", r["family_tokens"])
        print("  tabulka:", r["table_2x2_lol_vs_other_x_k_t"],
              "OR:", r["odds_ratio_total"], "MH OR:", r["mh_odds_ratio"])
        print("  informativní strata:", r["informative_strata_count"],
              "folia:", r["informative_folia"])
    print("verdikt:", out["verdict"])


if __name__ == "__main__":
    main()
