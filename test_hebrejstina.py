#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hebrejsko-aramejska hypoteza: test OPT9 (Gaona 2026) a statistickych
predpovedi Hauera & Kondraka (2016).
Kriteria predem v test-hebrejstina-kriteria.md (12.12.2026). Seed 42.

Zdroje lexikonu (nezavisle na Gaonovi):
- aramejstina: Sefaria API, Daniel 2-7 + Ezdras 4-7 (biblicka aramejstina,
  s malou primesi hebrejstiny v Dan 2,1-3 a Ezd 4,1-7 / 7,1-11)
- hebrejstina: Sefaria API, Genesis 1-50
- arabstina: Koran, uthmani text (AlQuranCloud API v1/quran/quran-uthmani)
- italstina: italian_60000.txt (mistni)
- nemcina: Cgm 38 diplomaticky text (mistni, data-historicke/F001_dipl.txt)
Lexikon = mnozina 3-souhlaskovych koster slov, jejichz vsechny souhlasky
lezi v Sigma9 (resp. u italstiny/nemciny v {b,h,m,n,p,r,s} po odstraneni
samohlasek). ACBR = |lexikon| / 729.
"""
import collections
import json
import math
import os
import random
import re
import sys

import numpy as np

VOY = os.path.expanduser("~/workspace/voynich")
DATA = os.path.join(VOY, "data-hebrejstina")
sys.path.insert(0, VOY)
from test_alternativni_vysvetleni import build_corpus_voynich  # noqa: E402

SEED = 42
rng = random.Random(SEED)
np_rng = np.random.default_rng(SEED)

# ---------------------------------------------------------------- OPT9
OPT9 = {'o': 'A', 'a': 'b', 'd': 'h', 'e': 'm', 'k': 'n',
        't': 'y', 'h': 's', 'f': 'p', 'p': 'r'}
SEM = set(OPT9)
SIGMA9 = set(OPT9.values())
# digrafy / sibenice jako jeden glyph (Gaona: ch, sh, ck, cth, ckh, cph, cfh)
DIGRAPHS = ('cth', 'ckh', 'cph', 'cfh', 'ch', 'sh', 'ck')


def glyphs(token):
    """EVA token -> seznam glyphu (digrafy a sibenice jako jeden)."""
    out, i = [], 0
    while i < len(token):
        for dg in DIGRAPHS:
            if token.startswith(dg, i):
                out.append(dg)
                i += len(dg)
                break
        else:
            out.append(token[i])
            i += 1
    return out


def w3_triple(token, rtl=True, glyph_mode=True):
    """W3 trojice tokenu podle Gaony, nebo None (nema >=3 SEM znaku)."""
    if glyph_mode:
        sem = [g for g in glyphs(token) if g in SEM]
    else:
        sem = [c for c in token if c in SEM]
    if len(sem) < 3:
        return None
    if rtl:
        sem = sem[::-1]
    return ''.join(OPT9[c] for c in sem[:3])


# ------------------------------------------------------- hebrejstina/aramejstina
HEB_STRIP = re.compile(r'[\u0591-\u05bd\u05bf-\u05c2\u05c4-\u05c7<>/a-zA-Z0-9]')
FINAL = {'\u05da': '\u05db', '\u05dd': '\u05de', '\u05df': '\u05e0',
         '\u05e3': '\u05e4', '\u05e5': '\u05e6'}
# aramejstina/hebrejstina -> Sigma9. Aramejstina: prime pres BTA sloupec
# Gaona tab. 2 (alef->A, bet->b, he->h, mem->m, nun->n, jod->y, samech->s,
# pe->p, res->r). Hebrejstina: pres hebrejsky sloupec tab. 2
# (waw->A, jod->b, res->h, pe->m, tav->n, tet->y, ajin->s, lamed->p).
ARAM_TO_S9 = {'\u05d0': 'A', '\u05d1': 'b', '\u05d4': 'h', '\u05de': 'm',
              '\u05e0': 'n', '\u05d9': 'y', '\u05e1': 's', '\u05e4': 'p',
              '\u05e8': 'r'}
HEB_TO_S9 = {'\u05d5': 'A', '\u05d9': 'b', '\u05e8': 'h', '\u05e4': 'm',
             '\u05ea': 'n', '\u05d8': 'y', '\u05e2': 's', '\u05dc': 'p'}


def clean_hebrew_word(w):
    w = HEB_STRIP.sub('', w)
    return ''.join(FINAL.get(c, c) for c in w)


def hebrew_words_from_json(path, chapters=None):
    """Sefaria JSON (seznam [kapitola, [verse...]]). Vraci slova."""
    data = json.load(open(path, encoding='utf-8'))
    words = []
    for ch, verses in data:
        if chapters is not None and ch not in chapters:
            continue
        for v in verses:
            v = re.sub(r'<[^>]+>', ' ', v)
            for w in re.split(r'[\s\u05be\u05c3\u05c0:;.,!?()\[\]"“”‘’]+', v):
                cw = clean_hebrew_word(w)
                if cw:
                    words.append(cw)
    return words


def skeleton_lexicon(words, mapping, sigma9_filter=True):
    """Mnozina 3-souhlaskovych koster (vsechny souhlasky v Sigma9)."""
    lex = set()
    for w in words:
        if any(c not in mapping for c in w):
            continue
        sk = ''.join(mapping[c] for c in w)
        if sigma9_filter and any(c not in SIGMA9 for c in sk):
            continue
        if len(sk) == 3:
            lex.add(sk)
    return lex


# ---------------------------------------------------------------- arabstina
AR_STRIP = re.compile(r'[\u064b-\u0652\u0640\u0670]')
AR_MAP = {'\u0627': 'A', '\u0622': 'A', '\u0623': 'A', '\u0625': 'A',
          '\u0628': 'b', '\u0647': 'h', '\u0645': 'm', '\u0646': 'n',
          '\u064a': 'y', '\u0649': 'y', '\u0633': 's', '\u0635': 's',
          '\u0641': 'p', '\u0631': 'r', '\u062a': 't', '\u062b': 't',
          '\u062c': 'j', '\u062d': 'h', '\u062e': 'x', '\u062f': 'd',
          '\u0630': 'd', '\u0632': 'z', '\u0634': 's', '\u0636': 'd',
          '\u0637': 't', '\u0638': 'z', '\u0639': 'E', '\u063a': 'g',
          '\u0642': 'q', '\u0643': 'k', '\u0644': 'l', '\u0648': 'w',
          '\u0629': 't'}


def arabic_words():
    data = json.load(open(os.path.join(DATA, 'quran_uthmani.json'),
                          encoding='utf-8'))
    words = []
    for ayah in data:
        t = AR_STRIP.sub('', ayah)
        for w in re.split(r'[\s:;.,!?()\[\]]+', t):
            w = w.strip()
            if w:
                words.append(w)
    return words


# ------------------------------------------------------------- italstina/nemcina
VOW_IT = set('aeiouàèéìòù')
VOW_DE = set('aeiouäöü')


def latin_skeleton_lexicon(words, vowels):
    lex = set()
    for w in words:
        w = w.lower()
        cons = ''.join(c for c in w if c.isalpha() and c not in vowels)
        if len(cons) == 3 and set(cons) <= set('bhmnprs'):
            lex.add(cons)
    return lex


def german_words():
    txt = open(os.path.join(VOY, 'data-historicke', 'F001_dipl.txt'),
               encoding='utf-8', errors='ignore').read()
    txt = re.sub(r'[^a-zäöüA-ZÄÖÜß ]', ' ', txt)
    return [w for w in txt.lower().split() if w]


# ---------------------------------------------------------------- metriky
def bhattacharyya(p, q):
    keys = set(p) | set(q)
    s = sum(math.sqrt(p.get(k, 0.0) * q.get(k, 0.0)) for k in keys)
    return -math.log(s) if s > 0 else float('inf')


def decomposition_dist(words, chars_fn):
    """Distribuce vzorcu rozkladu: serazena n-tice poctu vyskytu znaku."""
    cnt = collections.Counter()
    for w in words:
        chs = chars_fn(w)
        if len(chs) < 2:
            continue
        c = collections.Counter(chs)
        pat = tuple(sorted(c.values(), reverse=True))
        cnt[pat] += 1
    n = sum(cnt.values())
    return {k: v / n for k, v in cnt.items()}, n


def sukhotin(words, chars_fn):
    """Podil slov obsahujicich nejcastejsi znak (podle poctu slov)."""
    n = len(words)
    if n == 0:
        return None
    cov = collections.Counter()
    for w in words:
        for c in set(chars_fn(w)):
            cov[c] += 1
    top = cov.most_common(3)
    out = [(c, v / n) for c, v in top]
    # druha uroven: po odstraneni slov s nejcastejsim znakem
    rest = [w for w in words if top[0][0] not in set(chars_fn(w))]
    if rest:
        cov2 = collections.Counter()
        for w in rest:
            for c in set(chars_fn(w)):
                cov2[c] += 1
        t2 = cov2.most_common(1)
        out.append(('__2nd__', t2[0][1] / len(rest) if t2 else 0.0))
        out.append(('__n_rest__', len(rest)))
    return out


def alphagram_stats(words, chars_fn, n_sample=10000, restarts=20):
    """Dolni mez, hladove minimum a ocekavana alfagramova vzdalenost
    (prumer na slovo). Hauer & Kondrak 2016, §5.3."""
    words = list(words)
    if len(words) > n_sample:
        words = rng.sample(words, n_sample)
    seqs = [chars_fn(w) for w in words]
    seqs = [s for s in seqs if len(s) >= 2]
    alpha = sorted({c for s in seqs for c in s})
    idx = {c: i for i, c in enumerate(alpha)}
    A = len(alpha)
    B = np.zeros((A, A), dtype=np.int64)
    exp_num = 0.0
    for s in seqs:
        seen = collections.Counter()
        for c in s:
            for d, k in seen.items():
                if d != c:
                    B[idx[d], idx[c]] += k
            seen[c] += 1
        # ocekavana inverze pri nahodnem poradi abecedy: polovina
        # polohovych paru s ruznymi pismeny
        pos_pairs = sum(1 for i in range(len(s)) for j in range(i + 1, len(s))
                        if s[i] != s[j])
        exp_num += pos_pairs / 2.0
    n = len(seqs)
    lb = sum(min(B[i, j], B[j, i]) for i in range(A) for j in range(i + 1, A))
    lb_per = lb / n
    exp_per = exp_num / n

    def inversions(order):
        # order: seznam indexu; inverze = pary (x pred y v poradi,
        # ale y pred x ve slovech) = B[y,x]
        o = np.array(order)
        sub = B[np.ix_(o, o)]
        return int(np.tril(sub, k=-1).sum())

    best = None
    first_order = []
    for s in seqs:
        for c in s:
            if idx[c] not in first_order:
                first_order.append(idx[c])
    starts = [first_order]
    for _ in range(restarts):
        o = list(range(A))
        rng.shuffle(o)
        starts.append(o)
    for start in starts:
        order = list(start)
        cur = inversions(order)
        stall = 0
        while stall < 10:
            improved = False
            for pos in range(A):
                item = order.pop(pos)
                best_pos, best_val = pos, cur
                for np_ in range(A):
                    order.insert(np_, item)
                    v = inversions(order)
                    if v < best_val:
                        best_val, best_pos = v, np_
                    order.pop(np_)
                order.insert(best_pos, item)
                if best_val < cur:
                    cur = best_val
                    improved = True
            stall = 0 if improved else stall + 1
        if best is None or cur < best:
            best = cur
    return {'n_words': n, 'alphabet': A, 'lower_bound_per_word': lb_per,
            'greedy_min_per_word': best / n, 'expected_per_word': exp_per,
            'ratio_expected_min': exp_per / (best / n) if best else None}


# ---------------------------------------------------------------- main
def main():
    out = {'seed': SEED, 'sources': {}}

    # --- Voynich
    voy = {}
    for name, fn in [('ZL3b', 'data/ZL3b-n.txt'), ('IT2a', 'data/IT2a-n.txt')]:
        corp = build_corpus_voynich(os.path.join(VOY, fn))
        toks = []
        for fnum, tks, para in corp['lines']:
            toks.extend((fnum, t) for t in tks)
        voy[name] = toks
        out.setdefault('voynich_counts', {})[name] = {
            'tokens': len(toks), 'lines': len(corp['lines'])}
    print('Voynich tokens:', {k: len(v) for k, v in voy.items()})

    # --- kontrolni korpusy
    dan_words = hebrew_words_from_json(os.path.join(DATA, 'daniel_he.json'),
                                       chapters={2, 3, 4, 5, 6, 7})
    ezra_words = hebrew_words_from_json(os.path.join(DATA, 'ezra_he.json'),
                                        chapters={4, 5, 6, 7})
    onkelos_words = hebrew_words_from_json(
        os.path.join(DATA, 'onkelos_genesis_he.json'))
    aramaic_words = dan_words + ezra_words + onkelos_words
    hebrew_words = hebrew_words_from_json(os.path.join(DATA, 'genesis_he.json'))
    arabic_words_list = arabic_words()
    italian_words = [w.strip() for w in
                     open(os.path.join(VOY, 'italian_60000.txt'),
                          encoding='utf-8') if w.strip()]
    de_words = german_words()
    corpora = {'aramejstina': aramaic_words, 'hebrejstina': hebrew_words,
               'arabstina': arabic_words_list, 'italstina': italian_words,
               'nemcina': de_words}
    out['sources'] = {
        'aramejstina': 'Sefaria API Daniel 2-7 + Ezdras 4-7 + Targum Onkelos Genesis 1-50 (biblicka/targumska aramejstina)',
        'hebrejstina': 'Sefaria API Genesis 1-50',
        'arabstina': 'AlQuranCloud API quran-uthmani (6236 versu)',
        'italstina': 'italian_60000.txt (60444 slov)',
        'nemcina': 'Cgm 38 diplomaticky text (F001_dipl.txt)'}
    for k, v in corpora.items():
        print(k, 'slov:', len(v), 'unikatnich:', len(set(v)))

    # --- lexikony
    lex = {}
    lex['aramejstina'] = skeleton_lexicon(aramaic_words, ARAM_TO_S9)
    lex['hebrejstina'] = skeleton_lexicon(hebrew_words, HEB_TO_S9)
    lex['arabstina'] = skeleton_lexicon(arabic_words_list, AR_MAP)
    lex['italstina'] = latin_skeleton_lexicon(italian_words, VOW_IT)
    lex['nemcina'] = latin_skeleton_lexicon(de_words, VOW_DE)
    out['lexicons'] = {k: {'size': len(v), 'acbr': len(v) / 729.0,
                           'forms_sample': sorted(v)[:20]}
                      for k, v in lex.items()}
    for k, v in lex.items():
        print('lexikon', k, len(v), 'ACBR %.4f' % (len(v) / 729.0))

    # --- T1: OPT9 / W3
    t1 = {}
    for vname, toks in voy.items():
        # trojice pro glyph_mode i letter_mode, RTL i LTR
        variants = {}
        for gm in (True, False):
            for rtl in (True, False):
                key = ('glyph' if gm else 'letter') + ('_RTL' if rtl else '_LTR')
                tr = [w3_triple(t, rtl=rtl, glyph_mode=gm) for _, t in toks]
                variants[key] = tr
        res = {}
        for key, tr in variants.items():
            ev = [x for x in tr if x is not None]
            n_ev = len(ev)
            # parita folii
            ev_par = {0: [], 1: []}
            for (fnum, _), x in zip(toks, tr):
                if x is not None:
                    ev_par[fnum % 2].append(x)
            entry = {'n_evaluable': n_ev, 'n_tokens': len(toks)}
            for lname, L in lex.items():
                hits = sum(1 for x in ev if x in L)
                rate = hits / n_ev if n_ev else 0.0
                acbr = len(L) / 729.0
                entry[lname] = {
                    'hits': hits, 'rate': rate, 'acbr': acbr,
                    'enrichment': rate / acbr if acbr else 0.0,
                    'hits_even_folia': sum(1 for x in ev_par[0] if x in L),
                    'n_even': len(ev_par[0]),
                    'hits_odd_folia': sum(1 for x in ev_par[1] if x in L),
                    'n_odd': len(ev_par[1])}
            # nulove modely pro aramejstinu (kanonicka varianta glyph_RTL)
            if key == 'glyph_RTL':
                L = lex['aramejstina']
                obs = entry['aramejstina']['rate']
                # predpocet: cetnost glyphovych trojic (SEM, RTL, prvni 3)
                gcount = collections.Counter()
                for _, t in toks:
                    sem = [g for g in glyphs(t) if g in SEM][::-1][:3]
                    if len(sem) == 3:
                        gcount[''.join(sem)] += 1
                # (b) nahodne bijekce OPT9
                outs = list(OPT9.values())
                perm_rates = []
                for _ in range(1000):
                    po = outs[:]
                    rng.shuffle(po)
                    pmap = dict(zip(OPT9.keys(), po))
                    c = sum(n for gt, n in gcount.items()
                            if ''.join(pmap[g] for g in gt) in L)
                    perm_rates.append(c / n_ev if n_ev else 0.0)
                perm_rates = np.array(perm_rates)
                entry['null_random_bijection'] = {
                    'mean': float(perm_rates.mean()),
                    'p99': float(np.percentile(perm_rates, 99)),
                    'max': float(perm_rates.max()),
                    'p_value': float((perm_rates >= obs).mean())}
                # (c) nahodne lexikony stejne velikosti
                all_tri = [''.join(x) for x in
                           __import__('itertools').product(sorted(SIGMA9),
                                                          repeat=3)]
                rand_rates = []
                ev_count = collections.Counter(ev)
                for _ in range(1000):
                    RL = set(rng.sample(all_tri, len(L)))
                    rand_rates.append(
                        sum(n for x, n in ev_count.items() if x in RL) / n_ev)
                rand_rates = np.array(rand_rates)
                entry['null_random_lexicon'] = {
                    'mean': float(rand_rates.mean()),
                    'p99': float(np.percentile(rand_rates, 99)),
                    'max': float(rand_rates.max()),
                    'p_value': float((rand_rates >= obs).mean())}
                # jmenovane koreny Gaony (top nucleus)
                named = ['bnA', 'mnA', 'AnA', 'Amn', 'myA', 'byA', 'bbA',
                         'ArA', 'mmn', 'nAy', 'Asr', 'Abh', 'Amh', 'msh']
                entry['named_roots'] = {
                    r: sum(1 for x in ev if x == r) for r in named}
            res[key] = entry
        t1[vname] = res
    out['T1_OPT9_W3'] = t1
    for vname in t1:
        e = t1[vname]['glyph_RTL']
        print(vname, 'evaluable', e['n_evaluable'])
        for lname in lex:
            d = e[lname]
            print('  ', lname, 'rate %.4f enrich %.2f' % (d['rate'], d['enrichment']))
        print('   null bijekce:', e['null_random_bijection'])
        print('   null lexikon:', e['null_random_lexicon'])

    # --- T2: vzorce rozkladu
    def evachars(w):
        return list(w)
    t2 = {}
    voy_dist, voy_n = decomposition_dist([t for _, t in voy['ZL3b']], evachars)
    t2['voynich_ZL3b_n'] = voy_n
    ctrl_dists = {}
    ctrl_dists['aramejstina'] = decomposition_dist(
        aramaic_words, lambda w: list(w))[0]
    ctrl_dists['hebrejstina'] = decomposition_dist(
        hebrew_words, lambda w: list(w))[0]
    ctrl_dists['arabstina'] = decomposition_dist(
        arabic_words_list, lambda w: [c for c in w if c in AR_MAP])[0]
    ctrl_dists['italstina'] = decomposition_dist(
        italian_words, lambda w: list(w))[0]
    ctrl_dists['nemcina'] = decomposition_dist(
        de_words, lambda w: list(w))[0]
    t2['bhattacharyya_ZL3b'] = {k: bhattacharyya(voy_dist, d)
                                for k, d in ctrl_dists.items()}
    voy_dist_it, _ = decomposition_dist([t for _, t in voy['IT2a']], evachars)
    t2['bhattacharyya_IT2a'] = {k: bhattacharyya(voy_dist_it, d)
                                for k, d in ctrl_dists.items()}
    out['T2_decomposition'] = t2
    print('T2 Bhattacharyya ZL3b:', t2['bhattacharyya_ZL3b'])
    print('T2 Bhattacharyya IT2a:', t2['bhattacharyya_IT2a'])

    # --- T3: Sukhotin
    t3 = {}
    t3['voynich_ZL3b'] = sukhotin([t for _, t in voy['ZL3b']], evachars)
    t3['voynich_IT2a'] = sukhotin([t for _, t in voy['IT2a']], evachars)
    t3['aramejstina'] = sukhotin(aramaic_words, lambda w: list(w))
    t3['hebrejstina'] = sukhotin(hebrew_words, lambda w: list(w))
    t3['arabstina'] = sukhotin(arabic_words_list,
                               lambda w: [c for c in w if c in AR_MAP])
    t3['italstina'] = sukhotin(italian_words, lambda w: list(w))
    t3['nemcina'] = sukhotin(de_words, lambda w: list(w))
    out['T3_sukhotin'] = t3
    for k, v in t3.items():
        print('T3', k, v)

    # --- T4: alfagram
    t4 = {}
    t4['voynich_ZL3b'] = alphagram_stats([t for _, t in voy['ZL3b']], evachars)
    t4['voynich_IT2a'] = alphagram_stats([t for _, t in voy['IT2a']], evachars)
    t4['aramejstina'] = alphagram_stats(aramaic_words, lambda w: list(w))
    t4['hebrejstina'] = alphagram_stats(hebrew_words, lambda w: list(w))
    t4['arabstina'] = alphagram_stats(
        arabic_words_list, lambda w: [c for c in w if c in AR_MAP])
    t4['italstina'] = alphagram_stats(italian_words, lambda w: list(w))
    t4['nemcina'] = alphagram_stats(de_words, lambda w: list(w))
    out['T4_alphagram'] = t4
    for k, v in t4.items():
        print('T4', k, {kk: (round(vv, 3) if isinstance(vv, float) else vv)
                        for kk, vv in v.items()})

    json.dump(out, open(os.path.join(VOY, 'hebrejstina.json'), 'w'),
              ensure_ascii=False, indent=1)
    print('OK -> hebrejstina.json')


if __name__ == '__main__':
    main()
