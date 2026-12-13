#!/usr/bin/env python3
"""
Usek 4 - Kontrola dosavadnich dat (Voynich vs. Cgm 38).
Datum: 10. 12. 2026. Zpracoval: Atlas.

Tri ukoly:
(a) Rozsah Cgm 38: overit, zda 009ra-013ra je 17 folii, nebo 17 sloupcu.
    Zdroje: hlavicka ReF PDF (F001_dipl.pdf / F001_anno.pdf), extrahovany
    text, stranka ReF https://www.linguistics.ruhr-uni-bochum.de/ref/corpus/details.html
    (Blattangabe 9ra01-18ra37; 101va09-109ra19; 204rb15-209vb17; ca. 17.100 WF).
(b) Prirazeni folii ke Currier A/B: nase deleni (B = folia 39, 40, 49-56,
    75-86, 103-116) vs. literatura (Currier 1976; Reeds page data = Currierova
    ruka podle stranky; $L znacky v IVTFF souborech; voynich.nu) a vs.
    empiricke markery (qo-, -dy cetnost podle folia, ZL3b i IT2a).
    Prepocty MI pro alternativni deleni.
(c) Cgm 38: konkretni dvojice koncovych znaku (po macronu vs. po superscript s
    vs. konkretni pismena n/r/t/m...), MI/TVD mezi jejich podminenymi
    rozdelenimi zacatku; Voynich r/l jako reference.

Metoda a parsovani jsou prevzaty z test_karel_rl.py (Voynich),
test_zkratky_historicke.py (Cgm 38) a test_srovnani_voynich_cgm38.py
(MI + within-folio permutacni baseline, 200x, seed 42). Nic noveho se
nedefinuje ad hoc; kde se definice lisi od drivejska, je to zapsano.
"""
import collections
import hashlib
import json
import math
import os
import re
import sys
import unicodedata

import numpy as np

VOY = os.path.expanduser("~/workspace/voynich")
sys.path.insert(0, VOY)
OUT_JSON = os.path.join(VOY, "kontrola_dat.json")
SEED = 42
NPERM = 200

from test_karel_rl import parse as voynich_parse, build_pairs as voynich_build_pairs  # noqa: E402
from test_karel_rl import B_FOLIOS, is_B  # noqa: E402
import test_zkratky_historicke as cz  # noqa: E402


# ---------------------------------------------------------------- metriky
# (zkopirovano z test_srovnani_voynich_cgm38.py, aby byla cisla srovnatelna)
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
    x, y, kx, ky, xs, ys = encode(pairs_xy)
    mi = mi_codes(x, y, kx, ky)
    base = perm_baseline_within_folio(x, y, kx, ky, folios)
    return {"mi_nats": round(mi, 4), "n": len(pairs_xy),
            "n_x_cats": kx, "n_y_cats": ky,
            "perm_mean": round(base["mean"], 4), "perm_sd": round(base["sd"], 4),
            "perm_max": round(base["max"], 4), "perm_p95": round(base["p95"], 4),
            "ratio_vs_perm": round(mi / base["mean"], 2) if base["mean"] else None}


def tvd_dist(pairs_xy, x0, x1):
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


def mi_tvd_simple(pairs):
    """MI v natech z listu (x, y); stejny vzorec jako cz.mi_tvd."""
    n = len(pairs)
    cx = collections.Counter(x for x, y in pairs)
    cy = collections.Counter(y for x, y in pairs)
    cxy = collections.Counter(pairs)
    mi = 0.0
    for (x, y), c in cxy.items():
        mi += (c / n) * math.log((c * n) / (cx[x] * cy[y]))
    return mi


