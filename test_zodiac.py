import re, collections, random, pathlib, json
random.seed(11)
base=pathlib.Path.home()/"workspace/voynich/data"

# import decoder from previous test by copying function (self-contained)
ONSET = {'cth':'co','ckh':'go','cph':'vo','cfh':'mo','pch':'pe','dch':'de','tsh':'de','tch':'de','lch':'al','lk':'al','ch':'p','sh':'p','qo':'qu','ol':'lo','ot':'to','ok':'no'}
ROOT_SINGLE = {'l':'e','n':'e','k':'a','e':'e','o':'l','t':'t','r':'r','d':'d','i':'n','y':'s','s':'l','a':'o'}
def decode_core(word, onset_map=ONSET, root_map=ROOT_SINGLE):
    w=word; out=""; onset=""
    for k in sorted(onset_map, key=len, reverse=True):
        if w.startswith(k):
            onset=onset_map[k]; w=w[len(k):]; break
    out+=onset
    i=0; root_out=""; first_root=True
    while i < len(w):
        if w[i:]=='dy':
            root_out+='le'; i+=2; break
        if w[i:]=='y':
            if root_out and root_out[-1] not in 'aeiou': root_out+='a'
            elif out and out[-1] not in 'aeiou' and not root_out: root_out+='a'
            i+=1; break
        if w[i:i+2]=='ai':
            if first_root and onset and onset[-1] in 'aeiou':
                i+=2; first_root=False; continue
            root_out+='o'; i+=2; first_root=False; continue
        if w[i:i+2]=='dy' and first_root:
            root_out+='le'; i+=2; first_root=False; continue
        ch=w[i]
        if ch=='a' and first_root and onset and onset[-1] in 'aeiou':
            i+=1; first_root=False; continue
        if ch in root_map:
            if ch=='r' and i==len(w)-1: root_out+='e'
            else: root_out+=root_map[ch]
            i+=1; first_root=False; continue
        if ch=='c':
            if w[i:i+2]=='ch':
                root_out+='cc'; i+=2; first_root=False; continue
            else: return None
        if ch=='h': return None
        return None
    out+=root_out
    return out if out else None

# Italian zodiac names - modern Italian + medieval/Latin variants that Marland could claim
# Explicit list, pre-registered before decoding
ZODIAC_IT = {
 'ariete','ariet','aries',
 'toro','taurus',
 'gemelli','gemini','gemello',
 'cancro','cancer',
 'leone','leo',
 'vergine','virgo','vergina',
 'bilancia','libra',
 'scorpione','scorpio','scorpius',
 'sagittario','sagittarius',
 'capricorno','capricornus','capricorn',
 'acquario','aquarius',
 'pesci','pisces','pesce',
}
# Expected per folio (from ZL comments, parsed below)
# Parse ZL file: folio header, then following # comments until next locus, sign name is first non-empty comment line after "page NNN" ?
def parse_zodiac(path):
    text=open(path, encoding='utf-8', errors='ignore').readlines()
    folios={} # folio base -> {'sign': str, 'labels': [(locus, token)], 'cc': [...], 'ri': [...], 'all': [...]}
    current=None
    i=0
    while i < len(text):
        line=text[i]
        m=re.match(r'<(f\d+[rv][0-9]*)>', line)
        if m:
            current=m.group(1)
            basefolio=re.match(r'(f\d+[rv])', current).group(1)
            if basefolio not in folios:
                folios[basefolio]={'sign':None,'labels':[],'cc':[],'ri':[],'all':[]}
            i+=1
            continue
        # comment lines after a folio header, before first locus of that folio? Actually comments are interleaved.
        # Sign name detection: look for lines starting with '# ' + sign word in the block after folio header and before first locus? Simpler: use known mapping from manual reading (see below) and verify with comments search.
        i+=1
    return folios

