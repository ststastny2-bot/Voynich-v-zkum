#!/usr/bin/env python3
"""Nezávislý test Basrovy sinhálské hypotézy (Zenodo V7, 2026-05-15; TSV v3).
Autor: Atlas, 2026-12-10. Zdroje (staženo 2026-12-10):
 - paper V7: Zenodo 10.5281/zenodo.20198001, paper_v7.md (uloženo jako basra_paper_v7.md)
 - slovník v3: Zenodo 10.5281/zenodo.18599068, decoded_vocabulary.tsv (basra_decoded_vocabulary_v3.tsv)
 - korpusová DB V20/V28: Zenodo 20198001, voynich_v4_release.zip, md5 7ab2ef3e61301c69cd4048e1e81c55cf
   (basra_voynich_v20_corpus.db); pozor: zip je release V4, ne V7, viz test-basra.md
 - nezávislý sinhálský korpus: Hugging Face Miniruwan/aya_romanized_sinhala (romanizovaná sinhálština)
 - nezávislé přepisy: ~/workspace/voynich/data/ZL3b-n.txt (primární), IT2a-n.txt (replikace)
Parsování přepisů je stejné jako v test_marland.py.
Nic se nedoplňuje odhadem; kde autorův artefakt chybí, test se neprovede a zapíše se to.
"""
import re, collections, random, pathlib, json, math, sqlite3, csv
random.seed(11)
BASE = pathlib.Path.home() / "workspace/voynich"
DATA = BASE / "data"

def parse_with_folio(path):
    seq = []  # (folio_base, word)
    for raw in open(path, encoding='utf-8', errors='ignore'):
        if not raw.startswith('<f'):
            continue
        m = re.match(r'<(f\d+[rv][0-9]*)', raw)
        folio = m.group(1) if m else '?'
        basefolio = re.match(r'(f\d+[rv])', folio).group(1) if re.match(r'(f\d+[rv])', folio) else folio
        txt = raw.split('>', 1)[1] if '>' in raw else ''
        txt = re.sub(r'<[^>]*>', ' ', txt); txt = re.sub(r'\{[^}]*\}', '', txt)
        txt = re.sub(r'\[[^\]]*\]', '', txt); txt = re.sub(r'@\d+;', '', txt); txt = re.sub(r'[!%$,]', ' ', txt)
        words = [w.lower() for w in re.split(r'[.\s]+', txt.strip()) if re.fullmatch(r'[a-z]+', w)]
        for w in words:
            seq.append((basefolio, w))
    return seq

def parse_lines(path):
    """Vrátí seznam řádků: (folio_base, [slova]) — pro větný test."""
    lines = []
    for raw in open(path, encoding='utf-8', errors='ignore'):
        if not raw.startswith('<f'):
            continue
        m = re.match(r'<(f\d+[rv][0-9]*)', raw)
        folio = m.group(1) if m else '?'
        basefolio = re.match(r'(f\d+[rv])', folio).group(1) if re.match(r'(f\d+[rv])', folio) else folio
        txt = raw.split('>', 1)[1] if '>' in raw else ''
        txt = re.sub(r'<[^>]*>', ' ', txt); txt = re.sub(r'\{[^}]*\}', '', txt)
        txt = re.sub(r'\[[^\]]*\]', '', txt); txt = re.sub(r'@\d+;', '', txt); txt = re.sub(r'[!%$,]', ' ', txt)
        words = [w.lower() for w in re.split(r'[.\s]+', txt.strip()) if re.fullmatch(r'[a-z]+', w)]
        if words:
            lines.append((basefolio, words))
    return lines

def spearman(xs, ys):
    n = len(xs)
    def rank(v):
        order = sorted(range(n), key=lambda i: v[i])
        r = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    rx, ry = rank(xs), rank(ys)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den else 0.0

out = {}

