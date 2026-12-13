#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Úsek 5 — Alternativní vysvětlení rozdílů Voynich vs. historická kontrola
(Cgm 38).

Východisko: srovnani-voynich-cgm38.md, test-zkratky-historicke.md,
test-karel-rl.md, test-dy-qo.md. Klíčové rozdíly k vysvětlení:
  Voynich MI 0,1315 vs. Cgm 0,0634; poměr k baseline 16,6x vs. 4,05x;
  held-out Voynich +0,065 (B +0,137) vs. Cgm -0,011;
  vazba mizí přes konec řádku v obou korpusech.

Pro každý rozdíl se prověřuje, zda ho může vysvětlit některá
z alternativ — a kde to jde, OTESTUJE se:
  A. přirozená jazyková struktura (gramatické kolokace, slovní druh)
  B. ustálené formulace (bigramy i trigramy, i s nízkou frekvencí)
  C. místní opakování slov (copy efekt, okna +-5 / +-20)
  D. písařské konvence (heterogenita mezi sekcemi/folii, pozice)
  E. mechanické vytváření textu (vlastní simulace kopírování,
     reprodukce naivní simulace z test-karel-rl.md + nové varianty
     + modely G1 slovní bigram a G2 znakový bigram)

Metrika všude stejná jako v předchozích testech: MI (poslední znak
předchozího slova -> první znak dalšího slova), naty, plug-in odhad;
permutační baseline mícháním následujících začátků UVNITŘ FOLIA,
200 permutací, seed 42; held-out Δ log-likelihood na pár (alpha 0,1,
oběma směry). Páry jen uvnitř řádku, pokud není uvedeno jinak.

Data: data/ZL3b-n.txt (primární) + IT2a-n.txt (replikace);
Cgm 38 z data-historicke/ (vzorek 009ra-013ra, viz předchozí testy).
Nic nového se nestahuje, nic se nevymýšlí.

Rozlišení fakt / hypotéza / interpretace je ve zprávě
alternativni-vysvetleni.md; tento skript počítá jen fakta.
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

from test_karel_rl import parse as karel_parse, is_B, section_of  # noqa: E402
import test_zkratky_historicke as cz  # noqa: E402
from test_srovnani_voynich_cgm38 import (  # noqa: E402
    mi_block, heldout, cgm_pairs, encode, mi_codes)

SEED = 42
NPERM = 200
ALPHA = 0.1
OUT_JSON = os.path.join(VOY, "alternativni_vysvetleni.json")
B_FOLIOS = set([39, 40] + list(range(49, 57)) + list(range(75, 87))
               + list(range(103, 117)))

FOLIO_RE = re.compile(r'<(f\d+[rv][0-9]*)')
LOCUS_RE = re.compile(r'<([^,>]+)')


# ---------------------------------------------------------------- parsování
def parse_voynich(path):
    """Stejné čištění jako test_karel_rl.parse, navíc příznak
    para_start (řádek začínající odstavec: @P0 / *P0 / +P0 v lokusu).
    Vrací list (folio_str, fnum, locus, [tokeny], para_start)."""
    lines = []
    for raw in open(path, encoding='utf-8', errors='ignore'):
        if not raw.startswith('<f'):
            continue
        m = FOLIO_RE.search(raw)
        if not m:
            continue
        folio = m.group(1)
        lm = LOCUS_RE.match(raw)
        locus = lm.group(1) if lm else folio
        fm = re.match(r'f(\d+)[rv]', folio)
        fnum = int(fm.group(1)) if fm else -1
        header = raw.split('>', 1)[0]
        # jen @P0 je začátek odstavce (viz test-dy-qo.md); *P0 / +P0
        # jsou jiné značky lokusu a nese je většina řádků
        para = '@P0' in header
        txt = raw.split('>', 1)[1] if '>' in raw else ''
        txt = re.sub(r'<[^>]*>', ' ', txt)
        txt = re.sub(r'\{[^}]*\}', '', txt)
        txt = re.sub(r'\[[^\]]*\]', '', txt)
        txt = re.sub(r'@\d+;', '', txt)
        txt = re.sub(r'[!%$,]', ' ', txt)
        parts = re.split(r'[.\s]+', txt.strip())
        words = [p.strip().lower() for p in parts if p.strip()]
        clean = [w for w in words if re.fullmatch(r'[a-z]+', w)]
        lines.append((folio, fnum, locus, clean, para))
    return lines


def build_corpus_voynich(path):
    """Vrací dict: lines=[(folio_key, [tokeny], para_start)], pairs=[...].
    folio_key = fnum (int). Páry jen uvnitř řádku."""
    raw = parse_voynich(path)
    lines = [(fnum, toks, para) for _, fnum, _, toks, para in raw]
    pairs = []
    for li, (fnum, toks, para) in enumerate(lines):
        for i in range(len(toks) - 1):
            pairs.append({"prev": toks[i], "next": toks[i + 1],
                          "folio": fnum, "line_idx": li, "pos": i,
                          "line_len": len(toks), "para_start": para,
                          "currier": "B" if fnum in B_FOLIOS else "A",
                          "section": section_of(fnum),
                          "p_end": toks[i][-1], "n_init1": toks[i + 1][0]})
    return {"lines": lines, "pairs": pairs}


