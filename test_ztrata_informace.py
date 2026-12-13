#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test #6 (issue #6): informacni ztrata pri slucovani znaku.
Model P(Y | X): Y = prvni znak nasledujiciho slova, X = cele
soucasne slovo; plna vs. sloucena reprezentace X.
Primarni metrika L(M) = LL_plna - LL_sloucena (nats/token),
folio mod-4 split, oba smery; sekundarne paritni split.
Permutacni nula 2000 permutaci; blokovy bootstrap po foliich (1000).
Kriteria predem v test-ztrata-informace-kriteria.md (13.12.2026),
vcetne vysledku kroku 0 (overeni zdroje). Seed 42.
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
from test_lag2_v2 import parse_file, section_of  # noqa: E402

SEED = 42
ALPHA = 0.1
LAMBDAS = [0.0, 0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 1.0]
NPERM = 2000
NBOOT = 1000
Y_ALPHABET = [chr(ord("a") + i) for i in range(26)]
Y_INDEX = {c: i for i, c in enumerate(Y_ALPHABET)}
K_Y = len(Y_ALPHABET)


# ------------------------------------------------------------------- data
def pairs_of(lines):
    """Dvojice po sobe jdoucich slov uvnitr téhož řádku."""
    out = []
    for ln in lines:
        toks = ln["toks"]
        n = len(toks)
        for i in range(n - 1):
            out.append({"x": toks[i], "y": toks[i + 1][0],
                        "fnum": ln["fnum"], "section": ln["section"],
                        "L": ln["L"], "pos": i, "line_len": n,
                        "para": ln["para"], "page": ln["page"]})
    return out


# --------------------------------------------------------------- slouceni
# Placeholdery (znaky mimo [a-z]) pro sloucene symboly.
def merge_r_l(w):
    return w.replace("r", "R").replace("l", "R")


def merge_k_t(w):
    return w.replace("k", "T").replace("t", "T")


def merge_ch_sh(w):
    return w.replace("ch", "#").replace("sh", "#")


def merge_all(w):
    return merge_ch_sh(merge_k_t(merge_r_l(w)))


def merge_in_iin(w):
    if w.endswith("iin"):
        return w[:-3] + "I"
    if w.endswith("in"):
        return w[:-2] + "I"
    return w


def merge_in_iin_iiin(w):
    if w.endswith("iiin"):
        return w[:-4] + "I"
    return merge_in_iin(w)


def merge_a_o(w):
    return w.replace("a", "A").replace("o", "A")


def merge_d_p(w):
    return w.replace("d", "D").replace("p", "D")


MERGES = {
    "M1_r_l": merge_r_l,
    "M2_k_t": merge_k_t,
    "M3_ch_sh": merge_ch_sh,
    "M4_spolecne": merge_all,
    "M5_in_iin": merge_in_iin,
    "M5b_in_iin_iiin": merge_in_iin_iiin,
    "K1_a_o": merge_a_o,
    "K2_d_p": merge_d_p,
}
# Slouceni s permutacni nulou a verdiktem:
VERDICT_MERGES = ["M1_r_l", "M2_k_t", "M3_ch_sh", "M4_spolecne",
                  "M5_in_iin"]
PERM_MERGES = VERDICT_MERGES  # M5b, K1, K2 bez permutaci


# ------------------------------------------------------------------ model
def fit_counts(x_words, ys):
    """Pocetni matice C[x_id, y] nad transformovanymi slovy."""
    vocab = {}
    x_ids = np.empty(len(x_words), dtype=np.int64)
    for i, w in enumerate(x_words):
        j = vocab.get(w)
        if j is None:
            j = len(vocab)
            vocab[w] = j
        x_ids[i] = j
    C = np.zeros((len(vocab), K_Y))
    y_idx = np.array([Y_INDEX[y] for y in ys])
    np.add.at(C, (x_ids, y_idx), 1.0)
    return vocab, x_ids, C


def predict_logp(C, P0, x_ids_test, ys_test, lam):
    """log P(y|x) = log((1-lam)*P0[y] + lam*P1raw[x,y])."""
    N_x = C.sum(axis=1, keepdims=True)
    P1 = (C + ALPHA) / (N_x + ALPHA * K_Y)
    y_idx = np.array([Y_INDEX[y] for y in ys_test])
    p = (1.0 - lam) * P0[y_idx] + lam * P1[x_ids_test, y_idx]
    return np.log(p)