# ---------- 1. Korpusové přepisy ----------
zl = parse_with_folio(DATA / "ZL3b-n.txt")
it = parse_with_folio(DATA / "IT2a-n.txt")
zl_lines = parse_lines(DATA / "ZL3b-n.txt")
zl_tok = [w for _, w in zl]; it_tok = [w for _, w in it]
zl_c = collections.Counter(zl_tok); it_c = collections.Counter(it_tok)
out["zl3b_tokens"] = len(zl_tok); out["zl3b_types"] = len(zl_c)
out["it2a_tokens"] = len(it_tok); out["it2a_types"] = len(it_c)
out["zl3b_lines"] = len(zl_lines)

# ---------- 2. Slovník v3 (TSV) ----------
tsv = list(csv.DictReader(open(BASE / "basra_decoded_vocabulary_v3.tsv", encoding='utf-8'), delimiter='\t'))
out["tsv_rows"] = len(tsv)
out["tsv_distinct_eva"] = len(set(r['eva'] for r in tsv))
out["tsv_distinct_decoded"] = len(set(r['decoded'] for r in tsv))
out["tsv_distinct_meaning_all"] = len(set(r['meaning'] for r in tsv))
real = [r for r in tsv if r['meaning'].strip() and r['meaning'].strip() != '(in dictionary, unidentified)'
        and '{dict}' not in r['meaning']]
out["tsv_distinct_meaning_real"] = len(set(r['meaning'] for r in real))
out["tsv_rows_empty_meaning"] = sum(1 for r in tsv if not r['meaning'].strip())
out["tsv_rows_unidentified"] = sum(1 for r in tsv if r['meaning'].strip() == '(in dictionary, unidentified)')
out["tsv_rows_template_dict"] = sum(1 for r in tsv if '{dict}' in r['meaning'])
out["tsv_in_dictionary_Y_types"] = sum(1 for r in tsv if r['in_dictionary'] == 'Y')
out["tsv_confidence_types"] = dict(collections.Counter(r['confidence'] for r in tsv))
out["tsv_category_types"] = dict(collections.Counter(r['category'] for r in tsv))
out["tsv_freq_sum"] = sum(int(r['frequency']) for r in tsv)
# nejčastější glosy (podle počtu typů)
out["tsv_top_glosses_types"] = collections.Counter(r['meaning'] for r in tsv).most_common(10)
tsv_by_eva = {r['eva']: r for r in tsv}

def tsv_coverage(tokens):
    n = len(tokens)
    cnt = collections.Counter(tokens)
    def w(pred):
        return sum(c for t, c in cnt.items() if pred(tsv_by_eva.get(t)))
    return {
        "n": n,
        "in_tsv": w(lambda r: r is not None),
        "nonempty_meaning": w(lambda r: r is not None and r['meaning'].strip() != ''),
        "real_meaning": w(lambda r: r is not None and r['meaning'].strip() != '' and r['meaning'].strip() != '(in dictionary, unidentified)' and '{dict}' not in r['meaning']),
        "in_dictionary_Y": w(lambda r: r is not None and r['in_dictionary'] == 'Y'),
        "confidence_LOCKED": w(lambda r: r is not None and r['confidence'] == 'LOCKED'),
        "confidence_LOCKED_HIGH": w(lambda r: r is not None and r['confidence'] in ('LOCKED', 'HIGH')),
        "lexical_category": w(lambda r: r is not None and r['category'] in ('noun', 'verb', 'function_word', 'plant_name', 'processing_term', 'liquid', 'body_part', 'state_marker')),
    }
out["tsv_coverage_ZL3b"] = tsv_coverage(zl_tok)
out["tsv_coverage_IT2a"] = tsv_coverage(it_tok)

