#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepocent testu #7 (rodina koncovek y) s opravenym cistenim
a spolecnou statistikou misto prumeru p-hodnot.

Kriteria predem: test-rodina-y-dodatek-kriteria.md (13. 12. 2026).
Puvodni kriteria: test-rodina-y-kriteria.md. Puvodni skript:
test_rodina_y.py (jeho vysledky v rodina_y.json se nemeni;
zprava test-rodina-y.md se jen oznaci "ceka na overeni").

Zmeny proti test_rodina_y.py (stanovene predem v dodatku):
1. Cisteni: opraveny parser z test_parser_oprava.py
   (barierove sloty pro {...}, [...] a tokeny s ?, carka jako
   bariera, popisky @L mimo trojice, zachovani slotu/lokusu).
2. Spolecna statistika: D_T = vazeny prumer D pres smery
   mod-4 splitu (vahy = pocty testovacich trojic s X2 v {A,B}
   v danem smeru); p_spolecne z vazeneho prumeru permutacnich
   D pres smery (parovani permutaci podle indexu k).
3. G1lr kontrola z opravene vycisteneho textu, se spolecnym D
   jako kontrolni mezi.
4. Srovnavaci varianta se starym cistenim (parse_file /
   triples_of z test_lag2_v2.py) vcetne vyčísleni zaniklých
   a zmenenych trojic, barier, popisku a carek.
5. Kalibrace MDE vlozenou lag-2 vazbou (metoda
   test_lag2_v2_kalibrace.py) aplikovana na spolecne D.

