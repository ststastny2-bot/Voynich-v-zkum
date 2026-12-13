"""Test latinskych mesicu jako kotvy pro Marlanduv klic.
Navazuje na test-marland.md a test-zodiac.md, stejny core dekoder (§3.1-3.3).
Kotva: 3 slova v rimske abecede primo v rukopisu (podle komentaru v ZL3b):
  f70v2 Pisces  -> 'Mars'   (francouzsky brezen)
  f70v1 Aries   -> 'Abril'  (spanelsky duben)
  f71v  Taurus  -> 'May'    (anglicky kveten)
Nejsou to EVA tokeny, jsou to plaintext. Test: obsahuje voynichsky text na
techtez diagramech po dekodovani italske jmeno mesice (marzo/aprile/maggio)?
Predem dana kriteria: uspech = ocekavane italske jmeno mesice na vetsine
ze 3 diagramu; nahodna kontrola ~0.
"""
import re, collections, random, pathlib, json
random.seed(11)
base = pathlib.Path.home() / "workspace/voynich/data"

ONSET = {
    'cth':'co','ckh':'go','cph':'vo','cfh':'mo',
    'pch':'pe','dch':'de','tsh':'de','tch':'de',
    'lch':'al','lk':'al',
    'ch':'p','sh':'p','qo':'qu','ol':'lo','ot':'to','ok':'no',
}
ROOT_SINGLE = {
    'l':'e','n':'e','k':'a','e':'e','o':'l','t':'t','r':'r','d':'d','i':'n','y':'s','s':'l','a':'o',
}
def decode_core(word, onset_map=ONSET, root_map=ROOT_SINGLE):
    w = word; out = ""; onset = ""
    for k in sorted(onset_map, key=len, reverse=True):
        if w.startswith(k):
            onset = onset_map[k]; w = w[len(k):]; break
    out += onset
    i = 0; root_out = ""; first_root = True
    while i < len(w):
        if w[i:] == 'dy':
            root_out += 'le'; i += 2; break
        if w[i:] == 'y':
            if root_out and root_out[-1] not in 'aeiou':
                root_out += 'a'
            elif out and out[-1] not in 'aeiou' and not root_out:
                root_out += 'a'
            i += 1; break
        if w[i:i+2] == 'ai':
            if first_root and onset and onset[-1] in 'aeiou':
                i += 2; first_root = False; continue
            root_out += 'o'; i += 2; first_root = False; continue
        if w[i:i+2] == 'dy' and first_root:
            root_out += 'le'; i += 2; first_root = False; continue
        ch = w[i]
        if ch == 'a' and first_root and onset and onset[-1] in 'aeiou':
            i += 1; first_root = False; continue
        if ch in root_map:
            if ch == 'r' and i == len(w)-1:
                root_out += 'e'
            else:
                root_out += root_map[ch]
            i += 1; first_root = False; continue
        if ch == 'c':
            if w[i:i+2] == 'ch':
                root_out += 'cc'; i += 2; first_root = False; continue
            else:
                return None
        if ch == 'h':
            return None
        return None
    out += root_out
    return out if out else None

def parse_subfolio(path):
    """Return list of (subfolio, locus_id, locus_type, word). subfolio keeps f70v2/f70v1."""
    rows = []
    for raw in open(path, encoding='utf-8', errors='ignore'):
        if not raw.startswith('<f'): continue
        m = re.match(r'<(f\d+[rv][0-9]*)', raw)
        sub = m.group(1) if m else '?'
        lm = re.search(r'\.(\d+),(@|&|\+|=)([A-Za-z]+)', raw)
        locus_id = raw.split('>')[0].lstrip('<') if '>' in raw else sub
        ltype = lm.group(3) if lm else '?'
        txt = raw.split('>', 1)[1] if '>' in raw else ''
        txt = re.sub(r'<[^>]*>', ' ', txt); txt = re.sub(r'\{[^}]*\}', '', txt)
        txt = re.sub(r'\[[^\]]*\]', '', txt); txt = re.sub(r'@\d+;', '', txt); txt = re.sub(r'[!%$,]', ' ', txt)
        words = [w.lower() for w in re.split(r'[.\s]+', txt.strip()) if re.fullmatch(r'[a-z]+', w)]
        for w in words:
            rows.append((sub, locus_id, ltype, w))
    return rows

# Cilova jmena — predem, pred dekodovanim
TARGET_IT = {'marzo', 'aprile', 'maggio'}
TARGET_LAT = {'martius', 'aprilis', 'maius', 'mars', 'abril', 'may', 'mar', 'apr', 'mag'}
TARGET_ALL_MONTHS_IT = {'gennaio','febbraio','marzo','aprile','maggio','giugno','luglio',
                        'agosto','settembre','ottobre','novembre','dicembre'}
