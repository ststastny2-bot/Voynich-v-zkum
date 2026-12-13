#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lag-2 test v2 (prepracovany): interpolovany model M1_lambda,
primarni metrika = prebytek DeltaLL nad permutacni nulou (2000 permutaci),
mod-4 split folií (primarni), paritni split (sekundarni kontrola),
rezy A/B, sekce, pozice v radku, odstavce, TOP leave-out, opakovani,
shoda transkripci, kontrola G1lr.
Kriteria predem v test-lag2-v2-kriteria.md (12.12.2026). Seed 42.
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
from test_karel_rl import section_of  # noqa: E402
from test_alternativni_vysvetleni import (  # noqa: E402
    build_corpus_voynich, gen_bigram_word_model)

SEED = 42
ALPHA = 0.1
LAMBDAS = [0.0, 0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 1.0]
GAMMAS = [0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0]
ALPHA_TILT = 1.0
FOLIO_RE = re.compile(r'<(f\d+[rv][0-9]*)')
HEADER_RE = re.compile(r'^<(f\d+[rv][0-9]*)>\s+<!.*\$L=([AB])')


# ------------------------------------------------------------------ parsing
def parse_file(path):
    """Vraci list radku: page, fnum, section, L, toks, para, line_in_page."""
    lmap = {}
    with open(path, encoding="utf-8", errors="ignore") as fh:
        raw_lines = fh.readlines()
    for raw in raw_lines:
        hm = HEADER_RE.match(raw)
        if hm:
            lmap[hm.group(1)] = hm.group(2)
    lines = []
    per_page = collections.Counter()
    for raw in raw_lines:
        if not raw.startswith("<f"):
            continue
        m = FOLIO_RE.search(raw)
        if not m:
            continue
        folio = m.group(1)
        fm = re.match(r"f(\d+)[rv]", folio)
        fnum = int(fm.group(1)) if fm else -1
        header = raw.split(">", 1)[0]
        para = "@P0" in header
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
                      "L": lmap.get(folio, "?"), "toks": clean,
                      "para": para,
                      "line_in_page": per_page[folio]})
        per_page[folio] += 1
    return lines


def triples_of(lines):
    """Trojice uvnitr radku: dicty s metadaty."""
    out = []
    for ln in lines:
        toks = ln["toks"]
        for i in range(len(toks) - 2):
            out.append({"a": toks[i], "b": toks[i + 1], "c": toks[i + 2],
                        "fnum": ln["fnum"], "section": ln["section"],
                        "L": ln["L"], "pos": i, "para": ln["para"],
                        "page": ln["page"],
                        "line_in_page": ln["line_in_page"]})
    return out