def build_corpus_cgm():
    """Cgm 38, obě vrstvy. Rekonstrukce řádků z cgm_pairs()
    (stejná extrakce a zarovnání jako v předchozích testech).
    Vrací dict s lines/pairs pro vrstvy 'dipl' a 'anno'."""
    pairs_raw, cross_raw, info = cgm_pairs()
    by_ref = collections.defaultdict(list)
    order = []
    for p in pairs_raw:
        if p["ref"] not in by_ref:
            order.append(p["ref"])
        by_ref[p["ref"]].append(p)
    out = {"info": info}
    for layer in ("dipl", "anno"):
        lines, pairs = [], []
        for ref in order:
            ps = sorted(by_ref[ref], key=lambda q: q["prev_pos"])
            toks = [ps[0][f"prev_{layer}"]] + [q[f"next_{layer}"] for q in ps]
            folio = ref.split(",")[0]
            li = len(lines)
            lines.append((folio, toks, False))
            for i in range(len(toks) - 1):
                pairs.append({"prev": toks[i], "next": toks[i + 1],
                              "folio": folio, "line_idx": li, "pos": i,
                              "line_len": len(toks), "para_start": False,
                              "currier": "-", "section": folio,
                              "p_end": cz.last_letter(toks[i]),
                              "n_init1": cz.first_letter(toks[i + 1])})
        out[layer] = {"lines": lines, "pairs": pairs}
    return out


# ---------------------------------------------------------------- pomocné
def xy_of(pairs):
    return [(p["p_end"], p["n_init1"]) for p in pairs], [p["folio"] for p in pairs]


def mi_of_pairs(pairs, label=""):
    """MI + within-folio baseline pro seznam párů."""
    if len(pairs) < 50:
        return {"mi_nats": None, "n": len(pairs), "note": "malé n (<50)"}
    px, fol = xy_of(pairs)
    r = mi_block(px, fol)
    r["label"] = label
    return r


def heldout_of_pairs(pairs):
    if len(pairs) < 100:
        return {"delta_mean_both_directions": None, "note": "malé n (<100)"}
    return heldout([(p["p_end"], p["n_init1"], p["folio"]) for p in pairs])


def token_stream(lines):
    """Proud tokenů po foliích: {folio: [(token, line_idx, pos)]}."""
    stream = collections.defaultdict(list)
    for li, (folio, toks, _para) in enumerate(lines):
        for i, t in enumerate(toks):
            stream[folio].append((t, li, i))
    return stream


def word_freq(lines):
    c = collections.Counter()
    for _folio, toks, _para in lines:
        c.update(toks)
    return c


def bigram_counts(lines):
    c = collections.Counter()
    for _folio, toks, _para in lines:
        for a, b in zip(toks, toks[1:]):
            c[(a, b)] += 1
    return c


def trigram_counts(lines):
    c = collections.Counter()
    for _folio, toks, _para in lines:
        for i in range(len(toks) - 2):
            c[(toks[i], toks[i + 1], toks[i + 2])] += 1
    return c


# ================================================================ A. gramatika
MHG_FUNCTION = """der die daz den dem des ein eine einen einer einem
ez er si sie im in ir ich du wir iu mich mir dich dir uns iuwer unser din min sin
von an zu mit nach vor durch über umbe uf uz bi ane sunder gegen under zwischen
vnd und als ob do nu so swenne denne ouch niht nicht ne ja nein wanne wie wa wer waz
ist sint was wart wirt kan mac sol wil muoz hat hant""".split()
MHG_FUNCTION_NORM = {cz.norm(w) for w in MHG_FUNCTION}
# normované tvary diplomatických zkratek, které norm() nesjednotí s anno
MHG_FUNCTION_NORM |= {"vn", "ds", "de", "vo"}


def test_grammar(corpus, layer_name=""):
    """Kontroly na gramatické / frekvenční kolokace.
    corpus: dict s lines/pairs. Pro Cgm se volá zvlášť pro dipl/anno."""
    lines, pairs = corpus["lines"], corpus["pairs"]
    out = {}
    freq = word_freq(lines)
    out["baseline_all"] = mi_of_pairs(pairs, "všechny páry")
    # TOP50 nejčastějších předchozích slov pryč
    top50 = {w for w, _ in freq.most_common(50)}
    out["no_top50_prev"] = mi_of_pairs(
        [p for p in pairs if p["prev"] not in top50], "bez TOP50 prev")
    out["no_top50_prev_n_removed"] = sum(1 for p in pairs if p["prev"] in top50)
    # TOP50 na obou stranách pryč (gramatická páteř)
    out["no_top50_either"] = mi_of_pairs(
        [p for p in pairs if p["prev"] not in top50 and p["next"] not in top50],
        "bez TOP50 na obou stranách")
    out["no_top50_either_n_removed"] = sum(
        1 for p in pairs if p["prev"] in top50 or p["next"] in top50)
    # TOP100 na obou stranách
    top100 = {w for w, _ in freq.most_common(100)}
    out["no_top100_either"] = mi_of_pairs(
        [p for p in pairs if p["prev"] not in top100 and p["next"] not in top100],
        "bez TOP100 na obou stranách")
    # jen vzácná slova na obou stranách (frekvence <= 10, resp. <= 5)
    for thr in (10, 5):
        sub = [p for p in pairs
               if freq[p["prev"]] <= thr and freq[p["next"]] <= thr]
        out[f"rare_both_le{thr}"] = mi_of_pairs(sub, f"obě slova freq<={thr}")
    # stratifikace podle délky předchozího slova
    strata = {"len1_2": lambda p: len(p["prev"]) <= 2,
              "len3_4": lambda p: 3 <= len(p["prev"]) <= 4,
              "len5_6": lambda p: 5 <= len(p["prev"]) <= 6,
              "len7plus": lambda p: len(p["prev"]) >= 7}
    out["by_prev_len"] = {}
    for name, fn in strata.items():
        out["by_prev_len"][name] = mi_of_pairs([p for p in pairs if fn(p)],
                                               f"délka prev {name}")
    # stratifikace podle frekvence předchozího slova
    out["by_prev_freq"] = {}
    out["by_prev_freq"]["top100"] = mi_of_pairs(
        [p for p in pairs if p["prev"] in top100], "prev v TOP100")
    out["by_prev_freq"]["rest"] = mi_of_pairs(
        [p for p in pairs if p["prev"] not in top100], "prev mimo TOP100")
    return out