# ================================================================ (a) Cgm 38: rozsah
def part_a():
    res = {}
    ref_re = re.compile(r"^F001-(\d+)([rv])([ab]),(\d+)\s")
    for tag, txt in (("dipl", "F001_dipl.txt"), ("anno", "F001_anno.txt")):
        path = os.path.join(VOY, "data-historicke", txt)
        refs = []
        header = {}
        in_h = False
        for raw in open(path, encoding="utf-8"):
            s = raw.rstrip("\n")
            if s.strip() == "+H":
                in_h = True
                continue
            if s.strip() == "@H":
                in_h = False
                continue
            if in_h and ":" in s:
                k, v = s.split(":", 1)
                header[k.strip()] = v.strip()
            m = ref_re.match(s.strip())
            if m:
                refs.append((int(m.group(1)), m.group(2), m.group(3), int(m.group(4))))
        cols = sorted(set((f, s, c) for f, s, c, _ in refs))
        folia = sorted(set(f for f, _, _, _ in refs))
        per_col = collections.Counter((f, s, c) for f, s, c, _ in refs)
        # kontrola spojitosti cislovani radku uvnitr sloupcu
        gaps = {}
        for col in cols:
            nums = sorted(n for f, s, c, n in refs if (f, s, c) == col)
            g = [(a, b) for a, b in zip(nums, nums[1:]) if b != a + 1]
            if g:
                gaps["%03d%s%s" % col] = g
            if nums[0] != 1:
                gaps.setdefault("%03d%s%s" % col, []).append(("start", nums[0]))
        res[tag] = {
            "n_ref_lines": len(refs),
            "n_distinct_refs": len(set(refs)),
            "first_ref": "%03d%s%s,%02d" % refs[0],
            "last_ref": "%03d%s%s,%02d" % refs[-1],
            "n_columns": len(cols),
            "columns": ["%03d%s%s" % c for c in cols],
            "n_folia": len(folia),
            "folia": folia,
            "complete_folia_4_columns": [f for f in folia
                                         if sum(1 for c in cols if c[0] == f) == 4],
            "partial_folia": {f: ["%s%s" % (s, c) for ff, s, c in cols if ff == f]
                              for f in folia
                              if sum(1 for c in cols if c[0] == f) != 4},
            "lines_per_column": {"%03d%s%s" % c: per_col[c] for c in cols},
            "line_number_gaps": gaps,
            "header_extent": header.get("extent"),
            "header_extent_size": header.get("extent-size"),
            "header_reference_system": header.get("reference"),
        }
    for tag, pdf in (("dipl", "F001_dipl.pdf"), ("anno", "F001_anno.pdf")):
        p = os.path.join(VOY, "data-historicke", pdf)
        res[tag]["pdf_md5"] = hashlib.md5(open(p, "rb").read()).hexdigest()
        res[tag]["pdf_bytes"] = os.path.getsize(p)
    # PDF stranky (pdftotext hlavicka uz byla v txt; pocet stran z pdfinfo)
    res["pdf_pages_dipl"] = 22  # pdfinfo F001_dipl.pdf, overeno rucne 10. 12. 2026
    # tokeny / utvary pres stejny pipeline jako test_zkratky_historicke.py
    dipl, order = cz.load_lines(os.path.join(VOY, "data-historicke", "F001_dipl_raw.txt"))
    anno, _ = cz.load_lines(os.path.join(VOY, "data-historicke", "F001_anno_raw.txt"))
    assert set(dipl) == set(anno)
    res["n_lines_load_lines"] = len(order)
    res["n_dipl_whitespace_tokens"] = sum(len(dipl[r].split()) for r in order)
    res["n_anno_whitespace_tokens"] = sum(len(anno[r].split()) for r in order)
    res["refs_identical_dipl_anno"] = True
    return res


# ================================================================ (b) Currier A/B
PAGE_HDR_RE = re.compile(r"^<f(\d+[rv]\d*)>\s")

def page_labels(path):
    """$L (Currier language) a $H (hand) podle stranky z hlavicek IVTFF."""
    out = {}
    for raw in open(path, encoding="utf-8", errors="ignore"):
        m = PAGE_HDR_RE.match(raw)
        if not m:
            continue
        page = m.group(1)
        L = re.search(r"\$L=([A-Za-z])", raw)
        H = re.search(r"\$H=(\d+)", raw)
        out[page] = {"L": L.group(1) if L else None,
                     "H": H.group(1) if H else None}
    return out


def reeds_hand():
    """Currierova ruka podle stranky (Reeds page data, z Currierova
    pocitacoveho souboru, pres D'Imperio). Stranky 58r+ nemaji znacku.
    Vraci dict page ('39r') -> 'A'/'B' (jen znacene stranky)."""
    B = set()
    B.add("33v")
    for f in (34, 39, 40, 41, 43, 46, 48, 50, 55):
        B.add("%dr" % f); B.add("%dv" % f)
    B.add("57r")
    for f in range(75, 85):
        B.add("%dr" % f); B.add("%dv" % f)
    out = {}
    for f in range(1, 58):
        for s in ("r", "v"):
            p = "%d%s" % (f, s)
            if f == 57 and s == "v":
                continue  # 57v v Reeds bez znacky
            out[p] = "B" if p in B else "A"
    # biologicka cast 75r-84v je v Reeds rovnez B (obe strany)
    for f in range(75, 85):
        for s in ("r", "v"):
            out["%d%s" % (f, s)] = "B"
    return out


