#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nezavisly test Kummervoldovych tvrzeni o Voynichove rukopisu.

Implementace presne podle ~/workspace/voynich/test-kummervold-kriteria.md
(§3, predem registrovana kriteria, 17. 12. 2026). Nic se nemeni podle
vysledku; odchylky/upresneni specifikace jsou vypsany ve vystupnim JSON
v poli "odchylky".

Parser: parse_file_corrected2 z test_parser_oprava2.py (R1-R3, jen P-radky).
Split folii mod 5 (trenink fnum%5 v {0,1,2,3}, test fnum%5==4), seed 42.
Vystup: test-kummervold.json ve stejnem adresari jako tento skript.
"""
import collections
import json
import math
import os
import re
import sys
import unicodedata

import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage

VOY = os.path.expanduser("~/workspace/voynich")
SCRATCH = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, VOY)
from test_parser_oprava2 import parse_file_corrected2  # noqa: E402

SEED = 42
ALPHA = 0.1
NPERM = 2000
NBOOT = 1000
NRAND = 200
OUT_JSON = os.path.join(SCRATCH, "test-kummervold.json")

FOLIO_RE = re.compile(r"<(f\d+[rv][0-9]*)")
H_RE = re.compile(r"<(f\d+[rv][0-9]*)>\s+<!.*\$H\s*=\s*(\d+)")


# ------------------------------------------------------------------ glyfy
def glyphs_of(word):
    """EVA tokenizace: 'ch' -> CH, 'sh' -> SH, jinak jeden znak."""
    out = []
    i = 0
    while i < len(word):
        if word[i:i + 2] in ("ch", "sh"):
            out.append(word[i:i + 2].upper())
            i += 2
        else:
            out.append(word[i])
            i += 1
    return tuple(out)


def merge_L(gs):
    """Jen-L varianta: r/l/m -> jeden glyf L."""
    return tuple("L" if g in ("r", "l", "m") else g for g in gs)


def merge_N(gs):
    """Jen-N varianta: in/iin/iiin kdekoli -> N, g -> N (nejdelsi shoda)."""
    out = []
    i = 0
    while i < len(gs):
        if gs[i:i + 4] == ("i", "i", "i", "n"):
            out.append("N")
            i += 4
        elif gs[i:i + 3] == ("i", "i", "n"):
            out.append("N")
            i += 3
        elif gs[i:i + 2] == ("i", "n"):
            out.append("N")
            i += 2
        elif gs[i] == "g":
            out.append("N")
            i += 1
        else:
            out.append(gs[i])
            i += 1
    return tuple(out)


# ------------------------------------------------------------------ Voynich
def load_voynich(path):
    """Vrati (prose_lines, hmap, para_info, stats).
    prose_lines: list dictu {page, fnum, words, line_in_page, para_id,
    has_start, has_end}; para_id podle <%>/<$> ze syrovych radku pred
    parsovanim (stejny filtr radku jako parser: <f + FOLIO_RE).
    hmap: folio -> $H (int) z hlavicek folii."""
    with open(path, encoding="utf-8", errors="ignore") as fh:
        raw_lines = fh.readlines()
    hmap = {}
    for raw in raw_lines:
        m = H_RE.search(raw)
        if m:
            hmap[m.group(1)] = int(m.group(2))
    # mapa odstavcu: stavovy automat pres syrove radky (filtr = parser)
    para_ids, starts, ends = [], [], []
    state = False
    pid = -1
    n_para = 0
    for raw in raw_lines:
        if not raw.startswith("<f"):
            continue
        if not FOLIO_RE.search(raw):
            continue
        has_start = "<%>" in raw
        has_end = "<$>" in raw
        if has_start:
            assert not state, "odstavec zacina uvnitr odstavce"
            pid += 1
            state = True
            n_para += 1
        para_ids.append(pid if state else None)
        starts.append(has_start)
        ends.append(has_end)
        if has_end:
            assert state, "konec odstavce bez zacatku"
            state = False
    assert not state, "neuzavreny odstavec na konci souboru"
    lines, stats = parse_file_corrected2(path)
    assert len(lines) == len(para_ids), (len(lines), len(para_ids))
    prose = []
    for ln, p, s, e in zip(lines, para_ids, starts, ends):
        if not ln.get("prose"):
            continue
        prose.append({"page": ln["page"], "fnum": ln["fnum"],
                      "words": list(ln["words"]),
                      "line_in_page": ln["line_in_page"],
                      "para_id": p, "has_start": s, "has_end": e,
                      "section": ln["section"], "L": ln["L"]})
    return prose, hmap, {"n_paragraphs": n_para}, stats


# ------------------------------------------------------------------ L1 latina
def load_latin(path):
    """Jeden radek bez folii; tokeny [a-z]+, jen mala pismena."""
    with open(path, encoding="utf-8", errors="ignore") as fh:
        txt = fh.read()
    toks = re.findall(r"[a-z]+", txt.lower())
    return toks


# ------------------------------------------------------------------ F001 (Cgm 38)
def _norm_f001_token(tok):
    """Diplomaticky token -> [a-z]: NFKD, strip diakritiky, long-s -> s."""
    tok = unicodedata.normalize("NFKD", tok)
    tok = "".join(c for c in tok if not unicodedata.combining(c))
    tok = tok.replace("ſ", "s").replace("ꞅ", "s").lower()
    return "".join(c for c in tok if "a" <= c <= "z")


def load_f001(path):
    """Prime parsovani F001_dipl.txt (logicke radky F001-009ra,01 ...).
    Fyzicke radky bez ref jsou pokracovanim predchoziho logickeho radku
    (zalomeni extrakce z PDF); koncove '-'/'=' na fyzickem radku se pri
    spojovani maze. Slovo delene '-'/'=' na konci logickeho radku se spoji
    s prvnim slovem nasledujiciho logickeho radku a nepocita se jako cele
    slovo na konci radku. Vraci list dictu {page, fnum, words}."""
    with open(path, encoding="utf-8", errors="ignore") as fh:
        phys = fh.readlines()
    logical = []  # (ref, text)
    cur_ref, cur_txt = None, None
    for ln in phys:
        ln = ln.rstrip("\n")
        m = re.match(r"^(F001-\d+[rv][ab],\d+)\s+(.*)$", ln)
        if m:
            if cur_ref is not None:
                logical.append((cur_ref, cur_txt))
            cur_ref, cur_txt = m.group(1), m.group(2)
        elif cur_ref is not None and ln.strip():
            # pokracovani logickeho radku (zalomeni extrakce)
            if cur_txt.rstrip().endswith(("-", "=")):
                cur_txt = cur_txt.rstrip()[:-1] + ln.strip()
            else:
                cur_txt = cur_txt + " " + ln.strip()
    if cur_ref is not None:
        logical.append((cur_ref, cur_txt))
    lines = []
    n_joins = 0
    for ref, txt in logical:
        m = re.match(r"F001-(\d+)[rv][ab],(\d+)", ref)
        fnum = int(m.group(1))
        page = ref.split(",")[0].replace("F001-", "")
        ends_split = txt.rstrip().endswith(("-", "="))
        toks = [_norm_f001_token(t) for t in txt.split()]
        toks = [t for t in toks if t]
        lines.append({"page": page, "fnum": fnum, "words": toks,
                      "ends_split": ends_split})
    # spojeni delenych slov pres konec radku
    for i in range(len(lines) - 1):
        if lines[i]["ends_split"] and lines[i]["words"] and lines[i + 1]["words"]:
            lines[i]["words"][-1] = lines[i]["words"][-1] + lines[i + 1]["words"][0]
            lines[i + 1]["words"] = lines[i + 1]["words"][1:]
            n_joins += 1
    return lines, {"n_logical_lines": len(logical), "n_joins": n_joins,
                   "n_pages": len(set(l["page"] for l in lines))}


# ------------------------------------------------------------------ pomocne
def mi_plugin(pairs_idx, kx, ky):
    """Plug-in MI (naty) z indexovanych paru."""
    n = len(pairs_idx)
    if n == 0:
        return 0.0
    cnt = np.bincount(pairs_idx, minlength=kx * ky).reshape(kx, ky).astype(float)
    cx = cnt.sum(axis=1, keepdims=True)
    cy = cnt.sum(axis=0, keepdims=True)
    nz = cnt > 0
    return float(np.sum((cnt[nz] / n) * np.log((cnt[nz] * n) / (cx @ cy)[nz])))


def tvd_from_counts(c0, c1):
    p0 = c0 / c0.sum()
    p1 = c1 / c1.sum()
    return float(0.5 * np.abs(p0 - p1).sum())


def wald_ci(values):
    """Prumer + Wald 95% interval ze SE per-hodnotovych rozdilu."""
    v = np.asarray(values, dtype=float)
    n = len(v)
    mean = float(v.mean())
    se = float(v.std(ddof=1) / math.sqrt(n)) if n > 1 else 0.0
    return {"mean": mean, "se": se, "n": n,
            "ci95": [mean - 1.96 * se, mean + 1.96 * se]}


def r2(x):
    return round(float(x), 4) if x is not None else None


# ------------------------------------------------------------------ T1
def _pairs_of(word_glyphs, vocab):
    """Pary sousednich glyfu uvnitr slov; jen glyfy z vocab (oba)."""
    out = []
    for w in word_glyphs:
        for a, b in zip(w, w[1:]):
            if a in vocab and b in vocab:
                out.append((a, b))
    return out


def _bigram_acc(train_pairs, test_pairs, vocab):
    """Top-1 presnost bigramu P(next|cur), add-alpha=0.1. Vraci (acc, n)."""
    vlist = sorted(vocab)
    vi = {g: i for i, g in enumerate(vlist)}
    V = len(vlist)
    C = np.zeros((V, V))
    for a, b in train_pairs:
        C[vi[a], vi[b]] += 1
    P = (C + ALPHA) / (C.sum(axis=1, keepdims=True) + ALPHA * V)
    if not test_pairs:
        return None, 0
    cur = np.array([vi[a] for a, _ in test_pairs])
    nxt = np.array([vi[b] for _, b in test_pairs])
    pred = np.argmax(P[cur], axis=1)
    return float((pred == nxt).mean()), len(test_pairs)


def _class_acc(train_pairs, test_pairs, vocab, class_of, glyph_counts):
    """Top-1 presnost tridoveho bigramu: P(g2|g1) ~= P(c2|c1)*P(g2|c2).
    class_of: dict glyf -> trida (0..K-1). glyph_counts: Counter vyskytu
    glyfu v treninkovych slovech (pro P(g|c))."""
    vlist = sorted(vocab)
    vi = {g: i for i, g in enumerate(vlist)}
    V = len(vlist)
    K = len(set(class_of.values()))
    C = np.zeros((K, K))
    for a, b in train_pairs:
        C[class_of[a], class_of[b]] += 1
    Pc = (C + ALPHA) / (C.sum(axis=1, keepdims=True) + ALPHA * K)
    # P(g|c): MLE z vyskytu glyfu v treninkovych slovech
    gcount = glyph_counts
    ctot = collections.Counter()
    for g in vlist:
        ctot[class_of[g]] += gcount[g]
    pgc = np.zeros(V)
    for g in vlist:
        pgc[vi[g]] = gcount[g] / ctot[class_of[g]] if ctot[class_of[g]] else 0.0
    cls_of_g = np.array([class_of[g] for g in vlist])
    # S[c1, g] = P(c(g)|c1) * P(g|c(g))
    S = Pc[:, cls_of_g] * pgc[None, :]
    if not test_pairs:
        return None, 0
    cur = np.array([vi[a] for a, _ in test_pairs])
    nxt = np.array([vi[b] for _, b in test_pairs])
    pred = np.argmax(S[np.array([class_of[a] for a, _ in test_pairs])], axis=1)
    return float((pred == nxt).mean()), len(test_pairs)


def _cluster_glyphs(train_pairs, vocab):
    """Hierarchicke shlukovani do presne 11 trid (scipy, average linkage,
    kosinova vzdalenost). Vektor glyfu = zretzene normalizovane rozdeleni
    predchazejiciho a nasledujiciho glyfu uvnitr slov (trenink)."""
    vlist = sorted(vocab)
    vi = {g: i for i, g in enumerate(vlist)}
    V = len(vlist)
    prev = np.zeros((V, V))
    nxt = np.zeros((V, V))
    for a, b in train_pairs:
        prev[vi[b], vi[a]] += 1
        nxt[vi[a], vi[b]] += 1
    def _norm(M):
        rs = M.sum(axis=1, keepdims=True)
        out = np.zeros_like(M)
        nz = rs[:, 0] > 0
        out[nz] = M[nz] / rs[nz]
        out[~nz] = 1.0 / V
        return out
    X = np.hstack([_norm(prev), _norm(nxt)])
    Z = linkage(X, method="average", metric="cosine")
    labels = fcluster(Z, t=11, criterion="maxclust")
    return {g: int(labels[vi[g]] - 1) for g in vlist}, len(set(labels))


def t1_analysis(train_words, test_words, tag, variants=False):
    """train_words/test_words: listy glyfovych n-tic (slova).
    Pro topologii se pouzivaji retezcove formy slov (spojene glyfy)."""
    train_strs = ["".join(w) for w in train_words]
    test_strs = ["".join(w) for w in test_words]
    counts = collections.Counter()
    for w in train_words:
        counts.update(w)
    rare = {g for g, c in counts.items() if c < 5}
    vocab = {g for g, c in counts.items() if c >= 5}
    tr_pairs = _pairs_of(train_words, vocab)
    te_pairs = _pairs_of(test_words, vocab)
    acc_full, n_te = _bigram_acc(tr_pairs, te_pairs, vocab)
    vlist = sorted(vocab)
    vi = {g: i for i, g in enumerate(vlist)}
    V = len(vlist)
    mi_full = mi_plugin(np.array([vi[a] * V + vi[b] for a, b in te_pairs]),
                        V, V) if te_pairs else 0.0
    class_of, n_clusters = _cluster_glyphs(tr_pairs, vocab)
    acc_class, _ = _class_acc(tr_pairs, te_pairs, vocab, class_of, counts)
    R = acc_class / acc_full if acc_full else None
    K = len(set(class_of.values()))
    mi_class = mi_plugin(
        np.array([class_of[a] * K + class_of[b] for a, b in te_pairs]),
        K, K) if te_pairs else 0.0
    # nahodna nula: 200 rozdeleni se stejnym profilem velikosti
    rng = np.random.default_rng(SEED)
    sizes = sorted(collections.Counter(class_of.values()).values(),
                   reverse=True)
    r_rand = []
    for _ in range(NRAND):
        perm = rng.permutation(V)
        rnd = {}
        pos = 0
        for ci, s in enumerate(sizes):
            for j in range(s):
                rnd[vlist[perm[pos]]] = ci
                pos += 1
        a_r, _ = _class_acc(tr_pairs, te_pairs, vocab, rnd, counts)
        r_rand.append(a_r / acc_full if acc_full else 0.0)
    r_rand = np.array(r_rand)
    p_rand = float((r_rand >= R).mean()) if R is not None else None
    # topologie: 24 nejcastejsich orientovanych bigramu trid (trenink)
    cb = collections.Counter((class_of[a], class_of[b]) for a, b in tr_pairs)
    top24 = {e for e, _ in cb.most_common(24)}
    train_form = collections.Counter(train_strs)
    n_elig = n_cov = n_short = 0
    for s, w in zip(test_strs, test_words):
        if train_form[s] < 2:
            continue
        if len(w) < 2:
            n_short += 1
            continue
        n_elig += 1
        edges = [(class_of[a], class_of[b]) for a, b in zip(w, w[1:])
                 if a in vocab and b in vocab]
        # slovo s glyfem mimo vocab (vzacny) nemuze splnit podminku
        # "cela sekvence trid pouziva jen techto 24 hran": takove hrany
        # nejsou v top24 -> nepokryto
        if len(edges) != len(w) - 1:
            continue
        if all(e in top24 for e in edges):
            n_cov += 1
    out = {
        "n_train_words": len(train_words), "n_test_words": len(test_words),
        "n_train_pairs": len(tr_pairs), "n_test_pairs": len(te_pairs),
        "vocab_size": V,
        "n_rare_glyphs_lt5": len(rare),
        "rare_glyphs": sorted(rare),
        "n_rare_occurrences_train": int(sum(counts[g] for g in rare)),
        "n_clusters": n_clusters,
        "cluster_sizes": sorted(collections.Counter(
            class_of.values()).values(), reverse=True),
        "clusters": {g: class_of[g] for g in vlist},
        "acc_full": r2(acc_full), "acc_class": r2(acc_class),
        "R_retention": r2(R),
        "mi_full_heldout": r2(mi_full), "mi_class_heldout": r2(mi_class),
        "mi_ratio_class_over_full": r2(mi_class / mi_full) if mi_full else None,
        "random_null": {
            "n": NRAND, "mean_R": r2(r_rand.mean()),
            "sd_R": r2(r_rand.std()), "p95_R": r2(np.percentile(r_rand, 95)),
            "central95_R": [r2(np.percentile(r_rand, 2.5)),
                            r2(np.percentile(r_rand, 97.5))],
            "p_Rrand_ge_Robs": r2(p_rand)},
        "topology": {
            "n_top_edges": len(top24),
            "n_eligible_test_tokens_ge2_in_train": n_elig,
            "n_covered": n_cov,
            "coverage": r2(n_cov / n_elig) if n_elig else None,
            "n_excluded_short_lt2_glyphs": n_short,
            "n_test_tokens_total": len(test_words)},
    }
    if variants:
        for vname, fn in (("L_only", merge_L), ("N_only", merge_N)):
            tr_m = [fn(w) for w in train_words]
            te_m = [fn(w) for w in test_words]
            cm = collections.Counter()
            for w in tr_m:
                cm.update(w)
            vocab_m = {g for g, c in cm.items() if c >= 5}
            tr_pm = _pairs_of(tr_m, vocab_m)
            te_pm = _pairs_of(te_m, vocab_m)
            acc_m, n_m = _bigram_acc(tr_pm, te_pm, vocab_m)
            out[vname] = {
                "acc_merged": r2(acc_m),
                "R_vs_full": r2(acc_m / acc_full) if acc_full else None,
                "n_test_pairs": n_m,
                "n_rare_glyphs_lt5": len([g for g, c in cm.items() if c < 5]),
                "vocab_size": len(vocab_m)}
    return out


# ------------------------------------------------------------------ T2a
def t2a_analysis(word_records):
    """word_records: list dictu {last_glyph, group ('END'/'MID'), folio}.
    TVD rozdeleni posledniho glyfu KONEC vs. STRED, max fold-change,
    permutacni nula 2000x uvnitr folii, bootstrap 95% interval po foliich.
    """
    glyphs = sorted(set(r["last_glyph"] for r in word_records))
    gi = {g: i for i, g in enumerate(glyphs)}
    G = len(glyphs)
    folios = sorted(set(r["folio"] for r in word_records))
    fi = {f: i for i, f in enumerate(folios)}
    F = len(folios)
    n = len(word_records)
    gl = np.array([gi[r["last_glyph"]] for r in word_records])
    fo = np.array([fi[r["folio"]] for r in word_records])
    is_end = np.array([r["group"] == "END" for r in word_records])
    n_end_per_folio = np.bincount(fo[is_end], minlength=F)
    folio_sizes = np.bincount(fo, minlength=F)
    # matice poctu: END a MID podle folia
    c_end = np.zeros((F, G))
    c_mid = np.zeros((F, G))
    np.add.at(c_end, (fo[is_end], gl[is_end]), 1)
    np.add.at(c_mid, (fo[~is_end], gl[~is_end]), 1)
    tvd_obs = tvd_from_counts(c_end.sum(0), c_mid.sum(0))
    # fold-change: glyfy s podilem >= 1 % v nektere skupine
    p_end = c_end.sum(0) / c_end.sum()
    p_mid = c_mid.sum(0) / c_mid.sum()
    folds = []
    for g in range(G):
        if p_end[g] >= 0.01 or p_mid[g] >= 0.01:
            folds.append({"glyph": glyphs[g], "share_END": r2(p_end[g]),
                          "share_MID": r2(p_mid[g]),
                          "fold_END_over_MID": r2(p_end[g] / p_mid[g])
                          if p_mid[g] > 0 else None,
                          "fold_MID_over_END": r2(p_mid[g] / p_end[g])
                          if p_end[g] > 0 else None})
    max_fold = max(max(f["fold_END_over_MID"] or 0,
                       f["fold_MID_over_END"] or 0) for f in folds)
    # permutacni nula: michani oznaceni END/MID uvnitr folia
    rng = np.random.default_rng(SEED)
    tvd_perm = []
    order_base = np.arange(n)
    for _ in range(NPERM):
        keys = rng.random(n)
        order = np.lexsort((keys, fo))
        sel = np.zeros(n, dtype=bool)
        # v kazdem foliu prvnich n_end_per_folio pozic v zamichanem
        # poradi jsou END
        pos = 0
        for f in range(F):
            k = n_end_per_folio[f]
            if k:
                sel[order[pos:pos + k]] = True
            pos += int(folio_sizes[f])
        ce = np.bincount(gl[sel], minlength=G).astype(float)
        cm = np.bincount(gl[~sel], minlength=G).astype(float)
        tvd_perm.append(tvd_from_counts(ce, cm))
    tvd_perm = np.array(tvd_perm)
    p_perm = float((tvd_perm >= tvd_obs).mean())
    # bootstrap po foliich (percentilovy interval)
    rng = np.random.default_rng(SEED)
    tvd_boot = []
    for _ in range(NBOOT):
        idx = rng.integers(0, F, size=F)
        tvd_boot.append(tvd_from_counts(c_end[idx].sum(0), c_mid[idx].sum(0)))
    tvd_boot = np.array(tvd_boot)
    return {
        "n_END": int(is_end.sum()), "n_MID": int((~is_end).sum()),
        "n_folios": F, "n_glyphs_last": G,
        "tvd": r2(tvd_obs),
        "tvd_bootstrap_mean": r2(tvd_boot.mean()),
        "tvd_bootstrap95": [r2(np.percentile(tvd_boot, 2.5)),
                            r2(np.percentile(tvd_boot, 97.5))],
        "tvd_perm_null_mean": r2(tvd_perm.mean()),
        "tvd_perm_null_p95": r2(np.percentile(tvd_perm, 95)),
        "p_perm": r2(p_perm), "n_perm": NPERM,
        "max_fold_change": r2(max_fold),
        "fold_changes_ge1pct": folds,
        "dist_END": {glyphs[i]: r2(p_end[i]) for i in range(G)},
        "dist_MID": {glyphs[i]: r2(p_mid[i]) for i in range(G)},
    }


# ------------------------------------------------------------------ T2b
class PrefixModel:
    """Model (i) P(g | prefix slova) s backoffem:
    presny prefix -> posledni 2 glyfy prefixu -> posledni glyf prefixu
    -> marginalni rozdeleni. Na kazde urovni vyhlazeni add-alpha=0,1
    pres abecedu treninkovych glyfu. Top-1 = argmax (remizy: nejmensi
    index v abecede, deterministicky)."""

    def __init__(self, train_words, alpha=ALPHA):
        self.alpha = alpha
        self.vocab = sorted(set(g for w in train_words for g in w))
        self.vi = {g: i for i, g in enumerate(self.vocab)}
        self.V = len(self.vocab)
        self.exact = collections.defaultdict(collections.Counter)
        self.exact_n = collections.Counter()
        self.suf2 = collections.defaultdict(collections.Counter)
        self.suf2_n = collections.Counter()
        self.suf1 = collections.defaultdict(collections.Counter)
        self.suf1_n = collections.Counter()
        self.marg = collections.Counter()
        for w in train_words:
            if len(w) < 2:
                self.marg[w[-1]] += 1
                continue
            prefix, g = w[:-1], w[-1]
            self.exact[prefix][g] += 1
            self.exact_n[prefix] += 1
            if len(prefix) >= 2:
                self.suf2[prefix[-2:]][g] += 1
                self.suf2_n[prefix[-2:]] += 1
            self.suf1[prefix[-1:]][g] += 1
            self.suf1_n[prefix[-1:]] += 1
            self.marg[g] += 1
        self._marg_p = self._smooth(self.marg, sum(self.marg.values()))

    def _smooth(self, counter, n):
        p = np.full(self.V, self.alpha / (n + self.alpha * self.V))
        for g, c in counter.items():
            if g in self.vi:
                p[self.vi[g]] = (c + self.alpha) / (n + self.alpha * self.V)
        return p

    def prob(self, prefix):
        if prefix in self.exact:
            return self._smooth(self.exact[prefix], self.exact_n[prefix])
        if len(prefix) >= 2 and prefix[-2:] in self.suf2:
            return self._smooth(self.suf2[prefix[-2:]],
                                self.suf2_n[prefix[-2:]])
        if len(prefix) >= 1 and prefix[-1:] in self.suf1:
            return self._smooth(self.suf1[prefix[-1:]],
                                self.suf1_n[prefix[-1:]])
        return self._marg_p

    def predict(self, prefix):
        return int(np.argmax(self.prob(prefix)))


class CtxModel:
    """P(g | posledni glyf predchoziho slova, prvni glyf nasledujiciho
    slova), add-alpha=0,1; neznama dvojice -> marginalni rozdeleni
    (ze stejnych treninkovych slov)."""

    def __init__(self, records, prefix_model):
        self.pm = prefix_model
        self.ctx = collections.defaultdict(collections.Counter)
        self.ctx_n = collections.Counter()
        for r in records:
            if r["ctx"] is None:
                continue
            a, b = r["ctx"]
            self.ctx[(a, b)][r["last_glyph"]] += 1
            self.ctx_n[(a, b)] += 1

    def prob(self, ctx):
        if ctx is None or ctx not in self.ctx:
            return self.pm._marg_p
        return self.pm._smooth(self.ctx[ctx], self.ctx_n[ctx])


def _t2b_eval(records, pm, cm, lam):
    """Presnost top-1 pro model (i) a (ii) na seznamu recordu.
    Vraci (acc_i, acc_ii, n)."""
    n = len(records)
    if n == 0:
        return None, None, 0
    ci = cii = 0
    for r in records:
        true = pm.vi.get(r["last_glyph"])
        p_i = pm.prob(r["prefix"])
        if true is not None and int(np.argmax(p_i)) == true:
            ci += 1
        if r["ctx"] is None:
            p_ii = p_i
        else:
            p_ii = (1 - lam) * p_i + lam * cm.prob(r["ctx"])
        if true is not None and int(np.argmax(p_ii)) == true:
            cii += 1
    return ci / n, cii / n, n


def t2b_analysis(records, split_keys, group_names=("END", "MID")):
    """records: bazove zaznamy slov s poli glyphs/prefix/last_glyph/group
    a sousedy (prev_last, next_first, prev_sub/next_sub,
    prev_split/next_split) plus vlastni klice 'sub' a 'split'.
    split_keys: {'subtrain': set, 'valid': set, 'train': set,
    'test': set} hodnot techto klicu. Kontext (prev_last, next_first)
    plati jen tehdy, kdyz oba sousedi maji stejny klic jako slovo
    (v dane fazi: 'sub' pri vyberu lambdy, 'split' pri finalnim
    fitu/mereni). Lambda z {0; 0,25; 0,5; 0,75; 1,0}, remiza -> nejmensi
    lambda s maximalni presnosti."""
    grid = [0.0, 0.25, 0.5, 0.75, 1.0]

    def with_ctx(recs, key):
        out = []
        for r in recs:
            ctx = None
            if (r.get("prev_" + key) is not None
                    and r.get("prev_" + key) == r[key]
                    and r.get("next_" + key) is not None
                    and r.get("next_" + key) == r[key]):
                ctx = (r["prev_last"], r["next_first"])
            rr = dict(r)
            rr["ctx"] = ctx
            out.append(rr)
        return out

    sub = with_ctx([r for r in records if r["sub"] in split_keys["subtrain"]],
                   "sub")
    val = with_ctx([r for r in records if r["sub"] in split_keys["valid"]],
                   "sub")
    pm_sub = PrefixModel([r["glyphs"] for r in sub])
    cm_sub = CtxModel(sub, pm_sub)
    best_lam, best_acc = 0.0, -1.0
    lam_accs = {}
    for lam in grid:
        _, acc_ii, _ = _t2b_eval(val, pm_sub, cm_sub, lam)
        lam_accs[lam] = r2(acc_ii)
        if acc_ii is not None and acc_ii > best_acc + 1e-12:
            best_acc, best_lam = acc_ii, lam
    tr = with_ctx([r for r in records if r["split"] in split_keys["train"]],
                  "split")
    te = with_ctx([r for r in records if r["split"] in split_keys["test"]],
                  "split")
    pm = PrefixModel([r["glyphs"] for r in tr])
    cm = CtxModel(tr, pm)
    out = {"lambda_grid_valid_acc_ii": lam_accs, "lambda_chosen": best_lam,
           "lambda_valid_acc_ii": r2(best_acc),
           "n_subtrain": len(sub), "n_valid": len(val),
           "n_train": len(tr), "n_test": len(te)}
    for grp in group_names:
        if grp is None:
            continue
        te_g = [r for r in te if r["group"] == grp]
        acc_i, acc_ii, n = _t2b_eval(te_g, pm, cm, best_lam)
        out[grp] = {"n": n, "acc_i": r2(acc_i), "acc_ii": r2(acc_ii),
                    "Z_pp": r2((acc_ii - acc_i) * 100)
                    if acc_i is not None else None}
    if group_names == (None,):
        acc_i, acc_ii, n = _t2b_eval(te, pm, cm, best_lam)
        out["ALL"] = {"n": n, "acc_i": r2(acc_i), "acc_ii": r2(acc_ii),
                      "Z_pp": r2((acc_ii - acc_i) * 100)
                      if acc_i is not None else None}
    return out


# ------------------------------------------------------------------ T2c
def t2c_analysis(word_records, min_len=3, max_len=6):
    """TTR slov delky 3-6 glyfu, KONEC vs. STRED. word_records: dicts
    {word_str, n_glyphs, group, folio}. Bootstrap po foliich (1000x),
    permutacni nula 2000x uvnitr folii."""
    recs = [r for r in word_records if min_len <= r["n_glyphs"] <= max_len]
    folios = sorted(set(r["folio"] for r in recs))
    fi = {f: i for i, f in enumerate(folios)}
    F = len(folios)
    types = sorted(set(r["word_str"] for r in recs))
    ti = {t: i for i, t in enumerate(types)}
    T = len(types)
    n = len(recs)
    tid = np.array([ti[r["word_str"]] for r in recs])
    fo = np.array([fi[r["folio"]] for r in recs])
    is_end = np.array([r["group"] == "END" for r in recs])

    def _ttr(sel_end, sel_mid):
        te = len(np.unique(tid[sel_end])) if sel_end.any() else 0
        tm = len(np.unique(tid[sel_mid])) if sel_mid.any() else 0
        ne, nm = int(sel_end.sum()), int(sel_mid.sum())
        return te / ne if ne else None, tm / nm if nm else None

    ttr_e, ttr_m = _ttr(is_end, ~is_end)
    d_obs = ttr_e - ttr_m
    # bootstrap po foliich: bitmasky typu na folio (END/MID)
    masks_e = []
    masks_m = []
    n_e_f = []
    n_m_f = []
    for f in range(F):
        sel = fo == f
        me = 0
        mm = 0
        for t in np.unique(tid[sel & is_end]):
            me |= (1 << int(t))
        for t in np.unique(tid[sel & ~is_end]):
            mm |= (1 << int(t))
        masks_e.append(me)
        masks_m.append(mm)
        n_e_f.append(int((sel & is_end).sum()))
        n_m_f.append(int((sel & ~is_end).sum()))
    rng = np.random.default_rng(SEED)
    d_boot = []
    for _ in range(NBOOT):
        idx = rng.integers(0, F, size=F)
        me = 0
        mm = 0
        ne = nm = 0
        for j in idx:
            me |= masks_e[j]
            mm |= masks_m[j]
            ne += n_e_f[j]
            nm += n_m_f[j]
        d_boot.append(me.bit_count() / ne - mm.bit_count() / nm)
    d_boot = np.array(d_boot)
    # permutacni nula uvnitr folii (lexsort michani oznaceni)
    n_end_per_folio = np.bincount(fo[is_end], minlength=F)
    folio_sizes = np.bincount(fo, minlength=F)
    rng = np.random.default_rng(SEED)
    d_perm = []
    for _ in range(NPERM):
        keys = rng.random(n)
        order = np.lexsort((keys, fo))
        sel = np.zeros(n, dtype=bool)
        pos = 0
        for f in range(F):
            k = int(n_end_per_folio[f])
            if k:
                sel[order[pos:pos + k]] = True
            pos += int(folio_sizes[f])
        te_, tm_ = _ttr(sel, ~sel)
        d_perm.append(te_ - tm_)
    d_perm = np.array(d_perm)
    return {
        "n_END": int(is_end.sum()), "n_MID": int((~is_end).sum()),
        "n_types_END": int(len(np.unique(tid[is_end]))),
        "n_types_MID": int(len(np.unique(tid[~is_end]))),
        "n_folios": F,
        "ttr_END": r2(ttr_e), "ttr_MID": r2(ttr_m),
        "delta_ttr": r2(d_obs),
        "delta_ttr_perm_null_mean": r2(d_perm.mean()),
        "delta_ttr_perm_null_sd": r2(d_perm.std()),
        "delta_ttr_bootstrap_mean": r2(d_boot.mean()),
        "delta_ttr_bootstrap95": [r2(np.percentile(d_boot, 2.5)),
                                  r2(np.percentile(d_boot, 97.5))],
        "p_perm_two_sided": r2(float((np.abs(d_perm) >= abs(d_obs)).mean())),
        "p_perm_one_sided_le": r2(float((d_perm <= d_obs).mean())),
        "n_perm": NPERM, "n_boot": NBOOT,
    }


def t2c_first_line_tvd(word_records):
    """Popisne: prvni P-radek folia vs. ostatni radky, TVD posledniho
    glyfu slova (stejny test jako T2a)."""
    glyphs = sorted(set(r["last_glyph"] for r in word_records))
    gi = {g: i for i, g in enumerate(glyphs)}
    G = len(glyphs)
    folios = sorted(set(r["folio"] for r in word_records))
    fi = {f: i for i, f in enumerate(folios)}
    F = len(folios)
    n = len(word_records)
    gl = np.array([gi[r["last_glyph"]] for r in word_records])
    fo = np.array([fi[r["folio"]] for r in word_records])
    is_first = np.array([r["first_line"] for r in word_records])
    n_first_per_folio = np.bincount(fo[is_first], minlength=F)
    folio_sizes = np.bincount(fo, minlength=F)
    ce = np.bincount(gl[is_first], minlength=G).astype(float)
    cm = np.bincount(gl[~is_first], minlength=G).astype(float)
    tvd_obs = tvd_from_counts(ce, cm)
    rng = np.random.default_rng(SEED)
    tvd_perm = []
    for _ in range(NPERM):
        keys = rng.random(n)
        order = np.lexsort((keys, fo))
        sel = np.zeros(n, dtype=bool)
        pos = 0
        for f in range(F):
            k = int(n_first_per_folio[f])
            if k:
                sel[order[pos:pos + k]] = True
            pos += int(folio_sizes[f])
        ce_p = np.bincount(gl[sel], minlength=G).astype(float)
        cm_p = np.bincount(gl[~sel], minlength=G).astype(float)
        tvd_perm.append(tvd_from_counts(ce_p, cm_p))
    tvd_perm = np.array(tvd_perm)
    return {"n_first_line": int(is_first.sum()),
            "n_other_lines": int((~is_first).sum()),
            "tvd": r2(tvd_obs),
            "p_perm": r2(float((tvd_perm >= tvd_obs).mean())),
            "tvd_perm_null_mean": r2(tvd_perm.mean()), "n_perm": NPERM}


# ------------------------------------------------------------------ T3
def build_t3_voynich(prose, hmap):
    """Pary uvnitr radku a pres hranici (po sobe jdouci P-radky).
    kind: ordinary (oba radky v temze odstavci), para_end (predchozi
    konci <$>, nasledujici zacina <%>), folio_boundary (jina strana),
    other (ostatni). Pary pres split trenink/test se vyrazuji."""
    within = []
    cross = []
    n_skip_empty = 0
    n_split_spanning = 0
    for ln in prose:
        ws = [glyphs_of(w) for w in ln["words"]]
        if not ws:
            continue
        split = "train" if ln["fnum"] % 5 in (0, 1, 2, 3) else "test"
        for a, b in zip(ws, ws[1:]):
            within.append({"a": a[-1], "b": b[0], "split": split})
    for prev, nxt in zip(prose, prose[1:]):
        if not prev["words"] or not nxt["words"]:
            n_skip_empty += 1
            continue
        sp = "train" if prev["fnum"] % 5 in (0, 1, 2, 3) else "test"
        sn = "train" if nxt["fnum"] % 5 in (0, 1, 2, 3) else "test"
        if sp != sn:
            n_split_spanning += 1
            continue
        if prev["page"] != nxt["page"]:
            kind = "folio_boundary"
        elif prev["has_end"] and nxt["has_start"]:
            kind = "para_end"
        elif prev["para_id"] is not None and prev["para_id"] == nxt["para_id"]:
            kind = "ordinary"
        else:
            kind = "other"
        a = glyphs_of(prev["words"][-1])[-1]
        b = glyphs_of(nxt["words"][0])[0]
        cross.append({"a": a, "b": b, "split": sp, "kind": kind,
                      "hand": hmap.get(prev["page"], "neuvedena")})
    return within, cross, {"n_skip_empty": n_skip_empty,
                           "n_split_spanning": n_split_spanning}


def build_t3_f001(lines):
    """Stejny postup na F001: pary pres hranici jen uvnitr teze
    strany (page key), split podle fnum mod 5."""
    within = []
    cross = []
    for ln in lines:
        ws = [tuple(w) for w in ln["words"]]
        if not ws:
            continue
        split = "train" if ln["fnum"] % 5 in (0, 1, 2, 3) else "test"
        for a, b in zip(ws, ws[1:]):
            within.append({"a": a[-1], "b": b[0], "split": split})
    for prev, nxt in zip(lines, lines[1:]):
        if prev["page"] != nxt["page"]:
            continue
        if not prev["words"] or not nxt["words"]:
            continue
        sp = "train" if prev["fnum"] % 5 in (0, 1, 2, 3) else "test"
        sn = "train" if nxt["fnum"] % 5 in (0, 1, 2, 3) else "test"
        if sp != sn:
            continue
        a = prev["words"][-1][-1]
        b = nxt["words"][0][0]
        cross.append({"a": a, "b": b, "split": sp, "kind": "ordinary",
                      "hand": None})
    return within, cross


def t3_eval(train_within, test_pairs, alphabet):
    """Model P(prvni glyf dalsiho slova | posledni glyf soucasneho),
    add-alpha=0,1, trenovany na within-line parech treninku.
    Delta LL na par (podmineny minus marginalni) + Wald 95% CI."""
    alpha = ALPHA
    ab = sorted(set(alphabet))
    ai = {g: i for i, g in enumerate(ab)}
    K = len(ab)
    C = np.zeros((K, K))
    marg_c = np.zeros(K)
    for p in train_within:
        C[ai[p["a"]], ai[p["b"]]] += 1
        marg_c[ai[p["b"]]] += 1
    row = C.sum(axis=1, keepdims=True)
    Pc = (C + alpha) / (row + alpha * K)
    pm = (marg_c + alpha) / (marg_c.sum() + alpha * K)
    diffs = []
    for p in test_pairs:
        pc = Pc[ai[p["a"]], ai[p["b"]]]
        diffs.append(math.log(pc) - math.log(pm[ai[p["b"]]]))
    w = wald_ci(diffs) if diffs else None
    if w is None:
        return {"n": 0, "delta_LL_per_pair": None, "se": None,
                "ci95": [None, None]}
    return {"n": len(test_pairs),
            "delta_LL_per_pair": r2(w["mean"]),
            "se": r2(w["se"]),
            "ci95": [r2(w["ci95"][0]), r2(w["ci95"][1])]}


def t3_full(within, cross, alphabet, hand_key=True):
    tr_w = [p for p in within if p["split"] == "train"]
    te_w = [p for p in within if p["split"] == "test"]
    out = {"n_train_within": len(tr_w), "n_test_within": len(te_w),
           "within": t3_eval(tr_w, te_w, alphabet)}
    kinds = {}
    for kind in ("ordinary", "para_end", "folio_boundary", "other"):
        te_c = [p for p in cross if p["split"] == "test"
                and p["kind"] == kind]
        kinds[kind] = t3_eval(tr_w, te_c, alphabet)
        kinds[kind]["n_train_cross"] = len(
            [p for p in cross if p["split"] == "train"
             and p["kind"] == kind])
    out["cross"] = kinds
    if hand_key:
        by_hand = collections.defaultdict(list)
        for p in cross:
            if p["split"] == "test" and p["kind"] == "ordinary":
                by_hand[p["hand"]].append(p)
        hands = {}
        for h, ps in sorted(by_hand.items(), key=lambda kv: str(kv[0])):
            e = t3_eval(tr_w, ps, alphabet)
            e["evaluable_ge200"] = len(ps) >= 200
            hands[str(h)] = e
        out["cross_by_hand_ordinary"] = hands
    return out


# ------------------------------------------------------------------ verdikty
def verdict_t1(a, b):
    def sup(x):
        return (x["R_retention"] is not None and x["R_retention"] >= 0.85
                and x["R_retention"] > x["random_null"]["p95_R"]
                and x["topology"]["coverage"] is not None
                and x["topology"]["coverage"] >= 0.90)
    def uns_a(x):
        return x["R_retention"] is not None and x["R_retention"] < 0.75
    def uns_b(x):
        lo, hi = x["random_null"]["central95_R"]
        return (x["R_retention"] is not None and lo <= x["R_retention"] <= hi)
    if sup(a) and sup(b):
        return "PODPORENO"
    if (uns_a(a) and uns_a(b)) or (uns_b(a) and uns_b(b)):
        return "NEPODPORENO"
    return "NEROZHODNUTO"


def verdict_t2(t2a, t2b, t2c, z_lat):
    def ci_excludes_zero_below(lo_hi):
        return lo_hi[1] < 0
    sup_a = all(t2a[x]["p_perm"] < 0.01 for x in t2a)
    sup_b = (all(t2b[x]["END"]["Z_pp"] <= 2 for x in t2b)
             and z_lat is not None and z_lat >= 10)
    sup_c = all(t2c[x]["delta_ttr"] < 0
                and ci_excludes_zero_below(t2c[x]["delta_ttr_bootstrap95"])
                for x in t2c)
    uns_a = all(t2a[x]["p_perm"] >= 0.05 for x in t2a)
    uns_b = all(t2b[x]["END"]["Z_pp"] >= 10 for x in t2b)
    if z_lat is not None and z_lat < 10:
        return "NEROZHODNUTO", "metoda necitliva: zachrana v latine < 10 pp"
    if sup_a and sup_b and sup_c:
        return "PODPORENO", None
    if uns_a and uns_b:
        return "NEPODPORENO", None
    return "NEROZHODNUTO", None


def verdict_t3(a, b):
    def sup(x):
        cr = x["cross"]["ordinary"]
        w = x["within"]
        if cr["delta_LL_per_pair"] is None or w["delta_LL_per_pair"] is None:
            return False
        ci_ok = cr["ci95"][0] <= 0 <= cr["ci95"][1]
        hands_ok = all(
            h["ci95"][0] <= 0 <= h["ci95"][1]
            for h in x.get("cross_by_hand_ordinary", {}).values()
            if h["evaluable_ge200"])
        return (abs(cr["delta_LL_per_pair"]) <= 0.002 and ci_ok
                and w["delta_LL_per_pair"] > 0.02 and hands_ok)
    def uns(x):
        cr = x["cross"]["ordinary"]
        if cr["delta_LL_per_pair"] is None:
            return False
        return (cr["delta_LL_per_pair"] > 0.01
                and cr["ci95"][0] > 0)
    if sup(a) and sup(b):
        return "PODPORENO"
    if uns(a) and uns(b):
        return "NEPODPORENO"
    return "NEROZHODNUTO"


# ------------------------------------------------------------------ main
def _voynich_t2_records(prose):
    """Zaznamy slov z P-radku s >= 2 tokeny (radky s < 2 tokeny se
    vyrazuji, §3.2). Vraci dict s podklady pro T2a/T2b/T2c a pocty."""
    # prvni P-radek kazdeho folia (nejmensi line_in_page mezi P-radky)
    by_page = collections.defaultdict(list)
    for ln in prose:
        by_page[ln["page"]].append(ln)
    first_keys = {(pg, min(l["line_in_page"] for l in lns))
                  for pg, lns in by_page.items()}
    t2a, t2c, t2b_base = [], [], []
    n_lines_excluded = 0
    n_words_excluded = 0
    stream = []  # (glyphs, group, page, fnum, first_line) v poradi textu
    for ln in prose:
        if len(ln["words"]) < 2:
            n_lines_excluded += 1
            n_words_excluded += len(ln["words"])
            continue
        first = (ln["page"], ln["line_in_page"]) in first_keys
        for j, w in enumerate(ln["words"]):
            g = glyphs_of(w)
            grp = "END" if j == len(ln["words"]) - 1 else "MID"
            t2a.append({"last_glyph": g[-1], "group": grp,
                        "folio": ln["page"]})
            t2c.append({"word_str": w, "n_glyphs": len(g), "group": grp,
                        "folio": ln["page"]})
            stream.append({"glyphs": g, "prefix": g[:-1],
                           "last_glyph": g[-1], "group": grp,
                           "folio": ln["page"], "fnum": ln["fnum"],
                           "first_line": first})
    # sousedi ve streamu (P-radky s >= 2 tokeny, poradi souboru)
    for i, r in enumerate(stream):
        prev = stream[i - 1] if i > 0 else None
        nxt = stream[i + 1] if i + 1 < len(stream) else None
        r["prev_last"] = prev["last_glyph"] if prev else None
        r["next_first"] = nxt["glyphs"][0] if nxt else None
        r["prev_sub"] = prev["fnum"] % 5 if prev else None
        r["next_sub"] = nxt["fnum"] % 5 if nxt else None
        r["prev_split"] = ("train" if prev["fnum"] % 5 in (0, 1, 2, 3)
                           else "test") if prev else None
        r["next_split"] = ("train" if nxt["fnum"] % 5 in (0, 1, 2, 3)
                           else "test") if nxt else None
        r["sub"] = r["fnum"] % 5
        r["split"] = ("train" if r["fnum"] % 5 in (0, 1, 2, 3)
                      else "test")
    # prvni-radek TVD: zaznamy s priznakem first_line
    first_recs = [{"last_glyph": r["last_glyph"],
                   "first_line": r["first_line"], "folio": r["folio"]}
                  for r in stream]
    return {"t2a": t2a, "t2c": t2c, "t2b_base": stream,
            "first_line": first_recs,
            "n_lines_excluded_lt2": n_lines_excluded,
            "n_words_excluded_lt2": n_words_excluded}


def _latin_t2b_records(toks):
    """Stream tokenu L1; sub: <64 % subtrain, <80 % valid, jinak test;
    split: <80 % train, jinak test."""
    n = len(toks)
    stream = []
    for i, w in enumerate(toks):
        g = tuple(w)
        sub = "subtrain" if i < 0.64 * n else ("valid" if i < 0.80 * n
                                               else "test")
        split = "train" if i < 0.80 * n else "test"
        stream.append({"glyphs": g, "prefix": g[:-1],
                       "last_glyph": g[-1], "group": None,
                       "sub": sub, "split": split})
    for i, r in enumerate(stream):
        prev = stream[i - 1] if i > 0 else None
        nxt = stream[i + 1] if i + 1 < len(stream) else None
        r["prev_last"] = prev["last_glyph"] if prev else None
        r["next_first"] = nxt["glyphs"][0] if nxt else None
        r["prev_sub"] = prev["sub"] if prev else None
        r["next_sub"] = nxt["sub"] if nxt else None
        r["prev_split"] = prev["split"] if prev else None
        r["next_split"] = nxt["split"] if nxt else None
    return stream


def main():
    odchylky = []
    res = {
        "protocol": "test-kummervold-kriteria.md §3 (predem registrovano "
                    "17. 12. 2026); seed 42; split folii mod 5 "
                    "(trenink fnum%5 v {0,1,2,3}, test fnum%5==4); "
                    "add-alpha=0,1; permutace 2000; bootstrap 1000; "
                    "nahodna nula T1: 200 rozdeleni",
        "seed": SEED, "alpha": ALPHA, "n_perm": NPERM, "n_boot": NBOOT,
        "n_random_partitions_T1": NRAND,
        "odchylky": odchylky,
        "voynich": {}, "kontroly": {},
    }
    voy_t2a, voy_t2b, voy_t2c = {}, {}, {}
    for name in ("ZL3b", "IT2a"):
        path = os.path.join(VOY, "data", name + "-n.txt")
        prose, hmap, para_info, stats = load_voynich(path)
        expected_para = 736 if name == "ZL3b" else 772
        para_ok = para_info["n_paragraphs"] == expected_para
        if not para_ok:
            odchylky.append(
                f"{name}: pocet odstavcu {para_info['n_paragraphs']} != "
                f"{expected_para} podle hranice-radku.md §2")
        train_words, test_words = [], []
        train_glyph_set = set()
        for ln in prose:
            ws = [glyphs_of(w) for w in ln["words"]]
            if ln["fnum"] % 5 == 4:
                test_words.extend(ws)
            else:
                train_words.extend(ws)
                for w in ws:
                    train_glyph_set.update(w)
        t1 = t1_analysis(train_words, test_words, name, variants=True)
        recs = _voynich_t2_records(prose)
        t2a = t2a_analysis(recs["t2a"])
        t2c = t2c_analysis(recs["t2c"])
        t2c_first = t2c_first_line_tvd(recs["first_line"])
        t2b = t2b_analysis(
            recs["t2b_base"],
            {"subtrain": {0, 1, 2}, "valid": {3},
             "train": {"train"}, "test": {"test"}})
        within, cross, t3info = build_t3_voynich(prose, hmap)
        # abeceda T3: vsechny glyfy treninkovych slov + glyfy testovych
        # paru (aby vyhlazeni pokrylo i glyf jen v testu)
        alphabet = set(train_glyph_set)
        for p in within + cross:
            alphabet.add(p["a"])
            alphabet.add(p["b"])
        t3 = t3_full(within, cross, alphabet, hand_key=True)
        t3["pairs_info"] = t3info
        voy_t2a[name], voy_t2b[name], voy_t2c[name] = t2a, t2b, t2c
        res["voynich"][name] = {
            "data": {
                "n_prose_lines": stats["n_prose_lines"],
                "n_prose_words": stats["n_prose_words"],
                "n_folios_prose": len(set(ln["page"] for ln in prose)),
                "n_paragraphs": para_info["n_paragraphs"],
                "paragraphs_match_hrancie_radku_2": para_ok,
                "n_folios_with_H": len(hmap),
                "H_distribution": {str(k): v for k, v in sorted(
                    collections.Counter(hmap.values()).items())},
                "n_prose_folios_without_H": len(
                    [p for p in set(ln["page"] for ln in prose)
                     if p not in hmap]),
                "n_train_words_T1": len(train_words),
                "n_test_words_T1": len(test_words),
                "n_lines_excluded_lt2_T2": recs["n_lines_excluded_lt2"],
                "n_words_excluded_lt2_T2": recs["n_words_excluded_lt2"],
            },
            "T1": t1, "T2a": t2a, "T2b": t2b, "T2c": t2c,
            "T2c_first_line_descriptive": t2c_first,
            "T3": t3,
        }
        print(f"{name}: hotovo "
              f"(T1 R={t1['R_retention']}, T2a TVD={t2a['tvd']}, "
              f"T2b Z_END={t2b['END']['Z_pp']}, "
              f"T3 dLL cross={t3['cross']['ordinary']['delta_LL_per_pair']})",
              flush=True)
    # ---- latinska kontrola L1
    toks = load_latin(os.path.join(
        VOY, "korpus-kandidati/chirila/Secreta_Secretorum_LAT"))
    n_lat = len(toks)
    n80 = int(0.80 * n_lat)
    t1_lat = t1_analysis([tuple(w) for w in toks[:n80]],
                         [tuple(w) for w in toks[n80:]], "L1")
    t2b_lat = t2b_analysis(_latin_t2b_records(toks),
                           {"subtrain": {"subtrain"}, "valid": {"valid"},
                            "train": {"train"}, "test": {"test"}},
                           group_names=(None,))
    res["kontroly"]["L1_latina"] = {
        "data": {"n_tokens": n_lat, "n_types": len(set(toks)),
                 "n_train_tokens": n80, "n_test_tokens": n_lat - n80,
                 "split": "prvnich 80 % tokenu trenink, "
                          "poslednich 20 % test"},
        "T1": t1_lat, "T2b": t2b_lat,
    }
    print(f"L1: hotovo (T1 R={t1_lat['R_retention']}, "
          f"T2b Z={t2b_lat.get('ALL', {}).get('Z_pp')})", flush=True)
    # ---- nemecka kontrola F001
    flines, finfo = load_f001(os.path.join(
        VOY, "data-historicke/F001_dipl.txt"))
    f_train_words, f_test_words = [], []
    f_train_glyphs = set()
    for ln in flines:
        ws = [tuple(w) for w in ln["words"]]
        if ln["fnum"] % 5 == 4:
            f_test_words.extend(ws)
        else:
            f_train_words.extend(ws)
            for w in ws:
                f_train_glyphs.update(w)
    t1_f = t1_analysis(f_train_words, f_test_words, "F001")
    within_f, cross_f = build_t3_f001(flines)
    alphabet_f = set(f_train_glyphs)
    for p in within_f + cross_f:
        alphabet_f.add(p["a"])
        alphabet_f.add(p["b"])
    t3_f = t3_full(within_f, cross_f, alphabet_f, hand_key=False)
    res["kontroly"]["F001_nemcina_dipl"] = {
        "data": {"n_logical_lines": finfo["n_logical_lines"],
                 "n_pages": finfo["n_pages"],
                 "n_joins_across_line": finfo["n_joins"],
                 "n_tokens": len(f_train_words) + len(f_test_words),
                 "n_train_words": len(f_train_words),
                 "n_test_words": len(f_test_words),
                 "split": "folia mod 5 (test fnum%5==4, tj. folio 9)"},
        "T1": t1_f, "T3": t3_f,
    }
    print(f"F001: hotovo (T1 R={t1_f['R_retention']}, "
          f"T3 dLL cross={t3_f['cross']['ordinary']['delta_LL_per_pair']})",
          flush=True)
    # ---- upresneni specifikace (implementacni detaily, ktere kriteria
    # nedefinuji; metriky ani prahy se nemeni)
    odchylky.extend([
        "F001: kriteria §3.3 odkazuji extrakci na cgm_pairs "
        "(test_srovnani_voynich_cgm38.py), ta ale vraci jen pary slov, "
        "ne tokenove seznamy radku potrebne pro T1; F001 se proto parsuje "
        "primo z F001_dipl.txt podle specifikace zadani (logicke radky "
        "F001-009ra,01; slova delena '-'/'=' na konci radku se spoji). "
        "Soubor obsahuje jen vzorek 009ra-013rb (693 radku, 17 stran), "
        "ne cely rozsah z hlavicky.",
        "T1: kriteria definuji acc_tridy, ale ne dekodovaci pravidlo; "
        "pouzito standardni argmax_g P(trida(g)|trida(aktualni)) * "
        "P(g|trida(g)), P(g|c) MLE z vyskytu glyfu v treninkovych "
        "slovech, bigram trid add-alpha=0,1. Vektory pro shlukovani se "
        "stavi jen nad glyfy s >= 5 vyskyty v treninku (vzacne glyfy "
        "jsou z modelu vyrazeny). Slovo s vzacnym glyfem se v topologii "
        "pocita jako nepokryte (jeho sekvence trid neni definovana).",
        "T2b: kriteria neurcuji vyhlazeni backoffu/interpolace ani "
        "proceduru volby lambda; pouzito add-alpha=0,1 (stejne jako "
        "ostatni modely testu) a lambda voleno na validacni casti "
        "treninku (Voynich: fit na fnum%5 v {0,1,2}, validace na "
        "fnum%5==3; L1: fit na prvnich 64 % tokenu, validace na "
        "dalšich 16 %), pak prefit na celem treninku. Sousedni slova "
        "se berou ze streamu P-radku s >= 2 tokeny; soused z jineho "
        "splitu se povazuje za chybejici (model (ii) pada na (i)).",
        "T2b/T3: pary slov uvnitr radku jsou po sobe jdoucí slova "
        "v seznamu words parseru (vcetne slov oddelenych barierou, "
        "napr. carkou); kriteria bariery nezminuji.",
        "T2c popisne: line_in_page==0 je v parseru hlavickovy radek "
        "folia, zadny P-radek ho nema; jako prvni radek folia je pouzit "
        "prvni P-radek folia (nejmensi line_in_page mezi P-radky).",
        "T3: par pres hranici mezi radky z ruznych splitu "
        "(trenink/test) se vyrazuje; model se trenuje jen na "
        "within-line parech treninku; marginalni model je rozdeleni "
        "prvnich glyfu z treninkovych within-line paru.",
        "Odstavce ZL3b: kontrola proti hranice-radku.md §2 dava 736 "
        "odstavcu (shoda); hruby pocet 740 znacek <%> v souboru "
        "zahrnuje 4 znacky na radcich fRos, ktere parser preskakuje.",
    ])
    # ---- predbezne verdikty (finalni verdikt patri do protokolu)
    z_lat = res["kontroly"]["L1_latina"]["T2b"].get("ALL", {}).get("Z_pp")
    v_t1 = verdict_t1(res["voynich"]["ZL3b"]["T1"],
                      res["voynich"]["IT2a"]["T1"])
    v_t2, v_t2_note = verdict_t2(voy_t2a, voy_t2b, voy_t2c, z_lat)
    v_t3 = verdict_t3(res["voynich"]["ZL3b"]["T3"],
                      res["voynich"]["IT2a"]["T3"])
    res["verdikt_predbezny"] = {"T1": v_t1, "T2": v_t2, "T3": v_t3,
                                "T2_poznamka": v_t2_note}
    res["poznamky"] = {
        "latinska_kontrola_kummervold": "NEDOSTUPNA (data nejsou "
            "k dispozici; kriteria §3.4). L1 a F001 jsou vlastni "
            "nezavisle kontroly stejnych postupu, ne Kummervoldova data.",
        "srovnani_s_predchozim_testem_T3": "hranice-radku.md nameril "
            "pres bezny konec radku uvnitr odstavce prebytek MI -0,0002 "
            "(p=0,52; IT2a -0,0017, p=0,72); tento test pouziva held-out "
            "transfer Delta-LL misto MI na vsech foliich a rozdeleni "
            "podle ruky.",
        "T2b_model_popis": "Model (i) P(g|prefix): backoff presny "
            "prefix -> posledni 2 glyfy prefixu -> posledni glyf "
            "prefixu -> marginalni rozdeleni; na kazde urovni "
            "add-alpha=0,1. Model (ii): (1-lambda)*P(i) + lambda*P(g | "
            "posledni glyf predchoziho slova, prvni glyf nasledujiciho "
            "slova), P_ctx s add-alpha=0,1, neznama dvojice -> marginal. "
            "Lambda z {0; 0,25; 0,5; 0,75; 1,0} voleno na validacni "
            "casti treninku (Voynich: fit na fnum%5 v {0,1,2}, validace "
            "na fnum%5==3; L1: fit na prvnich 64 % tokenu, validace na "
            "dalšich 16 %); pak prefit na celem treninku. Sousedni "
            "slova se berou ze streamu P-radku s >= 2 tokeny; soused "
            "z jineho splitu (trenink/test, resp. subtrain/valid) se "
            "povazuje za chybejici a model (ii) pada na model (i). "
            "Presnost = top-1, remizy deterministicky nejmensi index "
            "v abecede.",
        "T2c_prvni_radek": "line_in_page==0 je v parseru hlavickovy "
            "radek folia, zadny P-radek ho nema; pouzit prvni P-radek "
            "folia (nejmensi line_in_page mezi P-radky folia).",
        "T2c_bootstrap_TTR": "Percentilovy bootstrapovy interval "
            "delta-TTR je vychyleny dolu (prevzorkovana folia se "
            "duplikuji: tokeny pribyvaji bez novych typu, takze TTR "
            "klesa; prumer bootstrapovych replik je ~0,18 proti "
            "pozorovane hodnote ~0,26). Interval se uvadi tak, jak "
            "ho kriteria predepisuji (bootstrap po foliich), ale "
            "nema se cist jako interval pokryvajici pozorovanou "
            "hodnotu; rozhodujici je permutacni nula, ktera velikost "
            "skupin zachovava. Stejne vychyleni percentiloveho "
            "bootstrapu u plug-in mer popisuje hranice-radku.md §2.",
        "T3_prazdne_druhy": "Druh hranice s N=0 v testu ma "
            "delta_LL/se/CI = null (drive NaN); plati pro IT2a 'other' "
            "a pro F001 vsechny druhy krome 'ordinary' (F001 nema "
            "odstavce ani hranice pres folio v tomto vzorku).",
        "T1_klasifikace": "Tridovy model predikuje glyf jako "
            "argmax_g P(trida(g)|trida(aktualni)) * P(g|trida(g)), "
            "P(g|c) je MLE z vyskytu glyfu v treninkovych slovech; "
            "bigram trid s add-alpha=0,1.",
        "F001_extrakce": "Prime parsovani F001_dipl.txt (logicke "
            "radky); funkce cgm_pairs z test_srovnani_voynich_cgm38.py "
            "vraci jen pary slov, ne tokenove seznamy radku potrebne "
            "pro T1. Normalizace: NFKD, strip diakritiky, long-s -> s, "
            "mala pismena, jen a-z.",
    }
    res["odchylky"] = odchylky
    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=1)
    print("ulozeno", OUT_JSON)
    print("verdikt_predbezny:", res["verdikt_predbezny"])


if __name__ == "__main__":
    main()
