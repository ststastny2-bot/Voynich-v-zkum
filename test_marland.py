import re, collections, random, pathlib, json, math
random.seed(7)
base=pathlib.Path.home()/"workspace/voynich/data"

def parse_with_folio(path):
    seq=[] # (folio, word)
    for raw in open(path, encoding='utf-8', errors='ignore'):
        if not raw.startswith('<f'): continue
        m=re.match(r'<(f\d+[rv][0-9]*)', raw)
        folio=m.group(1) if m else '?'
        # base folio without sub-number: f72r3 -> f72r
        basefolio=re.match(r'(f\d+[rv])', folio).group(1) if re.match(r'(f\d+[rv])', folio) else folio
        txt=raw.split('>',1)[1] if '>' in raw else ''
        txt=re.sub(r'<[^>]*>',' ',txt); txt=re.sub(r'\{[^}]*\}','',txt); txt=re.sub(r'\[[^\]]*\]','',txt); txt=re.sub(r'@\d+;','',txt); txt=re.sub(r'[!%$,]',' ',txt)
        words=[w.lower() for w in re.split(r'[.\s]+', txt.strip()) if re.fullmatch(r'[a-z]+', w)]
        for w in words:
            seq.append((basefolio, w))
    return seq

# --- Marland core key as published §3.1-3.3 ---
ONSET = {
    'cth':'co','ckh':'go','cph':'vo','cfh':'mo',
    'pch':'pe','dch':'de','tsh':'de','tch':'de',
    'lch':'al','lk':'al',
    'ch':'p','sh':'p','qo':'qu','ol':'lo','ot':'to','ok':'no',
}
# longest first
ONSET_KEYS=sorted(ONSET, key=len, reverse=True)
ROOT_SINGLE = {
    'l':'e','n':'e','k':'a','e':'e','o':'l','t':'t','r':'r','d':'d','i':'n','y':'s','s':'l','a':'o',
    # 'c' and 'h' alone are not in root table; treat as unknown -> '?'
}
def decode_core(word, onset_map=ONSET, root_map=ROOT_SINGLE):
    """Deterministic greedy decoder implementing ONLY the published core tables.
    Steps: 1) onset longest match at start, 2) root left-to-right, ai->o digraph first,
    dy->le as root-initial digraph (Marland §4.1 second crib), 3) suffix -dy->le if word ends dy and not already consumed,
    4) word-final r->e, 5) -y split: final y -> a if preceding decoded is consonant else drop.
    No split rules, no elision except: if onset ends in vowel and root starts a/ai, drop that a/ai (Rule 1, simplified).
    Returns decoded string or None if unknown glyph encountered.
    """
    w=word
    out=""
    # onset
    onset=""
    for k in sorted(onset_map, key=len, reverse=True):
        if w.startswith(k):
            onset=onset_map[k]; w=w[len(k):]; break
    out+=onset
    # elision flag: onset ends in vowel?
    # root processing
    i=0
    root_out=""
    first_root=True
    while i < len(w):
        # suffix -dy at end, if remaining is exactly 'dy'
        if w[i:]=='dy':
            root_out+='le'; i+=2; break
        # suffix -y at end
        if w[i:]=='y':
            # if preceding decoded char is consonant -> a else drop
            if root_out and root_out[-1] not in 'aeiou':
                root_out+='a'
            elif out and out[-1] not in 'aeiou' and not root_out:
                root_out+='a'
            # else drop
            i+=1; break
        # digraph ai -> o
        if w[i:i+2]=='ai':
            # elision: if onset ends vowel and this is first root glyph, drop
            if first_root and onset and onset[-1] in 'aeiou':
                i+=2; first_root=False; continue
            root_out+='o'; i+=2; first_root=False; continue
        # digraph dy -> le (only root-initial, per Marland dy->le)
        if w[i:i+2]=='dy' and first_root:
            root_out+='le'; i+=2; first_root=False; continue
        ch=w[i]
        # single a elision
        if ch=='a' and first_root and onset and onset[-1] in 'aeiou':
            i+=1; first_root=False; continue
        if ch in root_map:
            # word-final r -> e
            if ch=='r' and i==len(w)-1:
                root_out+='e'
            else:
                root_out+=root_map[ch]
            i+=1; first_root=False; continue
        if ch=='c':
            # root ch -> cc per Rule 4, simplified: 'ch' -> 'cc'
            if w[i:i+2]=='ch':
                root_out+='cc'; i+=2; first_root=False; continue
            else:
                return None
        if ch=='h':
            return None
        # unknown glyph
        return None
    out+=root_out
    return out if out else None