def part_b():
    res = {}
    labels = {}
    for tag, path in (("ZL3b", os.path.join(VOY, "data", "ZL3b-n.txt")),
                      ("IT2a", os.path.join(VOY, "data", "IT2a-n.txt"))):
        labels[tag] = page_labels(path)
    res["ivtff_pages_ZL3b"] = len(labels["ZL3b"])
    res["ivtff_pages_IT2a"] = len(labels["IT2a"])
    res["ivtff_L_counts_ZL3b"] = dict(collections.Counter(
        v["L"] for v in labels["ZL3b"].values()))
    res["ivtff_L_counts_IT2a"] = dict(collections.Counter(
        v["L"] for v in labels["IT2a"].values()))
    res["ivtff_H_x_L_ZL3b"] = {
        "%s/%s" % (h, l): n for (h, l), n in sorted(collections.Counter(
            (v["H"], v["L"]) for v in labels["ZL3b"].values()).items(),
            key=lambda kv: (str(kv[0][0]), str(kv[0][1])))}
    # ktere stranky nesou "zvláštní" kombinace $H/$L
    res["ivtff_H_L_odd_pages"] = {
        "H3_L_A": [p for p, v in labels["ZL3b"].items()
                   if v["H"] == "3" and v["L"] == "A"],
        "H1_L_None": [p for p, v in labels["ZL3b"].items()
                      if v["H"] == "1" and v["L"] is None],
        "H_None_L_B": [p for p, v in labels["ZL3b"].items()
                       if v["H"] is None and v["L"] == "B"],
        "H3_L_None": [p for p, v in labels["ZL3b"].items()
                      if v["H"] == "3" and v["L"] is None],
        "H5_pages": [p for p, v in labels["ZL3b"].items() if v["H"] == "5"],
    }
    # $L se mezi prepisy lisi jen na 116v (ZL3b nema znacku, IT2a nema stranku)
    diff = {p: (labels["ZL3b"].get(p), labels["IT2a"].get(p))
            for p in set(labels["ZL3b"]) | set(labels["IT2a"])
            if labels["ZL3b"].get(p, {}).get("L") != labels["IT2a"].get(p, {}).get("L")}
    res["ivtff_L_diff_ZL3b_vs_IT2a"] = {p: {"ZL3b": a["L"], "IT2a": b["L"]}
                                        for p, (a, b) in diff.items()}
    reeds = reeds_hand()
    res["reeds_n_labeled_pages"] = len(reeds)
    res["reeds_B_pages"] = sorted(p for p, v in reeds.items() if v == "B")
    # srovnani tri zdroju podle stranky
    disagree = []
    for p in sorted(set(labels["ZL3b"]) | set(reeds)):
        iv = labels["ZL3b"].get(p, {}).get("L")
        rd = reeds.get(p)
        fnum = int(re.match(r"(\d+)", p).group(1))
        old = "B" if is_B(fnum) else "A"
        if len({x for x in (iv, rd, old) if x}) > 1:
            disagree.append({"page": p, "folio": fnum, "old_range": old,
                             "ivtff_L": iv, "reeds_hand": rd})
    res["page_disagreements_old_vs_ivtff_vs_reeds"] = disagree
    # srovnani IVTFF $L vs Reeds ruka (jen kde jsou obe znacky)
    iv_reeds_diff = [d for d in disagree
                     if d["ivtff_L"] and d["reeds_hand"]
                     and d["ivtff_L"] != d["reeds_hand"]]
    res["ivtff_vs_reeds_diffs"] = iv_reeds_diff

    # --- empiricke markery podle folia + prepocty MI pro alternativni deleni
    res["divisions"] = {}
    res["per_folio_markers"] = {}
    for tag, path in (("ZL3b", os.path.join(VOY, "data", "ZL3b-n.txt")),
                      ("IT2a", os.path.join(VOY, "data", "IT2a-n.txt"))):
        lines = voynich_parse(path)
        pairs = voynich_build_pairs(lines, cross_line=False)
        lab = labels[tag]
        # markery podle folia
        by_folio_toks = collections.defaultdict(list)
        for folio, fnum, locus, toks in lines:
            by_folio_toks[fnum].extend(toks)
        by_folio_pairs = collections.defaultdict(list)
        for pr in pairs:
            by_folio_pairs[pr["fnum"]].append(pr)
        markers = {}
        for fnum in sorted(by_folio_toks):
            toks = by_folio_toks[fnum]
            prs = by_folio_pairs[fnum]
            qo = sum(1 for t in toks if t.startswith("qo"))
            dy = sum(1 for t in toks if t.endswith("dy"))
            dy_pairs = [p for p in prs if p["prev"].endswith("dy")]
            qo_after_dy = (sum(1 for p in dy_pairs if p["next"].startswith("qo"))
                           / len(dy_pairs)) if dy_pairs else None
            markers[fnum] = {
                "n_tokens": len(toks),
                "n_pairs_same_line": len(prs),
                "qo_rate": round(qo / len(toks), 4) if toks else None,
                "dy_rate": round(dy / len(toks), 4) if toks else None,
                "p_qo_after_dy": round(qo_after_dy, 4) if qo_after_dy is not None else None,
                "n_dy_pairs": len(dy_pairs),
                "old_label": "B" if is_B(fnum) else "A",
                # rozkladaci stranky (95r1, 95r2, ...) patri k foliu
                "ivtff_L": {s: next((lab.get(k, {}).get("L")
                                     for k in lab if k.startswith("%d%s" % (fnum, s))),
                                    None)
                            for s in ("r", "v")},
            }
        res["per_folio_markers"][tag] = markers
        # --- MI pro tri deleni
        divs = {}
        # 1) stare deleni podle rozsahu folii
        divs["old_range"] = {"B": [p for p in pairs if is_B(p["fnum"])],
                             "A": [p for p in pairs if not is_B(p["fnum"])]}
        # 2) IVTFF $L podle stranky (neznacene stranky mimo A/B)
        def _ivtff_group(pr):
            return lab.get(pr["folio"][1:], {}).get("L")
        divs["ivtff_L"] = {"B": [p for p in pairs if _ivtff_group(p) == "B"],
                           "A": [p for p in pairs if _ivtff_group(p) == "A"],
                           "unlabeled_pairs": sum(1 for p in pairs
                                                  if _ivtff_group(p) is None)}
        # 3) Reeds ruka podle stranky (neznacene stranky mimo A/B)
        def _reeds_group(pr):
            return reeds.get(pr["folio"][1:])
        divs["reeds_hand"] = {"B": [p for p in pairs if _reeds_group(p) == "B"],
                              "A": [p for p in pairs if _reeds_group(p) == "A"],
                              "unlabeled_pairs": sum(1 for p in pairs
                                                     if _reeds_group(p) is None)}
        # 4) Reeds ruka, jen herbal (folia 1-57): cisty herbalovy rez,
        #    aby se dalo rict, zda je vazba -dy->qo- v herbalu B-specificka
        def _reeds_herbal_group(pr):
            if pr["fnum"] > 57:
                return None
            return reeds.get(pr["folio"][1:])
        divs["reeds_herbal"] = {"B": [p for p in pairs if _reeds_herbal_group(p) == "B"],
                                "A": [p for p in pairs if _reeds_herbal_group(p) == "A"],
                                "unlabeled_pairs": sum(1 for p in pairs
                                                       if _reeds_herbal_group(p) is None)}
        out = {}
        all_xy = [(p["prev"][-1], p["next"][0]) for p in pairs]
        all_fol = [p["fnum"] for p in pairs]
        out["ALL"] = mi_block(all_xy, all_fol)
        for dname, groups in divs.items():
            for gname in ("B", "A"):
                g = groups[gname]
                xy = [(p["prev"][-1], p["next"][0]) for p in g]
                fol = [p["fnum"] for p in g]
                out["%s_%s_all_endings" % (dname, gname)] = mi_block(xy, fol)
                # r/l only
                rl = [p for p in g if p["prev"][-1] in ("r", "l")]
                rlx = [(p["prev"][-1], p["next"][0]) for p in rl]
                rlf = [p["fnum"] for p in rl]
                blk = mi_block(rlx, rlf)
                tvd = tvd_dist(rlx, "r", "l")
                out["%s_%s_rl_only" % (dname, gname)] = {
                    "mi": blk, "tvd_r_vs_l": tvd["tvd"],
                    "n_r": tvd["n0"], "n_l": tvd["n1"],
                    "p_a_after_r": tvd["dist0"].get("a"),
                    "p_a_after_l": tvd["dist1"].get("a")}
                # -dy -> qo-
                dy_pairs = [p for p in g if p["prev"].endswith("dy")]
                oth = [p for p in g if not p["prev"].endswith("dy")]
                p1 = (sum(1 for p in dy_pairs if p["next"].startswith("qo"))
                      / len(dy_pairs)) if dy_pairs else None
                p0 = (sum(1 for p in oth if p["next"].startswith("qo"))
                      / len(oth)) if oth else None
                out["%s_%s_dy_qo" % (dname, gname)] = {
                    "p_qo_after_dy": round(p1, 4) if p1 is not None else None,
                    "p_qo_after_other": round(p0, 4) if p0 is not None else None,
                    "n_dy": len(dy_pairs), "n_other": len(oth)}
            if "unlabeled_pairs" in groups:
                out["%s_unlabeled_pairs" % dname] = groups["unlabeled_pairs"]
        res["divisions"][tag] = out
    # --- markery podle STRANKY pro sporna folia (ZL3b, primarni)
    # (folio 57 michalo 57r a 57v; u spornych folii je treba videt r/v zvlast)
    lines_z = voynich_parse(os.path.join(VOY, "data", "ZL3b-n.txt"))
    pairs_z = voynich_build_pairs(lines_z, cross_line=False)
    by_page_toks = collections.defaultdict(list)
    for folio, fnum, locus, toks in lines_z:
        by_page_toks[folio].extend(toks)
    by_page_pairs = collections.defaultdict(list)
    for pr in pairs_z:
        by_page_pairs[pr["folio"]].append(pr)
    disputed_folia = sorted({d["folio"] for d in
                             res["page_disagreements_old_vs_ivtff_vs_reeds"]})
    page_markers = {}
    for fnum in disputed_folia:
        for side in ("r", "v"):
            pg = "f%d%s" % (fnum, side)
            # rozkladaci stranky (95r1 apod.) patri k foliu 95
            cand = [k for k in by_page_toks if k == pg or k.startswith(pg)]
            toks, prs = [], []
            for k in cand:
                toks.extend(by_page_toks[k])
                prs.extend(by_page_pairs[k])
            if not toks:
                continue
            qo = sum(1 for t in toks if t.startswith("qo"))
            dy = sum(1 for t in toks if t.endswith("dy"))
            dy_pairs = [p for p in prs if p["prev"].endswith("dy")]
            qo_after_dy = (sum(1 for p in dy_pairs if p["next"].startswith("qo"))
                           / len(dy_pairs)) if dy_pairs else None
            page_markers[cand[0][1:] if len(cand) == 1 else pg[1:]] = {
                "n_tokens": len(toks), "n_pairs": len(prs),
                "qo_rate": round(qo / len(toks), 4),
                "dy_rate": round(dy / len(toks), 4),
                "p_qo_after_dy": round(qo_after_dy, 4) if qo_after_dy is not None else None,
                "n_dy_pairs": len(dy_pairs),
                "ivtff_L": labels["ZL3b"].get(cand[0][1:], {}).get("L"),
                "reeds_hand": reeds.get(cand[0][1:]),
                "old_label": "B" if is_B(fnum) else "A",
            }
    res["per_page_markers_disputed_ZL3b"] = page_markers
    # --- markery: ktera folia vypadaji opacne nez jejich IVTFF znacka
    m = res["per_folio_markers"]["ZL3b"]
    lab_fol = {}
    for fnum, d in m.items():
        ls = {v for v in d["ivtff_L"].values() if v}
        lab_fol[fnum] = ls.pop() if len(ls) == 1 else None
    for grp in ("A", "B"):
        fs = [f for f, l in lab_fol.items() if l == grp]
        res.setdefault("marker_medians_ZL3b", {})[grp] = {
            "n_folia": len(fs),
            "qo_rate_median": round(float(np.median([m[f]["qo_rate"] for f in fs])), 4),
            "dy_rate_median": round(float(np.median([m[f]["dy_rate"] for f in fs])), 4),
            "qo_rate_q1_q3": [round(float(np.percentile([m[f]["qo_rate"] for f in fs], q)), 4)
                              for q in (25, 75)],
            "dy_rate_q1_q3": [round(float(np.percentile([m[f]["dy_rate"] for f in fs], q)), 4)
                              for q in (25, 75)],
        }
    med = res["marker_medians_ZL3b"]
    opposite = []
    for fnum, d in m.items():
        g = lab_fol.get(fnum)
        if not g:
            continue
        other = "B" if g == "A" else "A"
        qo_closer_other = (abs(d["qo_rate"] - med[other]["qo_rate_median"])
                           < abs(d["qo_rate"] - med[g]["qo_rate_median"]))
        dy_closer_other = (abs(d["dy_rate"] - med[other]["dy_rate_median"])
                           < abs(d["dy_rate"] - med[g]["dy_rate_median"]))
        if qo_closer_other and dy_closer_other:
            opposite.append({"folio": fnum, "ivtff_label": g,
                             "qo_rate": d["qo_rate"], "dy_rate": d["dy_rate"],
                             "qo_median_own": med[g]["qo_rate_median"],
                             "qo_median_other": med[other]["qo_rate_median"],
                             "dy_median_own": med[g]["dy_rate_median"],
                             "dy_median_other": med[other]["dy_rate_median"],
                             "old_label": d["old_label"]})
    res["marker_opposite_folia_ZL3b"] = opposite
    # --- stejny flag podle STRANKY (folio 57 michalo 57r a 57v)
    page_med = {}
    for grp in ("A", "B"):
        pgs = [p for p, v in labels["ZL3b"].items() if v["L"] == grp]
        qos, dys = [], []
        for p in pgs:
            tk = by_page_toks.get("f" + p, [])
            if not tk:
                continue
            qos.append(sum(1 for t in tk if t.startswith("qo")) / len(tk))
            dys.append(sum(1 for t in tk if t.endswith("dy")) / len(tk))
        page_med[grp] = {"n_pages": len(qos),
                         "qo_rate_median": round(float(np.median(qos)), 4),
                         "dy_rate_median": round(float(np.median(dys)), 4)}
    res["marker_medians_by_page_ZL3b"] = page_med
    page_opposite = []
    for p, v in labels["ZL3b"].items():
        g = v["L"]
        if not g:
            continue
        tk = by_page_toks.get("f" + p, [])
        if len(tk) < 50:
            continue
        qo = sum(1 for t in tk if t.startswith("qo")) / len(tk)
        dy = sum(1 for t in tk if t.endswith("dy")) / len(tk)
        other = "B" if g == "A" else "A"
        if (abs(qo - page_med[other]["qo_rate_median"])
                < abs(qo - page_med[g]["qo_rate_median"])
                and abs(dy - page_med[other]["dy_rate_median"])
                < abs(dy - page_med[g]["dy_rate_median"])):
            page_opposite.append({"page": p, "ivtff_label": g,
                                  "n_tokens": len(tk),
                                  "qo_rate": round(qo, 4), "dy_rate": round(dy, 4)})
    res["marker_opposite_pages_ZL3b"] = page_opposite
    return res


