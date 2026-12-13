#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lag-2 test - rodina koncovek y: nesou -ey/-hy vic nez -dy?
Kriteria predem v test-rodina-y-kriteria.md (13.12.2026). Seed 42.
Metoda = test koncovek (test_lag2_koncovky.py) uroven 2 (X2 = posledni
dva znaky slova i), tilt model (primarni); primarni metrika
D(A,B) = E_A - E_B, kde E_x je prebytek DeltaLL tilt modelu nad
permutacni nulou (2000 permutaci X2 uvnitr vrstev stejneho M),
na teze permutacni sade pro obe koncovky.
Interpretace D_perm (zapsana predem): pro permutaci k je
E_x^(k) centrovany permutovany prebytek, tj. (prumerna DeltaLL
pro koncovku x v permutaci k) minus (prumer pres vsechny
permutace); D_perm[k] = E_A^(k) - E_B^(k); p_perm = podil
permutaci s D_perm >= pozorovane D. To je spravny permutacni
test rozdilu (surove necentrovane prumery by porovnavaly
nesoumeritelne veliciny).
Párování na sdílených M, řezy pozice/sekce/Currier/četnost/
předchozí token, TOP10-removed, shoda přepisů; G1lr kontrola.
Buněčný model se nepočítá (zapsáno předem v kritériích).
"""
import argparse
import collections
import json
import math
import os
import sys

import numpy as np

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
from test_karel_rl import section_of  # noqa: E402
from test_lag2_v2 import (  # noqa: E402
    parse_file, triples_of, Model, choose_param, split_mod4,
    split_parity)
from test_lag2_koncovky import x2_triples  # noqa: E402
from test_alternativni_vysvetleni import (  # noqa: E402
    build_corpus_voynich, gen_bigram_word_model)

SEED = 42
NPERM = 2000
NBOOT = 1000
PAIRS_PRIMARY = [("ey", "dy"), ("hy", "dy")]
PAIRS_SECONDARY = [("ey", "ky"), ("ey", "ty"), ("hy", "ky"),
                   ("hy", "ty"), ("ey", "hy")]
PAIRS = PAIRS_PRIMARY + PAIRS_SECONDARY
PAIR_KEYS = [f"{a}_vs_{b}" for a, b in PAIRS]


# ------------------------------------------------------------------ helpers
def binom_sf(k, n, p=0.5):
    """P(X >= k) pro X ~ Bin(n, p), presne."""
    if n == 0:
        return None
    return round(sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i)
                     for i in range(k, n + 1)), 4)


def bootstrap_ci_d(fnums, dll_obs, sel_a, sel_b, pm_a, pm_b, nboot, rng):
    """95% interval D pres testovaci folia (blokovy bootstrap,
    prevzorkovani folii s vracenim). pm_a/pm_b = permutacni
    prumery (pevne). Vraci (se, lo, hi)."""
    folios = np.unique(fnums)
    fidx = np.searchsorted(folios, fnums)
    nf = len(folios)
    if nf < 2:
        return None, None, None
    sum_a = np.bincount(fidx[sel_a], weights=dll_obs[sel_a],
                        minlength=nf)
    n_a = np.bincount(fidx[sel_a], minlength=nf).astype(float)
    sum_b = np.bincount(fidx[sel_b], weights=dll_obs[sel_b],
                        minlength=nf)
    n_b = np.bincount(fidx[sel_b], minlength=nf).astype(float)
    samp = rng.integers(0, nf, size=(nboot, nf))
    sa = sum_a[samp].sum(axis=1)
    ca = n_a[samp].sum(axis=1)
    sb = sum_b[samp].sum(axis=1)
    cb = n_b[samp].sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        d = (sa / ca - pm_a) - (sb / cb - pm_b)
    d = d[np.isfinite(d)]
    if len(d) < 10:
        return None, None, None
    se = float(d.std(ddof=1))
    return se, None, None  # meze se dopoctou z D a SE v volajicim


def build_masks(te_o, tr_orig, line_len, line_toks, agree_loci):
    """Masky pres testovaci trojice (originalni, nezakodovane).
    Vraci (masks, info)."""
    n = len(te_o)
    m_counts = collections.Counter(t["b"] for t in tr_orig)
    mx_counts = collections.Counter((t["b"], t["a"][-2:])
                                    for t in tr_orig)
    cell_counts = collections.Counter(
        (t["b"], t["a"][-2:], t["c"][0]) for t in tr_orig)
    mids = [t["b"] for t in te_o]
    x2s = [t["a"][-2:] for t in te_o]
    cells = [(t["b"], t["a"][-2:], t["c"][0]) for t in te_o]
    masks = {"full": np.ones(n, dtype=bool)}
    for a, b in PAIRS:
        masks[f"sharedM_{a}_{b}"] = np.array(
            [mx_counts[(m, a)] >= 5 and mx_counts[(m, b)] >= 5
             for m in mids])
    masks["pos_first"] = np.array([
        t["pos"] < line_len[(t["page"], t["line_in_page"])] / 2
        for t in te_o])
    masks["pos_second"] = ~masks["pos_first"]
    masks["currierB"] = np.array([t["L"] == "B" for t in te_o])
    sec_counts = collections.Counter(t["section"] for t in te_o)
    largest = sec_counts.most_common(1)[0][0]
    masks["outside_largest_section"] = np.array(
        [t["section"] != largest for t in te_o])
    cvals = np.array([m_counts[m] for m in mids], dtype=float)
    q33, q66 = np.percentile(cvals, [100 / 3, 200 / 3])
    masks["freq_tercile_1"] = cvals <= q33
    masks["freq_tercile_2"] = (cvals > q33) & (cvals <= q66)
    masks["freq_tercile_3"] = cvals > q66
    prev = []
    for t in te_o:
        toks = line_toks[(t["page"], t["line_in_page"])]
        prev.append(toks[t["pos"] - 1] if t["pos"] > 0 else None)
    masks["prev_y"] = np.array([p is not None and p[-1] == "y"
                                for p in prev])
    masks["prev_other"] = np.array([p is not None and p[-1] != "y"
                                    for p in prev])
    masks["line_start"] = np.array([p is None for p in prev])
    for a, b in PAIRS:
        top_a = {key for key, _c in collections.Counter(
            (t["b"], t["a"][-2:], t["c"][0]) for t in tr_orig
            if t["a"][-2:] == a).most_common(10)}
        top_b = {key for key, _c in collections.Counter(
            (t["b"], t["a"][-2:], t["c"][0]) for t in tr_orig
            if t["a"][-2:] == b).most_common(10)}
        masks[f"top10removed_{a}_{b}"] = np.array(
            [c not in top_a and c not in top_b for c in cells])
    top20m = {m for m, _c in m_counts.most_common(20)}
    masks["top20M_removed"] = np.array([m not in top20m for m in mids])
    masks["common"] = np.array([
        (t["page"], t["line_in_page"], t["pos"]) in agree_loci
        for t in te_o])
    info = {"largest_section": largest,
            "freq_tercile_bounds": [round(float(q33), 1),
                                    round(float(q66), 1)],
            "n_test_common": int(masks["common"].sum()),
            "n_top20M": len(top20m)}
    return masks, info


def relevant_masks(a, b):
    return ["full", f"sharedM_{a}_{b}", "pos_first", "pos_second",
            "currierB", "outside_largest_section",
            "freq_tercile_1", "freq_tercile_2", "freq_tercile_3",
            "prev_y", "prev_other", "line_start",
            f"top10removed_{a}_{b}", "top20M_removed", "common"]


def direction_stats(arr, te_o, xstr, masks, pairs, nperm, rng, nboot):
    """Jedna permutacni sada na smer pro vsechny koncovky a masky.
    Vraci E podle koncovky (full), kontrasty D podle masek
    a znamenkovou shodu po M."""
    logp0, logp1mat, x_idx = arr["logp0"], arr["logp1mat"], arr["x_idx"]
    n = len(x_idx)
    idx = np.arange(n)
    seen = x_idx >= 0
    x = np.where(seen, x_idx, 0)
    dll_obs = np.where(seen, logp1mat[idx, x] - logp0, 0.0)
    groups = collections.defaultdict(list)
    for i, t in enumerate(te_o):
        if seen[i]:
            groups[t["b"]].append(i)
    glist = [np.array(v) for v in groups.values() if len(v) > 1]
    vals = sorted({xstr[i] for i in range(n) if seen[i]})
    code_of = {v: i for i, v in enumerate(vals)}
    K = len(vals)
    ec = np.array([code_of[xstr[i]] if seen[i] else -1
                   for i in range(n)])
    mcode = {}
    for name, m in masks.items():
        mm = np.array(m, dtype=bool) & seen
        mcode[name] = np.where(mm, ec, -1)
    obs, counts = {}, {}
    for name, c in mcode.items():
        sel = c >= 0
        obs[name] = np.bincount(c[sel], weights=dll_obs[sel],
                                minlength=K)
        counts[name] = np.bincount(c[sel], minlength=K).astype(float)
    perm = {name: np.zeros((nperm, K)) for name in mcode}
    for k in range(nperm):
        xp = x.copy()
        for g in glist:
            xp[g] = xp[rng.permutation(g)]
        dllp = np.where(seen, logp1mat[idx, xp] - logp0, 0.0)
        for name, c in mcode.items():
            sel = c >= 0
            perm[name][k] = np.bincount(c[sel], weights=dllp[sel],
                                       minlength=K)
    endings = {}
    for v in vals:
        e = code_of[v]
        nv = counts["full"][e]
        if nv == 0:
            continue
        pm = perm["full"][:, e] / nv
        o = obs["full"][e] / nv
        endings[v] = {
            "n_test": int(nv),
            "delta_ll_obs": round(float(o), 4),
            "perm_mean": round(float(pm.mean()), 4),
            "perm_sd": round(float(pm.std()), 4),
            "excess": round(float(o - pm.mean()), 4),
            "p_perm": round(float((pm >= o).mean()), 4)}
    fnums = np.array([t["fnum"] for t in te_o])
    contrasts = {}
    for a, b in pairs:
        key = f"{a}_vs_{b}"
        if a not in code_of or b not in code_of:
            contrasts[key] = {"note": "koncovka chybi v testu"}
            continue
        ea, eb = code_of[a], code_of[b]
        per_mask = {}
        for name in relevant_masks(a, b):
            if name not in mcode:
                continue
            n_a = counts[name][ea]
            n_b = counts[name][eb]
            if n_a < 10 or n_b < 10:
                per_mask[name] = {"n_A": int(n_a), "n_B": int(n_b),
                                  "note": "malé n (<10)"}
                continue
            pm_a = perm[name][:, ea] / n_a
            pm_b = perm[name][:, eb] / n_b
            e_a = obs[name][ea] / n_a - pm_a.mean()
            e_b = obs[name][eb] / n_b - pm_b.mean()
            d = e_a - e_b
            d_perm = (pm_a - pm_a.mean()) - (pm_b - pm_b.mean())
            p = float((d_perm >= d).mean())
            sd = float(d_perm.std())
            sel_a = (ec == ea) & (mcode[name] >= 0)
            sel_b = (ec == eb) & (mcode[name] >= 0)
            se, _lo, _hi = bootstrap_ci_d(
                fnums, dll_obs, sel_a, sel_b, float(pm_a.mean()),
                float(pm_b.mean()), nboot, rng)
            ci = ([round(float(d - 1.96 * se), 4),
                   round(float(d + 1.96 * se), 4)]
                  if se is not None else None)
            per_mask[name] = {
                "n_A": int(n_a), "n_B": int(n_b),
                "E_A": round(float(e_a), 4),
                "E_B": round(float(e_b), 4),
                "D": round(float(d), 4),
                "p_perm": round(p, 4),
                "perm_sd": round(sd, 4),
                "boot_se": round(se, 4) if se is not None else None,
                "ci95": ci}
        contrasts[key] = per_mask
    sign = {}
    for a, b in pairs:
        if a not in code_of or b not in code_of:
            continue
        by_m = collections.defaultdict(lambda: [[], []])
        for i, t in enumerate(te_o):
            if not seen[i]:
                continue
            if xstr[i] == a:
                by_m[t["b"]][0].append(float(dll_obs[i]))
            elif xstr[i] == b:
                by_m[t["b"]][1].append(float(dll_obs[i]))
        wins = tot = 0
        for _m, (la, lb) in by_m.items():
            if len(la) >= 3 and len(lb) >= 3:
                tot += 1
                if sum(la) / len(la) > sum(lb) / len(lb):
                    wins += 1
        if tot:
            sign[f"{a}_vs_{b}"] = {
                "n_M": tot, "n_wins_A": wins,
                "share_A_gt_B": round(wins / tot, 4),
                "p_binom_onesided": binom_sf(wins, tot)}
    return {"endings_full": endings, "contrasts": contrasts,
            "sign_agreement": sign, "n_test_seen": int(seen.sum())}


def run_direction(tr_orig, te_orig, tr2, te2, line_toks, agree_loci,
                  nperm, rng, pairs, nboot, mask_names=None):
    """Jeden smer (mod-4 nebo paritni): trenink tilt modelu,
    test, permutacni sada, kontrasty."""
    param, details = choose_param(tr2, "tilt")
    model = Model(tr2)
    idxs = [i for i, t in enumerate(te2) if t["b"] in model.elig_set]
    te_e = [te2[i] for i in idxs]
    te_o = [te_orig[i] for i in idxs]
    arr = model.arrays(te_e, param, "tilt")
    line_len = {k: len(v) for k, v in line_toks.items()}
    masks, info = build_masks(te_o, tr_orig, line_len, line_toks,
                              agree_loci)
    if mask_names is not None:
        masks = {k: v for k, v in masks.items() if k in mask_names}
    xstr = [t["a"][-2:] for t in te_o]
    st = direction_stats(arr, te_o, xstr, masks, pairs, nperm, rng,
                         nboot)
    st["gamma"] = param
    st["gamma_inner_details"] = details
    st["n_train_triples"] = len(tr2)
    st["n_test_triples_eligible"] = len(te_e)
    st["mask_info"] = info
    tot_n = sum(v["n_test"] for v in st["endings_full"].values())
    tot_e = sum(v["excess"] * v["n_test"]
                for v in st["endings_full"].values()) / tot_n if tot_n \
        else None
    st["total_excess_weighted"] = round(tot_e, 4) if tot_e is not None \
        else None
    return st


def mean_over_directions(dirs):
    """Prumer D / p / E pres oba smery pro kazdy par a masku."""
    out = {}
    for key in PAIR_KEYS:
        per_mask = {}
        masks = sorted({m for d in dirs.values()
                        for m in d["contrasts"].get(key, {})
                        if isinstance(d["contrasts"][key].get(m), dict)
                        and "D" in d["contrasts"][key][m]})
        for m in masks:
            rows = [d["contrasts"][key][m] for d in dirs.values()
                    if m in d["contrasts"].get(key, {})
                    and "D" in d["contrasts"][key][m]]
            if not rows:
                continue
            per_mask[m] = {
                "n_A_pooled": int(sum(r["n_A"] for r in rows)),
                "n_B_pooled": int(sum(r["n_B"] for r in rows)),
                "D_mean": round(sum(r["D"] for r in rows) / len(rows), 4),
                "D_by_direction": [r["D"] for r in rows],
                "p_perm_mean": round(
                    sum(r["p_perm"] for r in rows) / len(rows), 4),
                "p_perm_by_direction": [r["p_perm"] for r in rows],
                "perm_sd_mean": round(
                    sum(r["perm_sd"] for r in rows) / len(rows), 4),
                "E_A_mean": round(
                    sum(r["E_A"] for r in rows) / len(rows), 4),
                "E_B_mean": round(
                    sum(r["E_B"] for r in rows) / len(rows), 4),
                "ci95_mean": [round(sum(r["ci95"][0] for r in rows
                                       if r["ci95"]) / len(rows), 4),
                              round(sum(r["ci95"][1] for r in rows
                                       if r["ci95"]) / len(rows), 4)]
                if all(r["ci95"] for r in rows) else None}
        out[key] = per_mask
    return out


def mean_endings_over_directions(dirs):
    out = {}
    endings = sorted({v for d in dirs.values()
                      for v in d["endings_full"]})
    for v in endings:
        rows = [d["endings_full"][v] for d in dirs.values()
                if v in d["endings_full"]]
        out[v] = {
            "n_test_pooled": int(sum(r["n_test"] for r in rows)),
            "excess_mean": round(
                sum(r["excess"] for r in rows) / len(rows), 4),
            "excess_by_direction": [r["excess"] for r in rows],
            "p_perm_mean": round(
                sum(r["p_perm"] for r in rows) / len(rows), 4)}
    return out


def run_g1lr(nperm, n_sims, rng, pairs, nboot):
    print("== G1lr kontrola (tilt, uroven 2) ==", flush=True)
    corpus = build_corpus_voynich(os.path.join(VOY, "data",
                                              "ZL3b-n.txt"))
    tokens = [t for _f, toks, _p in corpus["lines"] for t in toks]
    out = {"sims": []}
    for seed in range(n_sims):
        gl, gf = gen_bigram_word_model(corpus["pairs"],
                                       corpus["lines"], tokens, seed,
                                       line_reset=True)
        lines = [{"page": f"f{f}r", "fnum": f,
                  "section": section_of(f), "L": "?",
                  "toks": toks, "para": False, "line_in_page": 0}
                 for toks, f in zip(gl, gf)]
        triples = triples_of(lines)
        triples2, _codes = x2_triples(triples)
        sim = {"seed": seed, "directions": {}}
        for first, label in ((True, "mod4_train01_test23"),
                             (False, "mod4_train23_test01")):
            tr2, te2 = split_mod4(triples2, first)
            tr_o, te_o = split_mod4(triples, first)
            param, _d = choose_param(tr2, "tilt")
            model = Model(tr2)
            idxs = [i for i, t in enumerate(te2)
                    if t["b"] in model.elig_set]
            te_e = [te2[i] for i in idxs]
            te_o = [te_o[i] for i in idxs]
            arr = model.arrays(te_e, param, "tilt")
            masks = {"full": np.ones(len(te_e), dtype=bool)}
            st = direction_stats(arr, te_o,
                                 [t["a"][-2:] for t in te_o], masks,
                                 pairs, nperm, rng, nboot)
            sim["directions"][label] = {
                "gamma": param,
                "contrasts": st["contrasts"],
                "endings_full": st["endings_full"]}
            print(f"  G1lr seed{seed} {label}: gamma={param} "
                  f"E_total={st and sum(v['excess'] * v['n_test'] for v in st['endings_full'].values()) / max(1, sum(v['n_test'] for v in st['endings_full'].values())):.4f}",
                  flush=True)
        sim["mean_D"] = {}
        for key in PAIR_KEYS:
            ds = [sim["directions"][l]["contrasts"][key]["full"]["D"]
                  for l in sim["directions"]
                  if "full" in sim["directions"][l]["contrasts"]
                  .get(key, {})
                  and "D" in sim["directions"][l]["contrasts"][key]
                  ["full"]]
            sim["mean_D"][key] = (round(sum(ds) / len(ds), 4)
                                  if ds else None)
        out["sims"].append(sim)
    out["max_mean_D"] = {}
    for key in PAIR_KEYS:
        vals = [s["mean_D"][key] for s in out["sims"]
                if s["mean_D"].get(key) is not None]
        out["max_mean_D"][key] = round(max(vals), 4) if vals else None
    return out


def check_verdict(res):
    """Mechanicke vyhodnoceni kriterii verdiktu z mod4_mean."""
    g1 = res["G1lr_control"]["max_mean_D"]
    check = {"primary": {}, "verdict": "NEROZHODNUTO",
             "notes": []}
    all_diff = True
    all_same = True
    for a, b in PAIRS_PRIMARY:
        key = f"{a}_vs_{b}"
        per_tr = {}
        for name in ("ZL3b", "IT2a"):
            mm = res[name]["mod4_mean"][key]
            full = mm.get("full", {})
            sh = mm.get(f"sharedM_{a}_{b}", {})
            com = mm.get("common", {})
            top = mm.get(f"top10removed_{a}_{b}", {})
            d = full.get("D_mean")
            p = full.get("p_perm_mean")
            d_cells = full.get("D_by_direction", [])
            # bunky: 2 smery x 2 prepisy -> kontrola az po obou
            per_tr[name] = {
                "D": d, "p_perm_mean": p,
                "D_by_direction": d_cells,
                "D_sharedM": sh.get("D_mean"),
                "D_shoda": com.get("D_mean"),
                "D_top10removed": top.get("D_mean"),
                "cond_a_D_gt_0004": d is not None and d > 0.004,
                "cond_b_p_lt_001": p is not None and p < 0.01,
                "cond_c_above_G1lr": (
                    d is not None and g1.get(key) is not None
                    and d > g1[key]),
                "cond_d_sharedM_gt_0002": (
                    sh.get("D_mean") is not None
                    and sh["D_mean"] > 0.002),
                "cond_e_shoda_gt_0002": (
                    com.get("D_mean") is not None
                    and com["D_mean"] > 0.002),
                "cond_f_top10_gt_0002": (
                    top.get("D_mean") is not None
                    and top["D_mean"] > 0.002),
                "same_a_absD_lt_00015": (
                    d is not None and abs(d) < 0.0015),
                "same_b_p_gt_005": p is not None and p > 0.05,
                "same_c_absSharedM_lt_00015": (
                    sh.get("D_mean") is not None
                    and abs(sh["D_mean"]) < 0.0015),
            }
        # (b) navic D > 0 v kazdem ze 4 smeru x prepisu
        cells = [d for name in ("ZL3b", "IT2a")
                 for d in per_tr[name]["D_by_direction"]]
        per_tr["D_gt_0_all_4_cells"] = bool(cells) and all(
            d > 0 for d in cells)
        for name in ("ZL3b", "IT2a"):
            per_tr[name]["cond_b_all"] = (
                per_tr[name]["cond_b_p_lt_001"]
                and per_tr["D_gt_0_all_4_cells"])
        check["primary"][key] = per_tr
        diff_ok = all(
            per_tr[n]["cond_a_D_gt_0004"]
            and per_tr[n]["cond_b_all"]
            and per_tr[n]["cond_c_above_G1lr"]
            and per_tr[n]["cond_d_sharedM_gt_0002"]
            and per_tr[n]["cond_e_shoda_gt_0002"]
            and per_tr[n]["cond_f_top10_gt_0002"]
            for n in ("ZL3b", "IT2a"))
        same_ok = all(
            per_tr[n]["same_a_absD_lt_00015"]
            and per_tr[n]["same_b_p_gt_005"]
            and per_tr[n]["same_c_absSharedM_lt_00015"]
            for n in ("ZL3b", "IT2a"))
        if not diff_ok:
            all_diff = False
        if not same_ok:
            all_same = False
    if all_diff:
        check["verdict"] = "ROZDÍL MEZI KONCOVKAMI"
    elif all_same:
        check["verdict"] = "STEJNÉ CHOVÁNÍ"
    else:
        check["verdict"] = "NEROZHODNUTO"
    return check


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nperm", type=int, default=NPERM)
    ap.add_argument("--quick", action="store_true",
                    help="smoke test: 50 permutaci, 1 G1lr simulace, "
                         "200 bootstrapu")
    args = ap.parse_args()
    nperm = 50 if args.quick else args.nperm
    n_g1lr = 1 if args.quick else 5
    nboot = 200 if args.quick else NBOOT
    rng = np.random.default_rng(SEED)
    res = {"criteria_file": "test-rodina-y-kriteria.md",
           "seed": SEED, "alpha": 0.1, "nperm": nperm,
           "nboot": nboot, "n_g1lr_sims": n_g1lr,
           "split_primary": "folio mod 4, both directions",
           "split_secondary": "folio parity, both directions",
           "model": "tilt (gamma volena na treninku, mod 8)",
           "pairs_primary": [list(p) for p in PAIRS_PRIMARY],
           "pairs_secondary": [list(p) for p in PAIRS_SECONDARY]}
    data = {}
    for name, fname in (("ZL3b", "ZL3b-n.txt"), ("IT2a", "IT2a-n.txt")):
        lines = parse_file(os.path.join(VOY, "data", fname))
        triples = triples_of(lines)
        data[name] = {"lines": lines, "triples": triples}
        print(f"== {name}: {len(lines)} radku, {len(triples)} trojic",
              flush=True)
    # shoda lokusu mezi prepisy (pred hlavnim vypoctem)
    def locus_map(triples):
        return {(t["page"], t["line_in_page"], t["pos"]): t
                for t in triples}
    mz = locus_map(data["ZL3b"]["triples"])
    mi = locus_map(data["IT2a"]["triples"])
    common_loci = set(mz) & set(mi)
    agree = {k for k in common_loci
             if (mz[k]["a"], mz[k]["b"], mz[k]["c"])
             == (mi[k]["a"], mi[k]["b"], mi[k]["c"])}
    res["transcription_agreement"] = {
        "n_loci_common": len(common_loci),
        "n_loci_agree_exact_triple": len(agree),
        "agree_share_of_common": round(len(agree) / len(common_loci), 4)
        if common_loci else None}
    print(f"shoda prepisu: {len(agree)}/{len(common_loci)} lokusu",
          flush=True)
    for name in ("ZL3b", "IT2a"):
        lines = data[name]["lines"]
        triples = data[name]["triples"]
        triples2, _codes = x2_triples(triples)
        line_toks = {(ln["page"], ln["line_in_page"]): ln["toks"]
                     for ln in lines}
        d = {"n_lines": len(lines), "n_triples_all": len(triples),
             "n_folios": len({t["fnum"] for t in triples})}
        d["mod4"] = {}
        for first, label in ((True, "mod4_train01_test23"),
                             (False, "mod4_train23_test01")):
            print(f"== {name} {label} ==", flush=True)
            tr2, te2 = split_mod4(triples2, first)
            tr_o, te_o = split_mod4(triples, first)
            d["mod4"][label] = run_direction(
                tr_o, te_o, tr2, te2, line_toks, agree, nperm, rng,
                PAIRS, nboot)
            print(f"  gamma={d['mod4'][label]['gamma']} "
                  f"E_total={d['mod4'][label]['total_excess_weighted']}",
                  flush=True)
        d["mod4_mean"] = mean_over_directions(d["mod4"])
        d["endings_mean"] = mean_endings_over_directions(d["mod4"])
        # paritni split (sekundarni, jen full maska)
        d["parity"] = {}
        for first, label in ((True, "parity_even_train_odd_test"),
                             (False, "parity_odd_train_even_test")):
            print(f"== {name} {label} (parita) ==", flush=True)
            tr2, te2 = split_parity(triples2, first)
            tr_o, te_o = split_parity(triples, first)
            d["parity"][label] = run_direction(
                tr_o, te_o, tr2, te2, line_toks, agree, nperm, rng,
                PAIRS, nboot, mask_names={"full"})
            print(f"  gamma={d['parity'][label]['gamma']}",
                  flush=True)
        d["parity_mean"] = mean_over_directions(d["parity"])
        res[name] = d
    res["G1lr_control"] = run_g1lr(nperm, n_g1lr, rng, PAIRS, nboot)
    res["verdict_check"] = check_verdict(res)
    print("VERDIKT:", res["verdict_check"]["verdict"], flush=True)
    with open(os.path.join(VOY, "rodina_y.json"), "w",
              encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("saved rodina_y.json")


if __name__ == "__main__":
    main()