# ------------------------------------------------------------------- model
class Model:
    """M0: P(Y|M); M1_raw: P(Y|M,X); interpolace lam. Huste numpy matice."""

    def __init__(self, train_triples, alpha=ALPHA):
        mid_counts = collections.Counter(t["b"] for t in train_triples)
        self.eligible = sorted(m for m, c in mid_counts.items() if c >= 20)
        self.elig_set = set(self.eligible)
        tr = [t for t in train_triples if t["b"] in self.elig_set]
        self.n_train = len(train_triples)
        self.n_train_eligible = len(tr)
        self.ys = sorted({t["c"][0] for t in tr})
        self.y_index = {y: i for i, y in enumerate(self.ys)}
        self.m_index = {m: i for i, m in enumerate(self.eligible)}
        self.xs = sorted({t["a"][-1] for t in tr})
        self.x_index = {x: i for i, x in enumerate(self.xs)}
        nM, nY, nX = len(self.eligible), len(self.ys), len(self.xs)
        C0 = np.zeros((nM, nY))
        C1 = np.zeros((nM, nX, nY))
        for t in tr:
            mi, yi = self.m_index[t["b"]], self.y_index[t["c"][0]]
            C0[mi, yi] += 1
            xi = self.x_index[t["a"][-1]]
            C1[mi, xi, yi] += 1
        N0 = C0.sum(axis=1, keepdims=True)
        self.N0 = N0[:, 0]
        self.K = nY
        self.P0 = (C0 + alpha) / (N0 + alpha * nY)
        N1 = C1.sum(axis=2, keepdims=True)
        P1raw = (C1 + alpha) / (N1 + alpha * nY)
        # nevidene (M,X): P1raw = P0 (backoff)
        unseen = (N1[:, :, 0] == 0)
        P1raw = np.where(unseen[:, :, None], self.P0[:, None, :], P1raw)
        self.P1raw = P1raw
        self.N1 = N1[:, :, 0]
        self.alpha = alpha
        # tilt tabulka t(X,Y) = (O+1)/(E+1): O = pozorovany pocet
        # trojic s danym (X,Y) v treninku, E = pocet ocekavany
        # podle M0 (secteno pres vsechna M). Odhad sdileny pres M.
        O = np.zeros((nX, nY))
        E = np.zeros((nX, nY))
        for t in tr:
            xi = self.x_index[t["a"][-1]]
            yi = self.y_index[t["c"][0]]
            O[xi, yi] += 1
            E[xi, :] += self.P0[self.m_index[t["b"]], :]
        self.tilt = (O + ALPHA_TILT) / (E + ALPHA_TILT)

    def arrays(self, triples, param, kind="cell"):
        """Vrati logp0 (n,), logp1mat (n, nX) pro dany model:
        kind='cell', param=lam (interpolace); kind='tilt',
        param=gamma (P0 * t^gamma, normalizovano pres Y).
        x_idx -1 = koncovka nevidena v treninku (backoff: dll 0)."""
        n = len(triples)
        m_idx = np.array([self.m_index[t["b"]] for t in triples])
        y_raw = np.array([self.y_index.get(t["c"][0], -1) for t in triples])
        y_idx = np.where(y_raw >= 0, y_raw, 0)
        x_idx = np.array([self.x_index.get(t["a"][-1], -1) for t in triples])
        # log P0; pro Y nevidene v treninku jen vyhlazovaci clen
        p0_seen = self.P0[m_idx, y_idx]
        p0_unseen = self.alpha / (self.N0[m_idx] + self.alpha * self.K)
        p0 = np.where(y_raw >= 0, p0_seen, p0_unseen)
        logp0 = np.log(p0)
        P0m = self.P0[m_idx]                                  # (n, nY)
        if kind == "cell":
            lam = param
            P1 = (1.0 - lam) * P0m[:, None, :] + lam * self.P1raw[m_idx]
        elif kind == "tilt":
            gamma = param
            Tg = self.tilt ** gamma                            # (nX, nY)
            Pg = P0m[:, None, :] * Tg[None, :, :]
            Pg = Pg / Pg.sum(axis=2, keepdims=True)
            P1 = Pg
        else:
            raise ValueError(f"neznamy model {kind}")
        logp1mat = np.log(P1[np.arange(n)[:, None],
                            np.arange(len(self.xs))[None, :],
                            y_idx[:, None]])
        # nevidene Y: prispevek 0 (logp1 = logp0)
        unseen_rows = y_raw < 0
        if np.any(unseen_rows):
            logp1mat[unseen_rows] = logp0[unseen_rows][:, None]
        # nevidene X: backoff na M0 (prispevek 0) u obou modelu
        unseen_x = x_idx < 0
        if np.any(unseen_x):
            logp1mat[unseen_x] = logp0[unseen_x][:, None]
        backoff = float(np.mean(
            [self.N1[mi, xi] == 0 if xi >= 0 else True
             for mi, xi in zip(m_idx, x_idx)])) if n else None
        return {"logp0": logp0, "logp1mat": logp1mat, "x_idx": x_idx,
                "m_idx": m_idx, "y_idx": y_idx, "backoff_share": backoff}

    def argmax_acc(self, triples, param, kind="cell"):
        # presnost jen na trojicich, jejichz Y se vyskytuje v treninku
        triples = [t for t in triples if t["c"][0] in self.y_index]
        n = len(triples)
        if n == 0:
            return {"n": 0, "acc_M0": None, "acc_M1": None}
        m_idx = np.array([self.m_index[t["b"]] for t in triples])
        y_idx = np.array([self.y_index[t["c"][0]] for t in triples])
        x_idx = np.array([self.x_index.get(t["a"][-1], -1) for t in triples])
        best0 = np.argmax(self.P0, axis=1)
        if kind == "cell":
            Plam = (1.0 - param) * self.P0[:, None, :] \
                + param * self.P1raw
        else:
            Tg = self.tilt ** param
            Plam = self.P0[:, None, :] * Tg[None, :, :]
            Plam = Plam / Plam.sum(axis=2, keepdims=True)
        best1 = np.argmax(Plam, axis=2)  # (nM, nX)
        ok0 = int(np.sum(best0[m_idx] == y_idx))
        pred1 = np.where(x_idx >= 0, best1[m_idx, np.maximum(x_idx, 0)],
                         best0[m_idx])
        ok1 = int(np.sum(pred1 == y_idx))
        return {"n": n, "acc_M0": round(ok0 / n, 4),
                "acc_M1": round(ok1 / n, 4)}


