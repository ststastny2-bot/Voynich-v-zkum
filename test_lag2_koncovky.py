#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lag-2 test - koncovky: nese reziduum konkretni koncovka (r/l a dalsi
kandidati na kontextove operatory), nebo je plosne?
Kriteria predem v test-lag2-koncovky-kriteria.md (12.12.2026). Seed 42.
Metoda = v2 (test_lag2_v2.py): mod-4 split folii, tilt (primarni)
a bunecny (sekundarni) model, primarni metrika E = prebytek DeltaLL
nad permutacni nulou (2000 permutaci X uvnitr vrstev M).
Rozklad E podle koncovky X (posledni znak slova i) a X2 (posledni
dva znaky); leave-ending-out; G1lr kontrola.
"""
import argparse
import collections
import json
import math
import os
import re
import sys

import numpy as np

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
from test_karel_rl import section_of  # noqa: E402,F401
from test_lag2_v2 import (  # noqa: E402
    parse_file, triples_of, Model, choose_param, evaluate,
    split_mod4, split_parity)
from test_alternativni_vysvetleni import (  # noqa: E402
    build_corpus_voynich, gen_bigram_word_model)

SEED = 42
NPERM = 2000


# ------------------------------------------------------------------ helpers
def lean_eval(train, test, kind, param=None):
    """Trenink modelu + pole pro test; bez permutaci (ty dela
    ending_perm_stats). Vraci (model, param, test_e, arr)."""
    if param is None:
        param, _details = choose_param(train, kind)
    model = Model(train)
    te = [t for t in test if t["b"] in model.elig_set]
    arr = model.arrays(te, param, kind)
    return model, param, te, arr


def _perm_groups(triples, seen):
    groups = collections.defaultdict(list)
    for i, t in enumerate(triples):
        if seen[i]:
            groups[t["b"]].append(i)
    return [np.array(v) for v in groups.values() if len(v) > 1]


def ending_perm_stats(arr, triples, xstr, nperm, rng):
    """Rozklad E podle koncovky na jednom smeru.
    xstr: list retezcu koncovek (X nebo X2) pro kazdou testovaci
    trojici. Jedna permutacni sada slouzi vsem koncovkam:
    permutuje se X uvnitr vrstev M; podmnoziny jsou dany
    puvodnim X. Vraci dict koncovka -> statistiky + celkove E
    a take leave-ending-out a B-only rezy."""
    logp0, logp1mat, x_idx = arr["logp0"], arr["logp1mat"], arr["x_idx"]
    n = len(x_idx)
    idx = np.arange(n)
    seen = x_idx >= 0
    x = np.where(seen, x_idx, 0)
    dll_obs = np.where(seen, logp1mat[idx, x] - logp0, 0.0)
    glist = _perm_groups(triples, seen)
    vals = sorted({xstr[i] for i in range(n) if seen[i]})
    code_of = {v: i for i, v in enumerate(vals)}
    K = len(vals)
    ec = np.array([code_of[xstr[i]] if seen[i] else -1 for i in range(n)])
    isB = np.array([1 if t["L"] == "B" else 0 for t in triples])
    # kod = ec*2 + isB pro videne; 2K = kos pro nevidene
    code = np.where(seen, ec * 2 + isB, 2 * K)
    counts = np.bincount(code, minlength=2 * K + 1).astype(float)
    obs_sums = np.bincount(code, weights=dll_obs, minlength=2 * K + 1)
    perm_sums = np.empty((nperm, 2 * K + 1))
    for k in range(nperm):
        xp = x.copy()
        for g in glist:
            xp[g] = xp[rng.permutation(g)]
        dllp = np.where(seen, logp1mat[idx, xp] - logp0, 0.0)
        perm_sums[k] = np.bincount(code, weights=dllp,
                                   minlength=2 * K + 1)
    n_seen = float(counts[:2 * K].sum())
    nB_seen = float(counts[1:2 * K:2].sum())
    tot_obs = float(obs_sums[:2 * K].sum())
    tot_perm = perm_sums[:, :2 * K].sum(axis=1)
    total = {
        "n_test_seen": int(n_seen),
        "n_test_all": int(n),
        "delta_ll_obs": round(tot_obs / n_seen, 4) if n_seen else None,
        "perm_mean": round(float(tot_perm.mean()) / n_seen, 4)
        if n_seen else None,
        "excess": round(tot_obs / n_seen - float(tot_perm.mean()) / n_seen, 4)
        if n_seen else None,
        "p_perm": round(float((tot_perm / n_seen >= tot_obs / n_seen).mean()), 4)
        if n_seen else None,
    }
    # folio SE pro celkove dll_obs
    total["folio_se_dll"] = _folio_se(dll_obs, triples, seen)
    out = {}
    for v in vals:
        e = code_of[v]
        n_v = counts[2 * e] + counts[2 * e + 1]
        n_vB = counts[2 * e + 1]
        o_v = obs_sums[2 * e] + obs_sums[2 * e + 1]
        o_vB = obs_sums[2 * e + 1]
        pm_v = perm_sums[:, 2 * e] + perm_sums[:, 2 * e + 1]
        pm_vB = perm_sums[:, 2 * e + 1]
        # leave-out (celkem a jen B)
        o_r = tot_obs - o_v
        n_r = n_seen - n_v
        pm_r = tot_perm - pm_v
        o_rB = float(obs_sums[1:2 * K:2].sum()) - o_vB
        n_rB = nB_seen - n_vB
        pm_rB = perm_sums[:, 1:2 * K:2].sum(axis=1) - pm_vB
        mask_v = np.array([seen[i] and xstr[i] == v for i in range(n)])
        out[v] = {
            "n_test": int(n_v),
            "n_test_B": int(n_vB),
            "delta_ll_obs": round(float(o_v / n_v), 4) if n_v else None,
            "perm_mean": round(float(pm_v.mean() / n_v), 4) if n_v else None,
            "perm_sd": round(float(pm_v.std() / n_v), 4) if n_v else None,
            "excess": round(float(o_v / n_v - pm_v.mean() / n_v), 4)
            if n_v else None,
            "p_perm": round(float((pm_v / n_v >= o_v / n_v).mean()), 4)
            if n_v else None,
            "folio_se_dll": _folio_se(dll_obs, triples, mask_v),
            "excess_B": round(float(o_vB / n_vB - pm_vB.mean() / n_vB), 4)
            if n_vB >= 50 else None,
            "p_perm_B": round(float((pm_vB / n_vB >= o_vB / n_vB).mean()), 4)
            if n_vB >= 50 else None,
            "n_test_B_for_p": int(n_vB),
            "leaveout_excess": round(
                float(o_r / n_r - pm_r.mean() / n_r), 4) if n_r else None,
            "leaveout_p_perm": round(
                float((pm_r / n_r >= o_r / n_r).mean()), 4) if n_r else None,
            "leaveout_excess_B": round(
                float(o_rB / n_rB - pm_rB.mean() / n_rB), 4)
            if n_rB >= 50 else None,
            "leaveout_p_perm_B": round(
                float((pm_rB / n_rB >= o_rB / n_rB).mean()), 4)
            if n_rB >= 50 else None,
            "contribution_share": None,  # doplni se po prumeru smeru
        }
    return {"total": total, "by_ending": out, "endings": vals}


def _folio_se(dll_arr, triples, mask):
    """SE prumeru dll pres folia (popisne)."""
    per = collections.defaultdict(lambda: [0.0, 0])
    for t, d, m in zip(triples, dll_arr, mask):
        if m:
            per[t["fnum"]][0] += float(d)
            per[t["fnum"]][1] += 1
    if len(per) < 2:
        return None
    fm = np.array([v[0] / v[1] for v in per.values()])
    return round(float(fm.std(ddof=1) / math.sqrt(len(fm))), 4)


def mask_perm_stats(arr, triples, keep_mask, nperm, rng):
    """E na podmnozine testovacich trojic dane keep_mask
    (bool pole), permutacni nula uvnitr M na teze podmnozine."""
    logp0, logp1mat, x_idx = arr["logp0"], arr["logp1mat"], arr["x_idx"]
    n = len(x_idx)
    idx = np.arange(n)
    seen = x_idx >= 0
    keep = np.array(keep_mask) & seen
    x = np.where(seen, x_idx, 0)
    dll_obs = np.where(keep, logp1mat[idx, x] - logp0, 0.0)
    glist = _perm_groups(triples, keep)
    n_keep = int(keep.sum())
    obs = float(dll_obs.sum()) / n_keep if n_keep else 0.0
    vals = np.empty(nperm)
    for k in range(nperm):
        xp = x.copy()
        for g in glist:
            xp[g] = xp[rng.permutation(g)]
        dllp = np.where(keep, logp1mat[idx, xp] - logp0, 0.0)
        vals[k] = float(dllp.sum()) / n_keep if n_keep else 0.0
    return {"n_test": n_keep, "delta_ll_obs": round(obs, 4),
            "perm_mean": round(float(vals.mean()), 4),
            "perm_sd": round(float(vals.std()), 4),
            "excess": round(obs - float(vals.mean()), 4),
            "p_perm": round(float((vals >= obs).mean()), 4),
            "nperm": nperm}


def x2_triples(triples):
    """Vrat trojice, kde posledni znak slova a je unikatni kod
    pro posledni dva znaky (X2). Model z test_lag2_v2 pak
    podminuje na X2. Kod je v private-use oblasti Unicode."""
    vals = sorted({t["a"][-2:] for t in triples})
    code_of = {v: chr(0xE000 + i) for i, v in enumerate(vals)}
    out = []
    for t in triples:
        t2 = dict(t)
        t2["a"] = "x" + code_of[t["a"][-2:]]
        out.append(t2)
    return out, code_of


def run_config(triples, xstr_fn, nperm, rng, kinds=("tilt", "cell")):
    """Hlavni beh pro jednu uroven koncovky: mod-4 oba smery,
    tilt (+ cell). Vraci dict kind -> {directions, mean_excess}."""
    res = {}
    for kind in kinds:
        dirs = {}
        for first, label in ((True, "mod4_train01_test23"),
                             (False, "mod4_train23_test01")):
            tr, te = split_mod4(triples, first)
            model, param, te_e, arr = lean_eval(tr, te, kind)
            xstr = [xstr_fn(t) for t in te_e]
            st = ending_perm_stats(arr, te_e, xstr, nperm, rng)
            dirs[label] = {"param": param,
                           "n_train_triples": len(tr),
                           "n_test_triples_eligible": len(te_e),
                           "total": st["total"],
                           "by_ending": st["by_ending"]}
            print(f"  [{kind}] {label}: param={param} "
                  f"n_test={len(te_e)} E_total={st['total']['excess']} "
                  f"p={st['total']['p_perm']}", flush=True)
        es = [d["total"]["excess"] for d in dirs.values()]
        res[kind] = {"directions": dirs,
                     "mean_excess_total": round(sum(es) / len(es), 4)}
    return res


def combine_directions(dirs):
    """Prumer E_x pres oba smery + prumer p; vrati dict
    koncovka -> souhrn."""
    endings = sorted({v for d in dirs.values()
                      for v in d["by_ending"]})
    out = {}
    for v in endings:
        rows = [d["by_ending"][v] for d in dirs.values()
                if v in d["by_ending"]]
        n = sum(r["n_test"] for r in rows)
        ex = [r["excess"] for r in rows if r["excess"] is not None]
        ps = [r["p_perm"] for r in rows if r["p_perm"] is not None]
        lo = [r["leaveout_excess"] for r in rows
              if r["leaveout_excess"] is not None]
        exB = [r["excess_B"] for r in rows if r["excess_B"] is not None]
        out[v] = {
            "n_test_pooled": int(n),
            "excess_mean": round(sum(ex) / len(ex), 4) if ex else None,
            "excess_by_direction": ex,
            "p_perm_mean": round(sum(ps) / len(ps), 4) if ps else None,
            "p_perm_by_direction": ps,
            "leaveout_excess_mean": round(sum(lo) / len(lo), 4)
            if lo else None,
            "leaveout_excess_by_direction": lo,
            "excess_B_mean": round(sum(exB) / len(exB), 4) if exB else None,
            "excess_B_by_direction": exB,
        }
    return out


def run_g1lr(nperm, n_sims, rng):
    print("== G1lr kontrola ==", flush=True)
    corpus = build_corpus_voynich(os.path.join(VOY, "data", "ZL3b-n.txt"))
    tokens = [t for _f, toks, _p in corpus["lines"] for t in toks]
    out = {}
    for kind, level in (("cell", 1), ("tilt", 1), ("tilt", 2)):
        key = f"{kind}_L{level}"
        sims = []
        for seed in range(n_sims):
            gl, gf = gen_bigram_word_model(corpus["pairs"],
                                           corpus["lines"],
                                           tokens, seed, line_reset=True)
            lines = [{"page": f"f{f}r", "fnum": f,
                      "section": section_of(f),
                      "L": "?", "toks": toks, "para": False,
                      "line_in_page": 0}
                     for toks, f in zip(gl, gf)]
            triples = triples_of(lines)
            if level == 2:
                triples, _ = x2_triples(triples)
                xfn = lambda t: t["a"][-2:]  # noqa: E731
                # u x2 trojic je a = "x"+kod; X2 ziskame z puvodnich:
                # (triples tu jsou uz prekodoovane, proto xfn nize
                #  prepsano v run_config volani - viz poznamka)
            else:
                xfn = lambda t: t["a"][-1]  # noqa: E731
            # pro uroven 2 potrebujeme xstr z puvodnich trojic:
            if level == 2:
                orig = triples_of(lines)
                xstr_by_id = [t["a"][-2:] for t in orig]
            cfg = {}
            for first, label in ((True, "mod4_train01_test23"),
                                 (False, "mod4_train23_test01")):
                tr, te = split_mod4(triples, first)
                model, param, te_e, arr = lean_eval(tr, te, kind)
                if level == 2:
                    # te_e jsou prekodoovane trojice; xstr podle
                    # poradi v puvodnich trojicich testu:
                    te_orig = [t for t in
                               split_mod4(orig, first)[1]
                               if t["b"] in model.elig_set]
                    xstr = [t["a"][-2:] for t in te_orig]
                else:
                    xstr = [xfn(t) for t in te_e]
                st = ending_perm_stats(arr, te_e, xstr, nperm, rng)
                cfg[label] = st
            sims.append({"seed": seed,
                         "mean_excess_total": round(
                             sum(s["total"]["excess"]
                                 for s in cfg.values()) / 2, 4),
                         "by_ending_mean": combine_directions(
                             {k: {"by_ending": v["by_ending"]}
                              for k, v in cfg.items()})})
            print(f"  G1lr [{key}] seed{seed}: "
                  f"E_total={sims[-1]['mean_excess_total']}", flush=True)
        # maximum pres simulace pro kazdou koncovku (kontrolni mez)
        endings = sorted({v for s in sims
                          for v in s["by_ending_mean"]})
        mx = {}
        for v in endings:
            vals_e = []
            for s in sims:
                e = s["by_ending_mean"].get(v)
                if e and e["excess_mean"] is not None:
                    vals_e.append(e["excess_mean"])
            mx[v] = round(max(vals_e), 4) if vals_e else None
        out[key] = {"sims": sims, "max_excess_by_ending": mx}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nperm", type=int, default=NPERM)
    ap.add_argument("--quick", action="store_true",
                    help="smoke test: 50 permutaci, 1 G1lr simulace, "
                         "bez pretrainovani a parity")
    args = ap.parse_args()
    nperm = 50 if args.quick else args.nperm
    n_g1lr = 1 if args.quick else 5
    rng = np.random.default_rng(SEED)
    res = {"criteria_file": "test-lag2-koncovky-kriteria.md",
           "seed": SEED, "alpha": 0.1, "nperm": nperm,
           "split_primary": "folio mod 4, both directions"}
    data = {}
    for name, fname in (("ZL3b", "ZL3b-n.txt"), ("IT2a", "IT2a-n.txt")):
        print(f"== {name}: uroven 1 (posledni znak) ==", flush=True)
        lines = parse_file(os.path.join(VOY, "data", fname))
        triples = triples_of(lines)
        d = {"n_lines": len(lines), "n_triples_all": len(triples),
             "n_folios": len({t["fnum"] for t in triples})}
        d["level1"] = run_config(triples, lambda t: t["a"][-1],
                                 nperm, rng, kinds=("tilt", "cell"))
        print(f"== {name}: uroven 2 (posledni dva znaky, tilt) ==",
              flush=True)
        triples2, _codes = x2_triples(triples)
        # xstr pro uroven 2: puvodni posledni dva znaky; poradi
        # trojic je stejne, takze mapujeme pres index testu:
        # run_config pocita xstr z trojic, ktere dostane; proto
        # predame puvodni trojice s prekodoovanym 'a' a xstr_fn
        # cte z pomocneho seznamu podle poradi - jednodussi:
        # vytvorime trojice, kde 'a' zustava puvodni, ale Model
        # dostane prekodoovane kopie; xstr_fn cte puvodni a.
        # Reseni: run_config volame nad triples2 a xstr_fn vraci
        # kodovany znak -> to neni X2. Proto uroven 2 resime
        # primo zde:
        d["level2"] = {}
        for first, label in ((True, "mod4_train01_test23"),
                             (False, "mod4_train23_test01")):
            tr2, te2 = split_mod4(triples2, first)
            tr_orig, te_orig = split_mod4(triples, first)
            model, param, te_e, arr = lean_eval(tr2, te2, "tilt")
            # te_e je podmnozina te2 (eligible M); xstr podle
            # odpovidajicich puvodnich trojic:
            elig = model.elig_set
            te_o = [t for t in te_orig if t["b"] in elig]
            assert len(te_o) == len(te_e), (len(te_o), len(te_e))
            xstr = [t["a"][-2:] for t in te_o]
            st = ending_perm_stats(arr, te_e, xstr, nperm, rng)
            d["level2"][label] = {"param": param,
                                  "n_train_triples": len(tr2),
                                  "n_test_triples_eligible": len(te_e),
                                  "total": st["total"],
                                  "by_ending": st["by_ending"]}
            print(f"  [tilt L2] {label}: param={param} "
                  f"n_test={len(te_e)} E_total={st['total']['excess']}",
                  flush=True)
        # souhrny pres smery
        for lvl, kinds in (("level1", ("tilt", "cell")),):
            for kind in kinds:
                dirs = d[lvl][kind]["directions"]
                d[lvl][kind]["by_ending_mean"] = combine_directions(dirs)
                tot = [dd["total"]["excess"] for dd in dirs.values()]
                d[lvl][kind]["mean_excess_total"] = round(
                    sum(tot) / len(tot), 4)
        dirs2 = d["level2"]
        d["level2_summary"] = combine_directions(
            {k: {"by_ending": v["by_ending"]} for k, v in dirs2.items()})
        tot2 = [v["total"]["excess"] for v in dirs2.values()]
        d["level2_mean_excess_total"] = round(sum(tot2) / len(tot2), 4)
        # prispevky C_x (podil na celkovem E) pro tilt uroven 1
        for lvl, kind in (("level1", "tilt"),):
            tot_e = d[lvl][kind]["mean_excess_total"]
            for v, s in d[lvl][kind]["by_ending_mean"].items():
                if s["excess_mean"] is not None and tot_e:
                    nfrac = s["n_test_pooled"] / sum(
                        ss["n_test_pooled"]
                        for ss in d[lvl][kind]["by_ending_mean"].values())
                    s["contribution_share"] = round(
                        nfrac * s["excess_mean"] / tot_e, 4)
        data[name] = d
        # paritni split (sekundarni, jen tilt uroven 1, hlavni E)
        if not args.quick:
            print(f"== {name}: paritni split (tilt L1, kontrola) ==",
                  flush=True)
            par = {}
            for first, label in ((True, "parity_even_train_odd_test"),
                                 (False, "parity_odd_train_even_test")):
                tr, te = split_parity(triples, first)
                ev = evaluate(tr, te, nperm, rng, "tilt")
                par[label] = {"param": ev["param"],
                              "n_test_triples_eligible":
                                  ev["n_test_triples_eligible"],
                              "excess": ev["excess"],
                              "p_perm": ev["perm"]["p_perm"]}
                print(f"  parity {label}: param={ev['param']} "
                      f"E={ev['excess']} p={ev['perm']['p_perm']}",
                      flush=True)
            es = [v["excess"] for v in par.values()]
            data[name]["parity_tilt_L1"] = {
                "directions": par,
                "mean_excess": round(sum(es) / len(es), 4)}
    res.update(data)
    # nejsilnejsi koncovky urovne 1 (tilt, prumer pres prepisy)
    def mean_tilt_excess(v):
        vals = []
        for name in ("ZL3b", "IT2a"):
            s = data[name]["level1"]["tilt"]["by_ending_mean"].get(v)
            if s and s["excess_mean"] is not None:
                vals.append(s["excess_mean"])
        return sum(vals) / len(vals) if vals else float("-inf")
    cands = sorted(
        data["ZL3b"]["level1"]["tilt"]["by_ending_mean"],
        key=mean_tilt_excess, reverse=True)
    top3 = [v for v in cands
            if data["ZL3b"]["level1"]["tilt"]["by_ending_mean"][v]
            ["n_test_pooled"] >= 200][:3]
    res["top3_endings_level1_tilt"] = top3
    print("top3 koncovky L1 (tilt):", top3, flush=True)
    # G1lr kontrola
    res["G1lr_control"] = run_g1lr(nperm, n_g1lr, rng)
    # TOP-removed kontrola pro nejsilnejsi koncovku (popisne)
    if not args.quick and top3:
        strongest = top3[0]
        print(f"== TOP-removed kontrola pro koncovku '{strongest}' ==",
              flush=True)
        res["top_removed_check"] = {"ending": strongest}
        for name, fname in (("ZL3b", "ZL3b-n.txt"),
                            ("IT2a", "IT2a-n.txt")):
            lines = parse_file(os.path.join(VOY, "data", fname))
            triples = triples_of(lines)
            per_tr = {}
            for first, label in ((True, "mod4_train01_test23"),
                                 (False, "mod4_train23_test01")):
                tr, te = split_mod4(triples, first)
                top = {key for key, _c in collections.Counter(
                    (t["b"], t["a"][-1], t["c"][0]) for t in tr
                    if t["a"][-1] == strongest).most_common(10)}
                model, param, te_e, arr = lean_eval(tr, te, "tilt")
                keep = np.array([
                    (t["b"], t["a"][-1], t["c"][0]) not in top
                    for t in te_e])
                st = mask_perm_stats(arr, te_e, keep, nperm, rng)
                per_tr[label] = st
                print(f"  {name} {label}: E_top_removed={st['excess']} "
                      f"p={st['p_perm']} n={st['n_test']}", flush=True)
            res["top_removed_check"][name] = per_tr
    # pretrainovani leave-out pro top3 (tilt vsechny, cell jen
    # nejsilnejsi) - pevny parametr z hlavniho behu
    if not args.quick and top3:
        print("== pretrainovani leave-out (top3) ==", flush=True)
        res["retrain_leaveout"] = {}
        for ending in top3:
            res["retrain_leaveout"][ending] = {}
            for name, fname in (("ZL3b", "ZL3b-n.txt"),
                                ("IT2a", "IT2a-n.txt")):
                lines = parse_file(os.path.join(VOY, "data", fname))
                triples = triples_of(lines)
                kinds = ("tilt", "cell") if ending == top3[0] \
                    else ("tilt",)
                for kind in kinds:
                    per = {}
                    for first, label in ((True, "mod4_train01_test23"),
                                         (False, "mod4_train23_test01")):
                        tr, te = split_mod4(triples, first)
                        param = data[name]["level1"][kind][
                            "directions"][label]["param"]
                        tr2 = [t for t in tr if t["a"][-1] != ending]
                        te2 = [t for t in te if t["a"][-1] != ending]
                        ev = evaluate(tr2, te2, nperm, rng, kind,
                                      param=param)
                        per[label] = {"param": param,
                                      "n_test_triples_eligible":
                                          ev["n_test_triples_eligible"],
                                      "excess": ev["excess"],
                                      "p_perm": ev["perm"]["p_perm"]}
                        print(f"  {ending} {name} [{kind}] {label}: "
                              f"E_rest_retrain={ev['excess']} "
                              f"p={ev['perm']['p_perm']}", flush=True)
                    es = [v["excess"] for v in per.values()]
                    res["retrain_leaveout"][ending][f"{name}_{kind}"] = {
                        "directions": per,
                        "mean_excess": round(sum(es) / len(es), 4)}
    with open(os.path.join(VOY, "lag2_koncovky.json"), "w",
              encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("saved lag2_koncovky.json")


if __name__ == "__main__":
    main()
