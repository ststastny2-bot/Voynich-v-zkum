#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Úsek 3 — Záhada hranice řádku (Voynich vs. Cgm 38).

Otázky (zadané předem, 10. 12. 2026):
 1. Je zeslabení vazby přes hranici řádku běžné ve středověkých
    rukopisech? Stejná metrika MI (koncovka -> začátek) uvnitř
    řádku vs. přes hranici, na Cgm 38 (dipl i anno) a na Voynichovi,
    s N, permutační baseline a intervaly nejistoty.
    Další rukopis: v ~/workspace/voynich/data-historicke/ žádný další
    není (jen Cgm 38, ReF F001) — Cgm 38 je tedy jediná kontrola.
 2. Běžný konec řádku vs. konec odstavce: Voynich — odstavce jsou
    v IVTFF vymezeny značkami <%> ... <$> v textu (ověřeno: 647
    odstavců v ZL3b, 647 začátků = 647 konců, 0 anomálií, žádný
    odstavec nepřechází přes folio). Cgm 38 — v ReF textu nejsou
    žádné značky odstavců (žádné ¶, prázdné řádky jsou jen záhlaví/
    zápatí stránek PDF) — netestuje se, přiznává se.
 3. Slábne vazba postupně už před koncem řádku? MI podle vzdálenosti
    páru od konce řádku (poslední 1., 2., 3. pár, ...) a podle
    relativní pozice páru v řádku (začátek / prostředek / konec),
    plus transfer-test (pravidlo natrénované daleko od konce řádku
    testované na párech u konce řádku a naopak).
 4. Rozdílná N uvnitř řádku vs. přes hranici: N, počet kategorií,
    přibližný plug-in bias (Kx-1)(Ky-1)/(2N), baseline při daném N
    a měřitelnost rozdílu pro každou kategorii.

Metrika (stejná jako v předchozích testech, aby byla čísla srovnatelná):
 - MI (poslední znak předchozího slova -> první znak následujícího
   slova), naty, plug-in odhad; u Voynicha ZL3b primární, IT2a replikace.
 - Permutační baseline: míchání následujících začátků UVNITŘ FOLIA,
   200 permutací, seed 42 (stejně jako v test_srovnani_voynich_cgm38.py).
   Pro malé podmnožiny přes hranici navíc globální permutace
   (míchání přes celou podmnožinu) jako citlivostní kontrola: při
   mnoha foliích s 1 párem je within-folio permutace téměř identita
   a baseline je vychýlená nahoru (konzervativní směr).
 - Bootstrap CI pro pozorovanou MI: resampling párů s vracením,
   1000 opakování (hlavní bloky), 500 (poziční podmnožiny), seed 123.
 - Millerova-Madowova korekce MI: MI_mm = MI - (Kx-1)(Ky-1)/(2N).
 - U malých N (hranice odstavce, N ~ 550) je plná MI s ~25x22
   kategoriemi neměřitelná (bias ~0,4 natu) — proto se tam navíc
   počítají nízko-dimenzionální fokusované míry: binární MI a TVD
   pro r/l (Voynich) resp. zkrácená/plná (Cgm), a u Voynicha
   -dy -> qo- (2x2, podíly s Wilsonovým 95% intervalem).

Parsování Voynicha: vlastní parser, který zachovává locus-kód a
značky <%> / <$> (test_karel_rl.parse je zahazuje). Čištění tokenů
je identické a je validováno proti test_karel_rl.parse (stejné
tokeny na každém lokusu). Cgm 38: extrakce a zarovnání převzaty
z test_srovnani_voynich_cgm38.cgm_pairs (stejný kód, stejná data,
vzorek 009ra-013ra, 693 řádků).

Výstup: hranice_radku.json + hranice-radku.md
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

from test_karel_rl import parse as karel_parse  # noqa: E402 (validace)
from test_karel_rl import B_FOLIOS  # noqa: E402
from test_srovnani_voynich_cgm38 import cgm_pairs  # noqa: E402
import test_zkratky_historicke as cz  # noqa: E402

SEED_PERM = 42
NPERM = 200
SEED_BOOT = 123
NBOOT_MAIN = 1000
NBOOT_SUB = 500
ALPHA = 0.1  # vyhlazování pro transfer-test
OUT_JSON = os.path.join(VOY, "hranice_radku.json")

LOCUS_RE = re.compile(r"<(f\d+[rv]\d*)\.(\d+),([^>]+)>")