def marginal_P0(ys):
    cnt = np.zeros(K_Y)
    for y in ys:
        cnt[Y_INDEX[y]] += 1.0
    return (cnt + ALPHA) / (cnt.sum() + ALPHA * K_Y)


def choose_lambda(train_pairs, transform):
    """Volba lam jen na treninku: vnitrni split folio mod 8,
    maximalizace prumerneho loglik na vnitrnim testu."""
    x_tr = [transform(p["x"]) for p in train_pairs]
    y_tr = [p["y"] for p in train_pairs]
    best = None
    details = {}
    for lam in LAMBDAS:
        vals = []
        for first in (True, False):
            if first:
                itr = [i for i, p in enumerate(train_pairs)
                       if p["fnum"] % 8 < 4]
                ite = [i for i, p in enumerate(train_pairs)
                       if p["fnum"] % 8 >= 4]
            else:
                itr = [i for i, p in enumerate(train_pairs)
                       if p["fnum"] % 8 >= 4]
                ite = [i for i, p in enumerate(train_pairs)
                       if p["fnum"] % 8 < 4]
            vocab, x_ids, C = fit_counts([x_tr[i] for i in itr],
                                         [y_tr[i] for i in itr])
            P0 = marginal_P0([y_tr[i] for i in itr])
            te_x = [x_tr[i] for i in ite]
            te_x_ids = np.array([vocab.get(w, -1) for w in te_x])
            seen = te_x_ids >= 0
            ll = np.empty(len(ite))
            if np.any(seen):
                ll[seen] = predict_logp(
                    C, P0, te_x_ids[seen],
                    [y_tr[i] for i in np.array(ite)[seen]], lam)
            if np.any(~seen):
                # nevidene X: backoff na marginal
                y_idx = np.array([Y_INDEX[y_tr[i]] for i in
                                  np.array(ite)[~seen]])
                ll[~seen] = np.log(P0[y_idx])
            vals.append(float(ll.mean()))
        m = sum(vals) / len(vals)
        details[str(lam)] = round(m, 4)
        if best is None or m > best[1]:
            best = (lam, m)
    return best[0], details


def fit_model(train_pairs, transform, lam=None):
    """Natrénuje model; lam se voli na treninku, neni-li dan.
    Vraci dict s vocab, C, P0, lam, lam_details."""
    x_tr = [transform(p["x"]) for p in train_pairs]
    y_tr = [p["y"] for p in train_pairs]
    vocab, x_ids, C = fit_counts(x_tr, y_tr)
    P0 = marginal_P0(y_tr)
    if lam is None:
        lam, details = choose_lambda(train_pairs, transform)
    else:
        details = {}
    return {"vocab": vocab, "C": C, "P0": P0, "lam": lam,
            "lam_details": details, "n_train": len(train_pairs)}


def model_logp(model, test_pairs, transform):
    """logp pro testovaci dvojice; nevidene X -> marginal."""
    x_te = [transform(p["x"]) for p in test_pairs]
    y_te = [p["y"] for p in test_pairs]
    x_ids = np.array([model["vocab"].get(w, -1) for w in x_te])
    ll = np.empty(len(test_pairs))
    seen = x_ids >= 0
    if np.any(seen):
        ll[seen] = predict_logp(model["C"], model["P0"],
                                x_ids[seen],
                                [y_te[i] for i in np.where(seen)[0]],
                                model["lam"])
    if np.any(~seen):
        y_idx = np.array([Y_INDEX[y_te[i]] for i in np.where(~seen)[0]])
        ll[~seen] = np.log(model["P0"][y_idx])
    return ll


# ------------------------------------------------------------------ split
def split_mod4(pairs, train_first=True):
    if train_first:
        tr = [p for p in pairs if p["fnum"] % 4 in (0, 1)]
        te = [p for p in pairs if p["fnum"] % 4 in (2, 3)]
    else:
        tr = [p for p in pairs if p["fnum"] % 4 in (2, 3)]
        te = [p for p in pairs if p["fnum"] % 4 in (0, 1)]
    return tr, te


