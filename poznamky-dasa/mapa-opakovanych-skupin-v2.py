#!/usr/bin/env python3
"""Popisná tematická mapa v2; python3 mapa-v2.py KOŘEN_REPO VÝSTUP.tsv.
Jen schválené folio ID před dekódováním; žádné výpočty prefixů/sufixů.
"""
import csv, sys, re, hashlib, json
from pathlib import Path
from collections import Counter, defaultdict
D=Path(sys.argv[1]); out=Path(sys.argv[2]); P=D/'poznamky-dasa'
CAL={3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108}; EXT={71,72,73}; ALLOW=CAL|EXT
wpath=D/'poznamky-adam/katalog-opakovanych-skupin-v2-whitelist.json'
def verify(p,s):
    if hashlib.sha256(p.read_bytes()).hexdigest()!=s: raise SystemExit('Nesouhlas SHA: '+str(p))
verify(wpath,'a0b55005e0a9883fe5318f334b076206df7f45bdc339d99d8243ca6dd50c090c')
w=json.loads(wpath.read_bytes())
assert set(w['kalibracni_folia'])==CAL and set(w['rozsirujici_folia'])==EXT and len(w['hodnotici_folia'])==80 and not ALLOW&set(w['hodnotici_folia'])
LABELS=set('L0 La Lc Lf Ln Lp Ls Lt Lx Lz Ca Cc Ri Ro'.split()); PROSE={'P','P0','Pt'}
srcs={'ZL3b':'bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc','IT2a':'7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5'}
def section(f): return 'A' if f in EXT else 'B' if f in (82,84) else 'R' if f in (106,108) else 'S58' if f==58 else 'H'
def scope(f,page,typ,meta):
    L,H,C=meta
    return [('téma',section(f)),('folio',str(f)),('panel',page),('téma×Currier',section(f)+'/'+L),('téma×ruka_FD',section(f)+'/'+H),('téma×Currier_písař',section(f)+'/'+C),('téma×typ_lokusu',section(f)+'/'+typ)]
den=Counter(); rej=Counter(); source={}; metad={}
for n,s in srcs.items():
    path=D/'data'/f'{n}-n.txt'; verify(path,s)
    for line in path.read_bytes().splitlines():
        m=re.match(rb'^<f(\d+)',line)
        if not m or int(m[1]) not in ALLOW: continue
        f=int(m[1]); body=line.decode('utf-8')
        h=re.match(r'^<(f\d+[rv]\d*)>.*',body)
        if h:
            a=dict(re.findall(r'\$([LHC])=([^\s>]+)',body))
            metad[n,h[1]]=tuple(a.get(k,'NEZNÁMÉ') if a.get(k)!='X' else 'NEZNÁMÉ' for k in 'LHC')
            continue
        m=re.fullmatch(r'<(f\d+[rv]\d*)\.([^,>]+),([@+*=~&!])([A-Za-z0-9]+)>(.*)',body)
        if not m: continue
        page,loc,flag,typ,t=m.groups(); layer='p' if typ in PROSE else 'l' if typ in LABELS else None
        if not layer: continue
        keys=scope(f,page,typ,metad[n,page]); loc=page+'.'+loc
        for slot,token in enumerate(re.split(r'\.|<->|<~>',t.replace('<%>','').replace('<$>','')),1):
            token=token.strip()
            for a,b in keys:
                if re.fullmatch('[a-z]+',token): den[n,layer,a,b]+=1
                else: rej[n,layer,a,b]+=1
            if re.fullmatch('[a-z]+',token): source[n,layer,loc,str(slot)]=(token,keys)
# Pro 71–73 v próze nula jmenovatele, nikoli absence skupin.
for n in srcs:
    for layer in ('p','l'):
        for sec in ('H','B','R','S58','A'): den[n,layer,'téma',sec]+=0
        for f in ALLOW: den[n,layer,'folio',str(f)]+=0
        for nn,page in metad:
            if nn==n: den[n,layer,'panel',page]+=0
assert all(metad['ZL3b',page]==metad['IT2a',page] for n,page in metad)
runs=defaultdict(Counter); slots=defaultdict(set); groups=defaultdict(set)
for layer,fn,sha in [('p','katalog-opakovanych-skupin-v2.tsv','66779d34f42ab32f3920fab82830ef8628406cb80ced2f7993354d0e228f25bc'),('l','katalog-opakovanych-skupin-v2-stitky.tsv','3c2e0dd5f83a9fb5154d88726cb831d600eaf8dc97f58e0369f57a36e3195c54')]:
    path=P/fn;verify(path,sha)
    for row in list(csv.reader(path.open(),delimiter='\t'))[1:]:
        n,mode,sec,page,loc,slot,t,g=row[:8]
        assert int(re.match(r'f(\d+)',page)[1]) in ALLOW
        token,keys=source[n,layer,loc,slot];assert t==token
        groups[mode].add(g)
        for a,b in keys:
            k=(n,layer,a,b,mode,g);runs[k][loc,t]+=1;slots[k].add((loc,slot))
allg=sorted(set.union(*groups.values()),key=lambda x:(len(x),x))
with out.open('w',encoding='utf-8',newline='') as fh:
    wr=csv.writer(fh,delimiter='\t',lineterminator='\n')
    wr.writerow(['přepis','vrstva','úroveň','hodnota','režim','jisté_tokeny','vyřazené_sloty',*allg])
    for n,layer,a,b in sorted(set(den)|set(rej)):
        for mode in ('A','B'):
            d=den[n,layer,a,b]; other='IT2a' if n=='ZL3b' else 'ZL3b'
            vals=[]
            for g in allg:
                k=(n,layer,a,b,mode,g); c=runs[k]; t=len(slots[k]); r=sum(c.values()); o=runs[other,layer,a,b,mode,g]
                if not d: v='NA'
                elif not t: v='0'
                else: v=f'{t}/{r}/{1000*t/d:.2f}/{sum((c&o).values())}/{len(c.keys()&o.keys())}/{len(c)}'
                vals.append(v)
            wr.writerow([n,layer,a,b,mode,d,rej[n,layer,a,b],*vals])
print('Skupiny:',allg,'řádky:',2*len(set(den)|set(rej)),'velikost:',out.stat().st_size)
