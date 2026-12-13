#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Srovnání Voynich vs. Cgm 38 stejnou metrikou — protokol §7 z
~/workspace/voynich/test-zkratky-historicke.md.

Cíl: rozhodnout, zda je voynichská vazba koncovka -> začátek dalšího
slova srovnatelná s historickou (Cgm 38 MI ~0,063), nebo výjimečná
(několikanásobně silnější a přetrvávající po odstranění TOP10 i formulí).

Metoda (pro obě strany stejně, předem daná):
- Páry jen uvnitř řádku; páry přes konec řádku zvlášť.
- MI (koncovka předchozího slova -> první znak dalšího slova), naty,
  plug-in odhad. Permutační baseline: míchání následujících začátků
  UVNITŘ FOLIA, 200 permutací, seed 42. (Pozor: v předchozím testu
  Cgm 38 se míchalo přes celý vzorek, ne uvnitř folia — proto se tu
  Cgm 38 přepočítává stejnou baseline jako Voynich; stará čísla
  0,0634/0,0629 se NEPŘEBÍRAJÍ jako srovnatelná, ale přepočítávají.)
- Totéž po odstranění TOP10 nejčastějších předchozích slov a po
  odstranění formulaických bigramů (bigram s frekvencí >= 20,
  definováno předem), a po odstranění obojího najednou.
- Held-out: pravidlo P(začátek | koncovka) natrénované na polovině
  folií, testované na druhé polovině (Δ log-likelihood na pár),
  vyhlazování add-alpha, alpha = 0,1; oběma směry.
- TVD mezi podmíněnými rozděleními pro dvě konkrétní koncovky
  (Voynich r vs. l; Cgm zkrácená vs. plná koncovka; navíc Cgm
  macron vs. superscript s).

Data (nic nového se nestahuje, nic se nevymýšlí):
- Voynich: ~/workspace/voynich/data/ZL3b-n.txt (primární) +
  IT2a-n.txt (replikace). Parsování převzato z test_karel_rl.py
  (parse, build_pairs, dělení Currier A/B).
- Cgm 38: extrakce a zarovnání převzaty z test_zkratky_historicke.py
  (load_lines, align_line, first_letter, last_letter, is_abbrev
  + logika spojování slov přes konec řádku). VZOREK JE JEN
  009ra-013ra (693 řádků), ne 17 100 forem — všechna čísla Cgm 38
  platí jen pro tento vzorek.

