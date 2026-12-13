import re, collections, random, pathlib, json
random.seed(11)
base=pathlib.Path.home()/"workspace/voynich/data"
ONSET = {'cth':'co','ckh':'go','cph':'vo','cfh':'mo','pch':'pe','dch':'de','tsh':'de','tch':'de','lch':'al','lk':'al','ch':'p','sh':'p','qo':'qu','ol':'lo','ot':'to','ok':'no'}
ROOT_SINGLE = {'l':'e','n':'e','k':'a','e':'e','o':'l','t':'t','r':'r','d':'d','i':'n','y':'s','s':'l','a':'o'}
def decode_core(word):
    w=word; out=""; onset=""
    for k in sorted(ONSET, key=len, reverse=True):
        if w.startswith(k): onset=ONSET[k]; w=w[len(k):]; break
    out+=onset; i=0; root_out=""; first=True
    while i < len(w):
        if w[i:]=='dy': root_out+='le'; i+=2; break
        if w[i:]=='y':
            if root_out and root_out[-1] not in 'aeiou': root_out+='a'
            elif out and out[-1] not in 'aeiou' and not root_out: root_out+='a'
            i+=1; break
        if w[i:i+2]=='ai':
            if first and onset and onset[-1] in 'aeiou': i+=2; first=False; continue
            root_out+='o'; i+=2; first=False; continue
        if w[i:i+2]=='dy' and first: root_out+='le'; i+=2; first=False; continue
        ch=w[i]
        if ch=='a' and first and onset and onset[-1] in 'aeiou': i+=1; first=False; continue
        if ch in ROOT_SINGLE:
            root_out+= 'e' if ch=='r' and i==len(w)-1 else ROOT_SINGLE[ch]; i+=1; first=False; continue
        if ch=='c' and w[i:i+2]=='ch': root_out+='cc'; i+=2; first=False; continue
        return None
    out+=root_out; return out or None

ZOD={'ariete','aries','toro','taurus','gemelli','gemini','cancro','cancer','leone','leo','vergine','virgo','bilancia','libra','scorpione','scorpio','scorpius','sagittario','sagittarius','capricorno','capricornus','acquario','aquarius','pesci','pisces','pesce'}
# manual sign mapping verified from ZL comments
SIGN={
 'f70v2':'Pisces','f70v1':'Aries (dark)','f71r':'Aries (light)','f71v':'Taurus (light)',
 'f72r1':'Taurus (dark)','f72r2':'Gemini','f72r3':'Cancer','f72v3':'Leo','f72v2':'Virgo','f72v1':'Libra',
 'f73r':'Scorpius','f73v':'Sagittarius',
}
EXPECTED={
 'f70v2':{'pesci','pisces'},'f70v1':{'ariete','aries'},'f71r':{'ariete','aries'},'f71v':{'toro','taurus'},
 'f72r1':{'toro','taurus'},'f72r2':{'gemelli','gemini'},'f72r3':{'cancro','cancer'},'f72v3':{'leone','leo'},
 'f72v2':{'vergine','virgo'},'f72v1':{'bilancia','libra'},'f73r':{'scorpione','scorpio','scorpius'},'f73v':{'sagittario','sagittarius'},
}
def parse_subfolio(path):
    res={}
    for raw in open(path, encoding='utf-8', errors='ignore'):
        if not raw.startswith('<f'): continue
        m=re.match(r'<(f\d+[rv][0-9]*)\.(\d+),([@&])([A-Za-z0-9]+)>', raw)
        if not m: continue
        folio, num, sep, typ = m.groups()
        if folio not in SIGN: continue
        if folio not in res: res[folio]={'Lz':[],'Cc':[],'Ri':[],'all':[]}
        txt=raw.split('>',1)[1] if '>' in raw else ''
        txt=re.sub(r'<[^>]*>',' ',txt); txt=re.sub(r'\{[^}]*\}','',txt); txt=re.sub(r'\[[^\]]*\]','',txt); txt=re.sub(r'@\d+;','',txt); txt=re.sub(r'[!%$,]',' ',txt)
        words=[w.lower() for w in re.split(r'[.\s]+', txt.strip()) if re.fullmatch(r'[a-z]+', w)]
        locus=f"{folio}.{num}"
        for w in words:
            res[folio]['all'].append((locus,w))
            if typ=='Lz': res[folio]['Lz'].append((locus,w))
            elif typ=='Cc': res[folio]['Cc'].append((locus,w))
            elif typ=='Ri': res[folio]['Ri'].append((locus,w))
    return res

