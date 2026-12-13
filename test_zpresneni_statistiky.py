#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zpřesnění statistického srovnání Voynich vs. Cgm 38.
Kritéria (K1-K5) byla zapsána do ~/workspace/voynich/zpresneni-statistiky.md
PŘED jakýmkoli výpočtem v tomto skriptu; skript je jen jejich provedením.

Nové metriky proti srovnani-voynich-cgm38.md:
- Stejně velké vzorky: subsampling obou korpusů na stejné N párů
  (5k/10k/16k), opakovaně, s rozptylem.
- Permutace zachovávající pozici v řádku (strata: přesná
  (pozice, délka řádku); jen pozice; tercil relativní pozice),
  srovnání s dřívější folio-permutací.
- Vedle poměru k baseline i absolutní rozdíl MI - baseline
  a predikční přínos (held-out Δ log-likelihood).
- Intervaly nejistoty blokovým bootstrapem podle folií
  (resampling celých folií, 200×, 95% intervaly pro MI, poměr i ΔLL).
- Citlivost: na velikost vzorku, na vyhlazování alpha
  (0,01/0,1/0,5/1,0), na způsob rozdělení trénink/test
  (chronologické podle čísla folia vs. sudé/liché vs. náhodné folia).

Data: Voynich ZL3b-n.txt (primární) + IT2a-n.txt (replikace);
Cgm 38 jen vzorek 009ra-013ra (extrakce/zarovnání převzaty
z test_zkratky_historicke.py, páry převzaty z
test_srovnani_voynich_cgm38.py: cgm_pairs). Nic nového se
nestahuje, nic se nevymýšlí.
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

from test_karel_rl import parse as voynich_parse, build_pairs as voynich_build_pairs  # noqa: E402
from test_srovnani_voynich_cgm38 import cgm_pairs as cgm_pairs_fn  # noqa: E402
import test_zkratky_historicke as cz  # noqa: E402

SEED = 42
NPERM = 200
NBOOT = 200
NSUB = 30
OUT_JSON = os.path.join(VOY, "zpresneni_statistiky.json")


# ---------------------------------------------------------------- metriky
def mi_codes(x, y, kx, ky):
    """MI v natech z kódovaných polí x, y (numpy, plug-in odhad)."""
    n = len(x)
    if n == 0:
        return 0.0
    cnt = np.bincount(x * ky + y, minlength=kx * ky).reshape(kx, ky).astype(float)
    cx = cnt.sum(axis=1, keepdims=True)
    cy = cnt.sum(axis=0, keepdims=True)
    nz = cnt > 0
    return float(np.sum((cnt[nz] / n) * np.log((cnt[nz] * n) / (cx @ cy)[nz])))


def encode_vals(xs, ys):
    xs_u = sorted(set(xs))
    ys_u = sorted(set(ys))
    xi = {v: i for i, v in enumerate(xs_u)}
    yi = {v: i for i, v in enumerate(ys_u)}
    return (np.array([xi[v] for v in xs], dtype=np.int64),
            np.array([yi[v] for v in ys], dtype=np.int64),
            len(xs_u), len(ys_u))


def group_ids(keys):
    """keys: list hashovatelných -> (int array skupin, seznam skupin)."""
    uniq, inv = np.unique(np.array(keys, dtype=object), return_inverse=True)
    return inv.astype(np.int64), uniq


def perm_baseline(x, y, kx, ky, groups, reps=NPERM, seed=SEED):
    """Baseline: míchání y uvnitř skupin daných `groups` (int array).
    Vrací mean/sd/max/p95 + podíl párů v singletových skupinách."""
    rng = np.random.default_rng(seed)
    uniq, inv = np.unique(groups, return_inverse=True)
    gidx = [np.where(inv == g)[0] for g in range(len(uniq))]
    sizes = np.array([len(g) for g in gidx])
    singleton_share = float(sizes[sizes == 1].sum() / len(x)) if len(x) else 0.0
    vals = []
    y_perm = y.copy()
    for _ in range(reps):
        for idx in gidx:
            if len(idx) > 1:
                y_perm[idx] = y[idx][rng.permutation(len(idx))]
        vals.append(mi_codes(x, y_perm, kx, ky))
    vals = np.array(vals)
    return {"mean": float(vals.mean()), "sd": float(vals.std()),
            "max": float(vals.max()), "p95": float(np.percentile(vals, 95)),
            "singleton_share": round(singleton_share, 4), "reps": reps}