def dll_of(arr):
    """mean logp1 - logp0 pro skutecne X; nevidene X (backoff) = 0."""
    n = len(arr["x_idx"])
    idx = np.arange(n)
    x = np.where(arr["x_idx"] >= 0, arr["x_idx"], 0)
    dll = arr["logp1mat"][idx, x] - arr["logp0"]
    return np.where(arr["x_idx"] >= 0, dll, 0.0)


def perm_excess(logp0, logp1mat, x_idx, group_keys, nperm, rng):
    """Permutace X uvnitr skupin (group_keys); vraci perm statistiky
    a E = dll_obs - perm_mean. x_idx -1 se nepermutuje (zustava 0)."""
    n = len(x_idx)
    idx = np.arange(n)
    seen = x_idx >= 0
    x = np.where(seen, x_idx, 0)
    dll_obs_arr = np.where(seen, logp1mat[idx, x] - logp0, 0.0)
    dll_obs = float(dll_obs_arr.mean())
    groups = collections.defaultdict(list)
    for i, g in enumerate(group_keys):
        if seen[i]:
            groups[g].append(i)
    glist = [np.array(v) for v in groups.values() if len(v) > 1]
    vals = np.empty(nperm)
    for k in range(nperm):
        xp = x.copy()
        for g in glist:
            xp[g] = xp[rng.permutation(g)]
        vals[k] = float(np.mean(
            np.where(seen, logp1mat[idx, xp] - logp0, 0.0)))
    return {"delta_ll_obs": round(dll_obs, 4),
            "perm_mean": round(float(vals.mean()), 4),
            "perm_sd": round(float(vals.std()), 4),
            "perm_max": round(float(vals.max()), 4),
            "perm_min": round(float(vals.min()), 4),
            "p_perm": round(float((vals >= dll_obs).mean()), 4),
            "excess": round(dll_obs - float(vals.mean()), 4),
            "nperm": nperm}


def choose_param(train_triples, kind="cell", rng_seed=SEED):
    """Volba lam (cell) / gamma (tilt) jen na treninku: vnitrni
    split podle (fnum % 8) < 4 vs. >= 4. (Paritni vnitrni split
    by degeneroval, kdyz je vnejsi split take paritni: vsechna
    treninkova folia by padla na jednu stranu. Opraveno
    12.12.2026 pred hlavnim vypoctem, viz kriteria.)"""
    grid = LAMBDAS if kind == "cell" else GAMMAS
    best = None
    details = {}
    for param in grid:
        vals = []
        for inner_first in (True, False):
            if inner_first:
                itr = [t for t in train_triples if t["fnum"] % 8 < 4]
                ite = [t for t in train_triples if t["fnum"] % 8 >= 4]
            else:
                itr = [t for t in train_triples if t["fnum"] % 8 >= 4]
                ite = [t for t in train_triples if t["fnum"] % 8 < 4]
            model = Model(itr)
            te = [t for t in ite if t["b"] in model.elig_set]
            if not te:
                continue
            arr = model.arrays(te, param, kind)
            vals.append(float(dll_of(arr).mean()))
        m = sum(vals) / len(vals) if vals else float("-inf")
        details[param] = round(m, 4)
        if best is None or m > best[1]:
            best = (param, m)
    return best[0], details


