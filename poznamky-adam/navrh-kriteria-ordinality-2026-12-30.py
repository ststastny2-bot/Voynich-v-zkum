#!/usr/bin/env python3
"""Syntetické kontroly pro návrh citlivějšího kritéria ordinality i/e — #12.

Pouze syntetická data; žádný inferenční běh na Voynichovi; 80 folií nedotčeno.
Počty (n1,n2,n3) na rámec jsou přesné počty z auditu proveditelnosti
(poznamky-adam/audit-proveditelnosti-ordinality-2026-12-30.md, §2, ZL3b).
Délky v rámci jsou pevný design; generuje se jen binární kontextový rys X
a pozice v řádku.

Scénáře (P(X=1 | délka 1/2/3), resp. H-P):
  H-0  nulový:        (0.50, 0.50, 0.50)
  H-O  ordinální silný/střední/slabý: (0.35,0.50,0.65)/(0.40,0.50,0.60)/(0.45,0.50,0.55)
  H-C  neordinální (kategorie): (0.35, 0.65, 0.50)
  H-P  poziční: délka i X závisí jen na pozici (konec řádku), ne na sobě

Kritérium (návrh):
  T_mono = max(min(p2-p1, p3-p2), min(p1-p2, p2-p3)) — monotónnost včetně středu,
  směr volný. Kalibrace permutací délek uvnitř rámce (T_pool), resp. uvnitř
  buňky rámec × pozice (T_strat). Pozičně stratifikovaná verze váží T_mono
  podle velikosti poziční vrstvy.
Verdikt „ordinální" v pilotu: p <= 0.05.

Autor: Adam, 30. 12. 2026. Seed 20261230.
"""
import json
import os

import numpy as np

SEED = 20261230
REPS = 150
PERMS = 99
ALPHA = 0.05

# (n1, n2, n3) na rámec, ZL3b, z auditu §2
FRAMES = {
    "i": [(6, 47, 2), (30, 132, 1), (3, 5, 1), (1, 1, 1),
          (10, 25, 1), (37, 48, 1), (11, 17, 1), (1, 1, 1)],
    "e": [(4, 3, 1), (54, 19, 1), (11, 9, 1), (1, 7, 1), (18, 33, 1),
          (7, 3, 1), (5, 7, 1), (1, 6, 2), (66, 79, 1), (23, 69, 7),
          (3, 7, 1)],
}

SCEN = {
    "H-0": (0.50, 0.50, 0.50),
    "H-O silny": (0.35, 0.50, 0.65),
    "H-O stredni": (0.40, 0.50, 0.60),
    "H-O slaby": (0.45, 0.50, 0.55),
    "H-C": (0.35, 0.65, 0.50),
}


def t_mono(p1, p2, p3):
    return max(min(p2 - p1, p3 - p2), min(p1 - p2, p2 - p3))


def props(lengths, x):
    """p1,p2,p3 z polí délek (1..3) a binárního X."""
    out = []
    for k in (1, 2, 3):
        m = lengths == k
        out.append(float(x[m].mean()) if m.any() else float("nan"))
    return out


def t_pool(lengths, x):
    p1, p2, p3 = props(lengths, x)
    return t_mono(p1, p2, p3)


def t_strat(lengths, x, pos):
    """Vážený průměr T_mono přes poziční vrstvy (konec řádku ano/ne)."""
    tot = 0.0
    n_all = len(x)
    for s in (0, 1):
        m = pos == s
        if m.sum() < 3:
            continue
        p1, p2, p3 = props(lengths[m], x[m])
        if any(np.isnan(v) for v in (p1, p2, p3)):
            continue
        tot += m.sum() / n_all * t_mono(p1, p2, p3)
    return tot


def permute_within(lengths, cells, rng):
    """Zamíchá délky uvnitř každé buňky (cells = kód buňky na výskyt)."""
    out = lengths.copy()
    for c in np.unique(cells):
        idx = np.where(cells == c)[0]
        out[idx] = rng.permutation(lengths[idx])
    return out