# ------------------------------------------------------------------ Voynich
def parse_voynich(path):
    """Vrátí list řádků (dict) s locus-kódem, značkami <%>/<$> a tokeny.
    Čištění tokenů identické s test_karel_rl.parse."""
    lines = []
    for raw in open(path, encoding="utf-8", errors="ignore"):
        if not raw.startswith("<f"):
            continue
        m = LOCUS_RE.match(raw)
        if not m:
            continue  # záhlaví folia <f1r> apod. — není textový řádek
        folio, lineno, code = m.group(1), int(m.group(2)), m.group(3)
        fm = re.match(r"f(\d+)[rv]", folio)
        fnum = int(fm.group(1)) if fm else -1
        txt = raw.split(">", 1)[1] if ">" in raw else ""
        para_start = "<%>" in txt
        para_end = "<$>" in txt
        txt2 = re.sub(r"<[^>]*>", " ", txt)
        txt2 = re.sub(r"\{[^}]*\}", "", txt2)
        txt2 = re.sub(r"\[[^\]]*\]", "", txt2)
        txt2 = re.sub(r"@\d+;", "", txt2)
        txt2 = re.sub(r"[!%$,]", " ", txt2)
        parts = re.split(r"[.\s]+", txt2.strip())
        words = [p.strip().lower() for p in parts if p.strip()]
        clean = [w for w in words if re.fullmatch(r"[a-z]+", w)]
        lines.append({"folio": folio, "fnum": fnum, "lineno": lineno,
                      "code": code, "locus": f"{folio}.{lineno}",
                      "para_start": para_start, "para_end": para_end,
                      "tokens": clean,
                      "currier": "B" if fnum in B_FOLIOS else "A"})
    # odstavce: stavový automat <%> ... <$>
    para_id = None
    n_para = 0
    anomalies = []
    for ln in lines:
        if ln["para_start"]:
            if para_id is not None:
                anomalies.append(("new-start-while-open", ln["locus"]))
            n_para += 1
            para_id = n_para
        ln["para_id"] = para_id
        if ln["para_end"]:
            if para_id is None:
                anomalies.append(("end-without-open", ln["locus"]))
            para_id = None
    return lines, {"n_paragraphs": n_para, "anomalies": anomalies,
                   "n_text_lines": len(lines),
                   "n_lines_with_tokens": sum(1 for ln in lines if ln["tokens"]),
                   "n_empty_lines": sum(1 for ln in lines if not ln["tokens"])}


def validate_against_karel(lines, path):
    """Tokeny na každém lokusu se musí shodovat s test_karel_rl.parse."""
    ref = {loc: toks for _, _, loc, toks in karel_parse(path) if toks}
    mine = {ln["locus"]: ln["tokens"] for ln in lines if ln["tokens"]}
    common = sorted(set(ref) & set(mine))
    mism = [loc for loc in common if ref[loc] != mine[loc]]
    return {"n_common_loci": len(common), "n_mismatched_loci": len(mism),
            "mismatched_loci_sample": mism[:5],
            "n_loci_only_in_karel": len(set(ref) - set(mine)),
            "n_loci_only_in_mine": len(set(mine) - set(ref))}


def voynich_pairs(lines):
    """Páry uvnitř řádku a přes konec řádku (jen v rámci folia).
    Cross-line pár má kind: 'para_boundary' (prev řádek končí <$>
    a next řádek začíná <%>), 'ordinary' (oba řádky ve stejném
    odstavci), 'other' (ostatní: štítky, kruhový text, řádky mimo
    odstavce, proložené štítky uvnitř odstavce apod.)."""
    within = []
    cross = []
    cross_folio_para = 0  # odstavec končí na konci folia, další začíná na dalším
    prev = None  # předchozí neprázdný textový řádek
    for ln in lines:
        toks = ln["tokens"]
        for i in range(len(toks) - 1):
            within.append({"prev": toks[i], "next": toks[i + 1],
                           "folio": ln["folio"], "fnum": ln["fnum"],
                           "currier": ln["currier"], "locus": ln["locus"],
                           "line_len": len(toks), "prev_pos": i,
                           # vzdálenost od konce řádku: kolik tokenů je
                           # za následujícím slovem (0 = poslední pár)
                           "dist_from_end": len(toks) - (i + 1) - 1,
                           "rel_pos": (i / (len(toks) - 1)) if len(toks) > 1 else 0.0,
                           "para_id": ln["para_id"]})
        if prev is not None and prev["tokens"] and toks:
            if prev["folio"] == ln["folio"]:
                if prev["para_end"] and ln["para_start"]:
                    kind = "para_boundary"
                elif (prev["para_id"] is not None
                        and prev["para_id"] == ln["para_id"]):
                    kind = "ordinary"
                else:
                    kind = "other"
                cross.append({"prev": prev["tokens"][-1], "next": toks[0],
                              "folio": ln["folio"], "fnum": ln["fnum"],
                              "currier": ln["currier"],
                              "prev_locus": prev["locus"], "locus": ln["locus"],
                              "kind": kind,
                              "prev_para_end": prev["para_end"],
                              "next_para_start": ln["para_start"]})
            else:
                if prev["para_end"] and ln["para_start"]:
                    cross_folio_para += 1
        # Stejně jako v test_karel_rl.build_pairs: předchozí řádek se
        # posouvá na KAŽDÝ číslovaný řádek, i prázdný (po čištění bez
        # tokenů) — pár přes prázdný řádek se pak netvoří. Bez toho by
        # N přes hranici vyšlo o 18 vyšší než v předchozích testech.
        prev = ln
    return within, cross, {"cross_folio_paragraph_boundaries": cross_folio_para}


