#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rozšíření historického srovnání: další párové rukopisy z ReF
(diplomatický vs. modernizovaný Lesetext, stejná metodika jako Cgm 38).

Korpusy (vše staženo 10. 12. 2026 do ~/workspace/voynich/data-historicke/,
HTTP 200, URL vzor https://www.linguistics.rub.de/ref/pub/texts/<SIG>_dipl.pdf
a <SIG>_anno.pdf):
- F120 Ulmer Wundarznei, 4. čtvrtina 15. stol., rukopis, próza, schwäbisch,
  Stadtbibliothek Schaffhausen, Cod. Gen. 26, ed. Martin 1991.
  HLAVNÍ: lékařský/receptářský text (salby, rány) — nejblíž ideálu zadání.
- F008 Tafeln christlicher Weisheit, c. 1448, rukopis, próza, BSB cgm 234.
  Kontrolní (ne-lékařský) text 15. stol.
- F019 Rationale divinorum officiorum, 1384, rukopis, próza, ÖNB CVP 2765.
  Kontrolní text 14. stol. (stejné století jako Cgm 38).
- F292 Wundarznei (Heinrich von Pfalzpaint), 1495-1505, rukopis, próza.
  Druhý lékařský text, konec 15. stol.
NEPOUŽITO pro test: F002 Runtingerbuch (staženo, ale PDF obsahuje jen
28 referenčních řádků 001,01-002,03; jeden "řádek" je celý účetní zápis
o stovkách slov — jednotka řádku není srovnatelná s Cgm 38).

Metoda: stejná jako v test_zkratky_historicke.py (extrakce pdftotext bez
-layout, řádky podle reference SIG-<folio>,<řádek>, spojení pokračovacích
vizuálních řádků PDF mezerou, zarovnání tokenů po řádcích difflibem na
normalizované podobě, spojení slov dělených přes konec řádku) a stejná
metrika jako v test_srovnani_voynich_cgm38.py (MI koncovka -> začátek
dalšího slova v natech, plug-in odhad, páry uvnitř řádku, permutační
baseline mícháním následujících začátků UVNITŘ FOLIA, 200 permutací,
seed 42; held-out Δ log-likelihood, alpha 0,1, oběma směry; TVD).

