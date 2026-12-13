import re, collections, random, math, pathlib
random.seed(123)
base=pathlib.Path.home()/"workspace/voynich/data"
def parse_ordered(path):
    seq=[]
    folio_re=re.compile(r'<(f\d+[rv][0-9]*)')
    for raw in open(path, encoding='utf-8', errors='ignore'):
        if not raw.startswith('<f'): continue
        m=folio_re.search(raw)
        if not m: continue
        folio=m.group(1)
        lm=re.match(r'<([^,>]+)', raw); locus=lm.group(1) if lm else folio
        is_para = '@P0' in raw.split('>')[0] or '*P0' in raw.split('>')[0]
        txt=raw.split('>',1)[1] if '>' in raw else ''
        txt=re.sub(r'<[^>]*>',' ',txt); txt=re.sub(r'\{[^}]*\}','',txt); txt=re.sub(r'\[[^\]]*\]','',txt); txt=re.sub(r'@\d+;','',txt); txt=re.sub(r'[!%$,]',' ',txt)
        words=[p.strip().lower() for p in re.split(r'[.\s]+', txt.strip()) if p.strip()]
        clean=[w for w in words if re.fullmatch(r'[a-z]+', w)]
        for i,w in enumerate(clean):
            seq.append({'w':w,'folio':folio,'pos':i,'para': is_para and i==0})
    return seq

def lev(a,b, maxd=2):
    if abs(len(a)-len(b))>maxd: return maxd+1
    prev=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        cur=[i]+[0]*len(b)
        for j,cb in enumerate(b,1):
            cur[j]=min(prev[j]+1, cur[j-1]+1, prev[j-1]+(0 if ca==cb else 1))
        prev=cur
    return prev[-1]

seq=parse_ordered(base/'ZL3b-n.txt')
toks=[s['w'] for s in seq]
print(f"N={len(toks)}")

# Lag curve: for lag L, proportion of pairs at distance L with lev<=1
for lag in [1,2,3,5,10,20,50,100,500]:
    hits=0; n=0
    # sample 2000 positions
    idxs=random.sample(range(lag, len(toks)), 2000)
    for i in idxs:
        if lev(toks[i], toks[i-lag],2)<=1: hits+=1
        n+=1
    print(f"lag {lag}: lev<=1 {hits/n:.3f} (n=2000)")

# shuffled lag (should be flat ~ random)
print("--- shuffled lag 1,20 ---")
shuf=toks[:]; random.shuffle(shuf)
for lag in [1,20]:
    hits=sum(1 for i in random.sample(range(lag,len(shuf)),2000) if lev(shuf[i], shuf[i-lag],2)<=1)
    print(f"shuf lag {lag}: {hits/2000:.3f}")

# Combo sparsity: prefix2 x suffix2
pairs=[(w[:2], w[-2:]) for w in toks if len(w)>=4]
prefs=sorted(set(p for p,s in pairs)); suffs=sorted(set(s for p,s in pairs))
obs=set(pairs)
print(f"\nPrefix2 distinct: {len(prefs)}  Suffix2 distinct: {len(suffs)}  possible combos: {len(prefs)*len(suffs)}  observed combos: {len(obs)} ({len(obs)/(len(prefs)*len(suffs)):.3f})")
# Expected under random recombination preserving marginals: simulate by shuffling suffixes 5x
for trial in range(3):
    suff_list=[s for p,s in pairs]; random.shuffle(suff_list)
    sim=set(zip([p for p,s in pairs], suff_list))
    print(f"  shuffled recombination trial {trial}: observed combos {len(sim)} ({len(sim)/(len(prefs)*len(suffs)):.3f})")
# Top prefixes: how many suffixes does each combine with?
cnt_pref=collections.Counter(p for p,s in pairs)
cnt_suff=collections.Counter(s for p,s in pairs)
for p,c in collections.Counter([p for p,s in pairs]).most_common(8):
    distinct_suff=len(set(s for pp,s in pairs if pp==p))
    print(f"prefix '{p}' n={c} distinct suffixes={distinct_suff}")
for s,c in collections.Counter([s for p,s in pairs]).most_common(8):
    distinct_pref=len(set(p for p,ss in pairs if ss==s))
    print(f"suffix '{s}' n={c} distinct prefixes={distinct_pref}")

# Paragraph-start vs overall initial letter
para=[s['w'] for s in seq if s['para']]
first_letter_para=collections.Counter(w[0] for w in para)
first_letter_all=collections.Counter(w[0] for w in toks)
print(f"\nParagraph-start n={len(para)}")
for ch in sorted(first_letter_all):
    print(f" '{ch}': para {first_letter_para.get(ch,0)/len(para):.3f} vs all {first_letter_all[ch]/len(toks):.3f}")
# First word in line vs para?
# Check 'p' words: where do they occur?
p_words=[i for i,w in enumerate(toks) if w.startswith('p')]
print(f"\nWords starting 'p': {len(p_words)} ({len(p_words)/len(toks):.3f} of all)")
# position in line for p-words
pos_para=sum(1 for s in seq if s['para'] and s['w'].startswith('p'))
print(f" p-words that are paragraph-start: {pos_para} / {len(para)} para-starts are p- ({pos_para/len(para):.3f}), vs p-words overall")
# Check words starting with 'p' + second letter
print(" p- prefix2:", collections.Counter(w[:2] for w in toks if w.startswith('p')).most_common(8))
print(" para-start prefix2:", collections.Counter(w[:2] for w in para).most_common(8))

# MI for synthetic copy corpus from previous run? Re-generate quickly with same method as before but compute MI
# Use vocab from real, generate copy corpus length 10000 for speed
vocab=list(set(toks))
synth=[]
for i in range(10000):
    if i<20 or random.random()<0.10:
        synth.append(random.choice(vocab))
    else:
        src=random.choice(synth[-20:])
        if random.random()<0.20:
            synth.append(src)
        else:
            w=list(src); op=random.choice(['sub','del','ins'])
            if op=='sub' and w:
                w[random.randrange(len(w))]=random.choice('abcdefghijklmnopqrstuvwxyz')
            elif op=='del' and len(w)>2:
                del w[random.randrange(len(w))]
            else:
                w.insert(random.randrange(len(w)+1), random.choice('abcdefghijklmnopqrstuvwxyz'))
            synth.append(''.join(w))
pairs_s=[(w[:2], w[-2:]) for w in synth if len(w)>=4]
cp=collections.Counter(p for p,s in pairs_s); cs=collections.Counter(s for p,s in pairs_s); cps=collections.Counter(pairs_s); N=len(pairs_s)
mi=sum((c/N)*math.log((c/N)/((cp[p]/N)*(cs[s]/N))) for (p,s),c in cps.items())
print(f"\nSynthetic copy corpus MI prefix2-suffix2: {mi:.4f} (real was 0.2801, shuffled 0.0835)")
print(f"Synthetic distinct prefix2: {len(set(p for p,s in pairs_s))} suffix2: {len(set(s for p,s in pairs_s))} combos observed: {len(set(pairs_s))}")