def test_grammar_cgm_function_words(cgm):
    """Jen Cgm: odstranění funkčních slov (seznam MHG) v anno vrstvě
    a v dipl vrstvě (normované tvary)."""
    out = {}
    for layer in ("dipl", "anno"):
        corpus = cgm[layer]
        pairs = corpus["pairs"]
        keep = [p for p in pairs
                if cz.norm(p["prev"]) not in MHG_FUNCTION_NORM
                and cz.norm(p["next"]) not in MHG_FUNCTION_NORM]
        out[f"no_function_words_{layer}"] = mi_of_pairs(
            keep, f"bez funkčních slov ({layer})")
        out[f"no_function_words_{layer}_n_removed"] = len(pairs) - len(keep)
        # jen páry, kde je předchozí slovo funkční, vs. jen obsahová
        out[f"prev_function_only_{layer}"] = mi_of_pairs(
            [p for p in pairs if cz.norm(p["prev"]) in MHG_FUNCTION_NORM],
            f"prev je funkční slovo ({layer})")
        out[f"prev_content_only_{layer}"] = mi_of_pairs(
            [p for p in pairs if cz.norm(p["prev"]) not in MHG_FUNCTION_NORM],
            f"prev je obsahové slovo ({layer})")
    return out


# ================================================================ B. formule
def test_formulas(corpus):
    """Odstranění ustálených bigramů (i s nízkou frekvencí) a trigramů."""
    lines, pairs = corpus["lines"], corpus["pairs"]
    out = {}
    bc = bigram_counts(lines)
    tc = trigram_counts(lines)
    out["n_distinct_bigrams"] = len(bc)
    out["n_distinct_trigrams"] = len(tc)
    out["bigram_freq_ge20_pairs"] = sum(1 for p in pairs
                                        if bc[(p["prev"], p["next"])] >= 20)
    for thr in (20, 10, 5, 3):
        form = {b for b, c in bc.items() if c >= thr}
        sub = [p for p in pairs if (p["prev"], p["next"]) not in form]
        out[f"no_bigrams_ge{thr}"] = mi_of_pairs(sub, f"bez bigramů freq>={thr}")
        out[f"no_bigrams_ge{thr}_n_removed"] = len(pairs) - len(sub)
        out[f"no_bigrams_ge{thr}_n_distinct_removed"] = len(form)
    # trigramy: pár je formulaický, pokud leží uvnitř trigramu s freq>=thr
    for thr in (5, 3):
        form_tri = {t for t, c in tc.items() if c >= thr}
        bad = set()  # (line_idx, pos) párů uvnitř formulaického trigramu
        for li, (_folio, toks, _para) in enumerate(lines):
            for i in range(len(toks) - 2):
                if (toks[i], toks[i + 1], toks[i + 2]) in form_tri:
                    bad.add((li, i))
                    bad.add((li, i + 1))
        sub = [p for p in pairs if (p["line_idx"], p["pos"]) not in bad]
        out[f"no_trigrams_ge{thr}"] = mi_of_pairs(
            sub, f"bez trigramů freq>={thr}")
        out[f"no_trigrams_ge{thr}_n_removed"] = len(pairs) - len(sub)
        out[f"no_trigrams_ge{thr}_n_distinct_trigrams"] = len(form_tri)
        # bigramy i trigramy dohromady (nejpřísnější)
        form_bi = {b for b, c in bc.items() if c >= 5}
        sub2 = [p for p in pairs
                if (p["prev"], p["next"]) not in form_bi
                and (p["line_idx"], p["pos"]) not in bad]
        out[f"no_bigrams_ge5_and_trigrams_ge{thr}"] = mi_of_pairs(
            sub2, f"bez bigramů>=5 a trigramů>={thr}")
        out[f"no_bigrams_ge5_and_trigrams_ge{thr}_n_removed"] = len(pairs) - len(sub2)
    return out


