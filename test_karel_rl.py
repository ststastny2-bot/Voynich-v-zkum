#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Nezávislé zpochybnění tvrzení z druhé ruky (tzv. "Karlův výsledek"):
"Rozdíl mezi koncovými znaky r a l v Currier B předpovídá především
začátek následujícího útvaru. Pravidlo se přeneslo na nové dvojice
a simulace mechanického opisování nedokázaly reprodukovat jeho sílu."

DŮLEŽITÉ:
- O Karlovi, jeho datech ani kódu nemáme nic. Žádný jeho soubor
  neexistuje, žádná jeho čísla nepřebíráme. Vše níže je moje vlastní
  formalizace, moje vlastní měření a můj vlastní kód, psaný od nuly
  pouze z EVA dat v ~/workspace/voynich/data/ (ZL3b primární,
  IT2a replikace).
- "Následující útvar" formalizuji jako následující slovo (token).
  Testuji dvě varianty: následující slovo na stejném řádku
  (primární) a následující slovo v proudu tokenů folia
  (včetně přes konec řádku).

Currier A/B (pracovní definice, standardní dělení podle Curriera,
jak je běžně uváděno v literatuře, např. Zandbergen, voynich.nu):
  Currier B: folia 39, 40, 49-56, 75-86, 103-116
  Currier A: všechna ostatní textová folia (1-38, 41-48, 57-74, 87-102)
  Poznámka: voynich-projekt.md / analyze.py dělení Currier A/B
  neobsahují, takže toto dělení přebírám z literatury a níže ho
  empiricky ověřuji podle četnosti qo- a -dy (Currierovy markery).
  Folio 74 v datech chybí.

FALSIFIKAČNÍ KRITÉRIA (zapsána před prohlédnutím výsledků):
H (moje formalizace Karlova tvrzení): "V Currier B nese koncový
znak slova (r vs l) informaci o počátečním znaku/znacích
následujícího slova, nad rámec toho, co vysvětlí mix folií,
identita slova, délka slova a pozice na řádku."
Hypotéza je zamítnuta (resp. redukována na slabší tvrzení), pokud
se spustí alespoň 2 ze 4 testů F1-F4:
  F1: stratifikovaná MI uvnitř folií < 50 % sdružené (pooled) MI
      -> vazbu vysvětluje mix folií (Simpsonův paradox).
  F2: minimální páry ol/or, al/ar, chol/chor nevykazují významný
      rozdíl v distribuci začátku následujícího slova (chi2 p>0.05
      a TVD < 0.10 u alespoň 2 ze 3 párů) -> koncový znak je jen
      zástupný znak (proxy) identity slova.
  F3: MI po vyloučení párů na hranici řádku a TOP10 slov
      < 50 % sdružené MI -> vazbu táhnou pozice / frekventovaná slova.
  F4: vlastní simulace kopírování reprodukuje >= 50 % pozorované MI
      -> mechanické opisování k vysvětlení stačí.