# ------------------------------------------------------------------ metriky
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
    xs = sorted(set(a for a, _ in pairs_xy))
    ys = sorted(set(b for _, b in pairs_xy))
    xi = {v: i for i, v in enumerate(xs)}
    yi = {v: i for i, v in enumerate(ys)}
    x = np.array([xi[a] for a, _ in pairs_xy], dtype=np.int64)
    y = np.array([yi[b] for _, b in pairs_xy], dtype=np.int64)
    return x, y, len(xs), len(ys)


def perm_baseline(x, y, kx, ky, folios, reps=NPERM, seed=SEED_PERM,
                  within_folio=True):
    """Baseline mícháním y (uvnitř folia, nebo globálně). Vrací
    mean/sd/max/p95 a p-hodnotu (podíl permutací >= pozorované MI)."""
    rng = np.random.default_rng(seed)
    obs = mi_codes(x, y, kx, ky)
    fol = np.array(folios)
    if within_folio:
        uniq, inv = np.unique(fol, return_inverse=True)
        groups = [np.where(inv == g)[0] for g in range(len(uniq))]
    else:
        groups = [np.arange(len(x))]
    vals = []
    y_perm = y.copy()
    for _ in range(reps):
        for idx in groups:
            if len(idx) > 1:
                y_perm[idx] = y[idx][rng.permutation(len(idx))]
        vals.append(mi_codes(x, y_perm, kx, ky))
    vals = np.array(vals)
    return {"mean": float(vals.mean()), "sd": float(vals.std()),
            "max": float(vals.max()), "p95": float(np.percentile(vals, 95)),
            "p_value": float((1 + int(np.sum(vals >= obs))) / (1 + reps)),
            "n_singleton_folio_groups": (int(sum(1 for g in groups if len(g) == 1))
                                         if within_folio else 0),
            "n_folio_groups": len(groups) if within_folio else 1}


def bootstrap_mi(x, y, kx, ky, reps, seed=SEED_BOOT):
    rng = np.random.default_rng(seed)
    n = len(x)
    vals = []
    for _ in range(reps):
        idx = rng.integers(0, n, size=n)
        vals.append(mi_codes(x[idx], y[idx], kx, ky))
    vals = np.array(vals)
    return {"mean": float(vals.mean()), "sd": float(vals.std()),
            "ci_low": float(np.percentile(vals, 2.5)),
            "ci_high": float(np.percentile(vals, 97.5))}


def mi_block(pairs_xy, folios, nboot=NBOOT_MAIN, label=""):
    """MI + within-folio baseline + globální baseline + bootstrap CI
    + Miller-Madow korekce. pairs_xy: list (x, y); folios: list."""
    x, y, kx, ky = encode(pairs_xy)
    mi = mi_codes(x, y, kx, ky)
    n = len(pairs_xy)
    base_w = perm_baseline(x, y, kx, ky, folios, within_folio=True)
    base_g = perm_baseline(x, y, kx, ky, folios, within_folio=False)
    boot = bootstrap_mi(x, y, kx, ky, reps=nboot)
    bias_approx = ((kx - 1) * (ky - 1)) / (2 * n) if n else None
    # Percentilový bootstrap CI je u plug-in MI NEPLATNÝ: bootstrapové
    # repliky mají systematicky vyšší MI než pozorovaná hodnota (posun
    # roste s počtem kategorií a klesajícím N; u Cgm přes hranici je
    # posun ~+0,08 natu). Primární interval je proto Waldův, centrovaný
    # na pozorovanou MI, s SE = bootstrapová směrodatná odchylka.
    # Percentilový interval je uložen jen pro dokumentaci posunu.
    se = boot["sd"]
    return {"label": label, "mi_nats": round(mi, 4), "n": n,
            "n_x_cats": kx, "n_y_cats": ky,
            "plug_in_bias_approx_nats": (round(bias_approx, 4)
                                         if bias_approx is not None else None),
            "miller_madow_mi": (round(mi - bias_approx, 4)
                                if bias_approx is not None else None),
            "perm_within_folio_mean": round(base_w["mean"], 4),
            "perm_within_folio_sd": round(base_w["sd"], 4),
            "perm_within_folio_p95": round(base_w["p95"], 4),
            "perm_within_folio_max": round(base_w["max"], 4),
            "perm_within_folio_p": round(base_w["p_value"], 4),
            "perm_within_folio_n_singleton_groups":
                base_w["n_singleton_folio_groups"],
            "perm_global_mean": round(base_g["mean"], 4),
            "perm_global_sd": round(base_g["sd"], 4),
            "perm_global_p95": round(base_g["p95"], 4),
            "perm_global_p": round(base_g["p_value"], 4),
            "excess_over_within_folio_perm": round(mi - base_w["mean"], 4),
            "excess_over_global_perm": round(mi - base_g["mean"], 4),
            "ratio_vs_within_folio_perm":
                round(mi / base_w["mean"], 2) if base_w["mean"] else None,
            "bootstrap_mean": round(boot["mean"], 4),
            "bootstrap_sd": round(boot["sd"], 4),
            "bootstrap_se": round(se, 4),
            "bootstrap_ci95_low": round(mi - 1.96 * se, 4),
            "bootstrap_ci95_high": round(mi + 1.96 * se, 4),
            "bootstrap_percentile_ci95_low": round(boot["ci_low"], 4),
            "bootstrap_percentile_ci95_high": round(boot["ci_high"], 4)}