def split_parity(pairs, train_even=True):
    if train_even:
        tr = [p for p in pairs if p["fnum"] % 2 == 0]
        te = [p for p in pairs if p["fnum"] % 2 == 1]
    else:
        tr = [p for p in pairs if p["fnum"] % 2 == 1]
        te = [p for p in pairs if p["fnum"] % 2 == 0]
    return tr, te


# ------------------------------------------------------- vyhodnoceni smeru
def eval_direction(train_pairs, test_pairs, transform, lam=None):
    """Jeden smer: plny a slouceny model, d = logp_plny - logp_slouceny
    na testovacich dvojicich. Vraci dict vcetne d a n_dotcenych."""
    full = fit_model(train_pairs, lambda w: w, lam=None)
    merged = fit_model(train_pairs, transform, lam=lam)
    ll_full = model_logp(full, test_pairs, lambda w: w)
    ll_merged = model_logp(merged, test_pairs, transform)
    d = ll_full - ll_merged
    n_aff = int(sum(1 for p in test_pairs
                    if transform(p["x"]) != p["x"]))
    return {"lam_full": full["lam"], "lam_merged": merged["lam"],
            "lam_full_details": full["lam_details"],
            "lam_merged_details": merged["lam_details"],
            "n_train": len(train_pairs), "n_test": len(test_pairs),
            "n_affected": n_aff,
            "ll_full_mean": round(float(ll_full.mean()), 4),
            "ll_merged_mean": round(float(ll_merged.mean()), 4),
            "L": round(float(d.mean()), 4),
            "_d": d, "_test": test_pairs, "_train": train_pairs}


def bootstrap_ci(dirs):
    """95% interval pro L = prumer pres oba smery; blokovy bootstrap
    po foliich (1000 opakovani, seed 42). dirs: list eval_direction
    vystupu (po smerech)."""
    rng = np.random.default_rng(SEED)
    per_dir = []
    for dd in dirs:
        by_folio = collections.defaultdict(list)
        for p, dv in zip(dd["_test"], dd["_d"]):
            by_folio[p["fnum"]].append(float(dv))
        folios = list(by_folio.keys())
        sums = np.array([sum(by_folio[f]) for f in folios])
        cnts = np.array([len(by_folio[f]) for f in folios], dtype=float)
        per_dir.append((folios, sums, cnts))
    vals = np.empty(NBOOT)
    for k in range(NBOOT):
        means = []
        for folios, sums, cnts in per_dir:
            idx = rng.integers(0, len(folios), size=len(folios))
            means.append(float(sums[idx].sum() / cnts[idx].sum()))
        vals[k] = sum(means) / len(means)
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return [round(float(lo), 4), round(float(hi), 4)]


