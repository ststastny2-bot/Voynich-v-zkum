#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kalibrace metody lag-2 v2: synteticka data bez vazby (beta=0) a
s umele vlozenou vazbou cilove populacni podminene MI
0,003 / 0,006 / 0,009 / 0,015 / 0,030 natu.
P_beta(Y|M,X) ∝ P(Y|M) * exp(beta * 1[Y = cil(X)]), cil(X) pevne
zobrazeni (seed 7). Populacni CMI se pocita presne z rozdeleni.
Kazdy replikat bezi celou procedurou v2 (vnitrni volba lam,
mod-4 split, 500 permutaci). MDE = nejmensi uroven s >=8/10
detekcemi (E_prumer > 0,005 a p_perm < 0,01 v obou smerech).
Kriteria predem v test-lag2-v2-kriteria.md (12.12.2026). Seed 42.
"""
import collections
import json
import math
import os
import sys

import numpy as np

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
from test_lag2_v2 import (  # noqa: E402
    parse_file, triples_of, evaluate, split_mod4)

SEED = 42
LEVELS = [0.0, 0.003, 0.006, 0.009, 0.015, 0.030]
NREP = 10
NPERM_CAL = 500


def estimate_base(triples):
    """P(M), P(X|M), P(Y|M) z realnych trojic ZL3b. Generovani
    vzorkuje M z PLNEHO rozdeleni (vcetne ridkych slov), aby brana
    >=20 v treninku pusobila stejne jako u realnych dat.
    'elig' = prostredni slova s cetnosti >=20 v celem korpusu
    (tam se pocita populacni CMI)."""
    mid_counts = collections.Counter(t["b"] for t in triples)
    all_mids = sorted(mid_counts)
    elig = sorted(m for m, c in mid_counts.items() if c >= 20)
    ys = sorted({t["c"][0] for t in triples})
    xs = sorted({t["a"][-1] for t in triples})
    y_idx = {y: i for i, y in enumerate(ys)}
    x_idx = {x: i for i, x in enumerate(xs)}
    m_idx = {m: i for i, m in enumerate(all_mids)}
    nM, nX, nY = len(all_mids), len(xs), len(ys)
    cM = np.zeros(nM)
    cXM = np.zeros((nM, nX))
    cYM = np.zeros((nM, nY))
    for t in triples:
        mi = m_idx[t["b"]]
        cM[mi] += 1
        cXM[mi, x_idx[t["a"][-1]]] += 1
        cYM[mi, y_idx[t["c"][0]]] += 1
    pM = cM / cM.sum()
    pXgM = cXM / cXM.sum(axis=1, keepdims=True)
    pYgM = cYM / cYM.sum(axis=1, keepdims=True)
    elig_idx = np.array([m_idx[m] for m in elig])
    return {"all_mids": all_mids, "elig": elig, "elig_idx": elig_idx,
            "ys": ys, "xs": xs, "pM": pM,
            "pXgM": pXgM, "pYgM": pYgM}


def target_map(xs, ys, seed=7):
    """Pevne zobrazeni koncovka -> preferovany pocatecni znak."""
    rng = np.random.default_rng(seed)
    perm = rng.permutation(len(ys))
    return {x: ys[perm[i % len(ys)]] for i, x in enumerate(xs)}


def population_cmi(base, cmap, beta):
    """Presna I(X;Y|M) konstrukce P_beta, pocitana jen na
    prostrednich slovech s cetnosti >=20 (tam plati brana).
    Vraci (cmi_nats, P_beta(Y|M,X) pro vsechna M)."""
    pM, pXgM, pYgM = base["pM"], base["pXgM"], base["pYgM"]
    ys, xs = base["ys"], base["xs"]
    y_idx = {y: i for i, y in enumerate(ys)}
    tgt = np.array([y_idx[cmap[x]] for x in xs])  # (nX,)
    # P_beta(y|m,x) ∝ pYgM[m,y] * exp(beta) pokud y == cil(x)
    w = np.ones((len(ys), len(xs)))
    w[tgt, np.arange(len(xs))] = math.exp(beta)
    # (nM, nX, nY)
    un = pYgM[:, None, :] * w.T[None, :, :]
    pYgMX = un / un.sum(axis=2, keepdims=True)
    pYgM_beta = np.einsum("mx,mxy->my", pXgM, pYgMX)
    # omezit na eligible M a renormalizovat p(M)
    ei = base["elig_idx"]
    pMe = pM[ei] / pM[ei].sum()
    joint = pMe[:, None, None] * pXgM[ei][:, :, None] * pYgMX[ei]
    ratio = pYgMX[ei] / pYgM_beta[ei][:, None, :]
    with np.errstate(divide="ignore", invalid="ignore"):
        logr = np.where(joint > 0, np.log(np.where(ratio > 0, ratio, 1.0)),
                        0.0)
        terms = joint * logr
    return float(terms.sum()), pYgMX


def beta_for_target(base, cmap, target):
    """Bisekce beta tak, aby populacni CMI = target (target 0 -> 0)."""
    if target <= 0:
        return 0.0, 0.0
    lo, hi = 0.0, 8.0
    for _ in range(30):
        mid = (lo + hi) / 2
        cmi, _ = population_cmi(base, cmap, mid)
        if cmi < target:
            lo = mid
        else:
            hi = mid
    beta = (lo + hi) / 2
    cmi, _ = population_cmi(base, cmap, beta)
    return beta, cmi


def gen_triples(base, cmap, beta, meta_rows, n, rng):
    """Synteticke trojice: m ~ P(M), x ~ P(X|m), y ~ P_beta(Y|m,x).
    Metadata (fnum, section, L, pos, para, page, line_in_page)
    prevzorkovana z realnych trojic."""
    pM, pXgM = base["pM"], base["pXgM"]
    _cmi, pYgMX = population_cmi(base, cmap, beta)
    all_mids, xs, ys = base["all_mids"], base["xs"], base["ys"]
    cumM = np.cumsum(pM)
    cumX = np.cumsum(pXgM, axis=1)
    cumY = np.cumsum(pYgMX, axis=2)
    out = []
    meta_idx = rng.integers(0, len(meta_rows), size=n)
    for k in range(n):
        mi = int(np.searchsorted(cumM, rng.random()))
        xi = int(np.searchsorted(cumX[mi], rng.random()))
        yi = int(np.searchsorted(cumY[mi, xi], rng.random()))
        meta = meta_rows[meta_idx[k]]
        out.append({"a": "q" + xs[xi], "b": all_mids[mi], "c": ys[yi] + "l",
                    "fnum": meta["fnum"], "section": meta["section"],
                    "L": meta["L"], "pos": meta["pos"],
                    "para": meta["para"], "page": meta["page"],
                    "line_in_page": meta["line_in_page"]})
    # 'a' konci na xs[xi] (posledni znak), 'c' zacina na ys[yi];
    # prvni/posledni znaky ostatnich pozic jsou libovolne, metoda
    # pouziva jen a[-1], b, c[0].
    return out


def run_replicate(triples, rng):
    """Cela procedura v2 na jednom syntetickem korpusu, oba modely.
    Detekce replikatu = kombinovane pravidlo (cell NEBO tilt)."""
    out = {}
    for kind in ("cell", "tilt"):
        dirs = {}
        for first, label in ((True, "mod4_train01_test23"),
                             (False, "mod4_train23_test01")):
            tr, te = split_mod4(triples, first)
            d = evaluate(tr, te, NPERM_CAL, rng, kind)
            dirs[label] = {"param": d["param"],
                           "n_test": d["n_test_triples_eligible"],
                           "delta_ll_obs": d["delta_ll_obs"],
                           "excess": d["excess"],
                           "p_perm": d["perm"]["p_perm"]}
        es = [v["excess"] for v in dirs.values()]
        mean_e = sum(es) / len(es)
        detected = bool(mean_e > 0.005
                        and all(v["p_perm"] < 0.01 for v in dirs.values()))
        out[kind] = {"directions": dirs,
                     "mean_excess": round(mean_e, 4),
                     "detected": detected}
    combined = out["cell"]["detected"] or out["tilt"]["detected"]
    out["combined_detected"] = combined
    return out


def main():
    rng = np.random.default_rng(SEED)
    lines = parse_file(os.path.join(VOY, "data", "ZL3b-n.txt"))
    real = triples_of(lines)
    base = estimate_base(real)
    cmap = target_map(base["xs"], base["ys"], seed=7)
    print("cilove zobrazeni (koncovka -> preferovany zacatek):",
          cmap, flush=True)
    res = {"criteria_file": "test-lag2-v2-kriteria.md", "seed": SEED,
           "nrep": NREP, "nperm_calibration": NPERM_CAL,
           "n_triples_per_replicate": len(real),
           "target_map": cmap,
           "levels": {}}
    for target in LEVELS:
        beta, achieved = beta_for_target(base, cmap, target)
        print(f"uroven {target}: beta={beta:.4f} "
              f"populacni CMI={achieved:.4f}", flush=True)
        reps = []
        for r in range(NREP):
            syn = gen_triples(base, cmap, beta, real, len(real), rng)
            rep = run_replicate(syn, rng)
            rep["replicate"] = r
            reps.append(rep)
            print(f"  rep{r}: cell_E={rep['cell']['mean_excess']} "
                  f"tilt_E={rep['tilt']['mean_excess']} "
                  f"detected={rep['combined_detected']}", flush=True)
        det_c = sum(1 for x in reps if x["cell"]["detected"])
        det_t = sum(1 for x in reps if x["tilt"]["detected"])
        det = sum(1 for x in reps if x["combined_detected"])
        res["levels"][str(target)] = {
            "target_cmi_nats": target, "beta": round(beta, 4),
            "achieved_population_cmi_nats": round(achieved, 4),
            "n_detected_combined": det,
            "n_detected_cell": det_c, "n_detected_tilt": det_t,
            "n_replicates": NREP,
            "detection_rate_combined": round(det / NREP, 2),
            "detection_rate_cell": round(det_c / NREP, 2),
            "detection_rate_tilt": round(det_t / NREP, 2),
            "mean_excess_cell": [x["cell"]["mean_excess"] for x in reps],
            "mean_excess_tilt": [x["tilt"]["mean_excess"] for x in reps],
            "replicates": reps}
    # MDE: nejmensi uroven s >=8/10 detekcemi (kombinovane i po modelech)
    def mde_for(key):
        prev = None
        for target in LEVELS:
            lv = res["levels"][str(target)]
            if lv[key] >= 8:
                return {"mde_le_target": target, "previous_level": prev,
                        "detection_rate": lv["detection_rate_combined"]
                        if key == "n_detected_combined"
                        else round(lv[key] / NREP, 2)}
            prev = target
        return {"mde_le_target": None,
                "note": "zadna uroven do 0,030 nedosahla 8/10 detekci",
                "previous_level": prev}
    res["MDE"] = {"combined": mde_for("n_detected_combined"),
                  "cell": mde_for("n_detected_cell"),
                  "tilt": mde_for("n_detected_tilt")}
    # falešně pozitivní míra kombinovaného pravidla na nulové úrovni
    res["false_positive_rate_null"] = \
        res["levels"]["0.0"]["detection_rate_combined"]
    with open(os.path.join(VOY, "lag2_v2_kalibrace.json"), "w",
              encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("saved lag2_v2_kalibrace.json")
    print("MDE:", json.dumps(res["MDE"], ensure_ascii=False))


if __name__ == "__main__":
    main()