def null_tvd(dist, n0, n1, reps=2000, seed=7):
    """TVD očekávané čistě náhodou: dva výběry ze stejného marginálního
    rozdělení (multinomické tahy), tj. nulový model pro TVD bez
    baseline. TVD bez této kontroly při malém N hrubě klame."""
    rng = np.random.default_rng(seed)
    cats = sorted(dist)
    p = np.array([dist[c] for c in cats], dtype=float)
    p /= p.sum()
    vals = []
    for _ in range(reps):
        a = rng.multinomial(n0, p) / n0
        b = rng.multinomial(n1, p) / n1
        vals.append(float(0.5 * np.abs(a - b).sum()))
    vals = np.array(vals)
    return {"null_mean": round(float(vals.mean()), 4),
            "null_p95": round(float(np.percentile(vals, 95)), 4),
            "null_max": round(float(vals.max()), 4),
            "reps": reps, "seed": seed}


def wilson(k, n, z=1.96):
    """Wilsonův 95% interval pro podíl k/n."""
    if n == 0:
        return {"p": None, "ci_low": None, "ci_high": None, "n": 0, "k": 0}
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return {"p": round(p, 4), "ci_low": round(max(0.0, (c - m) / d), 4),
            "ci_high": round(min(1.0, (c + m) / d), 4), "n": n, "k": k}


def tvd_pairs(pairs_xy, x0, x1):
    c0 = collections.Counter(y for x, y in pairs_xy if x == x0)
    c1 = collections.Counter(y for x, y in pairs_xy if x == x1)
    keys = set(c0) | set(c1)
    n0, n1 = sum(c0.values()), sum(c1.values())
    if n0 == 0 or n1 == 0:
        return {"tvd": None, "n0": n0, "n1": n1}
    tv = 0.5 * sum(abs(c0[k] / n0 - c1[k] / n1) for k in keys)
    return {"tvd": round(tv, 4), "n0": n0, "n1": n1}


def transfer_delta_ll(train_xy, test_xy, alpha=ALPHA):
    """Δ log-likelihood na pár: podmíněný model P(y|x) z tréninku
    vs. marginální model; vyhlazování add-alpha. Vrací i SE z
    rozptylu per-párových rozdílů."""
    if not train_xy or not test_xy:
        return {"delta_loglik_per_pair": None, "n_train": len(train_xy),
                "n_test": len(test_xy)}
    ycats = sorted(set(y for _, y in train_xy))
    K = len(ycats)
    cxy = collections.Counter(train_xy)
    cx = collections.Counter(x for x, _ in train_xy)
    cy = collections.Counter(y for _, y in train_xy)
    n_tr = len(train_xy)
    diffs = []
    for x, y in test_xy:
        p_c = (cxy[(x, y)] + alpha) / (cx[x] + alpha * K)
        p_m = (cy[y] + alpha) / (n_tr + alpha * K)
        diffs.append(math.log(p_c) - math.log(p_m))
    diffs = np.array(diffs)
    mean = float(diffs.mean())
    se = float(diffs.std(ddof=1) / math.sqrt(len(diffs))) if len(diffs) > 1 else 0.0
    return {"delta_loglik_per_pair": round(mean, 4),
            "se": round(se, 4),
            "ci95_low": round(mean - 1.96 * se, 4),
            "ci95_high": round(mean + 1.96 * se, 4),
            "n_train": n_tr, "n_test": len(test_xy)}


# ------------------------------------------------------------------ Voynich
def voynich_xy(pairs):
    return [(p["prev"][-1], p["next"][0]) for p in pairs]


