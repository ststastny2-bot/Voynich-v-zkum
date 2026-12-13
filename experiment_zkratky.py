import re, collections, random, math, json, pathlib
random.seed(42)
base = pathlib.Path.home()/"workspace/voynich/data"

def parse_ordered(path):
    seq=[] # list of dicts
    folio_re=re.compile(r'<(f\d+[rv][0-9]*)')
    for raw in open(path, encoding='utf-8', errors='ignore'):
        if not raw.startswith('<f'):
            continue
        m=folio_re.search(raw)
        if not m: continue
        folio=m.group(1)
        # locus id like f1r.1
        lm=re.match(r'<([^,>]+)', raw)
        locus=lm.group(1) if lm else folio
        is_para_start = ',@P0' in raw or ',*P0' in raw or '@P0' in raw.split('>')[0]
        try:
            txt=raw.split('>',1)[1]
        except: continue
        txt=re.sub(r'<[^>]*>', ' ', txt)
        txt=re.sub(r'\{[^}]*\}', '', txt)
        txt=re.sub(r'\[[^\]]*\]', '', txt)
        txt=re.sub(r'@\d+;', '', txt)
        txt=re.sub(r'[!%$,]', ' ', txt)
        parts=re.split(r'[.\s]+', txt.strip())
        words=[p.strip().lower() for p in parts if p.strip()]
        clean=[w for w in words if re.fullmatch(r'[a-z]+', w)]
        for i,w in enumerate(clean):
            seq.append({'w':w,'folio':folio,'locus':locus,'pos_in_line':i,'para_start': is_para_start and i==0,'line_idx':len(seq)})
    return seq

def lev(a,b, maxd=3):
    # early exit Levenshtein with cap
    if abs(len(a)-len(b))>maxd:
        return maxd+1
    # DP with two rows
    prev=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        cur=[i]+[0]*len(b)
        minrow=cur[0]
        for j,cb in enumerate(b,1):
            cost=0 if ca==cb else 1
            cur[j]=min(prev[j]+1, cur[j-1]+1, prev[j-1]+cost)
            if cur[j]<minrow: minrow=cur[j]
        if minrow>maxd:
            return maxd+1
        prev=cur
    return prev[-1]