# Manual sign mapping from ZL comments (verified by reading file 2026-12-09):
# f70v2 Pisces, f70v1 Aries (dark), f71r Aries (light), f71v Taurus? - need check, f72r1 Taurus (dark), f72r2 Gemini, f72r3 Cancer, f72v3 Leo, f72v2 Virgo, f72v1 Libra, f73r Scorpius, f73v Sagittarius
# Let's extract sign by searching comment blocks in file text
def extract_signs(path):
    raw=open(path, encoding='utf-8', errors='ignore').read()
    # split by folio header
    parts=re.split(r'\n(?=<f\d+[rv])', raw)
    signs={}
    for part in parts:
        hm=re.match(r'<(f\d+[rv][0-9]*)>', part)
        if not hm: continue
        folio=hm.group(1)
        base=re.match(r'(f\d+[rv])', folio).group(1)
        # find '# page' then next '# <Word>' lines
        comments=re.findall(r'^#\s*(.+)$', part, flags=re.M)
        # comments[0] is usually 'page NNN', comments[1] is sign or 'cosmological' etc.
        sign=None
        for c in comments:
            c=c.strip()
            if c.startswith('page'): continue
            if c in ('cosmological','',): continue
            # first meaningful word
            sign=c.split()[0] if c.split() else None
            break
        signs[base]=sign
    return signs

for fname in ['ZL3b-n.txt','IT2a-n.txt']:
    print(fname, extract_signs(base/fname))

# Now parse loci with types
def parse_loci(path):
    # returns dict folio_base -> {'sign':..., 'Lz': [(locus, token)], 'Cc': [...], 'Ri': [...], 'all': [...]}
    lines=open(path, encoding='utf-8', errors='ignore').readlines()
    result={}
    current_folio=None
    current_sign=None
    # we need sign per folio base: use extract_signs
    signs=extract_signs(path)
    for raw in lines:
        if raw.startswith('#'):
            continue
        m=re.match(r'<(f\d+[rv][0-9]*)\.(\d+),([@&])([A-Za-z0-9]+)>', raw)
        if not m:
            # folio header without locus?
            hm=re.match(r'<(f\d+[rv][0-9]*)>', raw)
            if hm:
                current_folio=re.match(r'(f\d+[rv])', hm.group(1)).group(1)
                if current_folio not in result:
                    result[current_folio]={'sign':signs.get(current_folio),'Lz':[],'Cc':[],'Ri':[],'all':[],'P':[]}
            continue
        folio_full, num, sep, typ = m.groups()
        folio=re.match(r'(f\d+[rv])', folio_full).group(1)
        if folio not in result:
            result[folio]={'sign':signs.get(folio),'Lz':[],'Cc':[],'Ri':[],'all':[],'P':[]}
        txt=raw.split('>',1)[1] if '>' in raw else ''
        txt=re.sub(r'<[^>]*>',' ',txt); txt=re.sub(r'\{[^}]*\}','',txt); txt=re.sub(r'\[[^\]]*\]','',txt); txt=re.sub(r'@\d+;','',txt); txt=re.sub(r'[!%$,]',' ',txt)
        words=[w.lower() for w in re.split(r'[.\s]+', txt.strip()) if re.fullmatch(r'[a-z]+', w)]
        locus=f"{folio_full}.{num}"
        for w in words:
            result[folio]['all'].append((locus,w))
            if typ in ('Lz',):
                result[folio]['Lz'].append((locus,w))
            elif typ in ('Cc',):
                result[folio]['Cc'].append((locus,w))
            elif typ in ('Ri',):
                result[folio]['Ri'].append((locus,w))
            elif typ.startswith('P'):
                result[folio]['P'].append((locus,w))
    return result