# ---------- 3. Korpusová DB V20 (dodaná data V4) ----------
con = sqlite3.connect(BASE / "basra_voynich_v20_corpus.db")
db_n = con.execute("SELECT COUNT(*) FROM tokens").fetchone()[0]
out["db_tokens"] = db_n
out["db_tiers"] = dict(con.execute("SELECT evidence_tier, COUNT(*) FROM tokens GROUP BY 1").fetchall())
out["db_blank_decoded_v17"] = con.execute("SELECT COUNT(*) FROM tokens WHERE decoded_v17 IS NULL OR decoded_v17=''").fetchone()[0]
out["db_blank_meaning_fixed"] = con.execute("SELECT COUNT(*) FROM tokens WHERE meaning_fixed IS NULL OR meaning_fixed=''").fetchone()[0]
out["db_in_sinhala_tokens"] = con.execute("SELECT COUNT(*) FROM tokens WHERE in_sinhala=1").fetchone()[0]
out["db_in_hindi_tokens"] = con.execute("SELECT COUNT(*) FROM tokens WHERE in_hindi=1").fetchone()[0]
out["db_in_sanskrit_tokens"] = con.execute("SELECT COUNT(*) FROM tokens WHERE in_sanskrit=1").fetchone()[0]
out["db_in_pali_tokens"] = con.execute("SELECT COUNT(*) FROM tokens WHERE in_pali=1").fetchone()[0]
out["db_in_tamil_tokens"] = con.execute("SELECT COUNT(*) FROM tokens WHERE in_tamil=1").fetchone()[0]
out["db_distinct_eva"] = con.execute("SELECT COUNT(DISTINCT eva) FROM tokens").fetchone()[0]
out["db_distinct_decoded_v17"] = con.execute("SELECT COUNT(DISTINCT decoded_v17) FROM tokens").fetchone()[0]
out["db_distinct_meaning_fixed"] = con.execute("SELECT COUNT(DISTINCT meaning_fixed) FROM tokens").fetchone()[0]
out["db_eva_multi_decoded"] = con.execute("SELECT COUNT(*) FROM (SELECT eva FROM tokens GROUP BY eva HAVING COUNT(DISTINCT decoded_v17)>1)").fetchone()[0]
out["db_eva_multi_meaning"] = con.execute("SELECT COUNT(*) FROM (SELECT eva FROM tokens GROUP BY eva HAVING COUNT(DISTINCT meaning_fixed)>1)").fetchone()[0]
out["db_decoded_multi_meaning"] = con.execute("SELECT COUNT(*) FROM (SELECT decoded_v17 FROM tokens GROUP BY decoded_v17 HAVING COUNT(DISTINCT meaning_fixed)>1)").fetchone()[0]
# modální mapování EVA -> (decoded, meaning, tier, in_sinhala)
rows = con.execute("SELECT eva, decoded_v17, meaning_fixed, evidence_tier, in_sinhala, COUNT(*) n FROM tokens GROUP BY eva, decoded_v17, meaning_fixed, evidence_tier, in_sinhala").fetchall()
modal = {}
for eva, dec, mea, tier, ins, n in rows:
    if eva not in modal or n > modal[eva][4]:
        modal[eva] = (dec, mea, tier, ins, n)
out["db_modal_types"] = len(modal)
# pokrytí ZL3b modálním mapováním z DB
def db_coverage(tokens):
    cnt = collections.Counter(tokens); n = len(tokens)
    def w(pred):
        return sum(c for t, c in cnt.items() if t in modal and pred(modal[t]))
    return {"n": n,
            "in_db": w(lambda m: True),
            "tier_A": w(lambda m: m[2] == 'A'),
            "tier_AB": w(lambda m: m[2] in ('A', 'B')),
            "tier_ABC": w(lambda m: m[2] in ('A', 'B', 'C')),
            "in_sinhala": w(lambda m: m[3] == 1),
            "nonempty_meaning": w(lambda m: m[1] not in (None, '')),
            }
out["db_coverage_ZL3b"] = db_coverage(zl_tok)
out["db_coverage_IT2a"] = db_coverage(it_tok)
# TOP typy z DB
out["db_top_types"] = [(r[0], r[1], r[2], r[3], r[4]) for r in
    con.execute("SELECT eva, decoded_v17, meaning_fixed, evidence_tier, COUNT(*) n FROM tokens GROUP BY eva ORDER BY n DESC LIMIT 20")]