def evaluate(train_triples, test_triples, nperm, rng, kind="cell",
             param=None):
    """Plna procedura pro jeden smer a jeden model: volba parametru
    (neni-li dan), trenink, test, permutacni nula, nejistota
    pres folia."""
    if param is None:
        param, param_details = choose_param(train_triples, kind)
    else:
        param_details = {}
    model = Model(train_triples)
    test_e = [t for t in test_triples if t["b"] in model.elig_set]
    arr = model.arrays(test_e, param, kind)
    dll_arr = dll_of(arr)
    dll_obs = float(dll_arr.mean())
    per = perm_excess(arr["logp0"], arr["logp1mat"], arr["x_idx"],
                      [t["b"] for t in test_e], nperm, rng)
    # nejistota pres testovaci folia (raw dll)
    per_folio = collections.defaultdict(lambda: [0.0, 0])
    for t, d in zip(test_e, dll_arr):
        per_folio[t["fnum"]][0] += float(d)
        per_folio[t["fnum"]][1] += 1
    fm = np.array([v[0] / v[1] for v in per_folio.values()])
    se = float(fm.std(ddof=1) / math.sqrt(len(fm))) if len(fm) > 1 else None
    out = {
        "model_kind": kind,
        "param": param,
        "lambda": param if kind == "cell" else None,
        "gamma": param if kind == "tilt" else None,
        "param_inner_details": param_details,
        "n_train_triples": len(train_triples),
        "n_test_triples_all": len(test_triples),
        "n_test_triples_eligible": len(test_e),
        "n_distinct_mid_eligible": len(model.eligible),
        "backoff_share": round(arr["backoff_share"], 4)
        if arr["backoff_share"] is not None else None,
        "delta_ll_obs": round(dll_obs, 4),
        "delta_ll_95ci_folio": [round(dll_obs - 1.96 * se, 4),
                                round(dll_obs + 1.96 * se, 4)]
        if se is not None else None,
        "folio_se": round(se, 4) if se is not None else None,
        "perm": per,
        "excess": per["excess"],
        "argmax_acc": model.argmax_acc(test_e, param, kind),
        "_pooled": {"test_triples": test_e, "dll_arr": dll_arr,
                    "logp0": arr["logp0"], "logp1mat": arr["logp1mat"],
                    "x_idx": arr["x_idx"], "m_idx": arr["m_idx"]},
    }
    return out


def split_mod4(triples, train_first=True):
    """train folia 0,1 mod 4 / test 2,3 mod 4 (train_first=True),
    nebo naopak."""
    if train_first:
        tr = [t for t in triples if t["fnum"] % 4 in (0, 1)]
        te = [t for t in triples if t["fnum"] % 4 in (2, 3)]
    else:
        tr = [t for t in triples if t["fnum"] % 4 in (2, 3)]
        te = [t for t in triples if t["fnum"] % 4 in (0, 1)]
    return tr, te


def split_parity(triples, train_even=True):
    if train_even:
        tr = [t for t in triples if t["fnum"] % 2 == 0]
        te = [t for t in triples if t["fnum"] % 2 == 1]
    else:
        tr = [t for t in triples if t["fnum"] % 2 == 1]
        te = [t for t in triples if t["fnum"] % 2 == 0]
    return tr, te


def run_directions(triples, nperm, rng, split_fn, labels, kind="cell"):
    """Oba smery daneho splitu pro jeden model; vraci dict + pooled."""
    dirs = {}
    pooled = {"test_triples": [], "dll_arr": [], "logp0": [],
              "logp1mat": [], "x_idx": [], "m_idx": []}
    for first, label in labels:
        tr, te = split_fn(triples, first)
        d = evaluate(tr, te, nperm, rng, kind)
        d["label"] = label
        dirs[label] = d
        p = d["_pooled"]
        pooled["test_triples"].extend(p["test_triples"])
        pooled["dll_arr"].append(p["dll_arr"])
        pooled["logp0"].append(p["logp0"])
        pooled["logp1mat"].append(p["logp1mat"])
        pooled["x_idx"].append(p["x_idx"])
        pooled["m_idx"].append(p["m_idx"])
        print(f"  {label}: param={d['param']} n_test={d['n_test_triples_eligible']} "
              f"dll={d['delta_ll_obs']} E={d['excess']} p={d['perm']['p_perm']}",
              flush=True)
    pooled["dll_arr"] = np.concatenate(pooled["dll_arr"]) \
        if pooled["dll_arr"] else np.array([])
    pooled["logp0"] = np.concatenate(pooled["logp0"]) \
        if pooled["logp0"] else np.array([])
    pooled["x_idx"] = np.concatenate(pooled["x_idx"]) \
        if pooled["x_idx"] else np.array([])
    pooled["m_idx"] = np.concatenate(pooled["m_idx"]) \
        if pooled["m_idx"] else np.array([])
    # logp1mat nelze spojit (ruzne X abecedy) -> ulozit po smerech
    return dirs, pooled