"""

import re, collections, math, json, random, pathlib
import numpy as np
from scipy import stats

BASE = pathlib.Path.home() / "workspace/voynich/data"
OUT = pathlib.Path.home() / "workspace/voynich/karel_rl.json"

# ---------------------------------------------------------------- parsování
FOLIO_RE = re.compile(r'<(f\d+[rv][0-9]*)')
LOCUS_RE = re.compile(r'<([^,>]+)')

def parse(path):
    """Vrátí list řádků: (folio_str, folio_num, locus, [tokeny]).
    Čištění stejné jako v analyze.py (reprodukovatelnost)."""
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
        txt = raw.split('>', 1)[1] if '>' in raw else ''
        txt = re.sub(r'<[^>]*>', ' ', txt)
        txt = re.sub(r'\{[^}]*\}', '', txt)
        txt = re.sub(r'\[[^\]]*\]', '', txt)
        txt = re.sub(r'@\d+;', '', txt)
        txt = re.sub(r'[!%$,]', ' ', txt)
        parts = re.split(r'[.\s]+', txt.strip())
        words = [p.strip().lower() for p in parts if p.strip()]
        clean = [w for w in words if re.fullmatch(r'[a-z]+', w)]
        lines.append((folio, fnum, locus, clean))
    return lines

def section_of(fnum):
    if 1 <= fnum <= 66: return 'Herbal'
    if 67 <= fnum <= 73: return 'Astronomická'
    if 75 <= fnum <= 84: return 'Biologická'
    if 85 <= fnum <= 86: return 'Kosmologická'
    if 87 <= fnum <= 102: return 'Farmaceutická'
    if 103 <= fnum <= 116: return 'Recepty'
    return 'jiná'

B_FOLIOS = set([39, 40] + list(range(49, 57)) + list(range(75, 87)) + list(range(103, 117)))

def is_B(fnum):
    return fnum in B_FOLIOS

# ---------------------------------------------------------------- metriky
def mi_from_counts(c):
    """c: dict (x, y) -> n. Vrací MI v natech."""
    n = sum(c.values())
    if n == 0:
        return 0.0
    cx = collections.Counter(); cy = collections.Counter()
    for (x, y), v in c.items():
        cx[x] += v; cy[y] += v
    mi = 0.0
    for (x, y), v in c.items():
        pxy = v / n; px = cx[x] / n; py = cy[y] / n
        mi += pxy * math.log(pxy / (px * py))
    return mi

def tvd(p, q):
    keys = set(p) | set(q)
    return 0.5 * sum(abs(p.get(k, 0.0) - q.get(k, 0.0)) for k in keys)

def cond_dist(pairs, key_x, key_y):
    """pairs: list dictů. Vrací (distribuce {x: {y: p}}, počty {x: n})."""
    cnt = collections.defaultdict(collections.Counter)
    for pr in pairs:
        cnt[pr[key_x]][pr[key_y]] += 1
    dist = {}
    for x, c in cnt.items():
        tot = sum(c.values())
        dist[x] = {y: v / tot for y, v in c.items()}
    return dist, {x: sum(c.values()) for x, c in cnt.items()}

def permutation_mi(pairs, key_x, key_y, reps=200, seed=1):
    """Baseline MI: náhodně permutuj hodnoty key_x, MI by měla být ~0."""
    rng = random.Random(seed)
    xs = [pr[key_x] for pr in pairs]
    ys = [pr[key_y] for pr in pairs]
    vals = []
    for _ in range(reps):
        xs2 = xs[:]; rng.shuffle(xs2)
        c = collections.Counter(zip(xs2, ys))
        vals.append(mi_from_counts(c))
    return float(np.mean(vals)), float(np.std(vals)), float(np.max(vals))

def chi2_tvd_mi(pairs, xvals=('r', 'l'), ykey='n_init1'):
    """2 x K tabulka pro x in {r, l} vs y. Vrací dict."""
    tab = collections.defaultdict(collections.Counter)
    for pr in pairs:
        if pr['p_end'] in xvals:
            tab[pr['p_end']][pr[ykey]] += 1
    cats = sorted(set(tab['r']) | set(tab['l']))
    arr = np.array([[tab[x][c] for c in cats] for x in xvals], dtype=float)
    chi2, p, dof, _ = stats.chi2_contingency(arr)
    c = collections.Counter()
    for x in xvals:
        for y, v in tab[x].items():
            c[(x, y)] = v
    mi = mi_from_counts(c)
    # TVD mezi podmíněnými distribucemi
    dr = {k: tab['r'][k] / sum(tab['r'].values()) for k in cats}
    dl = {k: tab['l'][k] / sum(tab['l'].values()) for k in cats}
    base_mi, base_sd, base_max = permutation_mi(
        [pr for pr in pairs if pr['p_end'] in xvals], 'p_end', ykey)
    # přesnost predikce: argmax z podmíněné distribuce (in-sample) vs baseline (majoritní třída)
    tot = collections.Counter(pr[ykey] for pr in pairs if pr['p_end'] in xvals)
    maj = tot.most_common(1)[0][1] / sum(tot.values())
    correct = 0; n = 0
    argmax = {}
    for x in xvals:
        argmax[x] = tab[x].most_common(1)[0][0]
    for pr in pairs:
        if pr['p_end'] in xvals:
            n += 1
            if pr[ykey] == argmax[pr['p_end']]:
                correct += 1
    return {
        'n_r': int(sum(tab['r'].values())), 'n_l': int(sum(tab['l'].values())),
        'n': int(n), 'n_cats': len(cats),
        'chi2': float(chi2), 'chi2_p': float(p), 'dof': int(dof),
        'mi_nats': float(mi), 'mi_perm_mean': base_mi, 'mi_perm_sd': base_sd,
        'mi_perm_max': base_max,
        'tvd': float(tvd(dr, dl)),
        'acc_argmax': float(correct / n) if n else 0.0,
        'acc_majority': float(maj),
        'dist_r': {k: round(v, 4) for k, v in sorted(dr.items())},
        'dist_l': {k: round(v, 4) for k, v in sorted(dl.items())},
    }

# ---------------------------------------------------------------- stavba párů
def build_pairs(lines, cross_line=False):
    """Páry sousedních tokenů. cross_line=False: jen uvnitř řádku.
    cross_line=True: i přes konec řádku (poslední token řádku ->
    první token dalšího řádku téhož folia)."""
    pairs = []
    prev_line = None
    for folio, fnum, locus, toks in lines:
        for i in range(len(toks) - 1):
            pairs.append(mk_pair(toks[i], toks[i + 1], folio, fnum,
                                 line_pos=i, line_len=len(toks),
                                 cross=False, locus=locus))
        if cross_line and prev_line is not None and prev_line[0] == folio \
                and prev_line[3] and toks:
            pairs.append(mk_pair(prev_line[3][-1], toks[0], folio, fnum,
                                 line_pos=len(prev_line[3]) - 1,
                                 line_len=len(prev_line[3]),
                                 cross=True, locus=locus))
        prev_line = (folio, fnum, locus, toks)
    return pairs

def mk_pair(p, n, folio, fnum, line_pos, line_len, cross, locus):
    return {
        'prev': p, 'next': n, 'folio': folio, 'fnum': fnum,
        'section': section_of(fnum), 'currier': 'B' if is_B(fnum) else 'A',
        'p_end': p[-1], 'p_init1': p[0], 'p_init2': p[:2], 'p_len': len(p),
        'n_init1': n[0], 'n_init2': n[:2], 'n_len': len(n),
        'cross_line': cross, 'line_pos': line_pos, 'line_len': line_len,
        'p_line_final': (line_pos == line_len - 1),
        'n_line_initial': cross,
        'locus': locus,
    }

# ---------------------------------------------------------------- hlavní výpočet
def analyse(lines, name):
    out = {}
    # --- validace dělení Currier: qo- a -dy podle skupiny
    tok_by = collections.defaultdict(list)
    for folio, fnum, locus, toks in lines:
        tok_by['B' if is_B(fnum) else 'A'].extend(toks)
    val = {}
    for g, toks in tok_by.items():
        n = len(toks)
        qo = sum(1 for w in toks if w.startswith('qo')) / n
        dy = sum(1 for w in toks if w.endswith('dy')) / n
        val[g] = {'tokens': n, 'qo_rate': round(qo, 4), 'dy_rate': round(dy, 4),
                  'end_r': round(sum(1 for w in toks if w.endswith('r')) / n, 4),
                  'end_l': round(sum(1 for w in toks if w.endswith('l')) / n, 4)}
    out['currier_validation'] = val

    pairs_same = build_pairs(lines, cross_line=False)
    pairs_stream = build_pairs(lines, cross_line=True)
    out['n_pairs_same_line'] = len(pairs_same)
    out['n_pairs_stream'] = len(pairs_stream)

    for label, pairs in [('same_line', pairs_same), ('stream', pairs_stream)]:
        for cur in ['B', 'A', 'ALL']:
            sub = pairs if cur == 'ALL' else [pr for pr in pairs if pr['currier'] == cur]
            sub_rl = [pr for pr in sub if pr['p_end'] in ('r', 'l')]
            out[f'{label}_{cur}_init1'] = chi2_tvd_mi(sub, ykey='n_init1')
            out[f'{label}_{cur}_init2'] = chi2_tvd_mi(sub, ykey='n_init2')
            # obecná závislost koncovka -> začátek (všechny koncovky, ne jen r/l)
            c = collections.Counter((pr['p_end'], pr['n_init1']) for pr in sub)
            out[f'{label}_{cur}_mi_all_endings_init1'] = round(mi_from_counts(c), 4)
            # kontrola: začátek předchozího -> začátek následujícího (kopírovací signál)
            c2 = collections.Counter((pr['p_init1'], pr['n_init1']) for pr in sub)
            out[f'{label}_{cur}_mi_previnit_nextinit'] = round(mi_from_counts(c2), 4)
            # kontrola lag 2: koncovka -> začátek slova o 2 dál (jen stream)
            out[f'{label}_{cur}_n_rl'] = len(sub_rl)

    # --- stratifikace v Currier B, same-line
    b_same = [pr for pr in pairs_same if pr['currier'] == 'B']
    # (a) uvnitř folií: MI na úrovni jednotlivých folií, vážený průměr
    per_folio_mi = {}
    for fnum in sorted(set(pr['fnum'] for pr in b_same)):
        sub = [pr for pr in b_same if pr['fnum'] == fnum and pr['p_end'] in ('r', 'l')]
        if len(sub) >= 50:
            c = collections.Counter((pr['p_end'], pr['n_init1']) for pr in sub)
            per_folio_mi[fnum] = {'n': len(sub), 'mi': round(mi_from_counts(c), 4)}
    wsum = sum(v['n'] * v['mi'] for v in per_folio_mi.values())
    wtot = sum(v['n'] for v in per_folio_mi.values())
    out['B_within_folio_mi_weighted'] = round(wsum / wtot, 4) if wtot else None
    out['B_within_folio_detail'] = per_folio_mi
    out['B_pooled_mi_init1'] = out['same_line_B_init1']['mi_nats']
    # podle sekcí
    out['B_by_section'] = {}
    for sec in sorted(set(pr['section'] for pr in b_same)):
        sub = [pr for pr in b_same if pr['section'] == sec]
        if len([pr for pr in sub if pr['p_end'] in ('r', 'l')]) >= 50:
            out['B_by_section'][sec] = chi2_tvd_mi(sub, ykey='n_init1')
    # (b) délka předchozího slova
    out['B_by_plen'] = {}
    for lo, hi, lab in [(1, 2, '1-2'), (3, 3, '3'), (4, 5, '4-5'), (6, 99, '6+')]:
        sub = [pr for pr in b_same if lo <= pr['p_len'] <= hi]
        if len([pr for pr in sub if pr['p_end'] in ('r', 'l')]) >= 50:
            out['B_by_plen'][lab] = chi2_tvd_mi(sub, ykey='n_init1')
    # (c) bez párů na hranici řádku (same-line už hranici nemá; test: bez prvního/posledního tokenu řádku)
    mid = [pr for pr in b_same if pr['line_pos'] > 0 and not pr['p_line_final']]
    out['B_midline_only_init1'] = chi2_tvd_mi(mid, ykey='n_init1')
    out['B_midline_only_n'] = len(mid)
    # bez TOP10 slov (jako prev i jako next)
    top10 = [w for w, _ in collections.Counter(
        t for _, _, _, toks in lines if True for t in toks).most_common(10)]
    out['top10_words'] = top10
    no_top = [pr for pr in b_same if pr['prev'] not in top10 and pr['next'] not in top10]
    out['B_no_top10_init1'] = chi2_tvd_mi(no_top, ykey='n_init1')
    # kombinace: midline + bez TOP10
    no_top_mid = [pr for pr in mid if pr['prev'] not in top10 and pr['next'] not in top10]
    out['B_midline_no_top10_init1'] = chi2_tvd_mi(no_top_mid, ykey='n_init1')
    # (d) minimální páry: ol/or, al/ar, chol/chor, dal/dar, ol/or vs. další
    out['B_minimal_pairs'] = {}
    for a, b in [('ol', 'or'), ('al', 'ar'), ('chol', 'chor'), ('dal', 'dar'),
                 ('ol', 'or'), ('dy', 'dol')]:
        pass
    for w_r, w_l in [('or', 'ol'), ('ar', 'al'), ('chor', 'chol'), ('dar', 'dal')]:
        sub_r = [pr for pr in b_same if pr['prev'] == w_r]
        sub_l = [pr for pr in b_same if pr['prev'] == w_l]
        if len(sub_r) >= 20 and len(sub_l) >= 20:
            dr = collections.Counter(pr['n_init1'] for pr in sub_r)
            dl = collections.Counter(pr['n_init1'] for pr in sub_l)
            cats = sorted(set(dr) | set(dl))
            arr = np.array([[dr[c] for c in cats], [dl[c] for c in cats]], dtype=float)
            chi2, p, dof, _ = stats.chi2_contingency(arr)
            pr_ = {k: dr[k] / sum(dr.values()) for k in cats}
            pl_ = {k: dl[k] / sum(dl.values()) for k in cats}
            out['B_minimal_pairs'][f'{w_r}_vs_{w_l}'] = {
                'n_r': len(sub_r), 'n_l': len(sub_l), 'chi2': round(float(chi2), 2),
                'p': round(float(p), 4), 'tvd': round(float(tvd(pr_, pl_)), 4),
                'dist_r': {k: round(v, 3) for k, v in sorted(pr_.items())},
                'dist_l': {k: round(v, 3) for k, v in sorted(pl_.items())},
            }
    # --- held-out: trénuj na polovině folií B, testuj na druhé
    b_folios = sorted(set(pr['fnum'] for pr in b_same))
    half = len(b_folios) // 2
    train_f, test_f = set(b_folios[:half]), set(b_folios[half:])
    out['heldout_folio_split'] = {'train_folios': b_folios[:half], 'test_folios': b_folios[half:]}
    for train_f, test_f, tag in [(set(b_folios[:half]), set(b_folios[half:]), 'first_half_train'),
                                  (set(b_folios[half:]), set(b_folios[:half]), 'second_half_train')]:
        tr = [pr for pr in b_same if pr['fnum'] in train_f and pr['p_end'] in ('r', 'l')]
        te = [pr for pr in b_same if pr['fnum'] in test_f and pr['p_end'] in ('r', 'l')]
        dist, _ = cond_dist(tr, 'p_end', 'n_init1')
        marg = collections.Counter(pr['n_init1'] for pr in tr)
        marg = {k: v / sum(marg.values()) for k, v in marg.items()}
        ll_cond, ll_marg, correct, correct_maj, n = 0.0, 0.0, 0, 0, 0
        argmax = {x: max(d, key=d.get) for x, d in dist.items()}
        maj = max(marg, key=marg.get)
        eps = 1e-6
        for pr in te:
            p_c = dist.get(pr['p_end'], {}).get(pr['n_init1'], eps)
            p_m = marg.get(pr['n_init1'], eps)
            ll_cond += math.log(p_c); ll_marg += math.log(p_m)
            n += 1
            if pr['n_init1'] == argmax.get(pr['p_end']):
                correct += 1
            if pr['n_init1'] == maj:
                correct_maj += 1
        out[f'heldout_{tag}'] = {
            'n_train': len(tr), 'n_test': len(te),
            'loglik_per_pair_cond': round(ll_cond / n, 4) if n else None,
            'loglik_per_pair_marg': round(ll_marg / n, 4) if n else None,
            'delta_loglik_per_pair': round((ll_cond - ll_marg) / n, 4) if n else None,
            'acc_argmax': round(correct / n, 4) if n else None,
            'acc_majority': round(correct_maj / n, 4) if n else None,
        }
    # --- míchací kontroly (Currier B, same-line páry)
    rng = random.Random(7)
    b_rl = [pr for pr in b_same if pr['p_end'] in ('r', 'l')]
    def mi_of(pairs):
        c = collections.Counter((pr['p_end'], pr['n_init1']) for pr in pairs)
        return mi_from_counts(c)
    out['shuffle_controls'] = {}
    out['shuffle_controls']['observed_mi'] = round(mi_of(b_rl), 4)
    # (i) míchání tokenů uvnitř folia (zachová unigramy folia, zničí pořadí)
    by_folio = collections.defaultdict(list)
    for folio, fnum, locus, toks in lines:
        if is_B(fnum):
            by_folio[fnum].extend(toks)
    for rep in range(5):
        sh_pairs = []
        for fnum, toks in by_folio.items():
            t2 = toks[:]; rng.shuffle(t2)
            for i in range(len(t2) - 1):
                if t2[i][-1] in ('r', 'l'):
                    sh_pairs.append({'p_end': t2[i][-1], 'n_init1': t2[i + 1][0]})
        out['shuffle_controls'].setdefault('within_folio_mi', []).append(round(mi_of(sh_pairs), 4))
    # (ii) míchání tokenů uvnitř řádku
    for rep in range(5):
        sh_pairs = []
        for folio, fnum, locus, toks in lines:
            if not is_B(fnum) or len(toks) < 2:
                continue
            t2 = toks[:]; rng.shuffle(t2)
            for i in range(len(t2) - 1):
                if t2[i][-1] in ('r', 'l'):
                    sh_pairs.append({'p_end': t2[i][-1], 'n_init1': t2[i + 1][0]})
        out['shuffle_controls'].setdefault('within_line_mi', []).append(round(mi_of(sh_pairs), 4))
    # (iii) míchání jen koncovek uvnitř folia (začátky slov zachovány)
    for rep in range(5):
        sh_pairs = []
        for fnum, toks in by_folio.items():
            ends = [t[-1] for t in toks]; rng.shuffle(ends)
            t2 = [t[:-1] + e for t, e in zip(toks, ends)]
            for i in range(len(t2) - 1):
                if t2[i][-1] in ('r', 'l'):
                    sh_pairs.append({'p_end': t2[i][-1], 'n_init1': t2[i + 1][0]})
        out['shuffle_controls'].setdefault('endings_only_shuffled_mi', []).append(round(mi_of(sh_pairs), 4))
    # (iv) míchání jen začátků uvnitř folia (koncovky zachovány)
    for rep in range(5):
        sh_pairs = []
        for fnum, toks in by_folio.items():
            inits = [t[0] for t in toks]; rng.shuffle(inits)
            t2 = [i_ + t[1:] for i_, t in zip(inits, toks)]
            for i in range(len(t2) - 1):
                if t2[i][-1] in ('r', 'l'):
                    sh_pairs.append({'p_end': t2[i][-1], 'n_init1': t2[i + 1][0]})
        out['shuffle_controls'].setdefault('initials_only_shuffled_mi', []).append(round(mi_of(sh_pairs), 4))
    return out

# ---------------------------------------------------------------- shoda přepisů
def transcription_agreement():
    zl = parse(BASE / 'ZL3b-n.txt')
    it = parse(BASE / 'IT2a-n.txt')
    zl_map = {locus: toks for _, _, locus, toks in zl}
    it_map = {locus: toks for _, _, locus, toks in it}
    common = sorted(set(zl_map) & set(it_map))
    n_lines_equal_len = 0; n_tok = 0
    agree_first = 0; agree_last = 0; agree_word = 0
    conf = collections.Counter()  # (zl_end, it_end) pro r/l
    conf_first = collections.Counter()
    for loc in common:
        a, b = zl_map[loc], it_map[loc]
        if len(a) != len(b) or not a:
            continue
        n_lines_equal_len += 1
        for wa, wb in zip(a, b):
            n_tok += 1
            if wa == wb:
                agree_word += 1
            if wa[0] == wb[0]:
                agree_first += 1
            if wa[-1] == wb[-1]:
                agree_last += 1
            if wa[-1] in ('r', 'l') or wb[-1] in ('r', 'l'):
                conf[(wa[-1], wb[-1])] += 1
            if wa[0] in ('r', 'l') or wb[0] in ('r', 'l'):
                conf_first[(wa[0], wb[0])] += 1
    # kappa-ish: shoda koncového r/l (binární r vs l) mezi přepisy
    rl_pairs = [(k, v) for k, v in conf.items() if k[0] in ('r', 'l') and k[1] in ('r', 'l')]
    n_rl = sum(v for _, v in rl_pairs)
    agree_rl = sum(v for (a, b), v in rl_pairs if a == b)
    return {
        'common_loci': len(common),
        'lines_equal_token_count': n_lines_equal_len,
        'tokens_compared': n_tok,
        'agree_whole_word': round(agree_word / n_tok, 4) if n_tok else None,
        'agree_first_char': round(agree_first / n_tok, 4) if n_tok else None,
        'agree_last_char': round(agree_last / n_tok, 4) if n_tok else None,
        'end_r_l_confusion': {f'{a}>{b}': v for (a, b), v in sorted(conf.items())},
        'end_r_vs_l_n': n_rl,
        'end_r_vs_l_agree': round(agree_rl / n_rl, 4) if n_rl else None,
        'first_r_l_confusion': {f'{a}>{b}': v for (a, b), v in sorted(conf_first.items())},
    }

# ---------------------------------------------------------------- simulace kopírování
def copy_simulation(lines_B_tokens, n_tokens, seed=0, copy_prob=0.5, mutate=True):
    """Vlastní naivní simulace mechanického opisování.
    Každé nové slovo: s pravděp. copy_prob zkopíruj náhodné slovo
    z předchozích 20 vygenerovaných tokenů a změň 1 znak (substituce);
    jinak vzorkuj slovo z unigramové distribuce korpusu B.
    Vrací MI(p_end, n_init1) pro páry r/l v simulovaném proudu."""
    rng = random.Random(seed)
    uni = collections.Counter(lines_B_tokens)
    words = list(uni.keys()); weights = [uni[w] for w in words]
    chars = collections.Counter(''.join(lines_B_tokens))
    char_list = list(chars.keys()); char_w = [chars[c] for c in char_list]
    out_tokens = []
    for _ in range(n_tokens):
        if out_tokens and rng.random() < copy_prob:
            src = rng.choice(out_tokens[-20:])
            if mutate and len(src) >= 2:
                pos = rng.randrange(len(src))
                new_ch = rng.choices(char_list, weights=char_w)[0]
                w = src[:pos] + new_ch + src[pos + 1:]
            else:
                w = src
            out_tokens.append(w)
        else:
            out_tokens.append(rng.choices(words, weights=weights)[0])
    pairs = [(out_tokens[i][-1], out_tokens[i + 1][0])
             for i in range(len(out_tokens) - 1)
             if out_tokens[i][-1] in ('r', 'l')]
    c = collections.Counter(pairs)
    return mi_from_counts(c), len(pairs)

def run_simulations(lines):
    toks_B = []
    for folio, fnum, locus, toks in lines:
        if is_B(fnum):
            toks_B.extend(toks)
    res = {}
    for cp in [0.3, 0.5, 0.8]:
        mis = []
        for seed in range(10):
            mi, n = copy_simulation(toks_B, len(toks_B), seed=seed, copy_prob=cp)
            mis.append(round(mi, 4))
        res[f'copy_prob_{cp}'] = {'mi_mean': round(float(np.mean(mis)), 4),
                                   'mi_min': min(mis), 'mi_max': max(mis),
                                   'mi_values': mis}
    # pozitivní kontrola simulace: MI(prev-init, next-init) by měla být vysoká
    rng = random.Random(0)
    return res

# ---------------------------------------------------------------- main
def main():
    results = {'note': 'Vlastní formalizace Karlova tvrzení; žádná Karlova data ani kód.'}
    zl_lines = parse(BASE / 'ZL3b-n.txt')
    it_lines = parse(BASE / 'IT2a-n.txt')
    results['ZL3b'] = analyse(zl_lines, 'ZL3b')
    results['IT2a'] = analyse(it_lines, 'IT2a')
    results['transcription_agreement_ZL_vs_IT'] = transcription_agreement()
    results['copy_simulation_ZL3b_B'] = run_simulations(zl_lines)
    # MI(prev-init, next-init) v simulaci vs realita — doplněk
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(json.dumps({k: v for k, v in results.items() if k != 'ZL3b' and k != 'IT2a'},
                     ensure_ascii=False, indent=2)[:2000])
    for name in ['ZL3b', 'IT2a']:
        r = results[name]
        print(f"\n=== {name} ===")
        print('Currier validace:', r['currier_validation'])
        for lab in ['same_line_B_init1', 'same_line_A_init1', 'same_line_ALL_init1',
                    'same_line_B_init2', 'stream_B_init1']:
            d = r[lab]
            print(f"{lab}: n={d['n']} (r={d['n_r']}, l={d['n_l']}) MI={d['mi_nats']:.4f} "
                  f"(perm {d['mi_perm_mean']:.4f}±{d['mi_perm_sd']:.4f}) chi2 p={d['chi2_p']:.2g} "
                  f"TVD={d['tvd']:.3f} acc={d['acc_argmax']:.3f} vs maj {d['acc_majority']:.3f}")
        print('within-folio MI (vážená):', r['B_within_folio_mi_weighted'],
              ' pooled:', r['B_pooled_mi_init1'])
        print('midline only:', {k: round(v, 4) if isinstance(v, float) else v
              for k, v in r['B_midline_only_init1'].items() if k in ('n', 'mi_nats', 'chi2_p', 'tvd')})
        print('no TOP10:', {k: round(v, 4) if isinstance(v, float) else v
              for k, v in r['B_no_top10_init1'].items() if k in ('n', 'mi_nats', 'chi2_p', 'tvd')})
        print('midline+noTOP10:', {k: round(v, 4) if isinstance(v, float) else v
              for k, v in r['B_midline_no_top10_init1'].items() if k in ('n', 'mi_nats', 'chi2_p', 'tvd')})
        print('minimal pairs:', {k: (v['n_r'], v['n_l'], v['p'], v['tvd']) for k, v in r['B_minimal_pairs'].items()})
        print('held-out:', r['heldout_first_half_train'], r['heldout_second_half_train'])
        print('shuffle:', r['shuffle_controls'])
        print('MI all endings:', r['same_line_B_mi_all_endings_init1'],
              ' MI prev-init->next-init:', r['same_line_B_mi_previnit_nextinit'])
    print('\ncopy simulation:', results['copy_simulation_ZL3b_B'])
    print('\ntranscription agreement:', results['transcription_agreement_ZL_vs_IT'])
    print('\nuloženo', OUT)

if __name__ == '__main__':
    main()