def voynich_analyse(lines, within, cross, cross_info, name, para_info):
    out = {"transcription": name, "paragraphs": para_info,
           "cross_folio_paragraph_boundaries_excluded":
               cross_info["cross_folio_paragraph_boundaries"],
           "n_pairs_within_line": len(within),
           "n_pairs_cross_line_all": len(cross)}
    fol_w = [p["folio"] for p in within]
    fol_c = [p["folio"] for p in cross]

    # --- úkol 1: uvnitř vs. přes hranici (replikace §6 srovnání)
    out["mi_within_line_ALL"] = mi_block(voynich_xy(within), fol_w,
                                         label="uvnitř řádku, vše")
    for cur in ("B", "A"):
        sub = [p for p in within if p["currier"] == cur]
        out[f"mi_within_line_{cur}"] = mi_block(
            voynich_xy(sub), [p["folio"] for p in sub], label=f"uvnitř řádku, {cur}")
    out["mi_cross_line_ALL"] = mi_block(voynich_xy(cross), fol_c,
                                        label="přes konec řádku, vše")
    for cur in ("B", "A"):
        sub = [p for p in cross if p["currier"] == cur]
        out[f"mi_cross_line_{cur}"] = mi_block(
            voynich_xy(sub), [p["folio"] for p in sub], label=f"přes konec řádku, {cur}")
    # kontrola specificity: jiné směry asociace uvnitř vs. přes hranici
    for label_xy, fn in [
            ("prev_init_to_next_init", lambda p: (p["prev"][0], p["next"][0])),
            ("prev_end_to_next_end", lambda p: (p["prev"][-1], p["next"][-1]))]:
        out[f"mi_within_line_{label_xy}"] = mi_block(
            [fn(p) for p in within], fol_w, label=f"uvnitř, {label_xy}")
        out[f"mi_cross_line_{label_xy}"] = mi_block(
            [fn(p) for p in cross], fol_c, label=f"přes řádek, {label_xy}")

    # --- úkol 2: konec odstavce vs. běžný konec řádku
    kinds = {}
    for kind in ("para_boundary", "ordinary", "other"):
        sub = [p for p in cross if p["kind"] == kind]
        kinds[kind] = sub
        out[f"n_cross_line_{kind}"] = len(sub)
        out[f"mi_cross_line_{kind}"] = mi_block(
            voynich_xy(sub), [p["folio"] for p in sub], nboot=NBOOT_MAIN,
            label=f"přes řádek, {kind}")
        # fokusované nízko-dimenzionální míry (měřitelné i při N~550)
        rl = [(x, y) for x, y in voynich_xy(sub) if x in ("r", "l")]
        out[f"mi_cross_line_{kind}_rl_only"] = mi_block(
            rl, [p["folio"] for p, (x, y) in zip(sub, voynich_xy(sub))
                 if x in ("r", "l")], nboot=NBOOT_SUB,
            label=f"přes řádek {kind}, jen r/l")
        out[f"tvd_cross_line_{kind}_r_vs_l"] = tvd_pairs(voynich_xy(sub), "r", "l")
        # -dy -> qo- (2x2)
        dy = [p for p in sub if p["prev"].endswith("dy")]
        ndy = [p for p in sub if not p["prev"].endswith("dy")]
        out[f"dy_qo_cross_line_{kind}"] = {
            "p_qo_after_dy": wilson(sum(1 for p in dy if p["next"].startswith("qo")),
                                    len(dy)),
            "p_qo_after_not_dy": wilson(sum(1 for p in ndy if p["next"].startswith("qo")),
                                        len(ndy)),
            "n_dy": len(dy), "n_not_dy": len(ndy)}
    # stejné fokusované míry uvnitř řádku (referenční úroveň)
    rl_w = [(x, y) for x, y in voynich_xy(within) if x in ("r", "l")]
    out["mi_within_line_rl_only"] = mi_block(
        rl_w, [p["folio"] for p, (x, y) in zip(within, voynich_xy(within))
               if x in ("r", "l")], nboot=NBOOT_SUB, label="uvnitř řádku, jen r/l")
    out["tvd_within_line_r_vs_l"] = tvd_pairs(voynich_xy(within), "r", "l")
    # nulový model pro TVD (marginální rozdělení začátků uvnitř řádku)
    marg_next = collections.Counter(y for _, y in voynich_xy(within))
    tot_m = sum(marg_next.values())
    marg_dist = {k: v / tot_m for k, v in marg_next.items()}
    out["null_tvd_within_line_r_vs_l"] = null_tvd(
        marg_dist, out["tvd_within_line_r_vs_l"]["n0"],
        out["tvd_within_line_r_vs_l"]["n1"])
    for kind in ("para_boundary", "ordinary", "other"):
        t = out[f"tvd_cross_line_{kind}_r_vs_l"]
        out[f"null_tvd_cross_line_{kind}_r_vs_l"] = null_tvd(
            marg_dist, t["n0"], t["n1"])
    dy_w = [p for p in within if p["prev"].endswith("dy")]
    ndy_w = [p for p in within if not p["prev"].endswith("dy")]
    out["dy_qo_within_line"] = {
        "p_qo_after_dy": wilson(sum(1 for p in dy_w if p["next"].startswith("qo")),
                                len(dy_w)),
        "p_qo_after_not_dy": wilson(sum(1 for p in ndy_w if p["next"].startswith("qo")),
                                    len(ndy_w)),
        "n_dy": len(dy_w), "n_not_dy": len(ndy_w)}
    # marginální kontrola: čím se liší první slovo odstavce od prvního
    # slova běžného řádku a poslední slovo odstavce od posledního slova
    # běžného řádku (vysvětluje část poklesu přes hranici?)
    first_para = collections.Counter()
    first_ord = collections.Counter()
    last_para = collections.Counter()
    last_ord = collections.Counter()
    for ln in lines:
        if not ln["tokens"]:
            continue
        if ln["para_start"]:
            first_para[ln["tokens"][0][0]] += 1
        elif ln["para_id"] is not None:
            first_ord[ln["tokens"][0][0]] += 1
        if ln["para_end"]:
            last_para[ln["tokens"][-1][-1]] += 1
        elif ln["para_id"] is not None:
            last_ord[ln["tokens"][-1][-1]] += 1
    def _dist(c):
        n = sum(c.values())
        return {k: round(v / n, 4) for k, v in c.most_common()} if n else {}
    out["marginals_line_edges"] = {
        "first_word_init_para_start_lines": {"n": sum(first_para.values()),
                                             "dist": _dist(first_para)},
        "first_word_init_other_para_lines": {"n": sum(first_ord.values()),
                                             "dist": _dist(first_ord)},
        "last_word_end_para_end_lines": {"n": sum(last_para.values()),
                                         "dist": _dist(last_para)},
        "last_word_end_other_para_lines": {"n": sum(last_ord.values()),
                                           "dist": _dist(last_ord)}}

    # --- úkol 3: gradient před koncem řádku
    grad = {}
    # (a) podle vzdálenosti od konce řádku d = 0,1,2,3,4+
    for d_label, sel in [
            ("d0_last_pair", lambda p: p["dist_from_end"] == 0),
            ("d1", lambda p: p["dist_from_end"] == 1),
            ("d2", lambda p: p["dist_from_end"] == 2),
            ("d3", lambda p: p["dist_from_end"] == 3),
            ("d4plus", lambda p: p["dist_from_end"] >= 4)]:
        sub = [p for p in within if sel(p)]
        grad[d_label] = mi_block(voynich_xy(sub), [p["folio"] for p in sub],
                                 nboot=NBOOT_SUB,
                                 label=f"uvnitř řádku, vzdálenost {d_label}")
        grad[d_label]["n_lines_contributing"] = len(
            set(p["locus"] for p in sub))
    # (b) podle relativní pozice páru v řádku (třetiny)
    for t_label, sel in [
            ("third_start", lambda p: p["rel_pos"] < 1 / 3),
            ("third_middle", lambda p: 1 / 3 <= p["rel_pos"] < 2 / 3),
            ("third_end", lambda p: p["rel_pos"] >= 2 / 3)]:
        sub = [p for p in within if sel(p)]
        grad[t_label] = mi_block(voynich_xy(sub), [p["folio"] for p in sub],
                                 nboot=NBOOT_SUB,
                                 label=f"uvnitř řádku, třetina {t_label}")
        grad[t_label]["n_lines_contributing"] = len(
            set(p["locus"] for p in sub))
    # (c) první pár řádku (předchozí slovo je první slovo řádku) vs. zbytek
    for f_label, sel in [
            ("first_pair_prev_is_line_first",
             lambda p: p["prev_pos"] == 0),
            ("not_first_pair", lambda p: p["prev_pos"] > 0)]:
        sub = [p for p in within if sel(p)]
        grad[f_label] = mi_block(voynich_xy(sub), [p["folio"] for p in sub],
                                 nboot=NBOOT_SUB, label=f"uvnitř řádku, {f_label}")
        grad[f_label]["n_lines_contributing"] = len(
            set(p["locus"] for p in sub))
    out["gradient_within_line"] = grad
    # (d) transfer-test: pravidlo z páru daleko od konce (d>=3) testované
    # na párech u konce (d=0,1,2) a naopak; a z uvnitř řádku na přes řádek
    far = [p for p in within if p["dist_from_end"] >= 3]
    near0 = [p for p in within if p["dist_from_end"] == 0]
    near12 = [p for p in within if p["dist_from_end"] in (1, 2)]
    out["transfer_gradient"] = {
        "train_far_d3plus_test_d0": transfer_delta_ll(
            voynich_xy(far), voynich_xy(near0)),
        "train_far_d3plus_test_d1_d2": transfer_delta_ll(
            voynich_xy(far), voynich_xy(near12)),
        "train_d0_test_far_d3plus": transfer_delta_ll(
            voynich_xy(near0), voynich_xy(far)),
        "train_within_line_test_cross_line_ordinary": transfer_delta_ll(
            voynich_xy(within),
            voynich_xy([p for p in cross if p["kind"] == "ordinary"])),
        "train_within_line_test_cross_line_para_boundary": transfer_delta_ll(
            voynich_xy(within),
            voynich_xy([p for p in cross if p["kind"] == "para_boundary"])),
        "train_within_line_test_cross_line_all": transfer_delta_ll(
            voynich_xy(within), voynich_xy(cross)),
    }
    return out