# forma -> in_sinhala (modální)
form_sinhala = {}
for eva, (dec, mea, tier, ins, n) in modal.items():
    if dec:
        form_sinhala.setdefault(dec, collections.Counter())[ins] += n
form_sinhala = {f: (c[1] > c[0]) for f, c in form_sinhala.items()}
# nakšatry
out["nakshatra"] = {}
for form in ['tusa', 'kuda', 'acena', 'alula', 'makhea']:
    tot = con.execute("SELECT COUNT(*) FROM tokens WHERE decoded_v17=?", (form,)).fetchone()[0]
    by_meaning = con.execute("SELECT meaning_fixed, COUNT(*) FROM tokens WHERE decoded_v17=? GROUP BY 1 ORDER BY 2 DESC", (form,)).fetchall()
    by_section = dict(con.execute("SELECT section, COUNT(*) FROM tokens WHERE decoded_v17=? GROUP BY 1", (form,)).fetchall())
    out["nakshatra"][form] = {"tokens": tot, "by_meaning": by_meaning, "by_section": by_section}
# f102v2: tusa jako opener + kuda
out["f102v2_line1"] = con.execute("SELECT eva, decoded_v17, meaning_fixed FROM tokens WHERE folio='f102v2' AND line_no=1 ORDER BY position").fetchall()
out["f102v2_kuda"] = con.execute("SELECT line_no, position, eva, decoded_v17 FROM tokens WHERE folio='f102v2' AND decoded_v17='kuda'").fetchall()
out["f102v2_tusa"] = con.execute("SELECT line_no, position, eva, decoded_v17 FROM tokens WHERE folio='f102v2' AND decoded_v17='tusa'").fetchall()
# f75r L44 (ukázka z §9.6)
out["f75r_L44_db"] = con.execute("SELECT eva, decoded_v17, meaning_fixed FROM tokens WHERE folio='f75r' AND line_no=44 ORDER BY position").fetchall()
# f112v L45 (ukázka z §9.6) — DB používá číslování řádků po foliu
out["f112v_L45_db"] = con.execute("SELECT eva, decoded_v17, meaning_fixed FROM tokens WHERE folio='f112v' AND line_no=45 ORDER BY position").fetchall()
con.close()

# ---------- 4. Permutační kontroly (náhodné klíče), 100 pokusů ----------
types = list(modal.keys())
freq = {t: zl_c.get(t, 0) for t in types}
forms = [modal[t][0] for t in types]
# P1: tokenově vážená míra in_sinhala při permutaci dekódovaných forem mezi typy
real_sinh = sum(freq[t] * (1 if form_sinhala.get(modal[t][0], False) else 0) for t in types) / max(1, sum(freq[t] for t in types if modal[t][0]))
perm_sinh = []
for _ in range(100):
    pf = forms[:]; random.shuffle(pf)
    perm_sinh.append(sum(freq[t] * (1 if form_sinhala.get(f, False) else 0) for t, f in zip(types, pf)) / max(1, sum(freq[t] for t in types if modal[t][0])))
out["perm_in_sinhala"] = {"real": real_sinh, "perm_mean": sum(perm_sinh) / len(perm_sinh),
                          "perm_max": max(perm_sinh), "perm_min": min(perm_sinh),
                          "perm_ge_real": sum(1 for v in perm_sinh if v >= real_sinh)}
# P2+P3: permutace (význam, tier) mezi typy — shlukování významů podle sekcí a větný test
# sekční počty z DB: pro každý typ podíl tokenů v sekcích (z DB tokens)
con = sqlite3.connect(BASE / "basra_voynich_v20_corpus.db")
sec_counts = collections.defaultdict(collections.Counter)
for eva, sec, n in con.execute("SELECT eva, section, COUNT(*) FROM tokens GROUP BY eva, section"):
    sec_counts[eva][sec] = n