Důležité upozornění (fakt, ověřeno při práci): hlavičky ReF PDF slibují
větší rozsahy (F120: 18 564 WF bez udání folií; F008: 22 811 WF, 124v-159v;
F019: cca 31 000 WF ve třech blocích; F292: viz zpráva). Stažené soubory
obsahují jen část: F120 ff. 50r-59v, F008 ff. 124va-130ra, F019 ff. 1ra-6vb,
F292 ff. 11r-16r. Všechna čísla níže platí jen pro tyto vzorky.
"""
import collections
import json
import math
import os
import random
import re
import subprocess
import sys
import unicodedata

import numpy as np

VOY = os.path.expanduser("~/workspace/voynich")
BASE = os.path.join(VOY, "data-historicke")
sys.path.insert(0, VOY)
import test_zkratky_historicke as cz  # noqa: E402  (norm, align_line, first/last_letter, is_abbrev, ...)

SEED = 42
NPERM = 200
ALPHA = 0.1
OUT_JSON = os.path.join(VOY, "rozsireni_historicke.json")

CORPORA = {
    "F120": {
        "shelfmark": "Stadtbibliothek Schaffhausen, Cod. Gen. 26",
        "work": "Ulmer Wundarznei",
        "author": "Magnus Bengger (Bl. 179v)",
        "date": "4. čtvrtina 15. století",
        "place": "—",
        "language": "němčina (schwäbisch, západní hornoněmčina)",
        "genre": "lékařství: Wundarznei / receptář (salby, rány, zlomeniny)",
        "medium": "rukopis, próza",
        "edition": "Jürgen Martin, Die Ulmer Wundarznei, Würzburg 1991",
        "dipl_pdf": "https://www.linguistics.rub.de/ref/pub/texts/F120_dipl.pdf",
        "anno_pdf": "https://www.linguistics.rub.de/ref/pub/texts/F120_anno.pdf",
        "header_claim": "18 564 WF, Blattangabe neuvedena",
        "ref": "https://handschriftencensus.de/17998",
    },
    "F008": {
        "shelfmark": "Bayerische Staatsbibliothek, cgm 234",
        "work": "Tafeln christlicher Weisheit",
        "author": "neznámý",
        "date": "c. 1448",
        "place": "—",
        "language": "němčina (severní bavorština, východní hornoněmčina)",
        "genre": "katechismus (křesťanská nauka, ctnosti/neřesti) — kontrola, ne lékařství",
        "medium": "rukopis, próza",
        "edition": "Weidenhiller 1965 (výběr, S. 83-101)",
        "dipl_pdf": "https://www.linguistics.rub.de/ref/pub/texts/F008_dipl.pdf",
        "anno_pdf": "https://www.linguistics.rub.de/ref/pub/texts/F008_anno.pdf",
        "header_claim": "22 811 WF, 124v-159v (komplett)",
        "ref": "https://handschriftencensus.de/5992",
    },
    "F019": {
        "shelfmark": "Österreichische Nationalbibliothek, CVP 2765 (Theol. 21)",
        "work": "Rationale divinorum officiorum (něm. překlad Duranda)",
        "author": "Guilelmus Durandus, překl. anonym (pro vévodu Albrechta III.)",
        "date": "6. 4. 1384",
        "place": "Vídeň",
        "language": "němčina (střední bavorština, východní hornoněmčina)",
        "genre": "liturgická příručka / církevní encyklopedie — kontrola 14. stol.",
        "medium": "rukopis, próza",
        "edition": "Buijssen 1966",
        "dipl_pdf": "https://www.linguistics.rub.de/ref/pub/texts/F019_dipl.pdf",
        "anno_pdf": "https://www.linguistics.rub.de/ref/pub/texts/F019_anno.pdf",
        "header_claim": "cca 31 000 WF; bloky 002rb,25-011ra,01 (kniha 1); 163rb,34-172va,50 (kniha 6); 310ra,01-320ra,02 (kniha 8)",
        "ref": "https://handschriftencensus.de/6503",
    },
    "F292": {
        "shelfmark": "Universitäts- und Landesbibliothek Sachsen-Anhalt, Halle, 23 G, 38",
        "work": "Wundarznei",
        "author": "Heinrich von Pfalzpaint",
        "date": "1495-1505",
        "place": "—",
        "language": "němčina (slezština, východní středoněmčina)",
        "genre": "lékařství: Wundarznei / chirurgie — druhý lékařský text",
        "medium": "rukopis, próza",
        "edition": "Haeser/Middeldorpf 1868 eduje JINÝ text (Buch der Bündth-Ertznei, 1460), ne tento rukopis — párovou vrstvou je jen ReF modernizovaný Lesetext",
        "dipl_pdf": "https://www.linguistics.rub.de/ref/pub/texts/F292_dipl.pdf",
        "anno_pdf": "https://www.linguistics.rub.de/ref/pub/texts/F292_anno.pdf",
        "header_claim": "25 536 WF, 011r,01-100r,05",
        "ref": "https://handschriftencensus.de/4867",
    },
    "F292ms": {
        "shelfmark": "Universitäts- und Landesbibliothek Sachsen-Anhalt, Halle, 23 G, 38",
        "work": "Wundarznei — TENTÝŽ rukopis jako F292, ale s rekonstruovanými řádky rukopisu",
        "author": "Heinrich von Pfalzpaint",
        "date": "1495-1505",
        "place": "—",
        "language": "němčina (slezština, východní středoněmčina)",
        "genre": "lékařství: Wundarznei / chirurgie — druhý lékařský text, řádky rekonstruovány",
        "medium": "rukopis, próza",
        "edition": "Haeser/Middeldorpf 1868 eduje JINÝ text, ne tento rukopis",
        "dipl_pdf": "https://www.linguistics.rub.de/ref/pub/texts/F292_dipl.pdf",
        "anno_pdf": "https://www.linguistics.rub.de/ref/pub/texts/F292_anno.pdf",
        "header_claim": "25 536 WF, 011r,01-100r,05; řádky rekonstruovány dělením na '/'",
        "ref": "https://handschriftencensus.de/4867",
        "files_sigle": "F292",
        "split_slash": True,
        "reconstruction_note": "Hypotéza: '/' v přepisu značí konec řádku rukopisu. Evidence: počet '/' se shoduje v dipl i anno na všech 342 referenčních jednotkách; segmenty po rozdělení mají medián 6 tokenů (velikost skutečného řádku rukopisu); dělená slova končí na konci segmentu '='. Není ověřeno proti snímkům rukopisu (veřejné digitalizáta Hallesche HS se nepodařilo najít); proto se uvádějí OBĚ čísla — na blocích (F292) i na rekonstruovaných řádcích (F292ms).",
    },
}


def load_lines(path, sigle):
    """-> (ordered dict ref -> text, order). Stejná logika jako v
    test_zkratky_historicke.load_lines, parametrizovaná siglou."""
    lines, order, cur = {}, [], None
    ref_re = re.compile(r"^" + sigle + r"-(\S+)$")
    for raw in open(path, encoding="utf-8"):
        s = raw.rstrip("\n")
        m = ref_re.match(s.strip())
        if m:
            cur = m.group(1)
            lines[cur] = []
            order.append(cur)
            continue
        if cur is None or not s.strip():
            continue
        if s.startswith((sigle + ":", "Referenzkorpus")) or s.strip().isdigit() \
                or s.startswith("\x0c"):
            continue
        if s.strip() in ("Diplomatischer Lesetext", "Modernisierter Lesetext"):
            continue
        lines[cur].append(s.strip())
    return {k: " ".join(v) for k, v in lines.items()}, order


# ---------------------------------------------------------------- metriky
# (převzato z test_srovnani_voynich_cgm38.py: mi_codes, encode,
# perm_baseline_within_folio, tvd_dist, heldout — beze změny)
def mi_codes(x, y, kx, ky):
    n = len(x)
    if n == 0:
        return 0.0
    cnt = np.bincount(x * ky + y, minlength=kx * ky).reshape(kx, ky).astype(float)
    cx = cnt.sum(axis=1, keepdims=True)
    cy = cnt.sum(axis=0, keepdims=True)
    nz = cnt > 0
    return float(np.sum((cnt[nz] / n) * np.log((cnt[nz] * n) / (cx @ cy)[nz])))


def encode(pairs_xy):
    xs = sorted(set(x for x, _ in pairs_xy))
    ys = sorted(set(y for _, y in pairs_xy))
    xi = {v: i for i, v in enumerate(xs)}
    yi = {v: i for i, v in enumerate(ys)}
    x = np.array([xi[a] for a, _ in pairs_xy], dtype=np.int64)
    y = np.array([yi[b] for _, b in pairs_xy], dtype=np.int64)
    return x, y, len(xs), len(ys), xs, ys


def perm_baseline_within_folio(x, y, kx, ky, folios, reps=NPERM, seed=SEED):
    rng = np.random.default_rng(seed)
    fol = np.array(folios)
    vals = []
    for _ in range(reps):
        y2 = y.copy()
        for f in np.unique(fol):
            idx = np.where(fol == f)[0]
            if len(idx) > 1:
                y2[idx] = y2[rng.permutation(idx)]
        vals.append(mi_codes(x, y2, kx, ky))
    vals = np.array(vals)
    return {"mean": float(vals.mean()), "sd": float(vals.std()),
            "max": float(vals.max()), "p95": float(np.percentile(vals, 95))}


def mi_block(pairs_xy, folios):
    x, y, kx, ky, _, _ = encode(pairs_xy)
    mi = mi_codes(x, y, kx, ky)
    base = perm_baseline_within_folio(x, y, kx, ky, folios)
    return {"mi_nats": mi, "n": len(pairs_xy), "n_x": kx, "n_y": ky,
            "perm_mean": base["mean"], "perm_sd": base["sd"],
            "perm_max": base["max"], "perm_p95": base["p95"],
            "ratio_vs_perm": mi / base["mean"] if base["mean"] else None}


def tvd_dist(pairs_xy, x0, x1):
    c0 = collections.Counter(y for x, y in pairs_xy if x == x0)
    c1 = collections.Counter(y for x, y in pairs_xy if x == x1)
    keys = set(c0) | set(c1)
    n0, n1 = sum(c0.values()), sum(c1.values())
    if n0 == 0 or n1 == 0:
        return None, n0, n1
    return 0.5 * sum(abs(c0[k] / n0 - c1[k] / n1) for k in keys), n0, n1


def heldout(pairs_xyf, alpha=ALPHA):
    """pairs_xyf: list (x, y, folio). Trénink na polovině folií, test na
    druhé polovině; Δ log-likelihood na pár vůči marginálnímu modelu."""
    folios = sorted(set(f for _, _, f in pairs_xyf))
    half = len(folios) // 2
    out = {"folios_sorted": [str(f) for f in folios],
           "n_folios": len(folios), "alpha": alpha, "splits": {}}
    for tag, tr_f, te_f in [("first_half_train", folios[:half], folios[half:]),
                            ("second_half_train", folios[half:], folios[:half])]:
        tr = [(x, y) for x, y, f in pairs_xyf if f in tr_f]
        te = [(x, y) for x, y, f in pairs_xyf if f in te_f]
        xs = sorted(set(x for x, _ in tr))
        ys = sorted(set(y for _, y in tr) | set(y for _, y in te))
        cx = collections.Counter(x for x, _ in tr)
        cy = collections.Counter(y for _, y in tr)
        cxy = collections.Counter(tr)
        ntr = len(tr)
        nte = len(te)
        ll_cond = ll_marg = 0.0
        for x, y in te:
            p_cond = (cxy[(x, y)] + alpha) / (cx[x] + alpha * len(ys))
            p_marg = (cy[y] + alpha) / (ntr + alpha * len(ys))
            ll_cond += math.log(p_cond)
            ll_marg += math.log(p_marg)
        out["splits"][tag] = {
            "train_folios": [str(f) for f in tr_f],
            "test_folios": [str(f) for f in te_f],
            "n_train": ntr, "n_test": nte,
            "dll_per_pair": (ll_cond - ll_marg) / nte if nte else None}
    d = [v["dll_per_pair"] for v in out["splits"].values()
         if v["dll_per_pair"] is not None]
    out["mean_dll_per_pair"] = sum(d) / len(d) if d else None
    return out


def analyse(sigle, meta, files_sigle=None, split_slash=False):
    files_sigle = files_sigle or sigle
    dipl_txt = os.path.join(BASE, files_sigle + "_dipl.txt")
    anno_txt = os.path.join(BASE, files_sigle + "_anno.txt")
    dipl_pdf = os.path.join(BASE, files_sigle + "_dipl.pdf")
    anno_pdf = os.path.join(BASE, files_sigle + "_anno.pdf")
    for p in (dipl_txt, anno_txt, dipl_pdf, anno_pdf):
        assert os.path.exists(p), "chybí soubor: " + p
    dipl, order = load_lines(dipl_txt, files_sigle)
    anno, _ = load_lines(anno_txt, files_sigle)
    if split_slash:
        # Rekonstrukce skutečných řádků rukopisu: v F292 je "/" značka
        # konce řádku rukopisu uvnitř referenční jednotky ReF (počet "/"
        # se shoduje v dipl i anno na všech 342 řádcích; segmenty mají
        # medián 6 tokenů, tj. velikost skutečného řádku; dělená slova
        # končí na konci segmentu "="). Segmenty se číslují #k.
        def split_refs(d, ord_in):
            out, ord2 = {}, []
            for ref in ord_in:
                parts = [p.strip() for p in d[ref].split("/")]
                parts = [p for p in parts if p]
                if len(parts) <= 1:
                    out[ref] = d[ref]
                    ord2.append(ref)
                else:
                    for k, p in enumerate(parts, 1):
                        key = f"{ref}#{k}"
                        out[key] = p
                        ord2.append(key)
            return out, ord2
        order_orig = list(order)
        dipl, order = split_refs(dipl, order_orig)
        anno, _ = split_refs(anno, order_orig)
    if set(dipl) != set(anno):
        only_d = sorted(set(dipl) - set(anno))
        only_a = sorted(set(anno) - set(dipl))
        raise ValueError(f"{sigle}: řádky se neshodují: jen dipl {only_d[:5]}, "
                         f"jen anno {only_a[:5]}")
    # kvalita zarovnání: rozdíl počtu whitespace tokenů dipl vs. anno na řádku
    tok_diff = [abs(len(dipl[r].split()) - len(anno[r].split())) for r in order]
    align_diag = {
        "lines": len(order),
        "lines_tokdiff_0": sum(1 for d in tok_diff if d == 0),
        "lines_tokdiff_1_2": sum(1 for d in tok_diff if 1 <= d <= 2),
        "lines_tokdiff_gt2": sum(1 for d in tok_diff if d > 2),
        "max_tokdiff": max(tok_diff) if tok_diff else 0,
        "mean_abs_tokdiff": sum(tok_diff) / len(tok_diff) if tok_diff else 0.0,
    }
    # zarovnání po řádcích
    lines_units = {ref: cz.align_line(dipl[ref].split(), anno[ref].split())
                   for ref in order}
    n_dipl_tok = sum(len(dipl[r].split()) for r in order)
    n_anno_tok = sum(len(anno[r].split()) for r in order)
    # fragmenty: útvar, který se nikdy nevyskytuje uprostřed řádku
    def mid_counts(idx):
        c = collections.Counter()
        for v in lines_units.values():
            for u in v[1:-1]:
                c[cz.norm(u[idx])] += 1
        return c
    mid_d, mid_a = mid_counts(0), mid_counts(1)
    # spojení přes konec řádku (stejná logika jako Cgm 38)
    joined_marked = 0
    joined_frag = 0
    seq = [(ref, list(lines_units[ref])) for ref in order]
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
            na = a_last + a_first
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
                         "dipl_marks": sorted(cz.abbrev_marks(d)),
                         "dipl_diph": cz.has_diphthong_mark(d)})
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
                          "prev_pos": p["pos"], "line_len": p["line_len"]})
    # páry přes konec řádku (poslední útvar řádku -> první útvar dalšího řádku)
    cross = []
    for (ref, us), (ref2, us2) in zip(seq, seq[1:]):
        if us and us2:
            cross.append({"ref": ref, "folio": ref.split(",")[0],
                          "prev_dipl": us[-1][0], "next_dipl": us2[0][0],
                          "prev_anno": us[-1][1], "next_anno": us2[0][1],
                          "prev_abbr": cz.is_abbrev(us[-1][0])})
    res = {"meta": meta,
           "folios_actual": order[0] + " až " + order[-1] if order else None,
           "n_folios": len(set(u["folio"] for u in flat)),
           "n_lines": len(order),
           "n_dipl_whitespace_tokens": n_dipl_tok,
           "n_anno_whitespace_tokens": n_anno_tok,
           "n_units_aligned": len(flat),
           "n_pairs_within_line": len(pairs),
           "n_pairs_cross_line": len(cross),
           "joined_across_line": {"marked": joined_marked,
                                  "unmarked_fragment": joined_frag},
           "lines_ending_split_marked": sum(
               1 for r in order if dipl[r].split()
               and dipl[r].split()[-1].endswith(("-", "="))),
           "align_diag": align_diag}
    ab = sum(1 for u in flat if u["dipl_abbr"])
    diph = sum(1 for u in flat if u["dipl_diph"])
    res["abbrev_density"] = {
        "units_with_abbrev_mark_narrow": ab, "pct": ab / len(flat),
        "units_with_diphthong_mark": diph, "pct_diph": diph / len(flat),
        "mark_counts": dict(collections.Counter(
            m for u in flat for m in u["dipl_marks"]))}
    pos_stats = {}
    for label, sel in [("first", lambda u: u["pos"] == 0),
                       ("last", lambda u: u["pos"] == u["line_len"] - 1),
                       ("middle", lambda u: 0 < u["pos"] < u["line_len"] - 1)]:
        s = [u for u in flat if sel(u)]
        pos_stats[label] = {"n": len(s),
                            "abbr_n": sum(1 for u in s if u["dipl_abbr"]),
                            "abbr_pct": (sum(1 for u in s if u["dipl_abbr"]) / len(s)
                                         if s else None)}
    res["position_abbrev_density"] = pos_stats
    # nejčastější zkrácené útvary
    res["most_common_abbrev_units"] = [
        {"dipl": d, "anno": a, "n": n}
        for (d, a), n in collections.Counter(
            (u["dipl"], u["anno"]) for u in flat if u["dipl_abbr"]).most_common(15)]
    # --- hlavní metrika: MI end->start, obě vrstvy, stejné páry
    for layer in ("dipl", "anno"):
        xy = [(cz.last_letter(p[f"prev_{layer}"]), cz.first_letter(p[f"next_{layer}"]))
              for p in pairs]
        fol = [p["folio"] for p in pairs]
        res[f"mi_end_start_{layer}"] = mi_block(xy, fol)
        # bez TOP10 nejčastějších předchozích útvarů (TOP10 z dipl, pro obě vrstvy)
        top_prev = [w for w, _ in collections.Counter(
            p["prev_dipl"] for p in pairs).most_common(10)]
        res["top_prev_dipl"] = top_prev
        keep = [k for k, p in enumerate(pairs) if p["prev_dipl"] not in top_prev]
        res[f"mi_end_start_{layer}_no_top10prev"] = mi_block(
            [xy[k] for k in keep], [fol[k] for k in keep])
        # bez formulaických bigramů (frekvence >= 20, definováno na dipl)
        big = collections.Counter((p["prev_dipl"], p["next_dipl"]) for p in pairs)
        form = {b for b, c in big.items() if c >= 20}
        res["n_formulaic_bigrams_ge20_dipl"] = len(form)
        res["n_pairs_in_formulaic_bigrams"] = sum(big[b] for b in form)
        keep2 = [k for k, p in enumerate(pairs)
                 if (p["prev_dipl"], p["next_dipl"]) not in form]
        keep2_set = set(keep2)
        res[f"mi_end_start_{layer}_no_formulaic"] = mi_block(
            [xy[k] for k in keep2], [fol[k] for k in keep2])
        keep3 = [k for k in keep if k in keep2_set]
        res[f"mi_end_start_{layer}_no_top10_no_formulaic"] = mi_block(
            [xy[k] for k in keep3], [fol[k] for k in keep3])
        # binární příznak zkrácen/plný -> začátek dalšího slova
        xy_b = [(("abbr" if p["prev_abbr"] else "full"),
                 cz.first_letter(p[f"next_{layer}"])) for p in pairs]
        xb, yb, kxb, kyb, _, _ = encode(xy_b)
        mi_b = mi_codes(xb, yb, kxb, kyb)
        base_b = perm_baseline_within_folio(xb, yb, kxb, kyb, fol)
        tvd, n0, n1 = tvd_dist(xy_b, "abbr", "full")
        res[f"mi_abbrflag_start_{layer}"] = {
            "mi_nats": mi_b, "perm_mean": base_b["mean"], "perm_sd": base_b["sd"],
            "ratio_vs_perm": mi_b / base_b["mean"] if base_b["mean"] else None,
            "tvd_abbr_vs_full": tvd, "n_abbr": n0, "n_full": n1}
        # MI end->start jen mezi zkrácenými / jen mezi plnými předchozími
        for lab, sel in [("prev_abbr", lambda p: p["prev_abbr"]),
                         ("prev_full", lambda p: not p["prev_abbr"])]:
            sub = [(cz.last_letter(p[f"prev_{layer}"]),
                    cz.first_letter(p[f"next_{layer}"])) for p in pairs if sel(p)]
            sub_fol = [p["folio"] for p in pairs if sel(p)]
            res[f"mi_end_start_{layer}_{lab}"] = (
                mi_block(sub, sub_fol) if len(sub) > 100 else
                {"mi_nats": None, "n": len(sub), "note": "málo párů"})
        # held-out
        xyf = [(cz.last_letter(p[f"prev_{layer}"]),
                cz.first_letter(p[f"next_{layer}"]), p["folio"]) for p in pairs]
        res[f"heldout_{layer}"] = heldout(xyf)
    # páry přes konec řádku
    for layer in ("dipl", "anno"):
        xy = [(cz.last_letter(p[f"prev_{layer}"]), cz.first_letter(p[f"next_{layer}"]))
              for p in cross]
        fol = [p["folio"] for p in cross]
        res[f"mi_end_start_cross_line_{layer}"] = mi_block(xy, fol)
    return res


def main():
    out = {"method": "Stejná metodika jako test_zkratky_historicke.py (zarovnání) "
                     "a test_srovnani_voynich_cgm38.py (metrika: MI, permutační "
                     "baseline uvnitř folia, 200 permutací, seed 42; held-out "
                     "alpha 0,1). Páry uvnitř řádku, pokud není uvedeno jinak.",
           "corpora": {}}
    for sigle, meta in CORPORA.items():
        try:
            r = analyse(sigle, meta, files_sigle=meta.get("files_sigle"),
                        split_slash=meta.get("split_slash", False))
            out["corpora"][sigle] = r
            print(f"== {sigle}: řádků {r['n_lines']}, útvarů {r['n_units_aligned']}, "
                  f"párů {r['n_pairs_within_line']}, zkrácených {r['abbrev_density']['pct']:.3f}, "
                  f"MI dipl {r['mi_end_start_dipl']['mi_nats']:.4f} "
                  f"(baseline {r['mi_end_start_dipl']['perm_mean']:.4f}, "
                  f"poměr {r['mi_end_start_dipl']['ratio_vs_perm']:.2f}x), "
                  f"MI anno {r['mi_end_start_anno']['mi_nats']:.4f} "
                  f"(poměr {r['mi_end_start_anno']['ratio_vs_perm']:.2f}x)")
        except Exception as e:
            import traceback
            traceback.print_exc()
            out["corpora"][sigle] = {"error": str(e)}
            print(f"== {sigle}: CHYBA {e}")
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("zapsáno:", OUT_JSON)


if __name__ == "__main__":
    main()