# ================================================================ C. copy efekt
def test_copy_window(corpus):
    """Odstranění párů, kde se slovo opakuje v okně +-5 / +-20 tokenů
    (v proudu folia). Plus held-out po odstranění."""
    lines, pairs = corpus["lines"], corpus["pairs"]
    stream = token_stream(lines)
    # pozice tokenu v proudu folia: (folio, line_idx, pos) -> index
    pos_index = {}
    for folio, toks in stream.items():
        for idx, (_t, li, pos) in enumerate(toks):
            pos_index[(folio, li, pos)] = idx
    # pro každý pár: indexy prev a next v proudu
    out = {}
    # copy-rate: podíl tokenů, které se rovnají některému tokenu
    # z předchozích 20 tokenů (proud folia)
    n_tok = n_copy = 0
    for folio, toks in stream.items():
        seen = collections.deque(maxlen=20)
        for t, _li, _pos in toks:
            n_tok += 1
            if t in seen:
                n_copy += 1
            seen.append(t)
    out["copy_rate_prev20"] = {"n_tokens": n_tok, "n_copy": n_copy,
                               "rate": round(n_copy / n_tok, 4) if n_tok else None}
    # baseline copy-rate po zamíchání proudu uvnitř folia
    rng = np.random.default_rng(SEED)
    rates = []
    for _ in range(20):
        nc = nt = 0
        for folio, toks in stream.items():
            arr = [t for t, _li, _pos in toks]
            arr = list(rng.permutation(arr))
            seen = collections.deque(maxlen=20)
            for t in arr:
                nt += 1
                if t in seen:
                    nc += 1
                seen.append(t)
        rates.append(nc / nt)
    out["copy_rate_prev20_shuffled_mean"] = round(float(np.mean(rates)), 4)
    out["copy_rate_prev20_shuffled_max"] = round(float(np.max(rates)), 4)

    for W in (5, 20):
        # (a) pár pryč, pokud se prev NEBO next opakuje v okně +-W
        #     kolem své vlastní pozice (kromě sebe sama)
        def repeats_around(folio, li, pos, word, W=W):
            idx = pos_index[(folio, li, pos)]
            toks = stream[folio]
            lo, hi = max(0, idx - W), min(len(toks), idx + W + 1)
            for j in range(lo, hi):
                if j != idx and toks[j][0] == word:
                    return True
            return False

        bad_any = []
        bad_next_copy = []  # next je kopií některého z předchozích W tokenů
        for p in pairs:
            folio = p["folio"]
            if (repeats_around(folio, p["line_idx"], p["pos"], p["prev"])
                    or repeats_around(folio, p["line_idx"], p["pos"] + 1,
                                      p["next"])):
                bad_any.append(p)
            idx_next = pos_index[(folio, p["line_idx"], p["pos"] + 1)]
            toks = stream[folio]
            if any(toks[j][0] == p["next"]
                   for j in range(max(0, idx_next - W), idx_next)):
                bad_next_copy.append(p)
        bad_ids = {id(p) for p in bad_any}
        keep_any = [p for p in pairs if id(p) not in bad_ids]
        bad_nc_ids = {id(p) for p in bad_next_copy}
        keep_nc = [p for p in pairs if id(p) not in bad_nc_ids]
        out[f"no_repeat_pm{W}"] = mi_of_pairs(
            keep_any, f"bez opakování v okně ±{W}")
        out[f"no_repeat_pm{W}_n_removed"] = len(bad_any)
        out[f"no_next_copy_prev{W}"] = mi_of_pairs(
            keep_nc, f"bez next=kopie z předchozích {W}")
        out[f"no_next_copy_prev{W}_n_removed"] = len(bad_next_copy)
        if W == 20:
            out["heldout_no_repeat_pm20"] = heldout_of_pairs(keep_any)
            out["heldout_no_next_copy_prev20"] = heldout_of_pairs(keep_nc)
    # přesné opakování slova: prev == next
    out["no_identical_pair"] = mi_of_pairs(
        [p for p in pairs if p["prev"] != p["next"]], "bez prev==next")
    out["n_identical_pairs"] = sum(1 for p in pairs if p["prev"] == p["next"])
    return out


# ================================================================ D. písařské konvence
def test_scribe(corpus, per_folio_min_n=200):
    """Heterogenita mezi sekcemi/folii a závislost na pozici v řádku."""
    lines, pairs = corpus["lines"], corpus["pairs"]
    out = {}
    # podle sekce (Voynich) / folia (Cgm: section == folio)
    by_section = collections.defaultdict(list)
    for p in pairs:
        by_section[p["section"]].append(p)
    out["by_section"] = {}
    for sec in sorted(by_section, key=lambda s: str(s)):
        out["by_section"][str(sec)] = mi_of_pairs(by_section[sec],
                                                   f"sekce/folio {sec}")
    # podle Currier (jen Voynich)
    if any(p["currier"] in ("A", "B") for p in pairs):
        out["by_currier"] = {}
        for cur in ("A", "B"):
            out["by_currier"][cur] = mi_of_pairs(
                [p for p in pairs if p["currier"] == cur], f"Currier {cur}")
    # podle folia (jen folia s dostatečným n)
    by_folio = collections.defaultdict(list)
    for p in pairs:
        by_folio[p["folio"]].append(p)
    per_folio = {}
    for folio in sorted(by_folio, key=lambda f: str(f)):
        sub = by_folio[folio]
        if len(sub) >= per_folio_min_n:
            per_folio[str(folio)] = mi_of_pairs(sub, f"folio {folio}")
    out["per_folio"] = per_folio
    mis = [v["mi_nats"] for v in per_folio.values()
           if v.get("mi_nats") is not None]
    ratios = [v["ratio_vs_perm"] for v in per_folio.values()
              if v.get("ratio_vs_perm")]
    if mis:
        out["per_folio_summary"] = {
            "n_folios": len(mis),
            "mi_min": round(min(mis), 4), "mi_median": round(float(np.median(mis)), 4),
            "mi_max": round(max(mis), 4),
            "ratio_min": round(min(ratios), 2), "ratio_median": round(float(np.median(ratios)), 2),
            "ratio_max": round(max(ratios), 2)}
    # pozice v řádku
    def frac(p):
        return p["pos"] / max(1, p["line_len"] - 1)
    strata = {
        "prev_first_word": lambda p: p["pos"] == 0,
        "prev_pos1_2": lambda p: p["pos"] in (1, 2),
        "prev_middle": lambda p: p["pos"] >= 3 and p["pos"] < p["line_len"] - 2,
        "next_last_word": lambda p: p["pos"] == p["line_len"] - 2,
        "next_second_last": lambda p: p["pos"] == p["line_len"] - 3,
        "pair_first_half": lambda p: frac(p) < 0.5,
        "pair_second_half": lambda p: frac(p) >= 0.5,
        "core_midline": lambda p: p["pos"] != 0 and p["pos"] != p["line_len"] - 2,
    }
    out["by_position"] = {}
    for name, fn in strata.items():
        out["by_position"][name] = mi_of_pairs([p for p in pairs if fn(p)],
                                               f"pozice {name}")
    # řádky začínající odstavec (jen Voynich; Cgm nemá značky odstavců)
    if any(p["para_start"] for p in pairs):
        out["by_position"]["prev_in_para_start_line"] = mi_of_pairs(
            [p for p in pairs if p["para_start"]], "řádek začíná odstavec")
        out["by_position"]["prev_not_para_start_line"] = mi_of_pairs(
            [p for p in pairs if not p["para_start"]], "řádek nezačíná odstavec")
    return out