con.close()
sections = ['HERBAL', 'ASTRO', 'COSMO', 'BALNEO', 'PHARMA', 'RECIPE', 'OTHER']
sec_tot = {s: sum(sec_counts[t][s] for t in types) for s in sections}
def meaning_concentration(assign):
    # assign: typ -> význam; statistika = tokenově vážený průměr max-sekčního podílu významu
    by_mean = collections.defaultdict(collections.Counter)
    for t in types:
        m = assign[t]
        for s in sections:
            by_mean[m][s] += sec_counts[t][s]
    tot_w, acc = 0, 0.0
    for m, cc in by_mean.items():
        n = sum(cc.values())
        if n == 0:
            continue
        tot_w += n
        acc += n * (max(cc.values()) / n)
    return acc / tot_w if tot_w else 0.0
real_assign = {t: (modal[t][1] or '') for t in types}
real_conc = meaning_concentration(real_assign)
meanings = [real_assign[t] for t in types]
perm_conc = []
for _ in range(100):
    pm = meanings[:]; random.shuffle(pm)
    perm_conc.append(meaning_concentration(dict(zip(types, pm))))
out["perm_meaning_concentration"] = {"real": real_conc, "perm_mean": sum(perm_conc) / len(perm_conc),
                                     "perm_max": max(perm_conc), "perm_min": min(perm_conc),
                                     "perm_ge_real": sum(1 for v in perm_conc if v >= real_conc)}
# P3: větný test na ZL3b řádcích: podíl řádků, kde >=50 % tokenů má tier A/B (modální)
def sentence_like(lines, tier_of):
    ok = tot = 0
    for _, ws in lines:
        if len(ws) < 3:
            continue
        tot += 1
        good = sum(1 for w in ws if tier_of.get(w) in ('A', 'B'))
        if good / len(ws) >= 0.5:
            ok += 1
    return ok, tot
real_tier = {t: modal[t][2] for t in types}
ok, tot = sentence_like(zl_lines, real_tier)
out["sentence_AB_ZL3b"] = {"lines_ok": ok, "lines_total": tot, "pct": ok / tot if tot else 0}
perm_sent = []
tiers = [real_tier[t] for t in types]
for _ in range(100):
    pt = tiers[:]; random.shuffle(pt)
    o, _ = sentence_like(zl_lines, dict(zip(types, pt)))
    perm_sent.append(o / tot if tot else 0)
out["perm_sentence_AB"] = {"real_pct": ok / tot if tot else 0, "perm_mean": sum(perm_sent) / len(perm_sent),
                           "perm_max": max(perm_sent), "perm_min": min(perm_sent)}
# P4: opakované bigramy významů v řádcích vs permutace významů
def meaning_bigram_repeat(lines, assign):
    seen = collections.Counter()
    tot_pairs = 0
    for _, ws in lines:
        ms = [assign.get(w, '') for w in ws]
        for a, b in zip(ms, ms[1:]):
            if a and b:
                seen[(a, b)] += 1; tot_pairs += 1
    rep = sum(c for c in seen.values() if c > 1)
    return rep / tot_pairs if tot_pairs else 0.0
real_rep = meaning_bigram_repeat(zl_lines, real_assign)
perm_rep = []
for _ in range(50):
    pm = meanings[:]; random.shuffle(pm)
    perm_rep.append(meaning_bigram_repeat(zl_lines, dict(zip(types, pm))))
out["perm_meaning_bigram_repeat"] = {"real": real_rep, "perm_mean": sum(perm_rep) / len(perm_rep),
                                     "perm_max": max(perm_rep), "perm_min": min(perm_rep)}