Seed 42. Spusteni bez rucnich zasahu. Jednotkove testy parseru
(test_parser_oprava.py) se spusteji pred hlavnim vypoctem;
pri jejich nesplneni se vypocet nespousti.
"""
import argparse
import collections
import difflib
import json
import math
import os
import sys

import numpy as np

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
from test_karel_rl import section_of  # noqa: E402
from test_lag2_v2 import (  # noqa: E402
    parse_file as old_parse_file, triples_of as old_triples_of,
    Model, choose_param, split_mod4, split_parity)
from test_lag2_koncovky import x2_triples  # noqa: E402
from test_parser_oprava import (  # noqa: E402
    parse_file_corrected, triples_of_corrected, run_tests as
    run_parser_tests)
from test_rodina_y import (  # noqa: E402
    build_masks, relevant_masks, binom_sf, PAIRS, PAIR_KEYS,
    PAIRS_PRIMARY, PAIRS_SECONDARY)
from test_alternativni_vysvetleni import (  # noqa: E402
    gen_bigram_word_model)

SEED = 42
NPERM = 2000
NBOOT = 1000
NPERM_CAL = 500
NREP_CAL = 10
LEVELS_CAL = [0.0, 0.002, 0.004, 0.008, 0.015, 0.030]


# ------------------------------------------------------------------ helpers
def clean_json(obj):
    """Prevod numpy typu na JSON-serializovatelne typy."""
    if isinstance(obj, dict):
        return {k: clean_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [clean_json(v) for v in obj]
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, (np.floating,)):
        return float(obj)
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.bool_,)):
        return bool(obj)
    return obj


def folio_sums(fnums, dll_obs, sel_a, sel_b):
    """Soucty dll a pocty po foliich pro bootstrap (blokovy,
    prevzorkovani folii). Vraci (folios, sum_a, n_a, sum_b, n_b)."""
    folios = np.unique(fnums)
    fidx = np.searchsorted(folios, fnums)
    nf = len(folios)
    sum_a = np.bincount(fidx[sel_a], weights=dll_obs[sel_a],
                        minlength=nf)
    n_a = np.bincount(fidx[sel_a], minlength=nf).astype(float)
    sum_b = np.bincount(fidx[sel_b], weights=dll_obs[sel_b],
                        minlength=nf)
    n_b = np.bincount(fidx[sel_b], minlength=nf).astype(float)
    return folios, sum_a, n_a, sum_b, n_b


def direction_stats2(arr, te_o, xstr, masks, pairs, nperm, rng, nboot):
    """Stejna procedura jako direction_stats v test_rodina_y.py
    (jedna permutacni sada na smer pro vsechny koncovky a masky;
    centrovane permutacni D), navic vraci pro kazdy par a masku:
    - "_d_perm": centrovane permutacni hodnoty D (pole, nperm),
      pro spolecnou agregaci pres smery,
    - "_boot": soucty po foliich pro spolecny blokovy bootstrap.
    """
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
            folios, sum_a, na_f, sum_b, nb_f = folio_sums(
                fnums, dll_obs, sel_a, sel_b)
            se = None
            if nboot and len(folios) >= 2:
                samp = rng.integers(0, len(folios),
                                    size=(nboot, len(folios)))
                with np.errstate(invalid="ignore", divide="ignore"):
                    dd = ((sum_a[samp].sum(axis=1)
                           / na_f[samp].sum(axis=1) - pm_a.mean())
                          - (sum_b[samp].sum(axis=1)
                             / nb_f[samp].sum(axis=1) - pm_b.mean()))
                dd = dd[np.isfinite(dd)]
                if len(dd) >= 10:
                    se = float(dd.std(ddof=1))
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
                "ci95": ci,
                "_d_perm": d_perm,
                "_boot": {"folios": folios, "sum_a": sum_a,
                          "n_a": na_f, "sum_b": sum_b, "n_b": nb_f,
                          "pm_a": float(pm_a.mean()),
                          "pm_b": float(pm_b.mean())}}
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


def run_direction2(tr_orig, te_orig, tr2, te2, line_toks, agree_loci,
                   nperm, rng, pairs, nboot, mask_names=None):
    """Jeden smer (mod-4 nebo paritni): trenink tilt modelu,
    test, permutacni sada, kontrasty (direction_stats2)."""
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
    st = direction_stats2(arr, te_o, xstr, masks, pairs, nperm, rng,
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


def strip_private(d):
    """Odstrani _d_perm a _boot (vnitrni pole) pred ulozenim."""
    if isinstance(d, dict):
        return {k: strip_private(v) for k, v in d.items()
                if not (isinstance(k, str) and k.startswith("_"))}
    if isinstance(d, list):
        return [strip_private(v) for v in d]
    return d


def combine_joint(dirs, pairs, nboot, rng):
    """Spolecna agregace pres smery (dodatek): D_T = vazeny
    prumer D pres smery, vahy = pocty testovacich trojic s X2
    v {A,B} v danem smeru (n_A + n_B dane masky); p_spolecne
    z vazeneho prumeru centrovanych permutacnich D; spolecny
    blokovy bootstrap po foliich pro CI spolecneho D."""
    out = {}
    for a, b in pairs:
        key = f"{a}_vs_{b}"
        masks = sorted({m for d in dirs.values()
                        for m in d["contrasts"].get(key, {})
                        if isinstance(d["contrasts"][key].get(m), dict)
                        and "D" in d["contrasts"][key][m]})
        per_mask = {}
        for m in masks:
            rows = []
            for label, d in dirs.items():
                r = d["contrasts"].get(key, {}).get(m)
                if isinstance(r, dict) and "D" in r:
                    rows.append((label, r))
            if not rows:
                continue
            weights = [r["n_A"] + r["n_B"] for _l, r in rows]
            wsum = sum(weights)
            d_joint = sum(w * r["D"] for w, (_l, r) in
                          zip(weights, rows)) / wsum
            # Vazeny prumer permutacnich D (parovani podle k).
            dperms = [r["_d_perm"] for _l, r in rows]
            nperm = min(len(dp) for dp in dperms)
            dperm_joint = sum(
                w * dp[:nperm] for w, dp in zip(weights, dperms)) / wsum
            p_joint = float((dperm_joint >= d_joint).mean())
            sd_joint = float(dperm_joint.std())
            e_a = sum(w * r["E_A"] for w, (_l, r) in
                      zip(weights, rows)) / wsum
            e_b = sum(w * r["E_B"] for w, (_l, r) in
                      zip(weights, rows)) / wsum
            se = None
            if nboot:
                boots = []
                ok = True
                for _l, r in rows:
                    bt = r.get("_boot")
                    if bt is None:
                        ok = False
                        break
                    boots.append(bt)
                if ok:
                    nf_list = [len(bt["folios"]) for bt in boots]
                    if all(nf >= 2 for nf in nf_list):
                        ds = []
                        for _ in range(nboot):
                            tot = 0.0
                            for w, bt in zip(weights, boots):
                                nf = len(bt["folios"])
                                samp = rng.integers(0, nf, size=nf)
                                with np.errstate(
                                        invalid="ignore",
                                        divide="ignore"):
                                    dd = (
                                        bt["sum_a"][samp].sum()
                                        / bt["n_a"][samp].sum()
                                        - bt["pm_a"]) - (
                                        bt["sum_b"][samp].sum()
                                        / bt["n_b"][samp].sum()
                                        - bt["pm_b"])
                                if not np.isfinite(dd):
                                    tot = None
                                    break
                                tot += w * float(dd)
                            if tot is None:
                                continue
                            ds.append(tot / wsum)
                        ds = np.array(ds)
                        if len(ds) >= 10:
                            se = float(ds.std(ddof=1))
            ci = ([round(float(d_joint - 1.96 * se), 4),
                   round(float(d_joint + 1.96 * se), 4)]
                  if se is not None else None)
            per_mask[m] = {
                "n_A_pooled": int(sum(r["n_A"] for _l, r in rows)),
                "n_B_pooled": int(sum(r["n_B"] for _l, r in rows)),
                "weights_by_direction": [int(w) for w in weights],
                "D_joint": round(float(d_joint), 4),
                "D_by_direction": [r["D"] for _l, r in rows],
                "p_spolecne": round(p_joint, 4),
                "p_perm_by_direction": [r["p_perm"] for _l, r in rows],
                "perm_sd_joint": round(sd_joint, 4),
                "perm_sd_by_direction": [r["perm_sd"] for _l, r in rows],
                "E_A_joint": round(float(e_a), 4),
                "E_B_joint": round(float(e_b), 4),
                "boot_se_joint": round(se, 4) if se is not None else None,
                "ci95_joint": ci,
                "n_directions": len(rows)}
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


# ------------------------------------------------- stare vs. nove cisteni
def compare_cleanings(old_lines, old_triples, new_lines, new_triples):
    """Porovnani starych a novych trojic radek po radku.
    Oba parsery ctou tytéz surove radky ve stejnem poradi
    (stejne line_in_page), takze radky se paruji indexem.
    Stara trojice je 'cista', pokud jeji tri slova odpovidaji
    trem po sobe jdoucim slovnim slotum v novem parseru;
    jinak 'zanikla' (pres barieru / z popisku / nezarovnatelna
    kvuli slouceni slov starym cistenim)."""
    assert len(old_lines) == len(new_lines), (
        len(old_lines), len(new_lines))
    for ol, nl in zip(old_lines, new_lines):
        assert (ol["page"], ol["line_in_page"]) == (
            nl["page"], nl["line_in_page"])
    old_by_line = collections.defaultdict(list)
    for t in old_triples:
        old_by_line[(t["page"], t["line_in_page"])].append(t)
    new_keys = {(t["page"], t["line_in_page"], t["pos"])
                for t in new_triples}
    clean_mapped = set()
    out = {"n_old_triples": len(old_triples),
           "n_new_triples": len(new_triples),
           "n_old_clean": 0,
           "n_old_vanished": 0,
           "n_old_crossing_any_barrier": 0,
           "n_old_crossing_comma": 0,
           "n_old_crossing_brace": 0,
           "n_old_crossing_bracket": 0,
           "n_old_crossing_question": 0,
           "n_old_crossing_other": 0,
           "n_old_from_labels": 0,
           "n_old_unmatched": 0,
           "n_new_not_in_old": 0}
    for li, (ol, nl) in enumerate(zip(old_lines, new_lines)):
        key = (ol["page"], ol["line_in_page"])
        ots = old_by_line.get(key, [])
        if nl.get("label"):
            out["n_old_from_labels"] += len(ots)
            out["n_old_vanished"] += len(ots)
            continue
        O = ol["toks"]
        W = []       # slova v novem parseru
        Wslot = []   # jejich sloty
        for s, (kind, val) in enumerate(nl["slots"]):
            if kind == "word":
                W.append(val)
                Wslot.append(s)
        sm = difflib.SequenceMatcher(None, O, W, autojunk=False)
        amap = {}
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                for k in range(i2 - i1):
                    amap[i1 + k] = j1 + k
        # Pozice starych trojic v O: trojice j je O[j..j+2].
        for j in range(len(O) - 2):
            if j not in amap or (j + 1) not in amap \
                    or (j + 2) not in amap:
                out["n_old_unmatched"] += 1
                out["n_old_vanished"] += 1
                continue
            s1, s2, s3 = (Wslot[amap[j]], Wslot[amap[j + 1]],
                          Wslot[amap[j + 2]])
            if s2 == s1 + 1 and s3 == s2 + 1:
                out["n_old_clean"] += 1
                clean_mapped.add((key[0], key[1], s1))
                continue
            out["n_old_vanished"] += 1
            out["n_old_crossing_any_barrier"] += 1
            kinds = set()
            for s in range(s1 + 1, s3):
                if nl["slots"][s][0] == "barrier":
                    kinds.update(nl["slots"][s][1])
            if "comma" in kinds:
                out["n_old_crossing_comma"] += 1
            if "brace" in kinds:
                out["n_old_crossing_brace"] += 1
            if "bracket" in kinds:
                out["n_old_crossing_bracket"] += 1
            if "question" in kinds:
                out["n_old_crossing_question"] += 1
            if "other" in kinds:
                out["n_old_crossing_other"] += 1
    out["n_new_not_in_old"] = len(new_keys - clean_mapped)
    return out


def transcription_agreement_new(triples_z, triples_i):
    """Shoda trojic mezi prepisy podle (page, line_in_page, slot)
    slova i; presna shoda (a, b, c)."""
    def locus_map(triples):
        return {(t["page"], t["line_in_page"], t["pos"]): t
                for t in triples}
    mz = locus_map(triples_z)
    mi = locus_map(triples_i)
    common = set(mz) & set(mi)
    agree = {k for k in common
             if (mz[k]["a"], mz[k]["b"], mz[k]["c"])
             == (mi[k]["a"], mi[k]["b"], mi[k]["c"])}
    return ({"n_loci_common": len(common),
             "n_loci_agree_exact_triple": len(agree),
             "agree_share_of_common": round(len(agree) / len(common), 4)
             if common else None}, agree)


# --------------------------------------------------------------------- G1lr
def corrected_corpus_for_g1lr(lines):
    """Korpus pro G1lr z opravene vycisteneho textu: radky
    (fnum, [slova], para) bez popisku; pary jen mezi dvema
    po sobe jdoucimi slovnimi sloty (pres barieru zadny par)."""
    clines, pairs, tokens = [], [], []
    for li, ln in enumerate(lines):
        if ln.get("label"):
            continue
        words = ln["words"]
        clines.append((ln["fnum"], words, ln["para"]))
        tokens.extend(words)
        slots = ln["slots"]
        for s in range(len(slots) - 1):
            if slots[s][0] == "word" and slots[s + 1][0] == "word":
                pairs.append({
                    "prev": slots[s][1], "next": slots[s + 1][1],
                    "folio": ln["fnum"], "line_idx": li, "pos": s,
                    "line_len": len(slots), "para_start": ln["para"],
                    "currier": ln["L"], "section": ln["section"],
                    "p_end": slots[s][1][-1],
                    "n_init1": slots[s + 1][1][0]})
    return {"lines": clines, "pairs": pairs, "tokens": tokens}


def run_g1lr_joint(lines_z, nperm, n_sims, rng, pairs, nboot):
    print("== G1lr kontrola (opraveny text, spolecne D) ==", flush=True)
    corpus = corrected_corpus_for_g1lr(lines_z)
    tokens = corpus["tokens"]
    out = {"sims": [], "n_lines_corpus": len(corpus["lines"]),
           "n_pairs_corpus": len(corpus["pairs"])}
    for seed in range(n_sims):
        gl, gf = gen_bigram_word_model(corpus["pairs"],
                                       corpus["lines"], tokens, seed,
                                       line_reset=True)
        glines = [{"page": f"f{f}r", "fnum": f,
                   "section": section_of(f), "L": "?",
                   "toks": toks, "para": False, "line_in_page": 0}
                  for toks, f in zip(gl, gf)]
        triples = old_triples_of(glines)
        triples2, _codes = x2_triples(triples)
        sim = {"seed": seed, "directions": {}}
        dirs = {}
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
            st = direction_stats2(
                arr, te_o, [t["a"][-2:] for t in te_o], masks,
                pairs, nperm, rng, 0)
            dirs[label] = st
            sim["directions"][label] = {
                "gamma": param,
                "contrasts": strip_private(st["contrasts"]),
                "endings_full": st["endings_full"]}
            print(f"  G1lr seed{seed} {label}: gamma={param}",
                  flush=True)
        joint = combine_joint(dirs, pairs, 0, rng)
        sim["joint_D"] = {k: {m: v["D_joint"]
                              for m, v in mv.items()}
                          for k, mv in joint.items()}
        out["sims"].append(sim)
    out["max_joint_D"] = {}
    for key in PAIR_KEYS:
        vals = [s["joint_D"].get(key, {}).get("full")
                for s in out["sims"]]
        vals = [v for v in vals if v is not None]
        out["max_joint_D"][key] = round(max(vals), 4) if vals else None
    return out


# --------------------------------------------------------------- kalibrace
def estimate_base_x2(triples):
    """P(M), P(X2|M), P(Y|M) z realnych (opravenych) trojic ZL3b.
    X2 = posledni dva znaky slova i."""
    mid_counts = collections.Counter(t["b"] for t in triples)
    all_mids = sorted(mid_counts)
    elig = sorted(m for m, c in mid_counts.items() if c >= 20)
    ys = sorted({t["c"][0] for t in triples})
    xs = sorted({t["a"][-2:] for t in triples})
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
        cXM[mi, x_idx[t["a"][-2:]]] += 1
        cYM[mi, y_idx[t["c"][0]]] += 1
    pM = cM / cM.sum()
    pXgM = cXM / cXM.sum(axis=1, keepdims=True)
    pYgM = cYM / cYM.sum(axis=1, keepdims=True)
    elig_idx = np.array([m_idx[m] for m in elig])
    return {"all_mids": all_mids, "elig": elig, "elig_idx": elig_idx,
            "ys": ys, "xs": xs, "pM": pM,
            "pXgM": pXgM, "pYgM": pYgM}


def target_map_x2(xs, ys, seed=7):
    rng = np.random.default_rng(seed)
    perm = rng.permutation(len(ys))
    return {x: ys[perm[i % len(ys)]] for i, x in enumerate(xs)}


def population_contrast_d(base, cmap, beta, boosted=("ey", "hy")):
    """Presne populacni E_x pro x v boosted (KL mezi
    P_beta(Y|M,x) a P(Y|M), vazeno P(M|x) pres eligible M)
    a D_pop(A, dy) = E_A (E_dy = 0, dy se netiltuje).
    Vraci dict x -> E_x^pop."""
    pM, pXgM, pYgM = base["pM"], base["pXgM"], base["pYgM"]
    ys, xs = base["ys"], base["xs"]
    y_idx = {y: i for i, y in enumerate(ys)}
    x_idx = {x: i for i, x in enumerate(xs)}
    tgt = np.array([y_idx[cmap[x]] if x in cmap else 0
                    for x in xs])
    w = np.ones((len(ys), len(xs)))
    for x in boosted:
        if x in x_idx:
            w[tgt[x_idx[x]], x_idx[x]] = math.exp(beta)
    un = pYgM[:, None, :] * w.T[None, :, :]
    pYgMX = un / un.sum(axis=2, keepdims=True)
    ei = base["elig_idx"]
    out = {}
    for x in boosted:
        if x not in x_idx:
            continue
        xi = x_idx[x]
        # P(M | X2 = x) pres eligible M, renormalizovano.
        pm_x = pM[ei] * pXgM[ei, xi]
        pm_x = pm_x / pm_x.sum()
        with np.errstate(divide="ignore", invalid="ignore"):
            ratio = np.where(pYgMX[ei, xi] > 0,
                             pYgMX[ei, xi] / pYgM[ei], 1.0)
            kl = np.where(pYgMX[ei, xi] > 0,
                          pYgMX[ei, xi] * np.log(ratio), 0.0).sum(axis=1)
        out[x] = float((pm_x * kl).sum())
    return out


def frequent_target_map(real_triples, boosted=("ey", "hy")):
    """Cilova Y pro kalibraci: nejcastejsi pocatecni znaky
    v realnych trojicich (ey -> nejcastejsi, hy -> druhy
    nejcastejsi, atd.). Duvod: kalibrace meri citlivost testu
    na diferencialni vazbu, kterou lze z poctu v principu
    zachytit. Nahodna mapa ze seed 7 (metoda v2) dava pro
    ey/hy vzacna cilova pismena (g, v; P(Y|M) ~ 0,00008),
    u nichz vyhlazovani tilt-odhadu (add-1) vlozenou vazbu
    temer vymaze a MDE by merilo vyhlazovaci podlahu
    odhadu, ne citlivost testu. Populacni D zustava presna
    znama sila vazby; volba cile ovlivnuje jen ucinnost
    odhadu. Poznamka ve zprave."""
    freq = collections.Counter(t["c"][0] for t in real_triples)
    top = [y for y, _c in freq.most_common()]
    return {x: top[i % len(top)] for i, x in enumerate(boosted)}


def beta_for_target_d(base, cmap, target, boosted=("ey", "hy"),
                      key="ey"):
    """Bisekce beta tak, aby populacni D(key, dy) = target."""
    if target <= 0:
        return 0.0, population_contrast_d(base, cmap, 0.0, boosted)
    lo, hi = 0.0, 8.0
    for _ in range(30):
        mid = (lo + hi) / 2
        d = population_contrast_d(base, cmap, mid, boosted)
        if d.get(key, 0.0) < target:
            lo = mid
        else:
            hi = mid
    beta = (lo + hi) / 2
    return beta, population_contrast_d(base, cmap, beta, boosted)


def gen_triples_x2(base, cmap, beta, meta_rows, n, rng,
                   boosted=("ey", "hy")):
    """Synteticke trojice: m ~ P(M), x2 ~ P(X2|m),
    y ~ P_beta(Y|m,x2) (tilt jen pro boosted). Meta
    prevzorkovana z realnych trojic."""
    pM, pXgM = base["pM"], base["pXgM"]
    ys, xs = base["ys"], base["xs"]
    y_idx = {y: i for i, y in enumerate(ys)}
    x_idx = {x: i for i, x in enumerate(xs)}
    tgt = np.array([y_idx[cmap[x]] if x in cmap else 0
                    for x in xs])
    w = np.ones((len(ys), len(xs)))
    for x in boosted:
        if x in x_idx:
            w[tgt[x_idx[x]], x_idx[x]] = math.exp(beta)
    pYgM = base["pYgM"]
    un = pYgM[:, None, :] * w.T[None, :, :]
    pYgMX = un / un.sum(axis=2, keepdims=True)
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
        out.append({"a": "q" + xs[xi], "b": base["all_mids"][mi],
                    "c": ys[yi] + "l",
                    "fnum": meta["fnum"], "section": meta["section"],
                    "L": meta["L"], "pos": meta["pos"],
                    "para": meta["para"], "page": meta["page"],
                    "line_in_page": meta["line_in_page"]})
    return out


def run_replicate_joint(triples, rng, nperm, pairs):
    """Cela procedura (tilt, mod-4 oba smery, spolecne D)
    na jednom syntetickem korpusu. Detekce kontrastu:
    D_joint > 0,004 a p_spolecne < 0,01."""
    triples2, _codes = x2_triples(triples)
    dirs = {}
    gammas = {}
    for first, label in ((True, "mod4_train01_test23"),
                         (False, "mod4_train23_test01")):
        tr2, te2 = split_mod4(triples2, first)
        tr_o, te_o = split_mod4(triples, first)
        param, _d = choose_param(tr2, "tilt")
        gammas[label] = param
        model = Model(tr2)
        idxs = [i for i, t in enumerate(te2)
                if t["b"] in model.elig_set]
        te_e = [te2[i] for i in idxs]
        te_o = [te_o[i] for i in idxs]
        arr = model.arrays(te_e, param, "tilt")
        masks = {"full": np.ones(len(te_e), dtype=bool)}
        dirs[label] = direction_stats2(
            arr, te_o, [t["a"][-2:] for t in te_o], masks,
            pairs, nperm, rng, 0)
    joint = combine_joint(dirs, pairs, 0, rng)
    out = {}
    for a, b in pairs:
        key = f"{a}_vs_{b}"
        full = joint.get(key, {}).get("full", {})
        d = full.get("D_joint")
        p = full.get("p_spolecne")
        out[key] = {"D_joint": d, "p_spolecne": p,
                    "detected": bool(
                        d is not None and p is not None
                        and d > 0.004 and p < 0.01),
                    "D_by_direction": full.get("D_by_direction"),
                    "gammas": gammas}
    return out


def calibrate_mde(real_triples, rng, levels, nrep, nperm):
    """MDE spolecneho D: vlozena lag-2 vazba zname sily jen
    pro -ey a -hy (kazda ke svemu cilovemu Y), -dy bez vazby.
    Populacni D(ey,dy) se kalibruje na uroven; D(hy,dy)
    se uvede dosazena. MDE = nejmensi uroven s >=8/10 detekcemi
    (D_joint > 0,004 a p_spolecne < 0,01)."""
    print("== Kalibrace MDE (vlozena vazba, spolecne D) ==", flush=True)
    base = estimate_base_x2(real_triples)
    cmap = frequent_target_map(real_triples)
    res = {"levels": {}, "target_map": cmap,
           "target_map_note": "cilova Y = nejcastejsi pocatecni "
           "znaky (ey -> nejcastejsi, hy -> druhy nejcastejsi); "
           "nahodna mapa seed 7 by dala vzacna g/v, u nichz "
           "vyhlazovani tilt-odhadu vazbu temer vymaze",
           "n_triples_per_replicate": len(real_triples),
           "nperm_calibration": nperm, "n_replicates": nrep,
           "method": "vlozena vazba jen pro ey/hy (tilt k cilovemu Y); "
                     "dy bez vazby; detekce = D_joint > 0,004 a "
                     "p_spolecne < 0,01"}
    for target in levels:
        beta, achieved = beta_for_target_d(base, cmap, target)
        print(f" uroven {target}: beta={beta:.4f} "
              f"populacni D(ey,dy)={achieved.get('ey', 0):.4f} "
              f"D(hy,dy)={achieved.get('hy', 0):.4f}", flush=True)
        reps = []
        for r in range(nrep):
            syn = gen_triples_x2(base, cmap, beta, real_triples,
                                 len(real_triples), rng)
            rep = run_replicate_joint(syn, rng, nperm, PAIRS_PRIMARY)
            rep["replicate"] = r
            reps.append(rep)
            print(f"  rep{r}: " + "; ".join(
                f"{k}: D={v['D_joint']} p={v['p_spolecne']} "
                f"det={v['detected']}" for k, v in rep.items()
                if k != "replicate"), flush=True)
        lv = {"target_population_D_ey_dy": target, "beta": round(beta, 4),
              "achieved_population_D": {
                  k: round(v, 4) for k, v in achieved.items()},
              "replicates": reps}
        for a, b in PAIRS_PRIMARY:
            key = f"{a}_vs_{b}"
            det = sum(1 for x in reps if x[key]["detected"])
            lv[f"n_detected_{key}"] = det
            lv[f"detection_rate_{key}"] = round(det / nrep, 2)
            lv[f"D_joint_{key}"] = [x[key]["D_joint"] for x in reps]
        res["levels"][str(target)] = lv
    res["MDE"] = {}
    for a, b in PAIRS_PRIMARY:
        key = f"{a}_vs_{b}"
        mde = None
        prev = None
        for target in levels:
            lv = res["levels"][str(target)]
            if lv[f"n_detected_{key}"] >= 8:
                mde = {"mde_le_target": target,
                       "previous_level": prev,
                       "detection_rate": lv[f"detection_rate_{key}"]}
                break
            prev = target
        if mde is None:
            mde = {"mde_le_target": None,
                   "note": "zadna uroven do %s nedosahla 8/10 detekci"
                           % levels[-1],
                   "previous_level": prev}
        res["MDE"][key] = mde
    res["false_positive_rate_null"] = {
        f"{a}_vs_{b}": res["levels"]["0.0"][f"detection_rate_{a}_vs_{b}"]
        for a, b in PAIRS_PRIMARY}
    return res


# ------------------------------------------------------------------ verdikt
def check_verdict_joint(res):
    """Mechanicke vyhodnoceni kriterii verdiktu z dodatku
    (spolecne D a p_spolecne, tilt model, primarni kontrasty)."""
    g1 = res["G1lr_control"]["max_joint_D"]
    mde = res["calibration_MDE"]["MDE"]
    check = {"primary": {}, "verdict": "NEROZHODNUTO", "notes": []}
    all_diff = True
    all_same = True
    for a, b in PAIRS_PRIMARY:
        key = f"{a}_vs_{b}"
        per_tr = {}
        for name in ("ZL3b", "IT2a"):
            j = res[name]["mod4_joint"][key]
            full = j.get("full", {})
            sh = j.get(f"sharedM_{a}_{b}", {})
            com = j.get("common", {})
            top = j.get(f"top10removed_{a}_{b}", {})
            d = full.get("D_joint")
            p = full.get("p_spolecne")
            d_cells = full.get("D_by_direction", [])
            per_tr[name] = {
                "D_joint": d, "p_spolecne": p,
                "D_by_direction": d_cells,
                "D_sharedM_joint": sh.get("D_joint"),
                "D_shoda_joint": com.get("D_joint"),
                "D_top10removed_joint": top.get("D_joint"),
                "cond_a_D_gt_0004": d is not None and d > 0.004,
                "cond_b_p_lt_001": p is not None and p < 0.01,
                "cond_c_above_G1lr": (
                    d is not None and g1.get(key) is not None
                    and d > g1[key]),
                "cond_d_sharedM_gt_0002": (
                    sh.get("D_joint") is not None
                    and sh["D_joint"] > 0.002),
                "cond_e_shoda_gt_0002": (
                    com.get("D_joint") is not None
                    and com["D_joint"] > 0.002),
                "cond_f_top10_gt_0002": (
                    top.get("D_joint") is not None
                    and top["D_joint"] > 0.002),
                "same_a_absD_lt_00015": (
                    d is not None and abs(d) < 0.0015),
                "same_b_p_gt_005": p is not None and p > 0.05,
                "same_c_absSharedM_lt_00015": (
                    sh.get("D_joint") is not None
                    and abs(sh["D_joint"]) < 0.0015),
            }
        cells = [d for name in ("ZL3b", "IT2a")
                 for d in per_tr[name]["D_by_direction"]]
        per_tr["D_gt_0_all_4_cells"] = bool(cells) and all(
            d > 0 for d in cells)
        for name in ("ZL3b", "IT2a"):
            per_tr[name]["cond_b_all"] = (
                per_tr[name]["cond_b_p_lt_001"]
                and per_tr["D_gt_0_all_4_cells"])
        mde_ok = (mde.get(key, {}).get("mde_le_target") is not None
                  and mde[key]["mde_le_target"] <= 0.004)
        per_tr["MDE_ok_le_0004"] = bool(mde_ok)
        per_tr["MDE"] = mde.get(key)
        check["primary"][key] = per_tr
        diff_ok = all(
            per_tr[n]["cond_a_D_gt_0004"]
            and per_tr[n]["cond_b_all"]
            and per_tr[n]["cond_c_above_G1lr"]
            and per_tr[n]["cond_d_sharedM_gt_0002"]
            and per_tr[n]["cond_e_shoda_gt_0002"]
            and per_tr[n]["cond_f_top10_gt_0002"]
            for n in ("ZL3b", "IT2a")) and bool(mde_ok)
        same_ok = all(
            per_tr[n]["same_a_absD_lt_00015"]
            and per_tr[n]["same_b_p_gt_005"]
            and per_tr[n]["same_c_absSharedM_lt_00015"]
            for n in ("ZL3b", "IT2a"))
        if not diff_ok:
            all_diff = False
        if not same_ok:
            all_same = False
    if not all_diff and not all_same:
        check["notes"].append(
            "NEROZHODNUTO: nesplneny podminky rozdilu ani stejneho "
            "chovani (nebo MDE > 0,004).")
    if all_diff:
        check["verdict"] = "ROZDÍL MEZI KONCOVKAMI"
    elif all_same:
        check["verdict"] = "STEJNÉ CHOVÁNÍ"
    else:
        check["verdict"] = "NEROZHODNUTO"
    return check


# ---------------------------------------------------------------------- main
def run_transcription_new(name, fname, agree_loci, nperm, rng, nboot,
                          pairs):
    """Hlavni beh s opravenym cistenim: mod-4 oba smery (vsechny
    masky) + paritni split (jen full maska), spolecne agregace."""
    lines, stats = parse_file_corrected(os.path.join(VOY, "data", fname))
    triples = triples_of_corrected(lines)
    line_toks = {(ln["page"], ln["line_in_page"]): ln["toks"]
                 for ln in lines}
    triples2, _codes = x2_triples(triples)
    d = {"n_lines": len(lines), "n_triples_new": len(triples),
         "n_folios": len({t["fnum"] for t in triples}),
         "cleaning_stats": stats}
    d["mod4"] = {}
    for first, label in ((True, "mod4_train01_test23"),
                         (False, "mod4_train23_test01")):
        print(f"== {name} {label} (nove cisteni) ==", flush=True)
        tr2, te2 = split_mod4(triples2, first)
        tr_o, te_o = split_mod4(triples, first)
        d["mod4"][label] = run_direction2(
            tr_o, te_o, tr2, te2, line_toks, agree_loci, nperm, rng,
            pairs, nboot)
        print(f"  gamma={d['mod4'][label]['gamma']} "
              f"E_total={d['mod4'][label]['total_excess_weighted']}",
              flush=True)
    d["mod4_joint"] = combine_joint(d["mod4"], pairs, nboot, rng)
    d["endings_mean"] = mean_endings_over_directions(d["mod4"])
    d["parity"] = {}
    for first, label in ((True, "parity_even_train_odd_test"),
                         (False, "parity_odd_train_even_test")):
        print(f"== {name} {label} (parita, nove cisteni) ==", flush=True)
        tr2, te2 = split_parity(triples2, first)
        tr_o, te_o = split_parity(triples, first)
        d["parity"][label] = run_direction2(
            tr_o, te_o, tr2, te2, line_toks, agree_loci, nperm, rng,
            pairs, nboot, mask_names={"full"})
        print(f"  gamma={d['parity'][label]['gamma']}", flush=True)
    d["parity_joint"] = combine_joint(d["parity"], pairs, nboot, rng)
    return d, lines, triples


def run_transcription_old(name, fname, agree_loci_old, nperm, rng,
                          nboot, pairs):
    """Srovnavaci varianta se starym cistenim (test_lag2_v2):
    mod-4 oba smery, masky full + sharedM/common/top10removed
    pro primarni kontrasty, spolecna agregace."""
    lines = old_parse_file(os.path.join(VOY, "data", fname))
    triples = old_triples_of(lines)
    line_toks = {(ln["page"], ln["line_in_page"]): ln["toks"]
                 for ln in lines}
    triples2, _codes = x2_triples(triples)
    d = {"n_lines": len(lines), "n_triples_old": len(triples),
         "n_folios": len({t["fnum"] for t in triples})}
    keep_masks = {"full"}
    for a, b in PAIRS_PRIMARY:
        keep_masks.add(f"sharedM_{a}_{b}")
        keep_masks.add(f"top10removed_{a}_{b}")
    keep_masks.add("common")
    d["mod4"] = {}
    for first, label in ((True, "mod4_train01_test23"),
                         (False, "mod4_train23_test01")):
        print(f"== {name} {label} (stare cisteni) ==", flush=True)
        tr2, te2 = split_mod4(triples2, first)
        tr_o, te_o = split_mod4(triples, first)
        d["mod4"][label] = run_direction2(
            tr_o, te_o, tr2, te2, line_toks, agree_loci_old, nperm,
            rng, pairs, nboot, mask_names=keep_masks)
        print(f"  gamma={d['mod4'][label]['gamma']} "
              f"E_total={d['mod4'][label]['total_excess_weighted']}",
              flush=True)
    d["mod4_joint"] = combine_joint(d["mod4"], pairs, nboot, rng)
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nperm", type=int, default=NPERM)
    ap.add_argument("--quick", action="store_true",
                    help="smoke test: 50 permutaci, 1 G1lr simulace, "
                         "200 bootstrapu, kalibrace 2 urovne x 2 replikaty")
    args = ap.parse_args()
    nperm = 50 if args.quick else args.nperm
    n_g1lr = 1 if args.quick else 5
    nboot = 200 if args.quick else NBOOT
    nperm_cal = 50 if args.quick else NPERM_CAL
    levels_cal = [0.0, 0.008] if args.quick else LEVELS_CAL
    nrep_cal = 2 if args.quick else NREP_CAL
    print("== Jednotkove testy parseru (musi projit pred vypoctem) ==",
          flush=True)
    if not run_parser_tests():
        print("CHYBA: jednotkove testy parseru selhaly; "
              "vypocet se nespousti.", flush=True)
        sys.exit(1)
    rng = np.random.default_rng(SEED)
    res = {"criteria_file": "test-rodina-y-dodatek-kriteria.md",
           "seed": SEED, "alpha": 0.1, "nperm": nperm,
           "nboot": nboot, "n_g1lr_sims": n_g1lr,
           "split_primary": "folio mod 4, both directions",
           "split_secondary": "folio parity, both directions",
           "model": "tilt (gamma volena na treninku, mod 8)",
           "pairs_primary": [list(p) for p in PAIRS_PRIMARY],
           "pairs_secondary": [list(p) for p in PAIRS_SECONDARY],
           "joint_statistic": "D_T = vazeny prumer D pres smery "
           "mod-4 splitu, vahy = pocty testovacich trojic s X2 v "
           "{A,B} v danem smeru; p_spolecne z vazeneho prumeru "
           "permutacnich D (parovani permutaci podle indexu k)"}
    # --- opravene cisteni: obe transkripce + shoda lokusu
    new_data = {}
    for name, fname in (("ZL3b", "ZL3b-n.txt"), ("IT2a", "IT2a-n.txt")):
        lines, stats = parse_file_corrected(
            os.path.join(VOY, "data", fname))
        triples = triples_of_corrected(lines)
        new_data[name] = {"lines": lines, "triples": triples,
                          "stats": stats}
        print(f"== {name} (nove cisteni): {len(lines)} radku, "
              f"{len(triples)} trojic, barier "
              f"{stats['n_barrier_slots']}, carek "
              f"{stats['n_comma_barriers']}, popisku "
              f"{stats['n_label_lines']}", flush=True)
    agree_info, agree = transcription_agreement_new(
        new_data["ZL3b"]["triples"], new_data["IT2a"]["triples"])
    res["transcription_agreement_new"] = agree_info
    print(f"shoda prepisu (nove cisteni): "
          f"{agree_info['n_loci_agree_exact_triple']}/"
          f"{agree_info['n_loci_common']} lokusu", flush=True)
    # --- hlavni behy s opravenym cistenim
    for name, fname in (("ZL3b", "ZL3b-n.txt"), ("IT2a", "IT2a-n.txt")):
        d, _ln, _tr = run_transcription_new(
            name, fname, agree, nperm, rng, nboot, PAIRS)
        res[name] = d
    # --- G1lr kontrola z opraveneho textu
    res["G1lr_control"] = run_g1lr_joint(
        new_data["ZL3b"]["lines"], nperm, n_g1lr, rng, PAIRS, nboot)
    print("G1lr max_joint_D:", res["G1lr_control"]["max_joint_D"],
          flush=True)
    # --- srovnavaci varianta se starym cistenim
    old_data = {}
    for name, fname in (("ZL3b", "ZL3b-n.txt"), ("IT2a", "IT2a-n.txt")):
        lines = old_parse_file(os.path.join(VOY, "data", fname))
        triples = old_triples_of(lines)
        old_data[name] = {"lines": lines, "triples": triples}
    def old_locus_map(triples):
        return {(t["page"], t["line_in_page"], t["pos"]): t
                for t in triples}
    mz = old_locus_map(old_data["ZL3b"]["triples"])
    mi = old_locus_map(old_data["IT2a"]["triples"])
    common_old = set(mz) & set(mi)
    agree_old = {k for k in common_old
                 if (mz[k]["a"], mz[k]["b"], mz[k]["c"])
                 == (mi[k]["a"], mi[k]["b"], mi[k]["c"])}
    res["transcription_agreement_old"] = {
        "n_loci_common": len(common_old),
        "n_loci_agree_exact_triple": len(agree_old),
        "agree_share_of_common": round(len(agree_old) / len(common_old), 4)
        if common_old else None}
    res["old_cleaning"] = {}
    res["comparison_old_vs_new"] = {}
    for name, fname in (("ZL3b", "ZL3b-n.txt"), ("IT2a", "IT2a-n.txt")):
        d = run_transcription_old(name, fname, agree_old, nperm, rng,
                                  nboot, PAIRS)
        res["old_cleaning"][name] = d
        comp = compare_cleanings(
            old_data[name]["lines"], old_data[name]["triples"],
            new_data[name]["lines"], new_data[name]["triples"])
        res["comparison_old_vs_new"][name] = comp
        print(f"srovnani {name}: stare {comp['n_old_triples']} -> "
              f"nove {comp['n_new_triples']} trojic; zaniklo "
              f"{comp['n_old_vanished']} (pres barieru "
              f"{comp['n_old_crossing_any_barrier']}, z popisku "
              f"{comp['n_old_from_labels']}, nezarovnano "
              f"{comp['n_old_unmatched']})", flush=True)
    # --- kalibrace MDE na spolecnem D
    res["calibration_MDE"] = calibrate_mde(
        new_data["ZL3b"]["triples"], rng, levels_cal, nrep_cal,
        nperm_cal)
    print("MDE:", json.dumps(res["calibration_MDE"]["MDE"],
                             ensure_ascii=False), flush=True)
    # --- verdikt
    res["verdict_check"] = check_verdict_joint(res)
    print("VERDIKT:", res["verdict_check"]["verdict"], flush=True)
    out_path = os.path.join(VOY, "rodina_y_prepocet.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(clean_json(strip_private(res)), f,
                  ensure_ascii=False, indent=1)
    print("saved rodina_y_prepocet.json")


if __name__ == "__main__":
    main()