# ================================================================ E. simulace
def fast_sampler(words, weights, rng):
    """Vrátí funkci pro rychlé vážené vzorkování (numpy searchsorted)."""
    cum = np.cumsum(np.asarray(weights, dtype=float))
    total = cum[-1]
    arr = np.asarray(words)

    def draw():
        return arr[np.searchsorted(cum, rng.random() * total)]
    return draw


def copy_simulation_stream(tokens, n_tokens, copy_prob, window, mutate,
                           seed, line_lengths=None):
    """Generuje proud tokenů kopírováním z okna předchozích `window`
    tokenů + 1 znaková mutace (nebo žádná při mutate='exact'), jinak
    unigram. Vrací list tokenů. mutate: 'sub' | 'exact' | 'subdelins'.
    Stejný algoritmus jako test_karel_rl.copy_simulation (tam okno 20,
    mutate=sub), jen s rychlejším vzorkováním a volitelnými parametry."""
    rng = np.random.default_rng(seed)
    uni = collections.Counter(tokens)
    words = list(uni.keys())
    weights = [uni[w] for w in words]
    draw_uni = fast_sampler(words, weights, rng)
    chars = collections.Counter(''.join(tokens))
    char_list = list(chars.keys())
    char_w = [chars[c] for c in char_list]
    draw_char = fast_sampler(char_list, char_w, rng)
    out = []
    for _ in range(n_tokens):
        if out and rng.random() < copy_prob:
            src = out[rng.integers(max(0, len(out) - window), len(out))]
            if mutate == 'exact' or len(src) < 2:
                w = src
            elif mutate == 'sub':
                pos = int(rng.integers(0, len(src)))
                w = src[:pos] + str(draw_char()) + src[pos + 1:]
            elif mutate == 'subdelins':
                kind = int(rng.integers(0, 3))
                pos = int(rng.integers(0, len(src)))
                if kind == 0:
                    w = src[:pos] + str(draw_char()) + src[pos + 1:]
                elif kind == 1:
                    w = src[:pos] + src[pos + 1:] if len(src) > 1 else src
                else:
                    w = src[:pos] + str(draw_char()) + src[pos:]
            else:
                raise ValueError(mutate)
            out.append(w)
        else:
            out.append(str(draw_uni()))
    return out


def chunk_into_lines(tokens, line_lengths):
    """Rozseká proud tokenů na řádky podle daných délek (cyklicky)."""
    lines, i = [], 0
    k = 0
    while i < len(tokens):
        L = line_lengths[k % len(line_lengths)]
        lines.append(tokens[i:i + L])
        i += L
        k += 1
    return lines


def pairs_from_lines(lines_tokens, folio_of_line, cgm=False):
    """Páry uvnitř řádku + páry přes konec řádku z vygenerovaných řádků.
    lines_tokens: list [tokeny]; folio_of_line: list klíčů folií.
    cgm=True: koncovka/začátek se berou přes cz.last_letter/first_letter
    (diplomatické tokeny obsahují kombinující značky, které nejsou
    písmena — holé [-1]/[0] by vytvořilo falešné kategorie)."""
    end_fn = cz.last_letter if cgm else (lambda w: w[-1])
    init_fn = cz.first_letter if cgm else (lambda w: w[0])
    same, cross = [], []
    prev_line, prev_folio = None, None
    for toks, folio in zip(lines_tokens, folio_of_line):
        for i in range(len(toks) - 1):
            same.append({"p_end": end_fn(toks[i]), "n_init1": init_fn(toks[i + 1]),
                         "folio": folio, "prev": toks[i], "next": toks[i + 1]})
        if prev_line is not None and prev_folio == folio and prev_line and toks:
            cross.append({"p_end": end_fn(prev_line[-1]), "n_init1": init_fn(toks[0]),
                          "folio": folio, "prev": prev_line[-1], "next": toks[0]})
        prev_line, prev_folio = toks, folio
    return same, cross