# ================================================================ (c) Cgm 38: konkretni koncovky
def cgm_pairs():
    """Stejny pipeline jako test_zkratky_historicke.py: zarovnani + spojeni
    slov delenych pres konec radku. Vraci (flat, pairs)."""
    dipl, order = cz.load_lines(os.path.join(VOY, "data-historicke", "F001_dipl_raw.txt"))
    anno, _ = cz.load_lines(os.path.join(VOY, "data-historicke", "F001_anno_raw.txt"))
    lines_units = {}
    for ref in order:
        lines_units[ref] = cz.align_line(dipl[ref].split(), anno[ref].split())
    n_dipl_tok = sum(len(dipl[r].split()) for r in order)
    n_anno_tok = sum(len(anno[r].split()) for r in order)

    def mid_counts(units_by_line, idx):
        c = collections.Counter()
        for v in units_by_line.values():
            for u in v[1:-1]:
                c[cz.norm(u[idx])] += 1
        return c
    mid_d, mid_a = mid_counts(lines_units, 0), mid_counts(lines_units, 1)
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
            flat.append({"ref": ref, "pos": pos, "line_len": len(units),
                         "dipl": d, "anno": a})
    by_line = collections.defaultdict(list)
    for u in flat:
        by_line[u["ref"]].append(u)
    pairs = []
    for ref, us in by_line.items():
        for p, n_ in zip(us, us[1:]):
            pairs.append({"ref": ref, "prev_dipl": p["dipl"], "next_dipl": n_["dipl"],
                          "prev_anno": p["anno"], "next_anno": n_["anno"]})
    info = {"n_lines": len(order), "n_dipl_whitespace_tokens": n_dipl_tok,
            "n_anno_whitespace_tokens": n_anno_tok,
            "n_units_aligned": len(flat), "n_pairs_within_line": len(pairs),
            "joined_marked": joined_marked, "joined_unmarked_fragment": joined_frag}
    return flat, pairs, info