def stratum_excess(pooled_dirs, key_fn, nperm, rng, strict_section=False):
    """E na pooled testovacich trojicich podle strata (popisne).
    pooled_dirs: list (pooled_dict, test_triples) po smerech."""
    # slouceni po smerech: kazdy smer ma vlastni logp1mat
    results = {}
    all_rows = []
    for pooled, triples in pooled_dirs:
        for i, t in enumerate(triples):
            all_rows.append((pooled, i, t))
    by_key = collections.defaultdict(list)
    for pooled, i, t in all_rows:
        by_key[key_fn(t)].append((pooled, i, t))
    for key, rows in sorted(by_key.items(), key=lambda kv: str(kv[0])):
        if len(rows) < 50:
            results[str(key)] = {"n_test_triples": len(rows),
                                 "note": "male n (<50)"}
            continue
        # permutace se musi pocitat po smerech zvlast (ruzne modely):
        # E a perm_mean secteme vazene po smerech
        tot_dll = 0.0
        tot_perm_mean = 0.0
        tot_perm_max = None
        n_tot = 0
        p_num = 0.0
        p_den = 0
        for pooled, i, t in rows:
            pass
        # jednodussi: pro kazdy smer zvlast
        per_dir = collections.defaultdict(list)
        for pooled, i, t in rows:
            per_dir[id(pooled)].append((pooled, i, t))
        dll_sum = 0.0
        perm_means = []
        perm_maxs = []
        p_ge = 0
        nperm_tot = 0
        for _pid, rws in per_dir.items():
            pooled = rws[0][0]
            idxs = [i for _p, i, _t in rws]
            logp0 = pooled["logp0"][idxs]
            logp1mat = pooled["logp1mat"][idxs]
            x_idx = pooled["x_idx"][idxs]
            if strict_section:
                gkeys = [(rws[j][2]["b"], rws[j][2]["section"])
                         for j in range(len(rws))]
            else:
                gkeys = [rws[j][2]["b"] for j in range(len(rws))]
            r = perm_excess(logp0, logp1mat, x_idx, gkeys, nperm, rng)
            dll_sum += r["delta_ll_obs"] * len(rws)
            perm_means.append((r["perm_mean"], len(rws)))
            perm_maxs.append(r["perm_max"])
            p_ge += r["p_perm"] * nperm * len(rws)
            nperm_tot += nperm * len(rws)
            n_tot += len(rws)
        dll_obs = dll_sum / n_tot
        perm_mean = sum(m * n for m, n in perm_means) / n_tot
        results[str(key)] = {
            "n_test_triples": n_tot,
            "delta_ll_obs": round(dll_obs, 4),
            "perm_mean_pooled": round(perm_mean, 4),
            "perm_max_worst_dir": max(perm_maxs),
            "excess": round(dll_obs - perm_mean, 4),
            "p_perm_pooled_approx": round(p_ge / nperm_tot, 4)
            if nperm_tot else None}
    return results