def heldout_dll(x_tr, y_tr, x_te, y_te, kx, ky, alpha):
    """Δ log-likelihood na pár (podmíněný vs. marginální model),
    vektorizovaně přes kontingenční tabulky. K = ky (všechny kategorie y)."""
    n_tr = len(x_tr)
    if n_tr == 0 or len(x_te) == 0:
        return None
    cxy = np.bincount(x_tr * ky + y_tr, minlength=kx * ky).reshape(kx, ky).astype(float)
    cx = cxy.sum(axis=1)
    cy = cxy.sum(axis=0)
    txy = np.bincount(x_te * ky + y_te, minlength=kx * ky).reshape(kx, ky).astype(float)
    p_c = (cxy + alpha) / (cx[:, None] + alpha * ky)
    p_m = (cy + alpha) / (n_tr + alpha * ky)
    n_te = len(x_te)
    ll_c = float(np.sum(txy * np.log(p_c)))
    ll_m = float(np.sum(txy * np.log(p_m)))
    return {"delta_loglik_per_pair": (ll_c - ll_m) / n_te,
            "loglik_per_pair_cond": ll_c / n_te,
            "loglik_per_pair_marg": ll_m / n_te,
            "n_train": int(n_tr), "n_test": int(n_te)}


# ---------------------------------------------------------------- data
class Corpus:
    def __init__(self, name, xs, ys, folios, line_pos, line_len):
        self.name = name
        self.x, self.y, self.kx, self.ky = encode_vals(xs, ys)
        fol_u, fol_inv = np.unique(np.array(folios, dtype=object), return_inverse=True)
        self.folio_idx = fol_inv.astype(np.int64)
        self.folio_labels = [str(f) for f in fol_u]
        self.n_folios = len(fol_u)
        self.line_pos = np.array(line_pos, dtype=np.int64)
        self.line_len = np.array(line_len, dtype=np.int64)
        self.n = len(xs)
        # skupiny pro permutace
        self.g_folio = self.folio_idx
        pos_key = [f"{p}" for p in self.line_pos]
        self.g_pos, _ = group_ids(pos_key)
        exact_key = [f"{p}|{L}" for p, L in zip(self.line_pos, self.line_len)]
        self.g_exact, _ = group_ids(exact_key)
        rel = self.line_pos / np.maximum(self.line_len, 1)
        terc = np.minimum((rel * 3).astype(int), 2)
        self.g_terc = terc.astype(np.int64)
        # indexy párů podle folia (pro bootstrap)
        self.by_folio = [np.where(self.folio_idx == g)[0] for g in range(self.n_folios)]

    def subset(self, mask, name):
        idx = np.where(mask)[0]
        c = Corpus.__new__(Corpus)
        c.name = name
        c.x, c.y = self.x[idx], self.y[idx]
        c.kx, c.ky = self.kx, self.ky
        fol_u, fol_inv = np.unique(
            np.array([self.folio_labels[i] for i in self.folio_idx[idx]], dtype=object),
            return_inverse=True)
        c.folio_idx = fol_inv.astype(np.int64)
        c.folio_labels = [str(f) for f in fol_u]
        c.n_folios = len(fol_u)
        c.line_pos = self.line_pos[idx]
        c.line_len = self.line_len[idx]
        c.n = len(idx)
        c.g_folio = c.folio_idx
        c.g_pos, _ = group_ids([f"{p}" for p in c.line_pos])
        c.g_exact, _ = group_ids([f"{p}|{L}" for p, L in zip(c.line_pos, c.line_len)])
        rel = c.line_pos / np.maximum(c.line_len, 1)
        c.g_terc = np.minimum((rel * 3).astype(int), 2).astype(np.int64)
        c.by_folio = [np.where(c.folio_idx == g)[0] for g in range(c.n_folios)]
        return c


def load_voynich(fname, name):
    lines = voynich_parse(os.path.join(VOY, "data", fname))
    same = voynich_build_pairs(lines, cross_line=False)
    xs = [p["p_end"] for p in same]
    ys = [p["n_init1"] for p in same]
    fol = [p["fnum"] for p in same]
    pos = [p["line_pos"] for p in same]
    ll = [p["line_len"] for p in same]
    cur = [p["currier"] for p in same]
    full = Corpus(name, xs, ys, fol, pos, ll)
    b = full.subset(np.array([c == "B" for c in cur]), name + " B")
    a = full.subset(np.array([c == "A" for c in cur]), name + " A")
    return full, b, a