# --------------------------------------------------------- permutacni nula
def char_freq_classes(train_pairs):
    """Cetnostni tridy znaku (tercily log-cetnosti v treninkovych X)."""
    cnt = collections.Counter()
    for p in train_pairs:
        cnt.update(p["x"])
    chars = sorted(cnt, key=lambda c: cnt[c])
    n = len(chars)
    classes = {}
    for i, c in enumerate(chars):
        classes[c] = min(2, (3 * i) // max(n, 1))
    return cnt, classes


def frequent_bigrams(train_pairs, top=30):
    cnt = collections.Counter()
    for p in train_pairs:
        w = p["x"]
        for i in range(len(w) - 1):
            cnt[w[i:i + 2]] += 1
    return [b for b, _ in cnt.most_common(top)]


def frequent_endings(train_pairs, length, top=30):
    cnt = collections.Counter()
    for p in train_pairs:
        w = p["x"]
        if len(w) >= length:
            cnt[w[-length:]] += 1
    return [e for e, _ in cnt.most_common(top)]


def random_merge_transform(kind, train_pairs, rng):
    """Nahodne slouceni stejneho typu a cetnostni tridy jako dane M.
    Vraci (transform_fn, popis)."""
    cnt, classes = char_freq_classes(train_pairs)
    if kind in ("M1_r_l", "M2_k_t", "K1_a_o", "K2_d_p"):
        orig = {"M1_r_l": ("r", "l"), "M2_k_t": ("k", "t"),
                "K1_a_o": ("a", "o"), "K2_d_p": ("d", "p")}[kind]
        a, b = orig
        cand_a = [c for c in cnt if classes[c] == classes[a] and c != b]
        cand_b = [c for c in cnt if classes[c] == classes[b] and c != a]
        a2 = str(rng.choice(cand_a)) if cand_a else a
        b2 = str(rng.choice(cand_b)) if cand_b else b
        if a2 == b2:
            b2 = b
        rep = a2.upper() if a2.islower() else "R"
        # placeholder mimo [a-z]: pouzij velke pismeno odvozene od a2
        def tr(w, _a=a2, _b=b2, _r=rep):
            return w.replace(_a, _r).replace(_b, _r)
        return tr, f"nahodne {a2}/{b2} -> {rep} (tridy {classes[a]}/{classes[b]})"
    if kind == "M3_ch_sh":
        big = [b for b in frequent_bigrams(train_pairs)
               if b not in ("ch", "sh")]
        u, v = rng.choice(big, size=2, replace=False)
        u, v = str(u), str(v)

        def tr(w, _u=u, _v=v):
            return w.replace(_u, "#").replace(_v, "#")
        return tr, f"nahodne bigramy {u}/{v} -> #"
    if kind == "M4_spolecne":
        pairs = [("r", "l"), ("k", "t")]
        reps = []
        table = {}
        for a, b in pairs:
            cand_a = [c for c in cnt if classes[c] == classes[a]
                      and c != b]
            cand_b = [c for c in cnt if classes[c] == classes[b]
                      and c != a]
            a2 = str(rng.choice(cand_a)) if cand_a else a
            b2 = str(rng.choice(cand_b)) if cand_b else b
            rep = a2.upper()
            table[a2] = rep
            table[b2] = rep
            reps.append(f"{a2}/{b2}")
        big = [bb for bb in frequent_bigrams(train_pairs)
               if bb not in ("ch", "sh")]
        u, v = rng.choice(big, size=2, replace=False)
        u, v = str(u), str(v)

        def tr(w, _t=dict(table), _u=u, _v=v):
            w = w.replace(_u, "#").replace(_v, "#")
            for ch, rp in _t.items():
                w = w.replace(ch, rp)
            return w
        return tr, ("nahodne " + "+".join(reps) + f" + bigramy {u}/{v}")
    if kind in ("M5_in_iin", "M5b_in_iin_iiin"):
        e2 = [e for e in frequent_endings(train_pairs, 2)
              if e != "in"]
        e3 = [e for e in frequent_endings(train_pairs, 3)
              if e != "iin"]
        a2 = str(rng.choice(e2)) if e2 else "in"
        b2 = str(rng.choice(e3)) if e3 else "iin"

        def tr(w, _a=a2, _b=b2):
            if w.endswith(_b):
                return w[:-len(_b)] + "I"
            if w.endswith(_a):
                return w[:-len(_a)] + "I"
            return w
        return tr, f"nahodne koncovky {a2}/{b2} -> I"
    raise ValueError(kind)


def permutation_null(train_pairs, test_pairs, kind, nperm, rng,
                     lam_merged):
    """L_perm pro nahodna slouceni; lam pevne z pozorovaneho
    slouceneho modelu (zaznamenano ve zprrave)."""
    full = fit_model(train_pairs, lambda w: w)
    ll_full = model_logp(full, test_pairs, lambda w: w)
    vals = np.empty(nperm)
    for k in range(nperm):
        tr_fn, _desc = random_merge_transform(kind, train_pairs, rng)
        merged = fit_model(train_pairs, tr_fn, lam=lam_merged)
        ll_m = model_logp(merged, test_pairs, tr_fn)
        vals[k] = float((ll_full - ll_m).mean())
    return vals


# ------------------------------------------------------------------- rezy
def cut_L(dirs, key_fn):
    """Prumerne d v rezech (popisne); dirs = list eval_direction."""
    by_key = collections.defaultdict(list)
    for dd in dirs:
        for p, dv in zip(dd["_test"], dd["_d"]):
            by_key[key_fn(p)].append(float(dv))
    out = {}
    for key in sorted(by_key, key=lambda k: str(k)):
        v = by_key[key]
        out[str(key)] = {"n_test_pairs": len(v),
                         "L": round(float(np.mean(v)), 4)}
    return out


def ambiguity_cut(dirs, transform):
    """Jednoznacne vs. nejednoznacne sloucene formy; jednoznacnost
    se posuzuje vzdy podle treninku daneho smeru."""
    by_key = collections.defaultdict(list)
    for dd in dirs:
        merged_to_orig = collections.defaultdict(set)
        for p in dd["_train"]:
            merged_to_orig[transform(p["x"])].add(p["x"])
        for p, dv in zip(dd["_test"], dd["_d"]):
            m = transform(p["x"])
            if m == p["x"]:
                by_key["nedotceno"].append(float(dv))
            elif len(merged_to_orig.get(m, set())) >= 2:
                by_key["nejednoznacne"].append(float(dv))
            else:
                by_key["jednoznacne"].append(float(dv))
    out = {}
    for key, v in by_key.items():
        out[key] = {"n_test_pairs": len(v),
                    "L": round(float(np.mean(v)), 4)}
    return out


# ------------------------------------------------------------ hlavni beh
def run_merge(pairs, kind, nperm, rng, do_perm):
    """Jeden typ slouceni pro jeden prepis: mod-4 oba smery,
    bootstrap CI, permutacni nula, rezy, paritni kontrola."""
    transform = MERGES[kind]
    dirs = []
    for first, label in ((True, "mod4_train01_test23"),
                         (False, "mod4_train23_test01")):
        tr, te = split_mod4(pairs, first)
        d = eval_direction(tr, te, transform)
        d["label"] = label
        dirs.append(d)
        print(f"  {kind} {label}: lam_full={d['lam_full']} "
              f"lam_merged={d['lam_merged']} n_test={d['n_test']} "
              f"n_aff={d['n_affected']} L={d['L']}", flush=True)
    Ls = [d["L"] for d in dirs]
    L_mean = round(sum(Ls) / len(Ls), 4)
    n_aff = sum(d["n_affected"] for d in dirs)
    ci = bootstrap_ci(dirs)
    out = {"merge": kind, "L_mean_mod4": L_mean,
           "L_per_direction": {d["label"]: d["L"] for d in dirs},
           "n_test_total": sum(d["n_test"] for d in dirs),
           "n_affected_total": n_aff,
           "lam_full": {d["label"]: d["lam_full"] for d in dirs},
           "lam_merged": {d["label"]: d["lam_merged"] for d in dirs},
           "ll_full_mean": {d["label"]: d["ll_full_mean"] for d in dirs},
           "ll_merged_mean": {d["label"]: d["ll_merged_mean"]
                              for d in dirs},
           "bootstrap_ci_95": ci,
           "directions": [{k: v for k, v in d.items()
                           if not k.startswith("_")}
                          for d in dirs]}
    # permutacni nula (jen kde je predepsana a n_aff >= 200)
    if do_perm and n_aff >= 200:
        perm_vals = []
        for d, (first, label) in zip(
                dirs, ((True, "mod4_train01_test23"),
                       (False, "mod4_train23_test01"))):
            tr, te = split_mod4(pairs, first)
            vals = permutation_null(tr, te, kind, nperm, rng,
                                    d["lam_merged"])
            perm_vals.append(vals)
            print(f"  {kind} {label}: perm mean={vals.mean():.4f} "
                  f"p5={np.percentile(vals, 5):.4f} "
                  f"p95={np.percentile(vals, 95):.4f}", flush=True)
        # L_perm pro prumer pres smery: parovani podle indexu
        mean_vals = (perm_vals[0] + perm_vals[1]) / 2.0
        p_perm = float((mean_vals >= L_mean).mean())
        out["perm"] = {"nperm": nperm,
                       "perm_mean_L": round(float(mean_vals.mean()), 4),
                       "perm_p5": round(float(np.percentile(mean_vals, 5)), 4),
                       "perm_p95": round(float(np.percentile(mean_vals, 95)), 4),
                       "perm_max": round(float(mean_vals.max()), 4),
                       "p_perm": round(p_perm, 4)}
    elif do_perm:
        out["perm"] = {"note": "n_affected < 200, bez p-hodnoty",
                       "nperm": 0}
    # rezy (popisne, pooled pres oba smery)
    out["cuts"] = {
        "currier": cut_L(dirs, lambda p: p["L"]),
        "position": cut_L(
            dirs, lambda p: ("zacatek" if p["pos"] == 0 else
                             ("konec" if p["pos"] == p["line_len"] - 2
                              else "stred"))),
        "paragraph": cut_L(
            dirs, lambda p: "zacatek_odstavce" if p["para"] else "jine"),
        "section": cut_L(dirs, lambda p: p["section"]),
        "ambiguity": ambiguity_cut(dirs, transform),
    }
    # cetnostni tercily X v treninku (pocet presneho X v celem korpusu)
    freq = collections.Counter(p["x"] for p in pairs)
    counts = sorted(freq.values())
    t1 = counts[len(counts) // 3]
    t2 = counts[2 * len(counts) // 3]
    out["cuts"]["frequency"] = cut_L(
        dirs, lambda p: ("vzacna" if freq[p["x"]] <= t1 else
                         ("stredni" if freq[p["x"]] <= t2 else "casta")))
    out["cuts"]["frequency_thresholds"] = {"t1": t1, "t2": t2}
    if kind == "M5_in_iin":
        # kontrola delky: jen dotcene dvojice (in/iin); viz kriteria
        aff = [d for d in dirs]
        by_key = collections.defaultdict(list)
        for dd in aff:
            for p, dv in zip(dd["_test"], dd["_d"]):
                if transform(p["x"]) != p["x"]:
                    by_key["dotcene_in_iin"].append(float(dv))
        out["cuts"]["M5_affected_only"] = {
            k: {"n_test_pairs": len(v),
                "L": round(float(np.mean(v)), 4)}
            for k, v in by_key.items()}
    # paritni split (popisne): jen L
    par = []
    for first, label in ((True, "parity_even_train_odd_test"),
                         (False, "parity_odd_train_even_test")):
        tr, te = split_parity(pairs, first)
        d = eval_direction(tr, te, transform)
        par.append(d["L"])
    out["parity_L_mean"] = round(sum(par) / len(par), 4)
    out["parity_L_per_direction"] = par
    return out


def run_transcription(name, path, nperm, rng):
    lines = parse_file(path)
    pairs = pairs_of(lines)
    print(f"== {name}: {len(lines)} radku, {len(pairs)} dvojic, "
          f"{len({p['fnum'] for p in pairs})} folii ==", flush=True)
    out = {"transcription": name, "n_lines": len(lines),
           "n_pairs": len(pairs),
           "n_folios": len({p["fnum"] for p in pairs})}
    for kind in MERGES:
        print(f" -- {kind} --", flush=True)
        out[kind] = run_merge(pairs, kind, nperm, rng,
                              do_perm=(kind in PERM_MERGES))
    return out


def main():
    global MERGES
    ap = argparse.ArgumentParser()
    ap.add_argument("--nperm", type=int, default=NPERM)
    ap.add_argument("--quick", action="store_true",
                    help="smoke test: 50 permutaci, jen M1 a M5")
    args = ap.parse_args()
    nperm = 50 if args.quick else args.nperm
    rng = np.random.default_rng(SEED)
    res = {"criteria_file": "test-ztrata-informace-kriteria.md",
           "seed": SEED, "alpha": ALPHA, "lambdas": LAMBDAS,
           "nperm": nperm, "nboot": NBOOT,
           "split_primary": "folio mod 4, both directions",
           "split_secondary": "folio parity, both directions",
           "step0": {
               "arxiv": "2612.17262, Kummervold, "
                        "Combinatorial grammar without lexical "
                        "conservation in the Voynich codex, "
                        "vlozeno 10. 12. 2026, v1, 40 stran",
               "tabulka2_overena": "zprostredkovane pres Karla "
                   "(audit poznamky-karel/2026-12-13-kummervold/"
                   "audit.md): -r/-l/-m trida L, "
                   "-in/-iin/-iiin/-g trida N; PDF primo necteno",
               "k_t_ch_sh": "prislusnost do tete tridy ve studii "
                   "neoverena; M2 a M3 jsou samostatne hypotezy "
                   "podle zadani, ne overena klasifikace studie",
               "replikace_cisel_clanku": False,
           },
           "permutation_null_note": "nahodna slouceni stejneho "
               "typu a cetnostni tridy (tercily log-cetnosti znaku; "
               "M3: nahodne bigramy z top-30; M5: nahodne koncovky "
               "z top-30); lam pevne z pozorovaneho slouceneho "
               "modelu",
           }
    merges = list(MERGES) if not args.quick else ["M1_r_l", "M5_in_iin"]
    MERGES = {k: MERGES[k] for k in merges}
    results = {}
    for name, fname in (("ZL3b", "ZL3b-n.txt"), ("IT2a", "IT2a-n.txt")):
        results[name] = run_transcription(
            name, os.path.join(VOY, "data", fname), nperm, rng)
    # kontrola citlivosti K1/K2 (obe transkripce); v quick rezimu
    # se K1/K2 nepocitaji, verdikty se nestanovuji
    if args.quick:
        res["verdicts"] = {"note": "quick rezim: verdikty se "
                                   "nestanovuji"}
        res["controls_sensitivity"] = {}
        for name in ("ZL3b", "IT2a"):
            res[name] = results[name]
        with open(os.path.join(VOY, "ztrata_informace.json"), "w",
                  encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, indent=1)
        print("saved ztrata_informace.json (quick)")
        return
    k_ok = {}
    for kind in ("K1_a_o", "K2_d_p"):
        vals = [results[t][kind]["L_mean_mod4"] for t in ("ZL3b", "IT2a")]
        k_ok[kind] = all(v > 0.005 for v in vals)
    res["controls_sensitivity"] = {
        kind: {"L_ZL3b": results["ZL3b"][kind]["L_mean_mod4"],
               "L_IT2a": results["IT2a"][kind]["L_mean_mod4"],
               "sensitive_L_gt_0.005_both": k_ok[kind]}
        for kind in ("K1_a_o", "K2_d_p")}
    # verdikty M1-M5 (podminky se overuji v obou prepisech)
    res["verdicts"] = {}
    for kind in VERDICT_MERGES:
        if kind not in MERGES:
            continue
        L_means = [results[t][kind]["L_mean_mod4"]
                   for t in ("ZL3b", "IT2a")]
        L_cells = []
        for t in ("ZL3b", "IT2a"):
            L_cells.extend(results[t][kind]["L_per_direction"].values())
        cis = [results[t][kind]["bootstrap_ci_95"]
               for t in ("ZL3b", "IT2a")]
        p_perms = [results[t][kind].get("perm", {}).get("p_perm")
                   for t in ("ZL3b", "IT2a")]
        both_ok = (max(L_means) < 0.002
                   and all(v < 0.003 for v in L_cells)
                   and all(c[0] <= 0 <= c[1] for c in cis)
                   and all(p is not None and p < 0.05 for p in p_perms))
        both_lose = (min(L_means) > 0.005
                     and all(v > 0 for v in L_cells)
                     and all(not (c[0] <= 0 <= c[1]) for c in cis)
                     and all(p is not None and p < 0.01
                             for p in p_perms))
        k_all = all(k_ok.values())
        if not k_all:
            v, why = ("NEROZHODNUTO",
                      "kontrolni slouceni K1/K2 neukazalo ztratu - "
                      "metoda necitliva")
        elif both_ok:
            v, why = ("SLOUCENI NEZTRACI INFORMACI",
                      "L<0,002 v obou prepisech, CI zahrnuje 0, "
                      "p_perm<0,05")
        elif both_lose:
            v, why = ("SLOUCENI ZTRACI INFORMACI",
                      "L>0,005 v obou prepisech, CI nezahrnuje 0, "
                      "p_perm<0,01")
        else:
            v, why = ("NEROZHODNUTO",
                      "kritéria pro ani jeden verdikt nejsou splnena "
                      "v obou prepisech")
        res["verdicts"][kind] = {
            "verdict": v, "why": why,
            "L_ZL3b": L_means[0], "L_IT2a": L_means[1],
            "L_cells": L_cells, "ci_ZL3b": cis[0], "ci_IT2a": cis[1],
            "p_perm_ZL3b": p_perms[0], "p_perm_IT2a": p_perms[1],
            "controls_sensitive": k_all}
    for name in ("ZL3b", "IT2a"):
        r = results[name]
        res[name] = {k: v for k, v in r.items()}
        # odstraneni velkych docasnych struktur (zadna tu nejsou)
    with open(os.path.join(VOY, "ztrata_informace.json"), "w",
              encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("saved ztrata_informace.json")
    for kind, v in res["verdicts"].items():
        print(f"VERDIKT {kind}: {v['verdict']} "
              f"(L ZL3b={v['L_ZL3b']}, IT2a={v['L_IT2a']})")


if __name__ == "__main__":
    main()