def run_corpus_kind(name, triples, nperm, rng, kind):
    print(f"== {name} [{kind}] ==", flush=True)
    res = {"transcription": name, "model_kind": kind,
           "n_triples_all": len(triples),
           "n_folios": len({t["fnum"] for t in triples})}
    # primarni mod-4 split
    print(" primarni mod-4 split:", flush=True)
    dirs, pooled = run_directions(
        triples, nperm, rng, split_mod4,
        [(True, "mod4_train01_test23"), (False, "mod4_train23_test01")],
        kind)
    res["mod4"] = {k: strip_pooled(v) for k, v in dirs.items()}
    es = [v["excess"] for v in dirs.values()]
    res["mod4_mean_excess"] = round(sum(es) / len(es), 4)
    # sekundarni paritni split
    print(" sekundarni paritni split:", flush=True)
    dirs2, pooled2 = run_directions(
        triples, nperm, rng, split_parity,
        [(True, "parity_even_train_odd_test"),
         (False, "parity_odd_train_even_test")],
        kind)
    res["parity"] = {k: strip_pooled(v) for k, v in dirs2.items()}
    es2 = [v["excess"] for v in dirs2.values()]
    res["parity_mean_excess"] = round(sum(es2) / len(es2), 4)
    # pooled strata z primarniho splitu
    pooled_dirs = [(pooled, pooled["test_triples"])]
    # pooled test_triples je jeden seznam; logp1mat je list po smerech
    # -> pro strata potrebujeme rozdeleni po smerech: rekonstruujeme
    # z dirs (kazdy smer ma vlastni _pooled)
    pooled_dirs = []
    for label in ("mod4_train01_test23", "mod4_train23_test01"):
        d = dirs[label]
        pooled_dirs.append((d["_pooled"], d["_pooled"]["test_triples"]))
    print(" rezy podle sekce / Currier / pozice / odstavce:", flush=True)
    res["strata_section"] = stratum_excess(
        pooled_dirs, lambda t: t["section"], nperm, rng)
    res["strata_section_strict_perm"] = stratum_excess(
        pooled_dirs, lambda t: t["section"], nperm, rng,
        strict_section=True)
    res["strata_currier"] = stratum_excess(
        pooled_dirs, lambda t: t["L"], nperm, rng)
    res["strata_position"] = stratum_excess(
        pooled_dirs, lambda t: min(t["pos"], 3), nperm, rng)
    res["strata_paragraph"] = stratum_excess(
        pooled_dirs, lambda t: "para_start" if t["para"] else "other",
        nperm, rng)
    # koncentrace prispevku (pooled, oba smery)
    all_dll = np.concatenate(
        [dirs[l]["_pooled"]["dll_arr"] for l in dirs])
    tot = float(all_dll.sum())
    srt = np.sort(all_dll)[::-1]
    pos_sum = float(all_dll[all_dll > 0].sum())
    for frac in (0.01, 0.05):
        k = max(1, int(len(srt) * frac))
        res[f"concentration_top_{int(frac*100)}pct_share"] = round(
            float(srt[:k].sum()) / tot, 4) if tot != 0 else None
        res[f"concentration_top_{int(frac*100)}pct_share_of_positive"] = \
            round(float(srt[:k].sum()) / pos_sum, 4) if pos_sum != 0 else None
    res["concentration_total_dll_sum"] = round(tot, 4)
    res["concentration_n_test_triples"] = int(len(all_dll))
    # opakovani slov odstraneno + TOP leave-out (jen mod-4, oba smery)
    res["leaveout"] = {}
    for label, filt, fname in (
            ("no_repeat", lambda t: not (t["a"] == t["b"] or t["b"] == t["c"]
                                         or t["a"] == t["c"]), "no_repeat"),
            ("top10_removed", None, "top10"),
            ("top20_removed", None, "top20"),
            ("top10_exact_removed", None, "top10_exact")):
        print(f" leave-out {fname}:", flush=True)
        dmap = {}
        for first, dlabel in ((True, "mod4_train01_test23"),
                              (False, "mod4_train23_test01")):
            tr, te = split_mod4(triples, first)
            if filt is not None:
                tr2 = [t for t in tr if filt(t)]
                te2 = [t for t in te if filt(t)]
                removed = len(te) - len(te2)
            elif fname == "top10_exact":
                # popisna kontrola: TOP10 presnych trojic (a,b,c)
                top = {key for key, _c in collections.Counter(
                           (t["a"], t["b"], t["c"])
                           for t in tr).most_common(10)}
                tr2 = [t for t in tr
                       if (t["a"], t["b"], t["c"]) not in top]
                te2 = [t for t in te
                       if (t["a"], t["b"], t["c"]) not in top]
                removed = len(te) - len(te2)
            else:
                k = 10 if fname == "top10" else 20
                # TOP bunky (M, X, Y) podle cetnosti v treninku
                top = {key for key, _c in collections.Counter(
                           (t["b"], t["a"][-1], t["c"][0])
                           for t in tr).most_common(k)}
                tr2 = [t for t in tr
                       if (t["b"], t["a"][-1], t["c"][0]) not in top]
                te2 = [t for t in te
                       if (t["b"], t["a"][-1], t["c"][0]) not in top]
                removed = len(te) - len(te2)
            d = evaluate(tr2, te2, nperm, rng, kind)
            d["label"] = dlabel
            d["n_test_removed"] = removed
            dmap[dlabel] = strip_pooled(d)
            print(f"  {dlabel}: param={d['param']} n_test={d['n_test_triples_eligible']} "
                  f"E={d['excess']} p={d['perm']['p_perm']} removed={removed}",
                  flush=True)
        es3 = [v["excess"] for v in dmap.values()]
        dmap["mean_excess"] = round(sum(es3) / len(es3), 4)
        res["leaveout"][fname] = dmap
    # Currier A / B samostatne (mod-4 uvnitr vrstvy)
    res["currier_separate"] = {}
    for L in ("A", "B"):
        sub = [t for t in triples if t["L"] == L]
        print(f" Currier {L} samostatne (n={len(sub)}):", flush=True)
        dmap = {}
        for first, dlabel in ((True, "mod4_train01_test23"),
                              (False, "mod4_train23_test01")):
            tr, te = split_mod4(sub, first)
            d = evaluate(tr, te, nperm, rng, kind)
            d["label"] = dlabel
            dmap[dlabel] = strip_pooled(d)
            print(f"  {dlabel}: param={d['param']} n_test={d['n_test_triples_eligible']} "
                  f"E={d['excess']} p={d['perm']['p_perm']}", flush=True)
        es4 = [v["excess"] for v in dmap.values()]
        dmap["mean_excess"] = round(sum(es4) / len(es4), 4)
        dmap["n_triples_all"] = len(sub)
        res["currier_separate"][L] = dmap
    res["_pooled_mod4"] = pooled  # docasne, pro shodu transkripci
    res["_triples"] = triples
    return res


