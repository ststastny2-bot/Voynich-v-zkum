#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lag-2 test: I(konec slova i ; zacatek slova i+2 | prostredni slovo).
Kriteria predem v test-lag2-kriteria.md (12.12.2026). Seed 42, 200 permutaci.
"""
import collections, json, math, os, sys
import numpy as np

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
from test_alternativni_vysvetleni import build_corpus_voynich, gen_bigram_word_model

SEED, NPERM = 42, 200

def cmi(xs, ys, ms):
    """Plug-in I(X;Y|M) v natech."""
    n = len(xs)
    cm = collections.Counter(ms)
    cxm = collections.Counter(zip(xs, ms))
    cym = collections.Counter(zip(ys, ms))
    cxym = collections.Counter(zip(xs, ys, ms))
    total = 0.0
    for (x, y, m), c in cxym.items():
        total += c / n * math.log((c * cm[m]) / (cxm[(x, m)] * cym[(y, m)]))
    return total

def mi(xs, ys):
    return cmi(xs, ys, [0] * len(xs))

def perm_excess(xs, ys, ms, rng):
    obs = cmi(xs, ys, ms)
    strata = collections.defaultdict(list)
    for i, m in enumerate(ms):
        strata[m].append(i)
    idx_groups = [np.array(v) for v in strata.values() if len(v) > 1]
    ys_arr = np.array(ys, dtype=object)
    perm_vals = []
    for _ in range(NPERM):
        yp = ys_arr.copy()
        for g in idx_groups:
            yp[g] = yp[rng.permutation(g)]
        perm_vals.append(cmi(xs, list(yp), ms))
    perm_vals = np.array(perm_vals)
    return {
        "n": len(xs), "cmi_nats": round(obs, 4),
        "perm_mean": round(float(perm_vals.mean()), 4),
        "perm_max": round(float(perm_vals.max()), 4),
        "excess_nats": round(obs - float(perm_vals.mean()), 4),
        "p_perm": round(float((perm_vals >= obs).mean()), 4),
        "n_strata": len(strata),
    }

def analyse_lines(lines, label):
    """lines: list of token lists."""
    triples = [(t[i], t[i+1], t[i+2]) for t in lines for i in range(len(t)-2)]
    pairs1 = [(t[i], t[i+1]) for t in lines for i in range(len(t)-1)]
    rng = np.random.default_rng(SEED)
    out = {"label": label, "n_triples": len(triples)}
    # kontext: lag1, lag2 nepodminene
    out["lag1_mi"] = perm_excess([a[-1] for a, b in pairs1], [b[0] for a, b in pairs1],
                                 [0]*len(pairs1), rng)
    out["lag2_mi_uncond"] = perm_excess([a[-1] for a, b, c in triples],
                                        [c[0] for a, b, c in triples],
                                        [0]*len(triples), rng)
    # L1: mediator (prvni,posledni) prostredniho
    out["L1_cmi_given_mid_boundary"] = perm_excess(
        [a[-1] for a, b, c in triples], [c[0] for a, b, c in triples],
        [(b[0], b[-1]) for a, b, c in triples], rng)
    # L2: presne prostredni slovo, jen casta (>=20 jako prostredni)
    mid_counts = collections.Counter(b for a, b, c in triples)
    tr2 = [(a, b, c) for a, b, c in triples if mid_counts[b] >= 20]
    out["L2_cmi_given_mid_word_freq20"] = perm_excess(
        [a[-1] for a, b, c in tr2], [c[0] for a, b, c in tr2],
        [b for a, b, c in tr2], rng)
    out["L2_n_distinct_mid_words"] = len({b for a, b, c in tr2})
    return out

def main():
    res = {"criteria_file": "test-lag2-kriteria.md", "seed": SEED, "nperm": NPERM}
    for name in ("ZL3b", "IT2a"):
        corpus = build_corpus_voynich(os.path.join(VOY, "data", f"{name}-n.txt"))
        lines = [toks for _f, toks, _p in corpus["lines"]]
        res[name] = analyse_lines(lines, name)
        print(name, json.dumps(res[name], ensure_ascii=False), flush=True)
        if name == "ZL3b":
            tokens = [t for toks in lines for t in toks]
            sims = []
            for seed in range(10):
                gl, _gf = gen_bigram_word_model(corpus["pairs"], corpus["lines"],
                                                tokens, seed, line_reset=True)
                s = analyse_lines(gl, f"G1lr_seed{seed}")
                sims.append(s)
                print(f"G1lr seed{seed} L1 excess={s['L1_cmi_given_mid_boundary']['excess_nats']} "
                      f"L2 excess={s['L2_cmi_given_mid_word_freq20']['excess_nats']} "
                      f"lag2uncond excess={s['lag2_mi_uncond']['excess_nats']}", flush=True)
            res["G1lr_simulations"] = sims
            for key in ("lag2_mi_uncond", "L1_cmi_given_mid_boundary",
                        "L2_cmi_given_mid_word_freq20"):
                vals = [s[key]["excess_nats"] for s in sims]
                res.setdefault("G1lr_summary", {})[key] = {
                    "excess_mean": round(float(np.mean(vals)), 4),
                    "excess_min": min(vals), "excess_max": max(vals), "values": vals}
    with open(os.path.join(VOY, "lag2.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("saved lag2.json")

if __name__ == "__main__":
    main()