def run_family(fam, rng):
    frames = FRAMES[fam]
    # pevný design: délky na výskyt + id rámce
    lengths0, frame_id = [], []
    for fi, (n1, n2, n3) in enumerate(frames):
        lengths0 += [1] * n1 + [2] * n2 + [3] * n3
        frame_id += [fi] * (n1 + n2 + n3)
    lengths0 = np.array(lengths0)
    frame_id = np.array(frame_id)
    n = len(lengths0)
    res = {}
    for name, probs in SCEN.items():
        fire_pool = fire_strat = 0
        t_obs_pool, t_obs_strat = [], []
        for _ in range(REPS):
            pos = (rng.random(n) < 0.30).astype(int)  # 1 = konec řádku
            # délky nezávislé na pozici (náhodné pořadí uvnitř rámce)
            lengths = permute_within(lengths0, frame_id, rng)
            p = np.array([probs[k - 1] for k in lengths])
            x = (rng.random(n) < p).astype(float)
            t0p, t0s = t_pool(lengths, x), t_strat(lengths, x, pos)
            t_obs_pool.append(t0p)
            t_obs_strat.append(t0s)
            cp = cs = 0
            for _ in range(PERMS):
                lp = permute_within(lengths, frame_id, rng)
                if t_pool(lp, x) >= t0p:
                    cp += 1
                ls = permute_within(lengths, frame_id * 2 + pos, rng)
                if t_strat(ls, x, pos) >= t0s:
                    cs += 1
            if (1 + cp) / (PERMS + 1) <= ALPHA:
                fire_pool += 1
            if (1 + cs) / (PERMS + 1) <= ALPHA:
                fire_strat += 1
        res[name] = {"fire_pool": fire_pool / REPS,
                     "fire_strat": fire_strat / REPS,
                     "median_T_pool": float(np.median(t_obs_pool)),
                     "median_T_strat": float(np.median(t_obs_strat))}
    # H-P: délka i X závisí jen na pozici
    fire_pool = fire_strat = 0
    t_obs_pool, t_obs_strat = [], []
    for _ in range(REPS):
        pos = (rng.random(n) < 0.30).astype(int)
        # délky: trojité přednostně na konec řádku, jednoduché mimo něj
        lengths = np.empty(n, dtype=int)
        for fi in range(len(frames)):
            idx = np.where(frame_id == fi)[0]
            order = idx[np.argsort(-pos[idx], kind="stable")]
            n1, n2, n3 = frames[fi]
            lengths[order[:n3]] = 3
            lengths[order[n3:n3 + n2]] = 2
            lengths[order[n3 + n2:]] = 1
        x = np.where(pos == 1, rng.random(n) < 0.85,
                     rng.random(n) < 0.15).astype(float)
        t0p, t0s = t_pool(lengths, x), t_strat(lengths, x, pos)
        t_obs_pool.append(t0p)
        t_obs_strat.append(t0s)
        cp = cs = 0
        for _ in range(PERMS):
            lp = permute_within(lengths, frame_id, rng)
            if t_pool(lp, x) >= t0p:
                cp += 1
            ls = permute_within(lengths, frame_id * 2 + pos, rng)
            if t_strat(ls, x, pos) >= t0s:
                cs += 1
        if (1 + cp) / (PERMS + 1) <= ALPHA:
            fire_pool += 1
        if (1 + cs) / (PERMS + 1) <= ALPHA:
            fire_strat += 1
    res["H-P"] = {"fire_pool": fire_pool / REPS,
                  "fire_strat": fire_strat / REPS,
                  "median_T_pool": float(np.median(t_obs_pool)),
                  "median_T_strat": float(np.median(t_obs_strat))}
    return res


def main():
    rng = np.random.default_rng(SEED)
    out = {"seed": SEED, "reps": REPS, "perms": PERMS, "alpha": ALPHA}
    for fam in ("i", "e"):
        out[fam] = run_family(fam, rng)
        print(f"== rodina {fam} ==")
        for name, r in out[fam].items():
            print(f"  {name:12s} fire_pool={r['fire_pool']:.2f} "
                  f"fire_strat={r['fire_strat']:.2f} "
                  f"medT_pool={r['median_T_pool']:+.3f} "
                  f"medT_strat={r['median_T_strat']:+.3f}")
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "navrh-kriteria-ordinality-2026-12-30.json"), "w"),
              ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