for name, fname in [('ZL3b','ZL3b-n.txt'),('IT2a','IT2a-n.txt')]:
    seq=parse_ordered(base/fname)
    toks=[s['w'] for s in seq]
    print(f"\n===== {name} : N={len(toks)} =====")
    # --- A: affix inventory empirical ---
    pref2=collections.Counter(w[:2] for w in toks)
    pref3=collections.Counter(w[:3] for w in toks if len(w)>=3)
    suff2=collections.Counter(w[-2:] for w in toks)
    suff3=collections.Counter(w[-3:] for w in toks if len(w)>=3)
    print("TOP prefix 2:", pref2.most_common(12))
    print("TOP prefix 3:", pref3.most_common(12))
    print("TOP suffix 2:", suff2.most_common(12))
    print("TOP suffix 3:", suff3.most_common(12))
    # coverage by top affixes
    top_pref2=set(p for p,c in pref2.most_common(10))
    top_suff2=set(p for p,c in suff2.most_common(10))
    cov_pref=sum(1 for w in toks if w[:2] in top_pref2)/len(toks)
    cov_suff=sum(1 for w in toks if w[-2:] in top_suff2)/len(toks)
    cov_both=sum(1 for w in toks if w[:2] in top_pref2 and w[-2:] in top_suff2)/len(toks)
    print(f"Pokrytí TOP10 prefix2: {cov_pref:.3f}  TOP10 suffix2: {cov_suff:.3f}  obojí: {cov_both:.3f}  (nezávislý odhad obojí: {cov_pref*cov_suff:.3f})")
    # --- B: adjacent edit distance ---
    adj=[lev(toks[i],toks[i+1],maxd=3) for i in range(len(toks)-1)]
    adj_c=collections.Counter(adj)
    print(f"Sousední slova (n={len(adj)}): dist0={adj_c.get(0,0)} ({adj_c.get(0,0)/len(adj):.3f}) dist1={adj_c.get(1,0)} ({adj_c.get(1,0)/len(adj):.3f}) dist2={adj_c.get(2,0)} ({adj_c.get(2,0)/len(adj):.3f}) dist>=3={adj_c.get(4,0)+adj_c.get(3,0)} mean_capped={sum(adj)/len(adj):.2f}")
    # random pairs control (same folio? global random)
    rnd=[]
    for _ in range(5000):
        a,b=random.sample(toks,2)
        rnd.append(lev(a,b,maxd=3))
    rnd_c=collections.Counter(rnd)
    print(f"Náhodné páry (n=5000): dist0={rnd_c.get(0,0)} ({rnd_c.get(0,0)/len(rnd):.3f}) dist1={rnd_c.get(1,0)} ({rnd_c.get(1,0)/len(rnd):.3f}) dist2={rnd_c.get(2,0)} ({rnd_c.get(2,0)/len(rnd):.3f}) mean_capped={sum(rnd)/len(rnd):.2f}")
    # same-line vs cross-line? adjacent already same line mostly? tokens are in line order, but line breaks not preserved in seq pos? We have locus; adjacent across line break also counted. Split:
    # Recompute with locus grouping
    # --- C: near-neighbour copy rate within previous 20 tokens ---
    def copy_rate(tokens, window=20, maxd=1):
        hit=0; hit2=0; total=0
        for i in range(1,len(tokens)):
            lo=max(0,i-window)
            window_tokens=tokens[lo:i]
            # check dist<=1
            found=False; found2=False
            for w in window_tokens:
                if abs(len(w)-len(tokens[i]))>2: continue
                d=lev(tokens[i],w,maxd=2)
                if d<=1: found=True
                if d<=2: found2=True
                if found and found2: break
            if found: hit+=1
            if found2: hit2+=1
            total+=1
        return hit/total, hit2/total
    r1,r2=copy_rate(toks,20,1)
    print(f"Kopie v okně 20 předchozích tokenů: dist<=1: {r1:.3f}  dist<=2: {r2:.3f}")
    # shuffled control: shuffle token order globally (preserves unigram freq, destroys order)
    shuf=toks[:]; random.shuffle(shuf)
    sr1,sr2=copy_rate(shuf,20,1)
    print(f"KONTROLA zamíchané pořadí: dist<=1: {sr1:.3f}  dist<=2: {sr2:.3f}  (poměr reálné/zamíchané <=1: {r1/sr1 if sr1 else 0:.2f}x, <=2: {r2/sr2 if sr2 else 0:.2f}x)")
    # --- D: prefix-suffix independence ---
    # define prefix = first 2 chars if word len>=4 else whole? Use first 2 and last 2 as units
    # Build contingency for top prefixes/suffixes
    # Mutual information between pref2 and suff2
    pairs=[(w[:2], w[-2:]) for w in toks if len(w)>=4]
    cp=collections.Counter(p[0] for p in pairs); cs=collections.Counter(p[1] for p in pairs); cps=collections.Counter(pairs)
    N=len(pairs)
    mi=0.0
    for (p,s),c in cps.items():
        mi+= (c/N)*math.log((c/N)/((cp[p]/N)*(cs[s]/N)))
    print(f"Vzájemná informace prefix2-suffix2 (nat log): MI={mi:.4f}  n={N}")
    # shuffled suffix control: permute suffixes
    prefs=[p for p,s in pairs]; suffs=[s for p,s in pairs]
    random.shuffle(suffs)
    pairs_s=list(zip(prefs,suffs))
    cp2=collections.Counter(p for p,s in pairs_s); cs2=collections.Counter(s for p,s in pairs_s); cps2=collections.Counter(pairs_s)
    mi_s=0.0
    for (p,s),c in cps2.items():
        mi_s+= (c/N)*math.log((c/N)/((cp2[p]/N)*(cs2[s]/N)))
    print(f"KONTROLA zamíchané suffixy: MI={mi_s:.4f}  (reálné/zamíchané: {mi/mi_s if mi_s else 0:.2f}x)")
    # Expected vs observed for most common combo
    # e.g. qok- + -dy etc.
    # --- E: position effect: first word in line vs others ---
    first=[s['w'] for s in seq if s['pos_in_line']==0]
    rest=[s['w'] for s in seq if s['pos_in_line']>0]
    print(f"První slovo na řádku: n={len(first)} prům.délka={sum(len(w) for w in first)/len(first):.2f} TOP pref2={collections.Counter(w[:2] for w in first).most_common(5)}")
    print(f"Ostatní slova: n={len(rest)} prům.délka={sum(len(w) for w in rest)/len(rest):.2f} TOP pref2={collections.Counter(w[:2] for w in rest).most_common(5)}")
    # first word starting with 'y' / 'o' / 'd' ?
    for ch in ['y','o','d','q','c','s']:
        print(f"  začíná na '{ch}': první {sum(1 for w in first if w.startswith(ch))/len(first):.3f} vs ostatní {sum(1 for w in rest if w.startswith(ch))/len(rest):.3f}")
    # paragraph-start words
    para=[s['w'] for s in seq if s['para_start']]
    if para:
        print(f"Začátek odstavce: n={len(para)} prům.délka={sum(len(w) for w in para)/len(para):.2f} TOP={collections.Counter(para).most_common(5)} TOP pref2={collections.Counter(w[:2] for w in para).most_common(5)}")
    # --- F: synthetic copy-mutation control ---
    # Generate synthetic corpus: same length, start with random vocab word, each next word = copy random word from previous 20, mutate 1 glyph with prob 0.8 else copy exact, else new random word with prob 0.1
    vocab=list(set(toks))
    synth=[]
    for i in range(len(toks)):
        if i<20 or random.random()<0.10:
            synth.append(random.choice(vocab))
        else:
            src=random.choice(synth[-20:])
            if random.random()<0.20:
                synth.append(src)
            else:
                # mutate 1 position
                w=list(src)
                op=random.choice(['sub','del','ins'])
                if op=='sub' and w:
                    pos=random.randrange(len(w)); w[pos]=random.choice('abcdefghijklmnopqrstuvwxyz')
                elif op=='del' and len(w)>2:
                    pos=random.randrange(len(w)); del w[pos]
                else:
                    pos=random.randrange(len(w)+1); w.insert(pos, random.choice('abcdefghijklmnopqrstuvwxyz'))
                synth.append(''.join(w))
    # metrics on synth
    adj_s=[lev(synth[i],synth[i+1],maxd=3) for i in range(len(synth)-1)]
    print(f"SYNTHETICKÁ KOPIE (Timm-Schinner styl): sousední dist1={sum(1 for d in adj_s if d==1)/len(adj_s):.3f} dist0={sum(1 for d in adj_s if d==0)/len(adj_s):.3f} mean={sum(adj_s)/len(adj_s):.2f}")
    sr1_s,sr2_s=copy_rate(synth,20,1)
    print(f"SYNTHETICKÁ KOPIE copy-rate okno20: <=1: {sr1_s:.3f} <=2: {sr2_s:.3f}")
    # Save summary for this transcription
    summary={'transcription':name,'N':len(toks),'adj_dist1':adj_c.get(1,0)/len(adj),'adj_dist0':adj_c.get(0,0)/len(adj),'rand_dist1':rnd_c.get(1,0)/len(rnd),'copy_le1':r1,'copy_le2':r2,'shuf_copy_le1':sr1,'shuf_copy_le2':sr2,'MI':mi,'MI_shuf':mi_s,'first_len':sum(len(w) for w in first)/len(first),'rest_len':sum(len(w) for w in rest)/len(rest)}
    with open(pathlib.Path.home()/f"workspace/voynich/exp_{name}.json","w",encoding='utf-8') as f:
        json.dump(summary,f,ensure_ascii=False,indent=2)