def mi_rl_only(pairs):
    sub = [p for p in pairs if p["p_end"] in ("r", "l")]
    return mi_of_pairs(sub, "jen r/l")


def evaluate_generated(lines_tokens, folio_of_line, tag, cgm=False):
    """MI všech koncovek + r/l + held-out + cross-line pro vygenerovaný text."""
    same, cross = pairs_from_lines(lines_tokens, folio_of_line, cgm=cgm)
    out = {"tag": tag, "n_pairs_same_line": len(same),
           "n_pairs_cross_line": len(cross)}
    out["mi_all"] = mi_of_pairs(same, "všechny koncovky")
    out["mi_rl_only"] = mi_rl_only(same)
    out["heldout_all"] = heldout_of_pairs(same)
    out["mi_cross_line"] = mi_of_pairs(cross, "přes konec řádku")
    return out


def group_lines_by_folio(real_lines):
    """Seskupí řádky podle folia (zachová pořadí prvního výskytu)."""
    order, by_folio = [], collections.defaultdict(list)
    for folio, toks, para in real_lines:
        if folio not in by_folio:
            order.append(folio)
        by_folio[folio].append(toks)
    return [(f, by_folio[f]) for f in order]


def gen_copy_corpus(real_lines, tokens, copy_prob, window, mutate, seed):
    """Vygeneruje řádky se stejnou strukturou folií a délek řádků jako
    reálný korpus; kopírování probíhá v proudu folia (okno nepřesahuje
    hranici folia)."""
    gen_lines, gen_folios = [], []
    for fi, (folio, folio_lines) in enumerate(group_lines_by_folio(real_lines)):
        n = sum(len(t) for t in folio_lines)
        gen = copy_simulation_stream(tokens, n, copy_prob, window, mutate,
                                     seed=seed + 1000 * fi)
        folio_line_lens = [len(t) for t in folio_lines]
        lines_f = chunk_into_lines(gen, folio_line_lens)
        gen_lines.extend(lines_f)
        gen_folios.extend([folio] * len(lines_f))
    return gen_lines, gen_folios


def gen_bigram_word_model(real_pairs, real_lines, tokens, seed,
                         line_reset=False):
    """G1: další slovo z P(next|prev) natrénované na reálných párech
    (s backoffem na unigram). Generuje proud po foliích.
    line_reset=True: řetězec se na začátku každého řádku restartuje —
    první slovo řádku se vzorkuje z empirického rozdělení prvních slov
    řádku (místo pokračování bigramového řetězce přes konec řádku)."""
    rng = np.random.default_rng(seed)
    cond = collections.defaultdict(collections.Counter)
    for p in real_pairs:
        cond[p["prev"]][p["next"]] += 1
    samplers = {}
    for prev, c in cond.items():
        samplers[prev] = fast_sampler(list(c.keys()), list(c.values()), rng)
    uni = collections.Counter(tokens)
    draw_uni = fast_sampler(list(uni.keys()), list(uni.values()), rng)
    line_init = collections.Counter(toks[0] for _f, toks, _p in real_lines
                                    if toks)
    draw_init = fast_sampler(list(line_init.keys()),
                             list(line_init.values()), rng)

    def next_word(prev):
        if prev in samplers and rng.random() < 0.95:
            return str(samplers[prev]())
        return str(draw_uni())

    gen_lines, gen_folios = [], []
    for folio, folio_lines in group_lines_by_folio(real_lines):
        n = sum(len(t) for t in folio_lines)
        if line_reset:
            # řádky se staví přímo (ne přes chunk_into_lines): prázdné
            # reálné řádky (hlavičky folií bez tokenů) nesmí posunout
            # zarovnání proudu — dřívější verze tu pro ně přidávala slovo
            # a tím posouvala všechny následující řádky o jeden token.
            lines_f = []
            for toks in folio_lines:
                if not toks:
                    lines_f.append([])
                    continue
                line = [str(draw_init())]
                while len(line) < len(toks):
                    line.append(next_word(line[-1]))
                lines_f.append(line)
            gen_lines.extend(lines_f)
            gen_folios.extend([folio] * len(lines_f))
        else:
            out = [str(draw_uni())]
            while len(out) < n:
                out.append(next_word(out[-1]))
            out = out[:n]
            folio_line_lens = [len(t) for t in folio_lines]
            lines_f = chunk_into_lines(out, folio_line_lens)
            gen_lines.extend(lines_f)
            gen_folios.extend([folio] * len(lines_f))
    return gen_lines, gen_folios


def gen_char_bigram_model(real_lines, tokens, seed, alphabet=None):
    """G2: znakový bigramový model nad proudem znaků (včetně mezery),
    pak rozdělení na slova a rozsekání do řádků podle reálných délek."""
    rng = np.random.default_rng(seed)
    stream = " ".join(" ".join(toks) for _f, toks, _p in real_lines)
    chars = sorted(set(stream))
    cond = collections.defaultdict(collections.Counter)
    for a, b in zip(stream, stream[1:]):
        cond[a][b] += 1
    samplers = {}
    for a, c in cond.items():
        samplers[a] = fast_sampler(list(c.keys()), list(c.values()), rng)
    uni = collections.Counter(stream)
    draw_uni = fast_sampler(list(uni.keys()), list(uni.values()), rng)
    n_tokens_target = len(tokens)
    out_chars = [str(draw_uni())]
    n_tokens = 0
    while n_tokens < n_tokens_target:
        prev = out_chars[-1]
        nxt = str(samplers[prev]()) if prev in samplers else str(draw_uni())
        out_chars.append(nxt)
        if nxt == " ":
            n_tokens += 1
    text = "".join(out_chars)
    gen_tokens = [w for w in text.split(" ") if w]
    # rozsekání do řádků podle reálných délek (v pořadí)
    all_lens = [len(t) for _f, t, _p in real_lines]
    all_folios = [f for f, _t, _p in real_lines]
    lines_f = chunk_into_lines(gen_tokens, all_lens)
    # folio řádku = folio odpovídajícího reálného řádku (podle pořadí)
    gen_folios = all_folios[:len(lines_f)]
    return lines_f, gen_folios