def load_cgm():
    pairs, cross, info = cgm_pairs_fn()
    out = {}
    for layer in ("dipl", "anno"):
        xs = [cz.last_letter(p[f"prev_{layer}"]) for p in pairs]
        ys = [cz.first_letter(p[f"next_{layer}"]) for p in pairs]
        # Jednotka folia = stejná jako v předchozích testech: ref.split(",")[0],
        # tj. "009ra" (list + strana + sloupec), celkem 17 jednotek.
        out[layer] = Corpus(f"Cgm38 {layer}",
                            xs, ys, [p["folio"] for p in pairs],
                            [p["prev_pos"] for p in pairs],
                            [p["line_len"] for p in pairs])
    return out, info


# ---------------------------------------------------------------- A: baseline
def section_baselines(corp):
    """MI + folio-baseline + 3 poziční baseline (200 permutací)."""
    mi = mi_codes(corp.x, corp.y, corp.kx, corp.ky)
    base_f = perm_baseline(corp.x, corp.y, corp.kx, corp.ky, corp.g_folio)
    base_exact = perm_baseline(corp.x, corp.y, corp.kx, corp.ky, corp.g_exact)
    base_pos = perm_baseline(corp.x, corp.y, corp.kx, corp.ky, corp.g_pos)
    base_terc = perm_baseline(corp.x, corp.y, corp.kx, corp.ky, corp.g_terc)
    def pack(b):
        return {"mean": round(b["mean"], 4), "sd": round(b["sd"], 4),
                "p95": round(b["p95"], 4), "singleton_share": b["singleton_share"]}
    res = {"n": corp.n, "n_folios": corp.n_folios,
           "n_x_cats": corp.kx, "n_y_cats": corp.ky,
           "mi": round(mi, 4),
           "baseline_folio": pack(base_f),
           "baseline_pos_exact": pack(base_exact),
           "baseline_pos_only": pack(base_pos),
           "baseline_pos_tercile": pack(base_terc)}
    for tag, b in [("folio", base_f), ("pos_exact", base_exact),
                   ("pos_only", base_pos), ("pos_tercile", base_terc)]:
        res[f"excess_vs_{tag}"] = round(mi - b["mean"], 4)
        res[f"ratio_vs_{tag}"] = round(mi / b["mean"], 2) if b["mean"] else None
        denom = mi - base_f["mean"]
        res[f"pos_share_explained_{tag}"] = (
            round((b["mean"] - base_f["mean"]) / denom, 4) if tag != "folio" and denom else None)
    return res


# ---------------------------------------------------------------- B: subsampling
def section_subsample(corp, levels=(5000, 10000, 16000), reps=NSUB, seed=SEED):
    rng = np.random.default_rng(seed)
    out = {}
    for N in levels:
        if N > corp.n:
            out[str(N)] = {"error": f"N={N} > n={corp.n}", "n_full": corp.n}
            continue
        mis, bases, ratios, excesses = [], [], [], []
        for _ in range(reps):
            idx = rng.choice(corp.n, size=N, replace=False)
            xs, ys = corp.x[idx], corp.y[idx]
            mi = mi_codes(xs, ys, corp.kx, corp.ky)
            b = perm_baseline(xs, ys, corp.kx, corp.ky, corp.g_folio[idx],
                              reps=20, seed=int(rng.integers(1 << 30)))
            mis.append(mi)
            bases.append(b["mean"])
            ratios.append(mi / b["mean"] if b["mean"] else float("nan"))
            excesses.append(mi - b["mean"])
        # analytická plug-in korekce biasu: (Kx-1)(Ky-1)/(2N)
        bias = (corp.kx - 1) * (corp.ky - 1) / (2 * N)
        out[str(N)] = {
            "n": N, "reps": reps,
            "mi_mean": round(float(np.mean(mis)), 4),
            "mi_sd": round(float(np.std(mis)), 4),
            "mi_min": round(float(np.min(mis)), 4),
            "mi_max": round(float(np.max(mis)), 4),
            "baseline_folio_mean": round(float(np.mean(bases)), 4),
            "baseline_folio_sd": round(float(np.std(bases)), 4),
            "ratio_mean": round(float(np.mean(ratios)), 2),
            "ratio_sd": round(float(np.std(ratios)), 2),
            "excess_mean": round(float(np.mean(excesses)), 4),
            "excess_sd": round(float(np.std(excesses)), 4),
            "plugin_bias_approx": round(bias, 4)}
    return out