# Marland 173 list - compiled from paper §6 table rows 1-173 (EVA->Italian as published)
# We extract Italian forms only (the decoded output). List manually transcribed from the paper tables read 2026-12-09.
MARLAND_ITALIAN = set("""lo leone pone que quale pele pelle qua done sta sale se sa la co cole poco poca loco or al go aloe alle nol poche pochi de pe po no e le o doe lone tone nole ele none pomo one pa a to te ale dele ore poe tole quae noele ne ole orle elle coe ala ste stele goe quelle gole del qual ta pedone delle pela pell tele ora peco pede loche nolle tolle da stelle ela vole ed pete nola et mole telle sala pale dol pepe logo dell dole pese toela pepa quase tose colle tosa col core donne per pel om toele loa el pole vo rone dee noelle tom ra lola pota dom sto dora nom rom eone re do tola lea eta nora quo pesa sone alone ca leale lor quel peone pelone sor volle pedo aele pego toelle del peta mo tol tale toole pelta orone orora peste qule torne gola eroe orla tolone alea cale nor pesta rota salone tolto tor asta mola oca onne pala pera por sleale so stole toro vola colla colmo colore dose fora ha nonne palmo paone polme polva vos""".split())
# Note: this set is 173-ish; some forms are standard/tentative in paper, kept as Marland's own dictionary for coverage test.
# Also add a few from earlier lines: pe, etc already included.