for fname in ['ZL3b-n.txt','IT2a-n.txt']:
    res=parse_subfolio(base/fname)
    print(f"\n===== {fname} =====")
    total_Lz=sum(len(v['Lz']) for v in res.values()); total_all=sum(len(v['all']) for v in res.values())
    print(f"12 zodiac diagrams, total @Lz labels: {total_Lz}, total tokens on zodiac folios: {total_all}")
    hits_Lz=0; hits_all=0; hits_expected=0
    for folio in sorted(res, key=lambda x: list(SIGN).index(x)):
        v=res[folio]
        lz_hits=[(l,w,decode_core(w)) for l,w in v['Lz'] if decode_core(w) in ZOD]
        all_hits=[(l,w,decode_core(w)) for l,w in v['all'] if decode_core(w) in ZOD]
        exp_hits=[x for x in all_hits if x[2] in EXPECTED[folio]]
        hits_Lz+=len(lz_hits); hits_all+=len(all_hits); hits_expected+=len(exp_hits)
        print(f"{folio} {SIGN[folio]:16} Lz n={len(v['Lz']):2} Cc n={len(v['Cc']):3} all n={len(v['all']):3} | Lz->zodiac: {len(lz_hits)} | all->zodiac: {len(all_hits)} {all_hits} | expected sign hit: {len(exp_hits)}")
    print(f"TOTAL: Lz->any zodiac {hits_Lz}/{total_Lz}, all->any zodiac {hits_all}/{total_all}, all->EXPECTED sign {hits_expected}/12 diagrams")
    # random control on Lz
    lz_words=[w for v in res.values() for _,w in v['Lz']]
    rand=[]
    for _ in range(100):
        r_onset=dict(zip(ONSET.keys(), random.sample(list(ONSET.values()), len(ONSET))))
        r_root=dict(zip(ROOT_SINGLE.keys(), random.sample(list(ROOT_SINGLE.values()), len(ROOT_SINGLE))))
        # decode with random maps using same function logic - need inline: reuse decode_core with maps? simplify: call a version
        # We'll just reuse decode_core by temporarily swapping globals - easier: implement inline
        def dec_rand(word):
            w=word; out=""; onset=""
            for k in sorted(r_onset, key=len, reverse=True):
                if w.startswith(k): onset=r_onset[k]; w=w[len(k):]; break
            out+=onset; i=0; root_out=""; first=True
            while i < len(w):
                if w[i:]=='dy': root_out+='le'; i+=2; break
                if w[i:]=='y':
                    if root_out and root_out[-1] not in 'aeiou': root_out+='a'
                    elif out and out[-1] not in 'aeiou' and not root_out: root_out+='a'
                    i+=1; break
                if w[i:i+2]=='ai':
                    if first and onset and onset[-1] in 'aeiou': i+=2; first=False; continue
                    root_out+='o'; i+=2; first=False; continue
                if w[i:i+2]=='dy' and first: root_out+='le'; i+=2; first=False; continue
                ch=w[i]
                if ch=='a' and first and onset and onset[-1] in 'aeiou': i+=1; first=False; continue
                if ch in r_root:
                    root_out+= 'e' if ch=='r' and i==len(w)-1 else r_root[ch]; i+=1; first=False; continue
                if ch=='c' and w[i:i+2]=='ch': root_out+='cc'; i+=2; first=False; continue
                return None
            out+=root_out; return out or None
        rand.append(sum(1 for w in lz_words if dec_rand(w) in ZOD))
    print(f"Random key control on Lz (100 trials): mean {sum(rand)/len(rand):.2f}, max {max(rand)}, real {hits_Lz}")
    with open(pathlib.Path.home()/f"workspace/voynich/zodiac2_{fname.split('-')[0]}.json","w",encoding='utf-8') as f:
        json.dump({'total_Lz':total_Lz,'total_all':total_all,'hits_Lz':hits_Lz,'hits_all':hits_all,'hits_expected':hits_expected,'rand_mean':sum(rand)/len(rand),'rand_max':max(rand)},f,indent=2)