# ---------------------------------------------------------------- C: bootstrap
def section_bootstrap(corp, reps=NBOOT, seed=SEED):
    rng = np.random.default_rng(seed)
    mis, ratios, excesses = [], [], []
    for r in range(reps):
        drawn = rng.integers(0, corp.n_folios, size=corp.n_folios)
        idx = np.concatenate([corp.by_folio[g] for g in drawn]) if corp.n_folios else np.array([], dtype=int)
        xs, ys = corp.x[idx], corp.y[idx]
        mi = mi_codes(xs, ys, corp.kx, corp.ky)
        b = perm_baseline(xs, ys, corp.kx, corp.ky, corp.g_folio[idx],
                          reps=10, seed=int(rng.integers(1 << 30)))
        mis.append(mi)
        ratios.append(mi / b["mean"] if b["mean"] else float("nan"))
        excesses.append(mi - b["mean"])
    def ci(v):
        v = np.array(v)
        return {"mean": round(float(v.mean()), 4), "sd": round(float(v.std()), 4),
                "lo_2.5": round(float(np.percentile(v, 2.5)), 4),
                "hi_97.5": round(float(np.percentile(v, 97.5)), 4)}
    return {"reps": reps, "resampled_unit": "folio (whole folio, with replacement)",
            "mi": ci(mis), "ratio_vs_folio_baseline": ci(ratios),
            "excess_vs_folio_baseline": ci(excesses)}


def folio_num_of(label):
    """Třídicí klíč folia: Voynich int fnum -> (fnum, 0, 0);
    Cgm "009ra" -> (9, 0 pro r / 1 pro v, 0 pro a / 1 pro b)."""
    if isinstance(label, (int, np.integer)):
        return (int(label), 0, 0)
    s = str(label).strip()
    if re.fullmatch(r"\d+", s):
        return (int(s), 0, 0)
    m = re.match(r"(\d+)([rv])([ab])?", s)
    if m:
        return (int(m.group(1)), 0 if m.group(2) == "r" else 1,
                0 if (m.group(3) or "a") == "a" else 1)
    return (0, 0, 0)


def folio_parity(label):
    """Sudé/liché podle čísla folia/listu (Voynich fnum; Cgm číslo listu)."""
    return folio_num_of(label)[0] % 2


def split_folio_lists(corp, scheme, seed=SEED):
    """Vrací seznam (train_folio_idx, test_folio_idx) pro dané schéma."""
    nums = [folio_num_of(l) for l in corp.folio_labels]
    order = sorted(range(corp.n_folios), key=lambda i: nums[i])
    half = corp.n_folios // 2
    if scheme == "chrono":
        return [(order[:half], order[half:]), (order[half:], order[:half])]
    if scheme == "even_odd":
        ev = [i for i in range(corp.n_folios) if folio_parity(corp.folio_labels[i]) == 0]
        od = [i for i in range(corp.n_folios) if folio_parity(corp.folio_labels[i]) == 1]
        return [(ev, od), (od, ev)]
    if scheme == "random":
        rng = np.random.default_rng(seed)
        out = []
        for _ in range(5):
            perm = rng.permutation(corp.n_folios)
            out.append((list(perm[:half]), list(perm[half:])))
            out.append((list(perm[half:]), list(perm[:half])))
        return out
    raise ValueError(scheme)


def heldout_for_scheme(corp, scheme, alpha):
    vals = []
    for tr_f, te_f in split_folio_lists(corp, scheme):
        tr = np.isin(corp.folio_idx, tr_f)
        te = np.isin(corp.folio_idx, te_f)
        d = heldout_dll(corp.x[tr], corp.y[tr], corp.x[te], corp.y[te],
                        corp.kx, corp.ky, alpha)
        if d:
            vals.append(d["delta_loglik_per_pair"])
    return {"n_splits": len(vals),
            "delta_mean": round(float(np.mean(vals)), 4) if vals else None,
            "delta_by_direction": [round(v, 4) for v in vals]}


def section_heldout(corp, alphas=(0.01, 0.1, 0.5, 1.0)):
    out = {}
    for scheme in ("chrono", "even_odd", "random"):
        out[scheme] = {}
        for alpha in alphas:
            out[scheme][str(alpha)] = heldout_for_scheme(corp, scheme, alpha)
    return out