Výstup: srovnani_voynich_cgm38.json + srovnani-voynich-cgm38.md
"""
import collections
import json
import math
import os
import sys

import numpy as np

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)

from test_karel_rl import parse as voynich_parse, build_pairs as voynich_build_pairs  # noqa: E402
import test_zkratky_historicke as cz  # noqa: E402

SEED = 42
NPERM = 200
ALPHA = 0.1  # vyhlazování pro held-out
OUT_JSON = os.path.join(VOY, "srovnani_voynich_cgm38.json")


# ---------------------------------------------------------------- metriky
def mi_codes(x, y, kx, ky):
    """MI v natech z kódovaných polí x, y (numpy)."""
    n = len(x)
    if n == 0:
        return 0.0
    cnt = np.bincount(x * ky + y, minlength=kx * ky).reshape(kx, ky).astype(float)
    cx = cnt.sum(axis=1, keepdims=True)
    cy = cnt.sum(axis=0, keepdims=True)
    nz = cnt > 0
    return float(np.sum((cnt[nz] / n) * np.log((cnt[nz] * n) / (cx @ cy)[nz])))


def encode(pairs_xy):
    """pairs_xy: list (x, y). -> (x kódy, y kódy, kx, ky, x_vals, y_vals)."""
    xs = sorted(set(x for x, _ in pairs_xy))
    ys = sorted(set(y for _, y in pairs_xy))
    xi = {v: i for i, v in enumerate(xs)}
    yi = {v: i for i, v in enumerate(ys)}
    x = np.array([xi[a] for a, _ in pairs_xy], dtype=np.int64)
    y = np.array([yi[b] for _, b in pairs_xy], dtype=np.int64)
    return x, y, len(xs), len(ys), xs, ys


def perm_baseline_within_folio(x, y, kx, ky, folios, reps=NPERM, seed=SEED):
    """Baseline: míchání y uvnitř folia (zachová marginály x i y na úrovni
    folia). Vrací mean/sd/max/p95."""
    rng = np.random.default_rng(seed)
    fol = np.array(folios)
    uniq, inv = np.unique(fol, return_inverse=True)
    groups = [np.where(inv == g)[0] for g in range(len(uniq))]
    vals = []
    y_perm = y.copy()
    for _ in range(reps):
        for idx in groups:
            if len(idx) > 1:
                y_perm[idx] = y[idx][rng.permutation(len(idx))]
        vals.append(mi_codes(x, y_perm, kx, ky))
    vals = np.array(vals)
    return {"mean": float(vals.mean()), "sd": float(vals.std()),
            "max": float(vals.max()), "p95": float(np.percentile(vals, 95))}


def mi_block(pairs_xy, folios):
    """MI + within-folio baseline pro jeden blok párů. Vrací dict."""
    x, y, kx, ky, xs, ys = encode(pairs_xy)
    mi = mi_codes(x, y, kx, ky)
    base = perm_baseline_within_folio(x, y, kx, ky, folios)
    return {"mi_nats": round(mi, 4), "n": len(pairs_xy),
            "n_x_cats": kx, "n_y_cats": ky,
            "perm_mean": round(base["mean"], 4), "perm_sd": round(base["sd"], 4),
            "perm_max": round(base["max"], 4), "perm_p95": round(base["p95"], 4),
            "ratio_vs_perm": round(mi / base["mean"], 2) if base["mean"] else None}


def tvd_dist(pairs_xy, x0, x1):
    """TVD mezi P(y|x0) a P(y|x1)."""
    c0 = collections.Counter(y for x, y in pairs_xy if x == x0)
    c1 = collections.Counter(y for x, y in pairs_xy if x == x1)
    keys = set(c0) | set(c1)
    n0, n1 = sum(c0.values()), sum(c1.values())
    if n0 == 0 or n1 == 0:
        return {"tvd": None, "n0": n0, "n1": n1}
    tv = 0.5 * sum(abs(c0[k] / n0 - c1[k] / n1) for k in keys)
    return {"tvd": round(tv, 4), "n0": n0, "n1": n1,
            "dist0": {k: round(c0[k] / n0, 4) for k in sorted(keys)},
            "dist1": {k: round(c1[k] / n1, 4) for k in sorted(keys)}}


def heldout(pairs_xyf, alpha=ALPHA):
    """pairs_xyf: list (x, y, folio). Trénink na polovině folií, test na
    druhé; oběma směry. Vrací Δ log-likelihood na pár (cond vs. marginal)."""
    folios = sorted(set(f for _, _, f in pairs_xyf))
    half = len(folios) // 2
    out = {"folios_sorted": [str(f) for f in folios],
           "n_folios": len(folios), "alpha": alpha, "splits": {}}
    for tag, tr_f, te_f in [("first_half_train", folios[:half], folios[half:]),
                            ("second_half_train", folios[half:], folios[:half])]:
        tr = [(x, y) for x, y, f in pairs_xyf if f in tr_f]
        te = [(x, y) for x, y, f in pairs_xyf if f in te_f]
        if not tr or not te:
            out["splits"][tag] = {"error": "prazdny split"}
            continue
        ycats = sorted(set(y for _, y in tr))
        K = len(ycats)
        cxy = collections.Counter(tr)
        cx = collections.Counter(x for x, _ in tr)
        cy = collections.Counter(y for _, y in tr)
        n_tr = len(tr)
        ll_c = ll_m = 0.0
        for x, y in te:
            p_c = (cxy[(x, y)] + alpha) / (cx[x] + alpha * K)
            p_m = (cy[y] + alpha) / (n_tr + alpha * K)
            ll_c += math.log(p_c)
            ll_m += math.log(p_m)
        n_te = len(te)
        out["splits"][tag] = {
            "train_folios": [str(f) for f in tr_f],
            "test_folios": [str(f) for f in te_f],
            "n_train": n_tr, "n_test": n_te,
            "loglik_per_pair_cond": round(ll_c / n_te, 4),
            "loglik_per_pair_marg": round(ll_m / n_te, 4),
            "delta_loglik_per_pair": round((ll_c - ll_m) / n_te, 4)}
    ds = [v["delta_loglik_per_pair"] for v in out["splits"].values()
          if "delta_loglik_per_pair" in v]
    out["delta_mean_both_directions"] = round(sum(ds) / len(ds), 4) if ds else None
    return out


# ---------------------------------------------------------------- Voynich
def voynich_pairs(path):
    lines = voynich_parse(path)
    same = voynich_build_pairs(lines, cross_line=False)
    stream = voynich_build_pairs(lines, cross_line=True)
    cross = [p for p in stream if p["cross_line"]]
    return lines, same, cross


def voynich_analyse(lines, same, cross, name):
    out = {"transcription": name}
    top_prev = [w for w, _ in collections.Counter(p["prev"] for p in same).most_common(10)]
    out["top10_prev_words"] = top_prev
    bigram_counts = collections.Counter((p["prev"], p["next"]) for p in same)
    formulaic = {b for b, c in bigram_counts.items() if c >= 20}
    out["n_formulaic_bigrams_ge20"] = len(formulaic)
    out["n_pairs_in_formulaic_bigrams"] = sum(
        1 for p in same if (p["prev"], p["next"]) in formulaic)
    out["n_pairs_same_line"] = len(same)
    out["n_pairs_cross_line"] = len(cross)
    out["n_folios"] = len(set(p["fnum"] for p in same))

    def xy(pairs):
        return [(p["p_end"], p["n_init1"]) for p in pairs], [p["fnum"] for p in pairs]

    for cur in ["ALL", "B", "A"]:
        sub = same if cur == "ALL" else [p for p in same if p["currier"] == cur]
        pairs_xy, fol = xy(sub)
        out[f"mi_all_{cur}"] = mi_block(pairs_xy, fol)
        no_top = [p for p in sub if p["prev"] not in top_prev]
        px, pf = xy(no_top)
        out[f"mi_all_{cur}_no_top10"] = mi_block(px, pf)
        out[f"mi_all_{cur}_no_top10_n_removed"] = len(sub) - len(no_top)
        no_form = [p for p in sub if (p["prev"], p["next"]) not in formulaic]
        px, pf = xy(no_form)
        out[f"mi_all_{cur}_no_formulaic"] = mi_block(px, pf)
        out[f"mi_all_{cur}_no_formulaic_n_removed"] = len(sub) - len(no_form)
        both = [p for p in sub if p["prev"] not in top_prev
                and (p["prev"], p["next"]) not in formulaic]
        px, pf = xy(both)
        out[f"mi_all_{cur}_no_top10_no_formulaic"] = mi_block(px, pf)
        # TVD r vs l
        out[f"tvd_r_vs_l_{cur}"] = tvd_dist(pairs_xy, "r", "l")
        # MI jen r/l (sekundární, pro srovnání s test-karel-rl)
        rl = [(x, y) for x, y in pairs_xy if x in ("r", "l")]
        rl_fol = [f for (x, y), f in zip(pairs_xy, fol) if x in ("r", "l")]
        out[f"mi_rl_only_{cur}"] = mi_block(rl, rl_fol)
        # held-out na všech koncovkách
        out[f"heldout_all_{cur}"] = heldout(
            [(p["p_end"], p["n_init1"], p["fnum"]) for p in sub])
    # páry přes konec řádku zvlášť (celý korpus + A/B)
    for cur in ["ALL", "B", "A"]:
        sub = cross if cur == "ALL" else [p for p in cross if p["currier"] == cur]
        pairs_xy, fol = xy(sub)
        out[f"mi_cross_line_{cur}"] = mi_block(pairs_xy, fol)
    return out


# ---------------------------------------------------------------- Cgm 38
def cgm_pairs():
    """Extrakce a zarovnání převzaty z test_zkratky_historicke.py
    (stejný kód, stejná data). Vrací (pairs, cross_pairs)."""
    dipl_txt = os.path.join(VOY, "data-historicke", "F001_dipl_raw.txt")
    anno_txt = os.path.join(VOY, "data-historicke", "F001_anno_raw.txt")
    dipl, order = cz.load_lines(dipl_txt)
    anno, _ = cz.load_lines(anno_txt)
    assert set(dipl) == set(anno), "řádky se neshodují"
    lines_units = {}
    for ref in order:
        lines_units[ref] = cz.align_line(dipl[ref].split(), anno[ref].split())
    # fragmenty: útvar, který se nikdy nevyskytuje uprostřed řádku
    def mid_counts(units_by_line, idx):
        c = collections.Counter()
        for v in units_by_line.values():
            for u in v[1:-1]:
                c[cz.norm(u[idx])] += 1
        return c
    mid_d, mid_a = mid_counts(lines_units, 0), mid_counts(lines_units, 1)
    # spojení slov přes konec řádku (stejně jako v původním skriptu)
    seq = [(ref, list(lines_units[ref])) for ref in order]
    joined_marked = 0
    joined_frag = 0
    i = 0
    while i < len(seq) - 1:
        ref, units = seq[i]
        ref2, units2 = seq[i + 1]
        if not units or not units2:
            i += 1
            continue
        d_last, a_last = units[-1]
        d_first, a_first = units2[0]
        marked = d_last.rstrip().endswith(("-", "="))
        frag = (mid_d[cz.norm(d_first)] == 0 and mid_a[cz.norm(a_first)] == 0
                and len(cz.norm(d_first)) <= 6 and len(cz.norm(a_first)) <= 6
                and d_first[0].islower() and a_first[0].islower())
        if marked or frag:
            nd = d_last.rstrip("-=") + d_first
            na = a_last + a_first  # v původním skriptu druhá větev přepíše první
            units[-1] = (nd, na)
            units2.pop(0)
            if marked:
                joined_marked += 1
            else:
                joined_frag += 1
            seq[i] = (ref, units)
            seq[i + 1] = (ref2, units2)
        i += 1
    flat = []
    for ref, units in seq:
        for pos, (d, a) in enumerate(units):
            flat.append({"ref": ref, "folio": ref.split(",")[0], "pos": pos,
                         "line_len": len(units), "dipl": d, "anno": a,
                         "dipl_abbr": cz.is_abbrev(d),
                         "dipl_marks": sorted(cz.abbrev_marks(d))})
    by_line = collections.defaultdict(list)
    for u in flat:
        by_line[u["ref"]].append(u)
    pairs = []
    for ref, us in by_line.items():
        for p, n_ in zip(us, us[1:]):
            pairs.append({"ref": ref, "folio": p["folio"],
                          "prev_dipl": p["dipl"], "next_dipl": n_["dipl"],
                          "prev_anno": p["anno"], "next_anno": n_["anno"],
                          "prev_abbr": p["dipl_abbr"],
                          "prev_marks": p["dipl_marks"],
                          "prev_pos": p["pos"], "line_len": p["line_len"]})
    # páry přes konec řádku: poslední útvar řádku -> první útvar
    # následujícího řádku téhož folia (po spojení dělených slov)
    cross = []
    for ref, ref2 in zip(order, order[1:]):
        us, us2 = by_line[ref], by_line[ref2]
        if not us or not us2:
            continue
        if ref.split(",")[0] != ref2.split(",")[0]:
            continue
        p, n_ = us[-1], us2[0]
        cross.append({"ref": ref, "folio": ref.split(",")[0],
                      "prev_dipl": p["dipl"], "next_dipl": n_["dipl"],
                      "prev_anno": p["anno"], "next_anno": n_["anno"],
                      "prev_abbr": p["dipl_abbr"],
                      "prev_marks": p["dipl_marks"],
                      "prev_pos": p["pos"], "line_len": p["line_len"]})
    return pairs, cross, {"n_lines": len(order), "n_units": len(flat),
                          "joined_marked": joined_marked,
                          "joined_frag": joined_frag,
                          "n_folios": len(set(u["folio"] for u in flat))}


def cgm_analyse(pairs, cross, info):
    out = {"source": "BSB Cgm 38, ReF F001, vzorek 009ra-013ra (693 radku)",
           "n_pairs_same_line": len(pairs), "n_pairs_cross_line": len(cross),
           "n_folios": info["n_folios"], "n_lines": info["n_lines"],
           "n_units_aligned": info["n_units"],
           "joined_across_line": {"marked": info["joined_marked"],
                                  "unmarked_fragment": info["joined_frag"]}}
    top_prev = [w for w, _ in collections.Counter(p["prev_dipl"] for p in pairs).most_common(10)]
    out["top10_prev_dipl"] = top_prev
    bigram_counts = collections.Counter((p["prev_dipl"], p["next_dipl"]) for p in pairs)
    formulaic = {b for b, c in bigram_counts.items() if c >= 20}
    out["n_formulaic_bigrams_ge20_dipl"] = len(formulaic)
    out["n_pairs_in_formulaic_bigrams"] = sum(
        1 for p in pairs if (p["prev_dipl"], p["next_dipl"]) in formulaic)

    def xy(pairs_, layer):
        return ([(cz.last_letter(p[f"prev_{layer}"]), cz.first_letter(p[f"next_{layer}"]))
                 for p in pairs_],
                [p["folio"] for p in pairs_])

    for layer in ("dipl", "anno"):
        pairs_xy, fol = xy(pairs, layer)
        out[f"mi_all_{layer}"] = mi_block(pairs_xy, fol)
        no_top = [p for p in pairs if p["prev_dipl"] not in top_prev]
        px, pf = xy(no_top, layer)
        out[f"mi_all_{layer}_no_top10"] = mi_block(px, pf)
        out[f"mi_all_{layer}_no_top10_n_removed"] = len(pairs) - len(no_top)
        no_form = [p for p in pairs if (p["prev_dipl"], p["next_dipl"]) not in formulaic]
        px, pf = xy(no_form, layer)
        out[f"mi_all_{layer}_no_formulaic"] = mi_block(px, pf)
        out[f"mi_all_{layer}_no_formulaic_n_removed"] = len(pairs) - len(no_form)
        both = [p for p in pairs if p["prev_dipl"] not in top_prev
                and (p["prev_dipl"], p["next_dipl"]) not in formulaic]
        px, pf = xy(both, layer)
        out[f"mi_all_{layer}_no_top10_no_formulaic"] = mi_block(px, pf)
        # TVD zkrácená vs. plná koncovka (binární příznak z dipl vrstvy)
        pairs_flag = [(("abbr" if p["prev_abbr"] else "full"),
                       cz.first_letter(p[f"next_{layer}"])) for p in pairs]
        out[f"tvd_abbr_vs_full_{layer}"] = tvd_dist(pairs_flag, "abbr", "full")
        # held-out na všech koncovkách
        out[f"heldout_all_{layer}"] = heldout(
            [(cz.last_letter(p[f"prev_{layer}"]), cz.first_letter(p[f"next_{layer}"]),
              p["folio"]) for p in pairs])
        # páry přes konec řádku zvlášť
        px, pf = xy(cross, layer)
        out[f"mi_cross_line_{layer}"] = mi_block(px, pf)
    # TVD macron vs. superscript s (jen dipl, sekundární; protokol §7)
    pairs_flag = []
    for p in pairs:
        m = p["prev_marks"]
        if "macron_vowel" in m or "macron_comb" in m:
            pairs_flag.append(("macron", cz.first_letter(p["next_dipl"])))
        elif "sup_s" in m:
            pairs_flag.append(("sup_s", cz.first_letter(p["next_dipl"])))
    out["tvd_macron_vs_sup_s_dipl"] = tvd_dist(pairs_flag, "macron", "sup_s")
    return out


# ---------------------------------------------------------------- main
def main():
    res = {"protocol": "§7 test-zkratky-historicke.md; MI end->start, "
                       "permutační baseline mícháním uvnitř folia, "
                       f"{NPERM} permutací, seed {SEED}; "
                       f"held-out alpha={ALPHA}",
           "seed": SEED, "nperm": NPERM, "heldout_alpha": ALPHA,
           "note_cgm_scope": "Cgm 38: jen vzorek 009ra-013ra (693 radku), "
                             "ne 17 100 forem; bloky 101va a 204rb ve "
                             "stazenem PDF nejsou."}
    for name, fname in [("ZL3b", "ZL3b-n.txt"), ("IT2a", "IT2a-n.txt")]:
        lines, same, cross = voynich_pairs(os.path.join(VOY, "data", fname))
        res[f"voynich_{name}"] = voynich_analyse(lines, same, cross, name)
        print(f"Voynich {name}: hotovo, same-line N={len(same)}, cross N={len(cross)}")
    pairs, cross, info = cgm_pairs()
    res["cgm38"] = cgm_analyse(pairs, cross, info)
    print(f"Cgm 38: hotovo, same-line N={len(pairs)}, cross N={len(cross)}")
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("ulozeno", OUT_JSON)
    # stručný výpis hlavních čísel
    for k in ("voynich_ZL3b", "voynich_IT2a"):
        r = res[k]
        for cur in ("ALL", "B", "A"):
            m = r[f"mi_all_{cur}"]
            print(f"{k} {cur}: MI={m['mi_nats']} (base {m['perm_mean']}±{m['perm_sd']}, "
                  f"{m['ratio_vs_perm']}x) N={m['n']}")
    for layer in ("dipl", "anno"):
        m = res["cgm38"][f"mi_all_{layer}"]
        print(f"Cgm38 {layer}: MI={m['mi_nats']} (base {m['perm_mean']}±{m['perm_sd']}, "
              f"{m['ratio_vs_perm']}x) N={m['n']}")


if __name__ == "__main__":
    main()
