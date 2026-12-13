#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Doplňující analýza ke test_karel_rl.py — hledání mechanismu.
1) Citlivost na nejčastější bigramy (odstranění TOP-K párů).
2) Srovnání mezislovních bigramů znaků s vnitroslovními bigramy
   (je mezera vůbec relevantní?).
3) Efekt pro každou koncovku zvlášť (je r/l něčím výjimečné?).
4) Lag 2, délka následujícího slova, koncovka následujícího slova.
5) Které konkrétní páry (prev, next) nesou MI.
"""
import re, collections, math, json, pathlib
import numpy as np
from test_karel_rl import parse, is_B, mi_from_counts, BASE

OUT = pathlib.Path.home() / "workspace/voynich/karel_rl2.json"

def pairs_same_line(lines):
    pairs = []
    for folio, fnum, locus, toks in lines:
        for i in range(len(toks) - 1):
            pairs.append((toks[i], toks[i + 1], fnum))
    return pairs

def main():
    lines = parse(BASE / 'ZL3b-n.txt')
    res = {}
    b_pairs = [(p, n, f) for p, n, f in pairs_same_line(lines) if is_B(f)]
    b_rl = [(p, n) for p, n, f in b_pairs if p[-1] in ('r', 'l')]
    res['n_B_pairs'] = len(b_pairs)
    res['n_B_rl_pairs'] = len(b_rl)

    # --- 1) odstranění TOP-K nejčastějších bigramů
    big = collections.Counter(b_rl)
    res['top_bigrams'] = [[list(k), v] for k, v in big.most_common(25)]
    for K in [0, 10, 25, 50, 100, 200]:
        drop = set(k for k, _ in big.most_common(K))
        kept = [(p, n) for p, n in b_rl if (p, n) not in drop]
        c = collections.Counter((p[-1], n[0]) for p, n in kept)
        res[f'mi_after_removing_top{K}_bigrams'] = {
            'n': len(kept), 'mi': round(mi_from_counts(c), 4)}
    # odstranění TOP-K nejčastějších PŘEDCHOZÍCH slov a NÁSLEDUJÍCÍCH slov
    prev_c = collections.Counter(p for p, n in b_rl)
    next_c = collections.Counter(n for p, n in b_rl)
    for K in [5, 10, 20]:
        drop_p = set(w for w, _ in prev_c.most_common(K))
        drop_n = set(w for w, _ in next_c.most_common(K))
        kept = [(p, n) for p, n in b_rl if p not in drop_p and n not in drop_n]
        c = collections.Counter((p[-1], n[0]) for p, n in kept)
        res[f'mi_after_removing_top{K}_prev_and_next_words'] = {
            'n': len(kept), 'mi': round(mi_from_counts(c), 4)}

    # --- 2) vnitroslovní bigramy znaků vs mezislovní
    # vnitroslovní: pro každé slovo B, pro každou pozici i (ne poslední),
    #   P(char[i+1] | char[i] in {r,l})
    within = collections.defaultdict(collections.Counter)
    toks_B = [t for _, fnum, _, toks in lines if is_B(fnum) for t in toks]
    for w in toks_B:
        for i in range(len(w) - 1):
            within[w[i]][w[i + 1]] += 1
    cross = collections.defaultdict(collections.Counter)
    for p, n in b_rl:
        cross[p[-1]][n[0]] += 1
    res['within_word_after_r'] = {k: round(v / sum(within['r'].values()), 3)
                                  for k, v in sorted(within['r'].items())}
    res['within_word_after_l'] = {k: round(v / sum(within['l'].values()), 3)
                                  for k, v in sorted(within['l'].items())}
    res['cross_word_after_r'] = {k: round(v / sum(cross['r'].values()), 3)
                                 for k, v in sorted(cross['r'].items())}
    res['cross_word_after_l'] = {k: round(v / sum(cross['l'].values()), 3)
                                 for k, v in sorted(cross['l'].items())}
    # TVD mezi vnitroslovní a mezislovní distribucí po r a po l
    def tvd(p, q):
        keys = set(p) | set(q)
        return 0.5 * sum(abs(p.get(k, 0.0) - q.get(k, 0.0)) for k in keys)
    res['tvd_within_vs_cross_after_r'] = round(
        tvd(res['within_word_after_r'], res['cross_word_after_r']), 3)
    res['tvd_within_vs_cross_after_l'] = round(
        tvd(res['within_word_after_l'], res['cross_word_after_l']), 3)
    # a co MI vnitroslovní: MI(char[i], char[i+1]) uvnitř slov
    cw = collections.Counter()
    for w in toks_B:
        for i in range(len(w) - 1):
            cw[(w[i], w[i + 1])] += 1
    res['mi_within_word_char_bigram'] = round(mi_from_counts(cw), 4)
    # mezislovní MI všech koncovek (už v hlavním skriptu: 0.1721)

    # --- 3) každá koncovka zvlášť
    all_pairs = [(p, n) for p, n, f in b_pairs]
    res['per_final_char'] = {}
    for end in sorted(set(p[-1] for p, n in all_pairs)):
        sub = [(p, n) for p, n in all_pairs if p[-1] == end]
        if len(sub) < 100:
            continue
        # MI této koncovky vs všech ostatních dohromady (binární) pro next-init
        c = collections.Counter((('END_' + end if p[-1] == end else 'OTHER'), n[0])
                                for p, n in all_pairs)
        res['per_final_char'][end] = {
            'n': len(sub),
            'mi_vs_rest': round(mi_from_counts(c), 4),
            'top_next_init': {k: round(v / len(sub), 3)
                              for k, v in collections.Counter(n[0] for p, n in sub).most_common(5)},
        }
    # rozdělení next-init po každé koncovce: které koncovky se liší od marginálu nejvíc (TVD)
    marg = collections.Counter(n[0] for p, n in all_pairs)
    marg = {k: v / sum(marg.values()) for k, v in marg.items()}
    for end in res['per_final_char']:
        sub = [(p, n) for p, n in all_pairs if p[-1] == end]
        d = collections.Counter(n[0] for p, n in sub)
        d = {k: v / len(sub) for k, v in d.items()}
        res['per_final_char'][end]['tvd_vs_marginal'] = round(tvd(d, marg), 3)

    # --- 4) lag 2, délka a koncovka následujícího slova
    # lag 2: trojice slov na řádku
    triples = []
    for folio, fnum, locus, toks in lines:
        if not is_B(fnum):
            continue
        for i in range(len(toks) - 2):
            triples.append((toks[i], toks[i + 1], toks[i + 2]))
    c_lag2 = collections.Counter((t[0][-1], t[2][0]) for t in triples if t[0][-1] in ('r', 'l'))
    res['lag2_mi_prev_end_to_nextnext_init'] = round(mi_from_counts(c_lag2), 4)
    res['lag2_n'] = sum(c_lag2.values())
    # délka následujícího slova podle koncovky předchozího
    for end in ('r', 'l'):
        lens = [len(n) for p, n in b_rl if p[-1] == end]
        res[f'next_len_after_{end}'] = {'n': len(lens), 'mean': round(float(np.mean(lens)), 3),
                                        'dist': {str(k): round(v / len(lens), 3)
                                                 for k, v in sorted(collections.Counter(lens).items())}}
    # koncovka následujícího slova podle koncovky předchozího
    c_end = collections.Counter((p[-1], n[-1]) for p, n in b_rl)
    res['mi_prev_end_to_next_end'] = round(mi_from_counts(c_end), 4)
    # první znak následujícího slova podle DÉLKY předchozího slova (kontrola)
    c_len = collections.Counter((len(p), n[0]) for p, n in b_rl)
    res['mi_prev_len_to_next_init'] = round(mi_from_counts(c_len), 4)

    # --- 5) příspěvek jednotlivých párů k MI (pointwise MI * podíl)
    n = len(b_rl)
    cx = collections.Counter(p[-1] for p, n in b_rl)
    cy = collections.Counter(n[0] for p, n in b_rl)
    contrib = []
    cc = collections.Counter((p[-1], n[0]) for p, n in b_rl)
    for (x, y), v in cc.items():
        pxy = v / n; px = cx[x] / n; py = cy[y] / n
        contrib.append(((x, y), v, round(pxy * math.log(pxy / (px * py)), 4)))
    contrib.sort(key=lambda t: -abs(t[2]))
    res['top_mi_contributions_end_init'] = [[list(k), v, c] for k, v, c in contrib[:12]]
    # top next WORDS po r vs po l
    for end in ('r', 'l'):
        top = collections.Counter(n for p, n in b_rl if p[-1] == end).most_common(12)
        tot = sum(1 for p, n in b_rl if p[-1] == end)
        res[f'top_next_words_after_{end}'] = [[w, v, round(v / tot, 3)] for w, v in top]
    for end in ('r', 'l'):
        top = collections.Counter(p for p, n in b_rl if p[-1] == end).most_common(12)
        tot = sum(1 for p, n in b_rl if p[-1] == end)
        res[f'top_prev_words_ending_{end}'] = [[w, v, round(v / tot, 3)] for w, v in top]

    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(res, f, ensure_ascii=False, indent=2)
    print(json.dumps(res, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