def strip_pooled(d):
    d = {k: v for k, v in d.items() if k != "_pooled"}
    return d


def run_corpus(name, path, nperm, rng):
    """Oba modely (cell, tilt) pro jeden prepis."""
    lines = parse_file(path)
    triples = triples_of(lines)
    out = {"transcription": name, "n_lines": len(lines),
           "n_triples_all": len(triples),
           "n_folios": len({t["fnum"] for t in triples}),
           "_triples": triples}
    for kind in ("cell", "tilt"):
        out[kind] = run_corpus_kind(name, triples, nperm, rng, kind)
    return out


def transcription_agreement(triples_z, triples_i):
    """Podil lokusu shodnych v obou prepisech.
    Lokus = (page, line_in_page, pos)."""
    def locus_map(triples):
        m = {}
        for t in triples:
            m[(t["page"], t["line_in_page"], t["pos"])] = t
        return m
    mz = locus_map(triples_z)
    mi = locus_map(triples_i)
    common = set(mz) & set(mi)
    agree = {k for k in common
             if (mz[k]["a"], mz[k]["b"], mz[k]["c"])
             == (mi[k]["a"], mi[k]["b"], mi[k]["c"])}
    out = {"n_loci_common": len(common),
           "n_loci_agree_exact_triple": len(agree),
           "agree_share_of_common": round(len(agree) / len(common), 4)
           if common else None}
    return out, agree