for fname in ['ZL3b-n.txt','IT2a-n.txt']:
    print(f"\n===== {fname} =====")
    res=parse_loci(base/fname)
    zodiac_folios=[f for f in sorted(res) if f in ('f70v','f71r','f71v','f72r','f72v','f73r','f73v')]
    # also f70r is cosmological, not zodiac
    print("Zodiac folios found:", [(f, res[f]['sign'], len(res[f]['Lz']), len(res[f]['Cc']), len(res[f]['all'])) for f in zodiac_folios])
    total_Lz=sum(len(res[f]['Lz']) for f in zodiac_folios)
    print(f"Total @Lz labels on zodiac folios: {total_Lz}")
    # Decode all Lz
    hits=[]
    for f in zodiac_folios:
        for locus, w in res[f]['Lz']:
            d=decode_core(w)
            if d in ZODIAC_IT:
                hits.append((f, res[f]['sign'], locus, w, d))
    print(f"@Lz labels decoding EXACTLY to an Italian/Latin zodiac name: {len(hits)} / {total_Lz}")
    for h in hits: print("  HIT:", h)
    # Per folio: expected sign
    expected_map={'f70v':'pisces','f70v1':'aries','f71r':'aries','f71v':'taurus?','f72r':'taurus/gemini/cancer','f72v':'leo/virgo/libra','f73r':'scorpio','f73v':'sagittarius'}
    # Detailed per folio using sign field
    for f in zodiac_folios:
        sign=res[f]['sign']
        dec=[(locus,w,decode_core(w)) for locus,w in res[f]['Lz']]
        # check if any decoded equals expected sign (in any variant)
        print(f"\n folio {f} sign={sign} Lz n={len(dec)}")
        print("   Lz decoded sample:", dec[:10])
        # check all tokens on folio (Cc+Ri+Lz) for zodiac names
        all_dec=[(locus,w,decode_core(w)) for locus,w in res[f]['all']]
        zod=[x for x in all_dec if x[2] in ZODIAC_IT]
        print(f"   ALL tokens on folio decoding to zodiac name: {len(zod)} / {len(all_dec)} : {zod[:20]}")
    # Leo folio specifically f72v
    print("\n--- Leo folio f72v detail ---")
    if 'f72v' in res:
        for locus,w in res['f72v']['Lz']:
            print(f"  {locus} {w} -> {decode_core(w)}")
        print("  alaiiin on f72v?", [x for x in res['f72v']['all'] if x[1]=='alaiiin'])
        print("  dyaiin on f72v?", [x for x in res['f72v']['all'] if x[1]=='dyaiin'])
    # Cancer folio f72r
    print("\n--- Cancer folio f72r alaiiin ---")
    if 'f72r' in res:
        print("  alaiiin:", [x for x in res['f72r']['all'] if x[1]=='alaiiin'])
        print("  dyaiin:", [x for x in res['f72r']['all'] if x[1]=='dyaiin'])
    # Control 1: random tokens from whole corpus, same decoder, how often zodiac name?
    # Build all tokens list
    all_toks=[]
    for f in res.values():
        all_toks.extend([w for _,w in f['all']])
    # Actually need full corpus, not just zodiac folios - reload full?
    # Use sample 5000 random tokens from zodiac Lz? No, use all tokens from previous parse? Simplify: use Lz tokens as population, random key control
    lz_words=[w for f in zodiac_folios for _,w in res[f]['Lz']]
    # Random key control: shuffle onset/root mappings 100x, decode Lz words, count zodiac hits
    onset_vals=list(ONSET.values()); root_vals=list(ROOT_SINGLE.values())
    rand_hits=[]
    for trial in range(100):
        r_onset=dict(zip(ONSET.keys(), random.sample(onset_vals, len(onset_vals))))
        r_root=dict(zip(ROOT_SINGLE.keys(), random.sample(root_vals, len(root_vals))))
        h=sum(1 for w in lz_words if decode_core(w, onset_map=r_onset, root_map=r_root) in ZODIAC_IT)
        rand_hits.append(h)
    print(f"\nRANDOM KEY CONTROL on @Lz labels (n={len(lz_words)}, 100 trials): mean hits {sum(rand_hits)/len(rand_hits):.2f}, max {max(rand_hits)}, min {min(rand_hits)}, real hits {len(hits)}")
    # Control 2: decode ALL tokens in whole manuscript (approx via res all folios) - how often zodiac name by chance?
    # We have res for all folios in this parse? parse_loci returned all folios, not just zodiac
    all_words=[w for f in res.values() for _,w in f['all']]
    zod_all=sum(1 for w in all_words if decode_core(w) in ZODIAC_IT)
    print(f"Whole corpus (this parse, n={len(all_words)}): tokens decoding to zodiac name: {zod_all} ({zod_all/len(all_words):.4f})")
    print(f"  @Lz zodiac rate: {len(hits)/total_Lz:.4f} vs whole corpus rate {zod_all/len(all_words):.4f}")
    # Save
    with open(pathlib.Path.home()/f"workspace/voynich/zodiac_{fname.split('-')[0]}.json","w",encoding='utf-8') as f:
        json.dump({'total_Lz':total_Lz,'hits':hits,'rand_mean':sum(rand_hits)/len(rand_hits),'rand_max':max(rand_hits),'whole_zod':zod_all,'whole_n':len(all_words)},f,ensure_ascii=False,indent=2)