def end_cat(tok):
    """Kategorie koncovky diplomatickeho tokenu:
    ('macron', pismeno) = posledni grafem nese macron (kombinujici U+0304
    na konci NFD tvaru, vcetne predkombinovanych a/e/i/o/u s macronem);
    ('sups', pismeno) = token konci na superscript s;
    ('us', pismeno) = token konci na ꝰ; ('plain', pismeno) = jinak.
    Pismeno je posledni zakladni pismeno (ſ->s, bez znacek)."""
    nfd = unicodedata.normalize("NFD", tok)
    letter = cz.last_letter(tok)
    if nfd.endswith("\u0304"):
        return ("macron", letter)
    if tok.endswith("ˢ"):
        return ("sups", letter)
    if tok.endswith("ꝰ"):
        return ("us", letter)
    return ("plain", letter)


def part_c():
    flat, pairs, info = cgm_pairs()
    res = {"info": info}
    # rozdeleni kategorii koncovek predchoziho tokenu
    cats = collections.Counter(end_cat(p["prev_dipl"]) for p in pairs)
    res["prev_end_categories_dipl"] = {"%s:%s" % k: v for k, v in sorted(cats.items())}
    # zakladni pismeno u sups-koncovek (kontrola, s cim se srovnava)
    res["sups_final_base_letters"] = dict(collections.Counter(
        end_cat(p["prev_dipl"])[1] for p in pairs
        if end_cat(p["prev_dipl"])[0] == "sups"))
    res["macron_final_letters"] = dict(collections.Counter(
        end_cat(p["prev_dipl"])[1] for p in pairs
        if end_cat(p["prev_dipl"])[0] == "macron"))
    res["anno_final_letters_prev"] = dict(collections.Counter(
        cz.last_letter(p["prev_anno"]) for p in pairs).most_common())

    def cat_of(p, kind):
        c = end_cat(p["prev_dipl"])
        if kind == "macron_all":
            return c[0] == "macron"
        if kind == "sups_all":
            return c[0] == "sups"
        if kind == "plain_all":
            return c[0] == "plain"
        if kind == "macron_n":
            return c == ("macron", "n")
        if kind.startswith("plain_"):
            return c == ("plain", kind.split("_", 1)[1])
        raise ValueError(kind)

    contrasts = [
        ("macron_all", "sups_all", "macron-final vs. sup-s-final (dipl)"),
        ("macron_n", "plain_n", "macron nad koncovym n vs. plain n (dipl)"),
        ("plain_n", "plain_r", "plain n vs. plain r (dipl)"),
        ("plain_n", "plain_t", "plain n vs. plain t (dipl)"),
        ("plain_n", "plain_m", "plain n vs. plain m (dipl)"),
        ("plain_r", "plain_t", "plain r vs. plain t (dipl)"),
        ("plain_r", "plain_s", "plain r vs. plain s (dipl)"),
        ("macron_all", "plain_all", "macron-final vs. plain (dipl)"),
        ("sups_all", "plain_d", "sup-s-final vs. plain d (dipl)"),
    ]
    res["contrasts"] = {}
    for k0, k1, label in contrasts:
        for layer in ("dipl", "anno"):
            sub = [(("X0" if cat_of(p, k0) else ("X1" if cat_of(p, k1) else None)),
                    cz.first_letter(p["next_%s" % layer]))
                   for p in pairs]
            sub = [(x, y) for x, y in sub if x is not None]
            if not sub:
                continue
            mi = mi_tvd_simple(sub)
            base = cz.perm_baseline(sub)  # globalni michani, 200x, seed 42
            tvd = cz.tvd_binary(sub, "X0", "X1")
            c0 = collections.Counter(y for x, y in sub if x == "X0")
            c1 = collections.Counter(y for x, y in sub if x == "X1")
            n0, n1 = sum(c0.values()), sum(c1.values())
            res["contrasts"]["%s_vs_%s_%s" % (k0, k1, layer)] = {
                "label": label, "layer_next_start": layer,
                "n0": n0, "n1": n1,
                "binary_mi_nats": round(mi, 4),
                "perm_mean": round(base["mean"], 4),
                "perm_sd": round(base["sd"], 4),
                "perm_max": round(base["max"], 4),
                "perm_p95": round(base["p95"], 4),
                "ratio_vs_perm": round(mi / base["mean"], 2) if base["mean"] else None,
                "tvd": round(tvd[0], 4) if tvd[0] is not None else None,
                "dist_X0_top": {k: round(v / n0, 3)
                                for k, v in c0.most_common(6)} if n0 else {},
                "dist_X1_top": {k: round(v / n1, 3)
                                for k, v in c1.most_common(6)} if n1 else {},
            }
    # ktera konkretni slova nesou kontrast plain n vs. plain m / plain r
    # (kontrola, zda jde o identitu nekolika frekventovanych slov)
    res["contrast_drivers"] = {}
    for k0, k1 in (("plain_n", "plain_m"), ("plain_n", "plain_r"),
                   ("plain_r", "plain_t")):
        for kk, kind in (("X0", k0), ("X1", k1)):
            c = collections.Counter(p["prev_dipl"] for p in pairs
                                    if cat_of(p, kind))
            res["contrast_drivers"]["%s_vs_%s_%s" % (k0, k1, kk)] = {
                "kind": kind, "n": sum(c.values()),
                "top_prev_words": [[w, n] for w, n in c.most_common(8)],
                "n_distinct_prev_words": len(c)}
    # anno final letters: primy analog voynichskeho r/l (rozepisene tvary)
    res["contrasts_anno_final_letters"] = {}
    for l0, l1 in (("n", "r"), ("n", "t"), ("n", "m"), ("r", "t")):
        sub = []
        for p in pairs:
            fl = cz.last_letter(p["prev_anno"])
            if fl == l0:
                sub.append(("X0", cz.first_letter(p["next_anno"])))
            elif fl == l1:
                sub.append(("X1", cz.first_letter(p["next_anno"])))
        mi = mi_tvd_simple(sub)
        base = cz.perm_baseline(sub)
        tvd = cz.tvd_binary(sub, "X0", "X1")
        c0 = collections.Counter(y for x, y in sub if x == "X0")
        c1 = collections.Counter(y for x, y in sub if x == "X1")
        n0, n1 = sum(c0.values()), sum(c1.values())
        res["contrasts_anno_final_letters"]["anno_%s_vs_%s" % (l0, l1)] = {
            "n0": n0, "n1": n1,
            "binary_mi_nats": round(mi, 4),
            "perm_mean": round(base["mean"], 4),
            "perm_max": round(base["max"], 4),
            "ratio_vs_perm": round(mi / base["mean"], 2) if base["mean"] else None,
            "tvd": round(tvd[0], 4) if tvd[0] is not None else None,
            "dist_X0_top": {k: round(v / n0, 3) for k, v in c0.most_common(6)} if n0 else {},
            "dist_X1_top": {k: round(v / n1, 3) for k, v in c1.most_common(6)} if n1 else {},
        }
    return res