def run_g1lr(nperm, n_sims, rng):
    print("== G1lr kontrola (v2 procedura) ==", flush=True)
    corpus = build_corpus_voynich(os.path.join(VOY, "data", "ZL3b-n.txt"))
    tokens = [t for _f, toks, _p in corpus["lines"] for t in toks]
    out = {}
    for kind in ("cell", "tilt"):
        runs = []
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
            dmap = {}
            dll_lists = []
            for first, dlabel in ((True, "mod4_train01_test23"),
                                  (False, "mod4_train23_test01")):
                tr, te = split_mod4(triples, first)
                d = evaluate(tr, te, nperm, rng, kind)
                dll_lists.append(d["_pooled"]["dll_arr"])
                dmap[dlabel] = strip_pooled(d)
            es = [v["excess"] for v in dmap.values()]
            mean_e = sum(es) / len(es)
            # koncentrace prispevku (pooled, oba smery) pro srovnani
            all_dll = np.concatenate(dll_lists)
            tot = float(all_dll.sum())
            srt = np.sort(all_dll)[::-1]
            pos_sum = float(all_dll[all_dll > 0].sum())
            conc = {}
            for frac in (0.01, 0.05):
                k = max(1, int(len(srt) * frac))
                conc[f"top_{int(frac*100)}pct_share"] = round(
                    float(srt[:k].sum()) / tot, 4) if tot != 0 else None
                conc[f"top_{int(frac*100)}pct_share_of_positive"] = round(
                    float(srt[:k].sum()) / pos_sum, 4) \
                    if pos_sum != 0 else None
            runs.append({"seed": seed, "directions": dmap,
                         "mean_excess": round(mean_e, 4),
                         "concentration": conc})
            print(f" G1lr [{kind}] seed{seed}: mean_E={mean_e:.4f}",
                  flush=True)
        vals = [o["mean_excess"] for o in runs]
        out[kind] = {"runs": runs, "mean_excess_min": min(vals),
                     "mean_excess_max": max(vals),
                     "mean_excess_mean": round(sum(vals) / len(vals), 4)}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nperm", type=int, default=2000)
    ap.add_argument("--quick", action="store_true",
                    help="smoke test: 50 permutaci, 1 G1lr simulace")
    args = ap.parse_args()
    nperm = 50 if args.quick else args.nperm
    n_g1lr = 1 if args.quick else 5
    rng = np.random.default_rng(SEED)
    res = {"criteria_file": "test-lag2-v2-kriteria.md", "seed": SEED,
           "alpha": ALPHA, "lambdas": LAMBDAS, "gammas": GAMMAS,
           "alpha_tilt": ALPHA_TILT, "nperm": nperm,
           "split_primary": "folio mod 4, both directions",
           "split_secondary": "folio parity, both directions"}
    results = {}
    for name, fname in (("ZL3b", "ZL3b-n.txt"), ("IT2a", "IT2a-n.txt")):
        results[name] = run_corpus(name, os.path.join(VOY, "data", fname),
                                   nperm, rng)
    # shoda transkripci: E na shodnych trojicich, per-direction,
    # pro oba modely, s parametrem z hlavniho behu
    print("== shoda transkripci ZL3b vs IT2a ==", flush=True)
    agree_info, agree = transcription_agreement(
        results["ZL3b"]["_triples"], results["IT2a"]["_triples"])
    agree_info["per_transcription"] = {}
    for name, r in results.items():
        keep = [t for t in r["_triples"]
                if (t["page"], t["line_in_page"], t["pos"]) in agree]
        agree_info["per_transcription"][name] = {
            "n_triples_agree_all": len(keep)}
        for kind in ("cell", "tilt"):
            param = r[kind]["mod4"]["mod4_train01_test23"]["param"]
            dmap = {}
            for first, dlabel in ((True, "mod4_train01_test23"),
                                  (False, "mod4_train23_test01")):
                tr, te = split_mod4(keep, first)
                d = evaluate(tr, te, nperm, rng, kind, param=param)
                dmap[dlabel] = strip_pooled(d)
            es = [v["excess"] for v in dmap.values()]
            agree_info["per_transcription"][name][kind] = {
                "param_used_from_main": param,
                "directions": dmap,
                "mean_excess": round(sum(es) / len(es), 4)}
            print(f" {name} [{kind}]: n_agree={len(keep)} "
                  f"mean_E={sum(es)/len(es):.4f}", flush=True)
    res["transcription_agreement"] = agree_info
    res["G1lr_control"] = run_g1lr(nperm, n_g1lr, rng)
    for name in ("ZL3b", "IT2a"):
        r = results[name]
        res[name] = {"transcription": name,
                     "n_lines": r["n_lines"],
                     "n_triples_all": r["n_triples_all"],
                     "n_folios": r["n_folios"],
                     "cell": {k: v for k, v in r["cell"].items()
                              if k not in ("_pooled_mod4", "_triples")},
                     "tilt": {k: v for k, v in r["tilt"].items()
                              if k not in ("_pooled_mod4", "_triples")}}
    with open(os.path.join(VOY, "lag2_v2.json"), "w",
              encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("saved lag2_v2.json")


if __name__ == "__main__":
    main()