def test_simulations(corpus, name, run_g2=True, seeds=(0, 1, 2), cgm=False):
    """Simulace mechanického vytváření textu pro jeden korpus.
    cgm=True: koncovka/začátek vygenerovaných párů přes
    cz.last_letter/first_letter (diplomatické značky)."""
    lines, pairs = corpus["lines"], corpus["pairs"]
    tokens = [t for _f, toks, _p in lines for t in toks]
    out = {}
    end_fn = cz.last_letter if cgm else (lambda w: w[-1])
    init_fn = cz.first_letter if cgm else (lambda w: w[0])
    # --- reprodukce naivní simulace z test-karel-rl.md (r/l MI)
    #     původní: okno 20, mutate=sub, copy_prob 0.3/0.5/0.8, 10 seedů,
    #     proud tokenů Currier B (u celého korpusu: všechny tokeny),
    #     MI jen pro páry r/l. Zde stejný algoritmus, rychlejší vzorkování.
    out["reproduction_naive_karel_rl"] = {}
    toks_B = [t for f, toks, _p in lines for t in toks
              if (f in B_FOLIOS if isinstance(f, int) else False)]
    stream_tokens = toks_B if toks_B else tokens
    for cp in (0.3, 0.5, 0.8):
        mis_rl, mis_all = [], []
        for seed in range(10):
            gen = copy_simulation_stream(stream_tokens, len(stream_tokens),
                                         cp, 20, "sub", seed=seed)
            gp = [{"p_end": end_fn(gen[i]), "n_init1": init_fn(gen[i + 1]),
                   "folio": 0} for i in range(len(gen) - 1)]
            mis_rl.append(mi_rl_only(gp)["mi_nats"])
            mis_all.append(mi_of_pairs(gp)["mi_nats"])
        out["reproduction_naive_karel_rl"][f"copy_prob_{cp}"] = {
            "mi_rl_mean": round(float(np.mean(mis_rl)), 4),
            "mi_rl_min": round(min(mis_rl), 4),
            "mi_rl_max": round(max(mis_rl), 4),
            "mi_rl_values": [round(v, 4) for v in mis_rl],
            "mi_all_mean": round(float(np.mean(mis_all)), 4),
            "mi_all_values": [round(v, 4) for v in mis_all],
            "n_seeds": 10,
            "note": "původní čísla z karel_rl.json (r/l MI): "
                    "0,3->0,0015; 0,5->0,0018; 0,8->0,0038"}
    # --- rozšířené kopírovací simulace se strukturou řádků/folií
    configs = [
        ("copy_w20_p50_sub", 20, 0.5, "sub"),
        ("copy_w20_p80_sub", 20, 0.8, "sub"),
        ("copy_w5_p80_sub", 5, 0.8, "sub"),
        ("copy_w50_p80_sub", 50, 0.8, "sub"),
        ("copy_w20_p80_exact", 20, 0.8, "exact"),
        ("copy_w20_p80_subdelins", 20, 0.8, "subdelins"),
        ("copy_w20_p95_sub", 20, 0.95, "sub"),
    ]
    out["copy_variants"] = {}
    for tag, window, cp, mutate in configs:
        runs = []
        for seed in seeds:
            gl, gf = gen_copy_corpus(lines, tokens, cp, window, mutate, seed)
            runs.append(evaluate_generated(gl, gf, f"{tag}_seed{seed}", cgm=cgm))
        out["copy_variants"][tag] = summarize_runs(runs)
    # --- G1 slovní bigram (pozitivní kontrola)
    runs = []
    for seed in seeds:
        gl, gf = gen_bigram_word_model(pairs, lines, tokens, seed)
        runs.append(evaluate_generated(gl, gf, f"G1_seed{seed}", cgm=cgm))
    out["word_bigram_G1"] = summarize_runs(runs)
    # --- G1 s restartem bigramového řetězce na začátku každého řádku
    runs = []
    for seed in seeds:
        gl, gf = gen_bigram_word_model(pairs, lines, tokens, seed,
                                       line_reset=True)
        runs.append(evaluate_generated(gl, gf, f"G1lr_seed{seed}", cgm=cgm))
    out["word_bigram_G1_line_reset"] = summarize_runs(runs)
    # --- G2 znakový bigram
    if run_g2:
        runs = []
        for seed in seeds:
            gl, gf = gen_char_bigram_model(lines, tokens, seed)
            runs.append(evaluate_generated(gl, gf, f"G2_seed{seed}", cgm=cgm))
        out["char_bigram_G2"] = summarize_runs(runs)
    return out