# ------------------------------------------------------------------ Cgm 38
def cgm_analyse(pairs, cross, info):
    out = {"source": "BSB Cgm 38, ReF F001, vzorek 009ra-013ra (693 radku)",
           "n_pairs_within_line": len(pairs), "n_pairs_cross_line": len(cross),
           "n_folios": info["n_folios"], "n_lines": info["n_lines"],
           "n_units_aligned": info["n_units"],
           "joined_across_line": {"marked": info["joined_marked"],
                                  "unmarked_fragment": info["joined_frag"]},
           "paragraph_note": "V ReF textu nejsou zadne znacky odstavcu "
                             "(zadne ¶, zadne prazdne radky jako oddelovac; "
                             "prazdne radky v extrahovanem txt jsou jen "
                             "zahlavi/zapati stranek PDF) a jen jediny radek "
                             "zacina velkym pismenem (009ra,01). Pozice "
                             "v odstavci se proto z techto dat neda testovat."}

    def xy(ps, layer):
        return [(cz.last_letter(p[f"prev_{layer}"]),
                 cz.first_letter(p[f"next_{layer}"])) for p in ps]

    for layer in ("dipl", "anno"):
        fol_w = [p["folio"] for p in pairs]
        fol_c = [p["folio"] for p in cross]
        out[f"mi_within_line_{layer}"] = mi_block(
            xy(pairs, layer), fol_w, label=f"uvnitř řádku, {layer}")
        out[f"mi_cross_line_{layer}"] = mi_block(
            xy(cross, layer), fol_c, label=f"přes konec řádku, {layer}")
        # kontrola specificity: jiné směry asociace
        out[f"mi_within_line_prev_init_to_next_init_{layer}"] = mi_block(
            [(cz.first_letter(p[f"prev_{layer}"]),
              cz.first_letter(p[f"next_{layer}"])) for p in pairs],
            fol_w, label=f"uvnitř, prev-init->next-init, {layer}")
        out[f"mi_cross_line_prev_init_to_next_init_{layer}"] = mi_block(
            [(cz.first_letter(p[f"prev_{layer}"]),
              cz.first_letter(p[f"next_{layer}"])) for p in cross],
            fol_c, label=f"přes řádek, prev-init->next-init, {layer}")
        out[f"mi_within_line_prev_end_to_next_end_{layer}"] = mi_block(
            [(cz.last_letter(p[f"prev_{layer}"]),
              cz.last_letter(p[f"next_{layer}"])) for p in pairs],
            fol_w, label=f"uvnitř, prev-end->next-end, {layer}")
        out[f"mi_cross_line_prev_end_to_next_end_{layer}"] = mi_block(
            [(cz.last_letter(p[f"prev_{layer}"]),
              cz.last_letter(p[f"next_{layer}"])) for p in cross],
            fol_c, label=f"přes řádek, prev-end->next-end, {layer}")
        # fokusované míry: zkrácená vs. plná koncovka (binární)
        flag_xy = [(("abbr" if p["prev_abbr"] else "full"),
                    cz.first_letter(p[f"next_{layer}"])) for p in pairs]
        out[f"tvd_within_line_abbr_vs_full_{layer}"] = tvd_pairs(
            flag_xy, "abbr", "full")
        flag_c = [(("abbr" if p["prev_abbr"] else "full"),
                   cz.first_letter(p[f"next_{layer}"])) for p in cross]
        out[f"tvd_cross_line_abbr_vs_full_{layer}"] = tvd_pairs(
            flag_c, "abbr", "full")
        # nulový model pro TVD (marginální rozdělení začátků uvnitř řádku)
        marg_next = collections.Counter(
            cz.first_letter(p[f"next_{layer}"]) for p in pairs)
        tot_m = sum(marg_next.values())
        marg_dist = {k: v / tot_m for k, v in marg_next.items()}
        out[f"null_tvd_within_line_abbr_vs_full_{layer}"] = null_tvd(
            marg_dist, out[f"tvd_within_line_abbr_vs_full_{layer}"]["n0"],
            out[f"tvd_within_line_abbr_vs_full_{layer}"]["n1"])
        out[f"null_tvd_cross_line_abbr_vs_full_{layer}"] = null_tvd(
            marg_dist, out[f"tvd_cross_line_abbr_vs_full_{layer}"]["n0"],
            out[f"tvd_cross_line_abbr_vs_full_{layer}"]["n1"])
        # gradient před koncem řádku (dist_from_end z prev_pos/line_len)
        grad = {}
        for d_label, sel in [
                ("d0_last_pair", lambda p: p["line_len"] - p["prev_pos"] - 2 == 0),
                ("d1", lambda p: p["line_len"] - p["prev_pos"] - 2 == 1),
                ("d2", lambda p: p["line_len"] - p["prev_pos"] - 2 == 2),
                ("d3", lambda p: p["line_len"] - p["prev_pos"] - 2 == 3),
                ("d4plus", lambda p: p["line_len"] - p["prev_pos"] - 2 >= 4)]:
            sub = [p for p in pairs if sel(p)]
            grad[d_label] = mi_block(xy(sub, layer),
                                     [p["folio"] for p in sub],
                                     nboot=NBOOT_SUB,
                                     label=f"uvnitř řádku, vzdálenost {d_label}, {layer}")
            grad[d_label]["n_lines_contributing"] = len(
                set(p["ref"] for p in sub))
        for t_label, sel in [
                ("third_start", lambda p: p["prev_pos"] / max(1, p["line_len"] - 1) < 1 / 3),
                ("third_middle", lambda p: 1 / 3 <= p["prev_pos"] / max(1, p["line_len"] - 1) < 2 / 3),
                ("third_end", lambda p: p["prev_pos"] / max(1, p["line_len"] - 1) >= 2 / 3)]:
            sub = [p for p in pairs if sel(p)]
            grad[t_label] = mi_block(xy(sub, layer),
                                     [p["folio"] for p in sub],
                                     nboot=NBOOT_SUB,
                                     label=f"uvnitř řádku, třetina {t_label}, {layer}")
            grad[t_label]["n_lines_contributing"] = len(
                set(p["ref"] for p in sub))
        out[f"gradient_within_line_{layer}"] = grad
        far = [p for p in pairs if p["line_len"] - p["prev_pos"] - 2 >= 3]
        near0 = [p for p in pairs if p["line_len"] - p["prev_pos"] - 2 == 0]
        near12 = [p for p in pairs if p["line_len"] - p["prev_pos"] - 2 in (1, 2)]
        out[f"transfer_gradient_{layer}"] = {
            "train_far_d3plus_test_d0": transfer_delta_ll(
                xy(far, layer), xy(near0, layer)),
            "train_far_d3plus_test_d1_d2": transfer_delta_ll(
                xy(far, layer), xy(near12, layer)),
            "train_d0_test_far_d3plus": transfer_delta_ll(
                xy(near0, layer), xy(far, layer)),
            "train_within_line_test_cross_line": transfer_delta_ll(
                xy(pairs, layer), xy(cross, layer)),
        }
    return out


