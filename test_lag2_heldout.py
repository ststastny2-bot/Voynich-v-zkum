#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lag-2 held-out potvrzovaci test: predikce zacatku slova i+2
z prostredniho slova samotneho (M0) vs. s koncem slova i navic (M1),
na held-out foliich (parita cisla folia, oba smery).
Kriteria predem v test-lag2-heldout-kriteria.md (12.12.2026).
Seed 42, alpha 0,1, 200 permutaci. Replikace IT2a + G1lr kontrola.
"""
import collections
import json
import math
import os
import re
import sys

import numpy as np

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
from test_karel_rl import section_of  # noqa: E402
from test_alternativni_vysvetleni import (  # noqa: E402
    build_corpus_voynich, gen_bigram_word_model)

SEED, NPERM, ALPHA = 42, 200, 0.1
FOLIO_RE = re.compile(r'<(f\d+[rv][0-9]*)')
HEADER_RE = re.compile(r'^<(f\d+[rv][0-9]*)>\s+<!.*\$L=([AB])')


def parse_file(path):
    """Stejne cisteni jako parse_voynich v test_alternativni_vysvetleni.py,
    navic stranka (folio_str) a Currier $L podle stranky z hlavicky.
    Vraci list dictu: page, fnum, section, L, toks."""
    lmap = {}
    with open(path, encoding="utf-8", errors="ignore") as fh:
        raw_lines = fh.readlines()
    for raw in raw_lines:
        hm = HEADER_RE.match(raw)
        if hm:
            lmap[hm.group(1)] = hm.group(2)
    lines = []
    for raw in raw_lines:
        if not raw.startswith("<f"):
            continue
        m = FOLIO_RE.search(raw)
        if not m:
            continue
        folio = m.group(1)
        fm = re.match(r"f(\d+)[rv]", folio)
        fnum = int(fm.group(1)) if fm else -1
        txt = raw.split(">", 1)[1] if ">" in raw else ""
        txt = re.sub(r"<[^>]*>", " ", txt)
        txt = re.sub(r"\{[^}]*\}", "", txt)
        txt = re.sub(r"\[[^\]]*\]", "", txt)
        txt = re.sub(r"@\d+;", "", txt)
        txt = re.sub(r"[!%$,]", " ", txt)
        parts = re.split(r"[.\s]+", txt.strip())
        words = [p.strip().lower() for p in parts if p.strip()]
        clean = [w for w in words if re.fullmatch(r"[a-z]+", w)]
        lines.append({"page": folio, "fnum": fnum,
                      "section": section_of(fnum),
                      "L": lmap.get(folio, "?"), "toks": clean})
    return lines


def triples_of(lines):
    """Trojice uvnitr radku: (a, b, c, fnum, section, L)."""
    out = []
    for ln in lines:
        toks = ln["toks"]
        for i in range(len(toks) - 2):
            out.append((toks[i], toks[i + 1], toks[i + 2],
                        ln["fnum"], ln["section"], ln["L"]))
    return out


def train_models(train_triples):
    """Vrati modely M0/M1 + meta. Brana: prostredni slovo >=20x v trenu."""
    mid_counts = collections.Counter(b for _a, b, _c, *_ in train_triples)
    eligible = {m for m, c in mid_counts.items() if c >= 20}
    tr = [t for t in train_triples if t[1] in eligible]
    ys = sorted({c[0] for _a, _b, c, *_ in tr})
    K = len(ys)
    c0 = collections.Counter((b, c[0]) for _a, b, c, *_ in tr)
    n0 = collections.Counter(b for _a, b, _c, *_ in tr)
    c1 = collections.Counter((b, a[-1], c[0]) for a, b, c, *_ in tr)
    n1 = collections.Counter((b, a[-1]) for a, b, _c, *_ in tr)
    return {"eligible": sorted(eligible), "K": K, "ys": ys,
            "c0": c0, "n0": n0, "c1": c1, "n1": n1,
            "n_train_triples": len(train_triples),
            "n_train_eligible": len(tr),
            "n_distinct_mid_train": len(mid_counts)}


def logprobs(model, triples):
    """(ll0, ll1, n_backoff) pro testovaci trojice (jen eligible mid)."""
    c0, n0, c1, n1, K = (model["c0"], model["n0"], model["c1"],
                        model["n1"], model["K"])
    ll0 = ll1 = 0.0
    n_backoff = 0
    for a, b, c, *_ in triples:
        y = c[0]
        p0 = (c0[(b, y)] + ALPHA) / (n0[b] + ALPHA * K)
        if (b, a[-1]) in n1:
            p1 = (c1[(b, a[-1], y)] + ALPHA) / (n1[(b, a[-1])] + ALPHA * K)
        else:
            p1 = p0
            n_backoff += 1
        ll0 += math.log(p0)
        ll1 += math.log(p1)
    return ll0, ll1, n_backoff


def argmax_acc(model, triples):
    """Presnost argmax predikce Y (M0 vs M1) na testovacich trojicich."""
    c0, n0, c1, n1, K, ys = (model["c0"], model["n0"], model["c1"],
                            model["n1"], model["K"], model["ys"])
    best0, best1 = {}, {}
    for b in model["eligible"]:
        best0[b] = max(ys, key=lambda y: ((c0[(b, y)] + ALPHA)
                                          / (n0[b] + ALPHA * K), y))
    for (b, e) in n1:
        best1[(b, e)] = max(
            ys, key=lambda y: ((c1[(b, e, y)] + ALPHA)
                               / (n1[(b, e)] + ALPHA * K), y))
    ok0 = ok1 = 0
    for a, b, c, *_ in triples:
        y = c[0]
        if best0[b] == y:
            ok0 += 1
        pred1 = best1.get((b, a[-1]), best0[b])
        if pred1 == y:
            ok1 += 1
    n = len(triples)
    return {"n": n, "acc_M0": round(ok0 / n, 4) if n else None,
            "acc_M1": round(ok1 / n, 4) if n else None}


def perm_null(model, test_triples, rng):
    """Permutace X uvnitr vrstev stejneho M v testu; 200x; delta LL."""
    c0, n0, c1, n1, K = (model["c0"], model["n0"], model["c1"],
                        model["n1"], model["K"])
    # predpocitat log P0 a log P1 pro kazdou trojici
    base_ll0 = []
    ends = []
    for a, b, c, *_ in test_triples:
        y = c[0]
        base_ll0.append(math.log((c0[(b, y)] + ALPHA) / (n0[b] + ALPHA * K)))
        ends.append(a[-1])
    groups = collections.defaultdict(list)
    for i, (_a, b, _c, *_) in enumerate(test_triples):
        groups[b].append(i)
    idx_groups = [np.array(v) for v in groups.values() if len(v) > 1]
    ends_arr = np.array(ends, dtype=object)
    vals = []
    for _ in range(NPERM):
        ep = ends_arr.copy()
        for g in idx_groups:
            ep[g] = ep[rng.permutation(g)]
        tot = 0.0
        for i, (a, b, c, *_) in enumerate(test_triples):
            y = c[0]
            key = (b, ep[i])
            if key in n1:
                p1 = (c1[(b, ep[i], y)] + ALPHA) / (n1[key] + ALPHA * K)
            else:
                p1 = math.exp(base_ll0[i])
            tot += math.log(p1) - base_ll0[i]
        vals.append(tot / len(test_triples))
    vals = np.array(vals)
    return {"perm_mean": round(float(vals.mean()), 4),
            "perm_sd": round(float(vals.std()), 4),
            "perm_max": round(float(vals.max()), 4),
            "nperm": NPERM}


def delta_by_stratum(model, test_triples, key_fn):
    """Prumerne delta LL podle strata (klic z trojice)."""
    c0, n0, c1, n1, K = (model["c0"], model["n0"], model["c1"],
                        model["n1"], model["K"])
    agg = collections.defaultdict(lambda: [0.0, 0])
    for a, b, c, *rest in test_triples:
        y = c[0]
        p0 = (c0[(b, y)] + ALPHA) / (n0[b] + ALPHA * K)
        if (b, a[-1]) in n1:
            p1 = (c1[(b, a[-1], y)] + ALPHA) / (n1[(b, a[-1])] + ALPHA * K)
        else:
            p1 = p0
        d = math.log(p1) - math.log(p0)
        k = key_fn((a, b, c, *rest))
        agg[k][0] += d
        agg[k][1] += 1
    return {str(k): {"delta_ll_per_triple": round(v[0] / v[1], 4),
                     "n_test_triples": v[1]}
            for k, v in sorted(agg.items(), key=lambda kv: str(kv[0]))}


def run_direction(all_triples, train_parity, label):
    """train_parity 0 = trenink sude folia, test liche; 1 = naopak."""
    train = [t for t in all_triples if (t[3] % 2 == 0) == (train_parity == 0)]
    test = [t for t in all_triples if (t[3] % 2 == 0) != (train_parity == 0)]
    model = train_models(train)
    test_e = [t for t in test if t[1] in set(model["eligible"])]
    ll0, ll1, n_backoff = logprobs(model, test_e)
    n = len(test_e)
    dll = (ll1 - ll0) / n if n else None
    # nejistota pres testovaci folia
    per_folio = collections.defaultdict(lambda: [0.0, 0])
    c0, n0, c1, n1, K = (model["c0"], model["n0"], model["c1"],
                        model["n1"], model["K"])
    for a, b, c, fnum, *_ in test_e:
        y = c[0]
        p0 = (c0[(b, y)] + ALPHA) / (n0[b] + ALPHA * K)
        p1 = ((c1[(b, a[-1], y)] + ALPHA) / (n1[(b, a[-1])] + ALPHA * K)
              if (b, a[-1]) in n1 else p0)
        per_folio[fnum][0] += math.log(p1) - math.log(p0)
        per_folio[fnum][1] += 1
    folio_means = np.array([v[0] / v[1] for v in per_folio.values()])
    se = float(folio_means.std(ddof=1) / math.sqrt(len(folio_means))) \
        if len(folio_means) > 1 else None
    rng = np.random.default_rng(SEED)
    out = {
        "label": label,
        "train_folios_parity": "even" if train_parity == 0 else "odd",
        "n_train_folios": len({t[3] for t in train}),
        "n_test_folios": len({t[3] for t in test}),
        "n_train_triples": model["n_train_triples"],
        "n_test_triples_all": len(test),
        "n_test_triples_eligible": n,
        "n_distinct_mid_eligible": len(model["eligible"]),
        "n_backoff_triples": n_backoff,
        "backoff_share": round(n_backoff / n, 4) if n else None,
        "loglik_per_triple_M0": round(ll0 / n, 4) if n else None,
        "loglik_per_triple_M1": round(ll1 / n, 4) if n else None,
        "delta_ll_per_triple": round(dll, 4) if dll is not None else None,
        "folio_se": round(se, 4) if se is not None else None,
        "delta_ll_95ci": [round(dll - 1.96 * se, 4), round(dll + 1.96 * se, 4)]
        if (dll is not None and se is not None) else None,
        "perm_null": perm_null(model, test_e, rng),
        "argmax_acc": argmax_acc(model, test_e),
        "delta_by_section": delta_by_stratum(
            model, test_e, lambda t: t[4]),
        "delta_by_currier_L": delta_by_stratum(
            model, test_e, lambda t: t[5]),
        "delta_by_section_x_L": delta_by_stratum(
            model, test_e, lambda t: (t[4], t[5])),
    }
    return out


def run_corpus(name, path):
    lines = parse_file(path)
    triples = triples_of(lines)
    res = {"transcription": name,
           "n_lines": len(lines),
           "n_triples_all": len(triples),
           "n_pages_with_L": len({ln["page"] for ln in lines
                                  if ln["L"] in ("A", "B")}),
           "n_pages_unlabelled": len({ln["page"] for ln in lines
                                      if ln["L"] == "?"}),
           "directions": {}}
    for parity, label in ((0, "even_train_odd_test"),
                          (1, "odd_train_even_test")):
        res["directions"][label] = run_direction(triples, parity, label)
        d = res["directions"][label]
        print(f"{name} {label}: n_test={d['n_test_triples_eligible']} "
              f"delta={d['delta_ll_per_triple']} "
              f"perm_max={d['perm_null']['perm_max']} "
              f"CI={d['delta_ll_95ci']}", flush=True)
    ds = [v["delta_ll_per_triple"] for v in res["directions"].values()]
    res["mean_delta_ll_both_directions"] = round(sum(ds) / len(ds), 4)
    return res


def run_g1lr_control():
    """Stejna procedura na 5 simulovanych korpusech G1lr (ZL3b, seedy 0-4).
    Jen sdruzene delta LL, bez vrstev $L."""
    corpus = build_corpus_voynich(os.path.join(VOY, "data", "ZL3b-n.txt"))
    tokens = [t for _f, toks, _p in corpus["lines"] for t in toks]
    out = []
    for seed in range(5):
        gl, gf = gen_bigram_word_model(corpus["pairs"], corpus["lines"],
                                       tokens, seed, line_reset=True)
        lines = [{"fnum": f, "section": section_of(f), "L": "?",
                  "toks": toks} for toks, f in zip(gl, gf)]
        triples = triples_of(lines)
        dirs = []
        for parity in (0, 1):
            train = [t for t in triples
                     if (t[3] % 2 == 0) == (parity == 0)]
            test = [t for t in triples
                    if (t[3] % 2 == 0) != (parity == 0)]
            model = train_models(train)
            test_e = [t for t in test if t[1] in set(model["eligible"])]
            ll0, ll1, _nb = logprobs(model, test_e)
            dirs.append((ll1 - ll0) / len(test_e) if test_e else None)
        mean_d = sum(dirs) / len(dirs)
        out.append({"seed": seed, "delta_by_direction":
                    [round(d, 4) for d in dirs],
                    "mean_delta_ll": round(mean_d, 4)})
        print(f"G1lr seed{seed}: mean_delta={mean_d:.4f}", flush=True)
    vals = [o["mean_delta_ll"] for o in out]
    return {"runs": out, "mean_min": min(vals), "mean_max": max(vals),
            "mean_of_means": round(sum(vals) / len(vals), 4)}


def main():
    res = {"criteria_file": "test-lag2-heldout-kriteria.md",
           "seed": SEED, "nperm": NPERM, "alpha": ALPHA,
           "split": "folio-number parity, both directions",
           "reference_lag2_excess": {"ZL3b": 0.0093, "IT2a": 0.0089,
                                     "threshold_L2": 0.01,
                                     "section_stratified": {"ZL3b": 0.0060,
                                                            "IT2a": 0.0064}}}
    for name, fname in (("ZL3b", "ZL3b-n.txt"), ("IT2a", "IT2a-n.txt")):
        res[name] = run_corpus(name, os.path.join(VOY, "data", fname))
    res["G1lr_control"] = run_g1lr_control()
    with open(os.path.join(VOY, "lag2_heldout.json"), "w",
              encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("saved lag2_heldout.json")


if __name__ == "__main__":
    main()