for name, fname in [('ZL3b','ZL3b-n.txt'),('IT2a','IT2a-n.txt')]:
    seq=parse_with_folio(base/fname)
    toks=[w for _,w in seq]
    print(f"\n===== {name} N={len(toks)} =====")
    # raw vowel-final
    raw_vf=sum(1 for w in toks if w[-1] in 'aeiou')/len(toks)  # EVA letters aeiou are not Italian vowels, this is just surface; Marland says raw EVA ~35% vowel-final - need define: EVA vowel letters? In EVA, a,e,i,o,y? Hmm. Compute with a,e,i,o as vowel-final
    # Marland raw 35% - likely counting a,e,i,o,y? Let's compute both
    raw_vf_aeio=sum(1 for w in toks if w[-1] in 'aeio')/len(toks)
    raw_vf_aeiouy=sum(1 for w in toks if w[-1] in 'aeiouy')/len(toks)
    print(f"Raw EVA vowel-final (a/e/i/o): {raw_vf_aeio:.3f}  (a/e/i/o/u/y): {raw_vf_aeiouy:.3f}  (Marland claims ~35%)")
    decoded=[]
    failed=0
    for w in toks:
        d=decode_core(w)
        if d is None:
            failed+=1; decoded.append(None)
        else:
            decoded.append(d)
    dec=[d for d in decoded if d]
    print(f"Decoder success (no unknown glyph): {len(dec)/len(toks):.3f}  failed: {failed} ({failed/len(toks):.3f})")
    vf=sum(1 for d in dec if d[-1] in 'aeiou')/len(dec) if dec else 0
    print(f"Decoded vowel-final rate: {vf:.3f}  (Marland claims 85.3%, target Italian 85-95%)")
    print(f"Decoded mean length: {sum(len(d) for d in dec)/len(dec):.2f}  (Marland §7.9: decoded 4.62 vs Italian 4.67)")
    # coverage vs Marland dictionary
    cov=sum(1 for d in dec if d in MARLAND_ITALIAN)/len(toks)
    cov_dec=sum(1 for d in dec if d in MARLAND_ITALIAN)/len(dec) if dec else 0
    print(f"Coverage vs Marland 173 list: {cov:.3f} of all tokens, {cov_dec:.3f} of decoded tokens  (Marland claims 93.7% corpus coverage)")
    # top decoded
    cnt=collections.Counter(dec)
    print("TOP decoded:", cnt.most_common(20))
    # specific crib words
    for eva in ['alaiiin','dyaiin','daiin','cheody','cheol','qol','qokdy','qoky','chedy','shedy']:
        print(f"  {eva} -> {decode_core(eva)}  count in corpus: {toks.count(eva)}")
    # pele count
    pele_tokens=sum(1 for d in dec if d in ('pele','pelle'))
    print(f"Decoded pele/pelle tokens (core decoder): {pele_tokens} ({pele_tokens/len(toks):.3f})  Marland findings page claims pele 3,856 occurrences")
    # held-out folios: Marland blind test folios
    blind=['f34r','f99r','f78r','f68r','f72r','f101r','f80r','f44v','f75r']
    # note f68r3 -> base f68r, f72r1 -> f72r
    for folio in blind:
        idx=[i for i,(f,w) in enumerate(seq) if f==folio]
        if not idx: continue
        sub_dec=[decoded[i] for i in idx if decoded[i]]
        sub_cov=sum(1 for d in sub_dec if d in MARLAND_ITALIAN)/len(idx) if idx else 0
        sub_vf=sum(1 for d in sub_dec if d[-1] in 'aeiou')/len(sub_dec) if sub_dec else 0
        print(f"  folio {folio}: n={len(idx)} coverage vs Marland list {sub_cov:.3f} vowel-final {sub_vf:.3f} decoded {len(sub_dec)/len(idx):.3f}  (Marland blind claims: f34r 87.4%, f99r 88.0%, f78r 86.5%, f68r3 91.1%, f72r1 75.5%, f101r 75.1%)")
    # random key control: shuffle onset+root mappings, same decoder structure, 100 trials
    # Build random mappings: onset outputs shuffled among Italian outputs, root outputs shuffled
    onset_vals=list(ONSET.values()); root_vals=list(ROOT_SINGLE.values())
    rand_covs=[]
    for trial in range(100):
        r_onset_vals=onset_vals[:]; random.shuffle(r_onset_vals)
        r_onset=dict(zip(ONSET.keys(), r_onset_vals))
        r_root_vals=root_vals[:]; random.shuffle(r_root_vals)
        r_root=dict(zip(ROOT_SINGLE.keys(), r_root_vals))
        # decode sample 5000 tokens for speed
        sample=random.sample(toks, 5000)
        rc=0; rd=0
        for w in sample:
            d=decode_core(w, onset_map=r_onset, root_map=r_root)
            if d:
                rd+=1
                if d in MARLAND_ITALIAN: rc+=1
        rand_covs.append(rc/len(sample))
    print(f"RANDOM KEY CONTROL (100 trials, n=5000 each, same decoder, Marland dict): mean coverage {sum(rand_covs)/len(rand_covs):.3f}  max {max(rand_covs):.3f}  min {min(rand_covs):.3f}")
    print(f"  Real coverage {cov:.3f} vs random mean ratio: {cov/(sum(rand_covs)/len(rand_covs)) if sum(rand_covs) else 0:.2f}x")
    # Save
    with open(pathlib.Path.home()/f"workspace/voynich/marland_{name}.json","w",encoding='utf-8') as f:
        json.dump({'N':len(toks),'vowel_final_decoded':vf,'coverage_marland':cov,'failed':failed/len(toks),'random_mean':sum(rand_covs)/len(rand_covs),'random_max':max(rand_covs)},f,indent=2)