def summarize_runs(runs):
    """Průměr (a min/max) přes seedy pro klíčové metriky."""
    def agg(key):
        vals = [r[key]["mi_nats"] for r in runs if r[key].get("mi_nats") is not None]
        return {"mean": round(float(np.mean(vals)), 4) if vals else None,
                "min": round(min(vals), 4) if vals else None,
                "max": round(max(vals), 4) if vals else None,
                "values": [round(v, 4) for v in vals]}
    def agg_ratio(key):
        vals = [r[key]["ratio_vs_perm"] for r in runs
                if r[key].get("ratio_vs_perm")]
        return {"mean": round(float(np.mean(vals)), 2) if vals else None,
                "values": [round(v, 2) for v in vals]}
    def agg_held():
        vals = [r["heldout_all"]["delta_mean_both_directions"] for r in runs
                if r["heldout_all"].get("delta_mean_both_directions") is not None]
        return {"mean": round(float(np.mean(vals)), 4) if vals else None,
                "values": [round(v, 4) for v in vals]}
    return {
        "n_runs": len(runs),
        "mi_all": agg("mi_all"), "mi_all_ratio": agg_ratio("mi_all"),
        "mi_rl_only": agg("mi_rl_only"),
        "mi_cross_line": agg("mi_cross_line"),
        "mi_cross_ratio": agg_ratio("mi_cross_line"),
        "heldout_delta_mean": agg_held(),
        "n_pairs_same_line_run0": runs[0]["n_pairs_same_line"],
    }


def save_partial(res):
    """Průběžné uložení (proti výpadku běhu)."""
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)


# ================================================================ main
def main():
    res = {
        "protocol": "Úsek 5: alternativní vysvětlení rozdílů Voynich vs. Cgm 38. "
                    "Metrika MI (poslední znak -> první znak), baseline mícháním "
                    "uvnitř folia, 200 permutací, seed 42; held-out alpha 0,1.",
        "seed": SEED, "nperm": NPERM, "heldout_alpha": ALPHA,
        "real_reference": {
            "voynich_ZL3b_MI": 0.1315, "voynich_ZL3b_B_MI": 0.1721,
            "voynich_ZL3b_ratio": 16.6, "voynich_ZL3b_B_ratio": 22.5,
            "voynich_ZL3b_heldout": 0.065, "voynich_ZL3b_B_heldout": 0.137,
            "cgm38_dipl_MI": 0.0634, "cgm38_dipl_ratio": 4.05,
            "cgm38_heldout": -0.011,
            "source": "srovnani-voynich-cgm38.md"},
    }

    print("== Voynich ZL3b ==", flush=True)
    voy = build_corpus_voynich(os.path.join(VOY, "data", "ZL3b-n.txt"))
    res["voynich_ZL3b"] = {}
    res["voynich_ZL3b"]["n_pairs"] = len(voy["pairs"])
    res["voynich_ZL3b"]["grammar"] = test_grammar(voy)
    print("  gramatika hotovo", flush=True)
    res["voynich_ZL3b"]["formulas"] = test_formulas(voy)
    print("  formule hotovo", flush=True)
    res["voynich_ZL3b"]["copy_window"] = test_copy_window(voy)
    print("  copy-okno hotovo", flush=True)
    res["voynich_ZL3b"]["scribe"] = test_scribe(voy)
    print("  písařské konvence hotovo", flush=True)
    res["voynich_ZL3b"]["simulations"] = test_simulations(voy, "ZL3b")
    print("  simulace hotovo", flush=True)
    save_partial(res)

    print("== Voynich IT2a (replikace hlavních testů) ==", flush=True)
    it = build_corpus_voynich(os.path.join(VOY, "data", "IT2a-n.txt"))
    res["voynich_IT2a"] = {}
    res["voynich_IT2a"]["n_pairs"] = len(it["pairs"])
    res["voynich_IT2a"]["grammar"] = test_grammar(it)
    res["voynich_IT2a"]["formulas"] = test_formulas(it)
    res["voynich_IT2a"]["copy_window"] = test_copy_window(it)
    res["voynich_IT2a"]["scribe"] = test_scribe(it)
    print("  IT2a hotovo (bez simulací)", flush=True)
    save_partial(res)

    print("== Cgm 38 ==", flush=True)
    cgm = build_corpus_cgm()
    res["cgm38"] = {"info": cgm["info"]}
    for layer in ("dipl", "anno"):
        res["cgm38"][layer] = {}
        res["cgm38"][layer]["n_pairs"] = len(cgm[layer]["pairs"])
        res["cgm38"][layer]["grammar"] = test_grammar(cgm[layer])
        res["cgm38"][layer]["formulas"] = test_formulas(cgm[layer])
        res["cgm38"][layer]["copy_window"] = test_copy_window(cgm[layer])
        res["cgm38"][layer]["scribe"] = test_scribe(cgm[layer], per_folio_min_n=100)
        print(f"  Cgm {layer} hotovo", flush=True)
    res["cgm38"]["function_words"] = test_grammar_cgm_function_words(cgm)
    print("  Cgm funkční slova hotovo", flush=True)
    # simulace jen na diplomatické vrstvě (zkratky jsou tam)
    res["cgm38"]["simulations_dipl"] = test_simulations(cgm["dipl"], "Cgm38-dipl",
                                                        run_g2=False, cgm=True)
    print("  Cgm simulace hotovo", flush=True)
    save_partial(res)

    print("uloženo", OUT_JSON)


if __name__ == "__main__":
    main()