def section_bootstrap_dll(corp, alpha=0.1, reps=NBOOT, seed=SEED):
    """Blokový bootstrap ΔLL: folia se vzorkují s vracením uvnitř
    tréninkové i testové poloviny chronologického splitu; průměr obou směrů."""
    rng = np.random.default_rng(seed)
    nums = [folio_num_of(l) for l in corp.folio_labels]
    order = sorted(range(corp.n_folios), key=lambda i: nums[i])
    half = corp.n_folios // 2
    halves = [(order[:half], order[half:]), (order[half:], order[:half])]
    vals = []
    for _ in range(reps):
        ds = []
        for tr_f, te_f in halves:
            tr_drawn = [tr_f[i] for i in rng.integers(0, len(tr_f), size=len(tr_f))]
            te_drawn = [te_f[i] for i in rng.integers(0, len(te_f), size=len(te_f))]
            tr_idx = np.concatenate([corp.by_folio[g] for g in tr_drawn])
            te_idx = np.concatenate([corp.by_folio[g] for g in te_drawn])
            d = heldout_dll(corp.x[tr_idx], corp.y[tr_idx],
                            corp.x[te_idx], corp.y[te_idx],
                            corp.kx, corp.ky, alpha)
            if d:
                ds.append(d["delta_loglik_per_pair"])
        if ds:
            vals.append(float(np.mean(ds)))
    v = np.array(vals)
    return {"alpha": alpha, "reps": reps, "split": "chrono, both directions averaged",
            "delta_mean": round(float(v.mean()), 4), "delta_sd": round(float(v.std()), 4),
            "lo_2.5": round(float(np.percentile(v, 2.5)), 4),
            "hi_97.5": round(float(np.percentile(v, 97.5)), 4)}


# ---------------------------------------------------------------- main
def main():
    res = {"protocol": "Kriteria K1-K5 zapsana pred vypocty v zpresneni-statistiky.md; "
                       "MI end->start uvnitr radku, plug-in odhad, naty.",
           "seed": SEED, "nperm": NPERM, "nboot": NBOOT, "nsub_reps": NSUB,
           "note_cgm_scope": "Cgm 38: jen vzorek 009ra-013ra (693 radku), "
                             "ne 17 100 forem; bloky 101va a 204rb ve "
                             "stazenem PDF nejsou."}
    zl3b, zl3b_b, zl3b_a = load_voynich("ZL3b-n.txt", "ZL3b")
    it2a, it2a_b, _ = load_voynich("IT2a-n.txt", "IT2a")
    cgm, cgm_info = load_cgm()
    res["cgm_info"] = cgm_info
    corpora = {"voynich_ZL3b": zl3b, "voynich_ZL3b_B": zl3b_b,
               "voynich_ZL3b_A": zl3b_a, "voynich_IT2a": it2a,
               "voynich_IT2a_B": it2a_b,
               "cgm38_dipl": cgm["dipl"], "cgm38_anno": cgm["anno"]}
    for key, corp in corpora.items():
        print(f"--- {key}: n={corp.n}, folia={corp.n_folios}", flush=True)
        res[key] = {}
        res[key]["baselines"] = section_baselines(corp)
        print(f"    MI={res[key]['baselines']['mi']} base_folio="
              f"{res[key]['baselines']['baseline_folio']['mean']} "
              f"base_exact={res[key]['baselines']['baseline_pos_exact']['mean']}", flush=True)
    for key in ("voynich_ZL3b", "voynich_ZL3b_B", "cgm38_dipl", "cgm38_anno"):
        corp = corpora[key]
        print(f"--- subsample {key}", flush=True)
        res[key]["subsample"] = section_subsample(corp)
        print(f"--- bootstrap {key}", flush=True)
        res[key]["bootstrap"] = section_bootstrap(corp)
        print(f"    boot MI 95% CI: {res[key]['bootstrap']['mi']['lo_2.5']} - "
              f"{res[key]['bootstrap']['mi']['hi_97.5']}", flush=True)
    for key in ("voynich_ZL3b", "voynich_ZL3b_B", "voynich_IT2a",
                "cgm38_dipl", "cgm38_anno"):
        corp = corpora[key]
        print(f"--- heldout {key}", flush=True)
        res[key]["heldout_sensitivity"] = section_heldout(corp)
        print(f"--- bootstrap DLL {key}", flush=True)
        res[key]["heldout_bootstrap_dll"] = section_bootstrap_dll(corp)
        print(f"    boot DLL 95% CI: {res[key]['heldout_bootstrap_dll']['lo_2.5']} - "
              f"{res[key]['heldout_bootstrap_dll']['hi_97.5']}", flush=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("ulozeno", OUT_JSON)


if __name__ == "__main__":
    main()