# ------------------------------------------------------------------ main
def main():
    res = {"protocol": "Usek 3 — hranice radku. MI (posledni znak -> prvni "
                       "znak), permutacni baseline michanim uvnitr folia, "
                       f"{NPERM} permutaci, seed {SEED_PERM}; bootstrap CI "
                       f"seed {SEED_BOOT} ({NBOOT_MAIN} hlavni bloky, "
                       f"{NBOOT_SUB} podmnoziny); transfer-test alpha={ALPHA}.",
           "seed_perm": SEED_PERM, "nperm": NPERM, "seed_boot": SEED_BOOT,
           "nboot_main": NBOOT_MAIN, "nboot_sub": NBOOT_SUB,
           "heldout_alpha": ALPHA,
           "note_other_manuscript": "Dalsi rukopis (usek 1) neni v "
           "~/workspace/voynich/data-historicke/ k dispozici — je tam jen "
           "Cgm 38 (ReF F001). Cgm 38 je proto jedina historicka kontrola."}
    for name, fname in [("ZL3b", "ZL3b-n.txt"), ("IT2a", "IT2a-n.txt")]:
        path = os.path.join(VOY, "data", fname)
        lines, para_info = parse_voynich(path)
        val = validate_against_karel(lines, path)
        within, cross, cross_info = voynich_pairs(lines)
        res[f"voynich_{name}"] = voynich_analyse(
            lines, within, cross, cross_info, name, para_info)
        res[f"voynich_{name}"]["parser_validation_vs_test_karel_rl"] = val
        print(f"Voynich {name}: odstavcu={para_info['n_paragraphs']} "
              f"anomalie={para_info['anomalies']} validace={val} "
              f"within N={len(within)} cross N={len(cross)} "
              f"cross-folio-para={cross_info['cross_folio_paragraph_boundaries']}")
    pairs, cross, info = cgm_pairs()
    res["cgm38"] = cgm_analyse(pairs, cross, info)
    print(f"Cgm 38: within N={len(pairs)} cross N={len(cross)}")
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("ulozeno", OUT_JSON)
    for k in ("voynich_ZL3b", "voynich_IT2a"):
        r = res[k]
        for key in ("mi_within_line_ALL", "mi_cross_line_ALL",
                    "mi_cross_line_para_boundary", "mi_cross_line_ordinary"):
            m = r[key]
            print(f"{k} {key}: MI={m['mi_nats']} CI[{m['bootstrap_ci95_low']},"
                  f"{m['bootstrap_ci95_high']}] base={m['perm_within_folio_mean']}"
                  f"±{m['perm_within_folio_sd']} excess={m['excess_over_within_folio_perm']} "
                  f"N={m['n']}")
    for layer in ("dipl", "anno"):
        m = res["cgm38"][f"mi_cross_line_{layer}"]
        print(f"Cgm38 cross {layer}: MI={m['mi_nats']} "
              f"CI[{m['bootstrap_ci95_low']},{m['bootstrap_ci95_high']}] "
              f"base={m['perm_within_folio_mean']}±{m['perm_within_folio_sd']} "
              f"excess={m['excess_over_within_folio_perm']} N={m['n']}")


if __name__ == "__main__":
    main()