EXPECTED = {'f70v2': ('Pisces', 'marzo'), 'f70v1': ('Aries', 'aprile'), 'f71v': ('Taurus', 'maggio')}

results = {}
for name, fname in [('ZL3b', 'ZL3b-n.txt'), ('IT2a', 'IT2a-n.txt')]:
    rows = parse_subfolio(base / fname)
    toks = [w for _, _, _, w in rows]
    print(f"\n===== {name} N={len(toks)} =====")
    # 0) Jsou latinska slova vubec v EVA token streamu?
    for lat in ['mars', 'abril', 'may']:
        print(f"  EVA token '{lat}' v korpusu: {toks.count(lat)}x")
    # 1) Dekodovani vsech tokenu
    dec = [decode_core(w) for _, _, _, w in rows]
    dec_ok = [d for d in dec if d]
    print(f"  Dekodovano: {len(dec_ok)}/{len(toks)} = {len(dec_ok)/len(toks):.3f}")
    # 2) Tri diagramy s latinskym mesicem
    for sub, (sign, exp) in EXPECTED.items():
        idx = [i for i, (s, _, _, _) in enumerate(rows) if s == sub]
        sub_dec = [dec[i] for i in idx if dec[i]]
        hits_it = [d for d in sub_dec if d in TARGET_ALL_MONTHS_IT]
        hits_exp = [d for d in sub_dec if d == exp]
        hits_lat = [d for d in sub_dec if d in TARGET_LAT]
        print(f"  {sub} {sign}: n={len(idx)} dekodovano={len(sub_dec)} "
              f"ocekavane '{exp}': {len(hits_exp)}x, jakykoli italsky mesic: {len(hits_it)} {hits_it}, "
              f"latinske/francouzske/spanelske: {hits_lat}")
        # vsechny unikatni dekodovane formy na diagramu, pro kontrolu
        print(f"    unikatni dekodovane (top 25): {collections.Counter(sub_dec).most_common(25)}")
    # 3) Centralni slovo f70v2.33
    for i, (s, lid, lt, w) in enumerate(rows):
        if lid == 'f70v2.33':
            print(f"  CENTRALNI slovo f70v2.33 ({lt}): EVA '{w}' -> '{dec[i]}'  (vedle slova Mars)")
    # 4) Cely korpus: kde se vubec dekoduje na italsky mesic?
    month_hits = collections.Counter()
    month_loci = collections.defaultdict(list)
    for (s, lid, lt, w), d in zip(rows, dec):
        if d in TARGET_ALL_MONTHS_IT:
            month_hits[d] += 1
            month_loci[d].append((s, lid, w))
    print(f"  Cely korpus -> italsky mesic: {dict(month_hits)} (celkem {sum(month_hits.values())})")
    for m, locs in month_loci.items():
        print(f"    '{m}': {locs[:10]}")
    # 5) Nahodna kontrola: 100 nahodnych klicu, hity na 3 diagramech + v korpusu
    onset_vals = list(ONSET.values()); root_vals = list(ROOT_SINGLE.values())
    rand_diagram_hits = []; rand_corpus_hits = []
    for trial in range(100):
        r_onset_vals = onset_vals[:]; random.shuffle(r_onset_vals)
        r_onset = dict(zip(ONSET.keys(), r_onset_vals))
        r_root_vals = root_vals[:]; random.shuffle(r_root_vals)
        r_root = dict(zip(ROOT_SINGLE.keys(), r_root_vals))
        dh = 0; ch_ = 0
        for (s, lid, lt, w), d0 in zip(rows, dec):
            d = decode_core(w, onset_map=r_onset, root_map=r_root)
            if d in TARGET_ALL_MONTHS_IT:
                ch_ += 1
                if s in EXPECTED:
                    dh += 1
        rand_diagram_hits.append(dh); rand_corpus_hits.append(ch_)
    print(f"  NAHODNA KONTROLA (100 klicu): hity italskych mesicu na 3 diagramech: "
          f"prumer {sum(rand_diagram_hits)/100:.2f}, max {max(rand_diagram_hits)}; "
          f"v celem korpusu: prumer {sum(rand_corpus_hits)/100:.2f}, max {max(rand_corpus_hits)}")
    results[name] = {
        'N': len(toks),
        'month_hits_corpus': dict(month_hits),
        'random_diagram_mean': sum(rand_diagram_hits)/100,
        'random_diagram_max': max(rand_diagram_hits),
        'random_corpus_mean': sum(rand_corpus_hits)/100,
        'random_corpus_max': max(rand_corpus_hits),
    }
    with open(pathlib.Path.home()/f"workspace/voynich/latina_{name}.json", "w", encoding='utf-8') as f:
        json.dump(results[name], f, indent=2, ensure_ascii=False)
print("\nHotovo.")