# ---------- 5. Nezávislý sinhálský lexikon (Aya, romanizovaná sinhálština) ----------
aya_path = pathlib.Path("/tmp/basra/aya_sinhala.csv")
aya_counter = collections.Counter()
if aya_path.exists():
    with open(aya_path, encoding='utf-8', errors='ignore') as fh:
        rdr = csv.DictReader(fh)
        for row in rdr:
            for col in ('romanized_input', 'romanized_target'):
                txt = (row.get(col) or '').lower()
                aya_counter.update(re.findall(r'[a-z]+', txt))
    out["aya_tokens"] = sum(aya_counter.values())
    out["aya_types"] = len(aya_counter)
    out["aya_top20"] = aya_counter.most_common(20)
    def in_aya(form):
        f = form.replace('-', '') if form else ''
        return f in aya_counter
    # tokenově vážená míra forem v Aya (DB frekvence)
    dbfreq = collections.Counter()
    con = sqlite3.connect(BASE / "basra_voynich_v20_corpus.db")
    for eva, n in con.execute("SELECT eva, COUNT(*) FROM tokens GROUP BY eva"):
        dbfreq[eva] = n
    con.close()
    tot = sum(dbfreq.values())
    real_aya = sum(n for eva, n in dbfreq.items() if modal.get(eva, ('',))[0] and in_aya(modal[eva][0])) / tot
    perm_aya = []
    for _ in range(100):
        pf = forms[:]; random.shuffle(pf)
        perm_aya.append(sum(dbfreq[t] for t, f in zip(types, pf) if in_aya(f)) / tot)
    out["aya_decoded_in_corpus"] = {"real_token_weighted": real_aya,
                                    "perm_mean": sum(perm_aya) / len(perm_aya),
                                    "perm_max": max(perm_aya), "perm_min": min(perm_aya)}
    # Spearman: frekvence EVA typu (DB) vs frekvence jeho dekódované formy v Aya
    xs, ys = [], []
    for t in types:
        if dbfreq.get(t, 0) >= 5 and modal[t][0]:
            xs.append(dbfreq[t]); ys.append(aya_counter.get(modal[t][0].replace('-', ''), 0))
    out["aya_spearman"] = {"n_types": len(xs), "rho": spearman(xs, ys)}
    perm_rho = []
    for _ in range(100):
        pf = forms[:]; random.shuffle(pf)
        m = {t: f for t, f in zip(types, pf)}
        ys2 = [aya_counter.get(m[t].replace('-', ''), 0) if m[t] else 0 for t in types if dbfreq.get(t, 0) >= 5 and m[t]]
        xs2 = [dbfreq[t] for t in types if dbfreq.get(t, 0) >= 5 and m[t]]
        perm_rho.append(spearman(xs2, ys2))
    out["aya_spearman_perm"] = {"mean": sum(perm_rho) / len(perm_rho), "max": max(perm_rho), "min": min(perm_rho)}
    # TOP20 dekódovaných forem vs Aya
    out["aya_top_decoded"] = [(r[0], r[1], aya_counter.get(r[1].replace('-', ''), 0)) for r in out["db_top_types"]]
else:
    out["aya_tokens"] = None

json.dump(out, open(BASE / "basra_ZL3b.json", "w", encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
print(json.dumps({k: out[k] for k in ["zl3b_tokens", "tsv_rows", "tsv_distinct_meaning_real", "db_tokens", "db_tiers", "db_blank_meaning_fixed"]}, ensure_ascii=False, indent=1))
print("TSV coverage ZL3b:", out["tsv_coverage_ZL3b"])
print("DB coverage ZL3b:", out["db_coverage_ZL3b"])
print("perm in_sinhala:", out["perm_in_sinhala"])
print("perm meaning concentration:", out["perm_meaning_concentration"])
print("sentence AB:", out["sentence_AB_ZL3b"], out["perm_sentence_AB"])
print("meaning bigram repeat:", out["perm_meaning_bigram_repeat"])
print("aya:", out.get("aya_decoded_in_corpus"), out.get("aya_spearman"), out.get("aya_spearman_perm"))
print("nakshatra:", json.dumps(out["nakshatra"], ensure_ascii=False, indent=1))