def main():
    out = {"task": "Usek 4 - Kontrola dosavadnich dat (Voynich vs. Cgm 38)",
           "date": "2026-12-10", "seed": SEED, "nperm": NPERM,
           "sources": {
               "ref_details_page": "https://www.linguistics.ruhr-uni-bochum.de/ref/corpus/details.html",
               "ref_F001_dipl_pdf": "https://linguistics.ruhr-uni-bochum.de/ref/pub/texts/F001_dipl.pdf",
               "ref_F001_anno_pdf": "https://www.linguistics.rub.de/ref/pub/texts/F001_anno.pdf",
               "reeds_page_data": "https://ic.unicamp.br/~stolfi/voynich/Notes/040/reeds-page-data.txt",
               "voynich_nu_lang": "http://www.voynich.nu/extra/lang.html",
               "currier_1976": "Currier, P.: Some Notes and Observations, New Research on the Voynich Manuscript: Proceedings of a Seminar, 30 November 1976, Washington DC.",
           }}
    out["part_a_cgm_extent"] = part_a()
    out["part_b_currier"] = part_b()
    out["part_c_cgm_endings"] = part_c()
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("OK", OUT_JSON)
    print("A:", json.dumps(out["part_a_cgm_extent"]["dipl"], ensure_ascii=False, indent=1)[:1500])
    print("B disagreements:", len(out["part_b_currier"]["page_disagreements_old_vs_ivtff_vs_reeds"]))
    print("B marker-opposite:", out["part_b_currier"]["marker_opposite_folia_ZL3b"])
    print("B divisions ZL3b ALL:", out["part_b_currier"]["divisions"]["ZL3b"]["ALL"])
    for tag in ("ZL3b", "IT2a"):
        for d in ("old_range", "ivtff_L", "reeds_hand", "reeds_herbal"):
            for g in ("B", "A"):
                k = "%s_%s_all_endings" % (d, g)
                print(tag, k, out["part_b_currier"]["divisions"][tag][k])


if __name__ == "__main__":
    main()
