#!/usr/bin/env python3
"""Nezávislá reprodukce popisného katalogu v2 (#12, 29. 12. 2026).
Použití: python3 poznamky-dasa/audit-katalogu-v2.py [kořen repozitáře].
Pouze čtení; zámek 80 folií zachován, před dekódováním se kontroluje identifikátor folia.
Bez importu reprodukčního .cjs, inferenčních testů a změny kritérií.
"""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import groupby
import re, json, hashlib, csv, sys
D=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
P=D/'poznamky-dasa'
A=D/'poznamky-adam'
CAL={3,5,10,15,17,22,24,29,34,36,46,48,58,82,84,87,96,106,108}
EXT={71,72,73}
ALLOW=CAL|EXT
LABELS=set('L0 La Lc Lf Ln Lp Ls Lt Lx Lz Ca Cc Ri Ro'.split())
PROSE={'P','P0','Pt'}
EXCLUDED={'P1','Pb','Pc','Pr'}
def section(f):
    return 'A' if f in EXT else 'B' if f in (82,84) else 'R' if f in (106,108) else 'S58' if f==58 else 'H'
def h(raw): return hashlib.sha256(raw).hexdigest()
def valid(t): return bool(re.fullmatch('[a-z]+',t))
def load(name):
    records=defaultdict(list); cover=defaultdict(Counter); cause=Counter(); excluded=Counter(); inventories=set()
    raw=(D/'data'/f'{name}-n.txt').read_bytes()
    for line in raw.splitlines():
        # Check only physical folio first. No other matching/decoding of withheld content.
        m=re.match(rb'^<f(\d+)',line)
        if not m: continue
        f=int(m[1]); inventories.add(f)
        if f not in ALLOW: continue
        match=re.fullmatch(r'<(f\d+[rv]\d*)\.([^,>]+),([@+*=~&!])([A-Za-z0-9]+)>(.*)',line.decode('utf-8'))
        if not match: continue
        page,loc,flag,typ,body=match.groups()
        if typ in EXCLUDED: excluded[typ]+=1
        layer='p' if typ in PROSE else 'l' if typ in LABELS else None
        if not layer: continue
        cover[layer,f,'rows'][typ]+=1
        parts=re.split(r'(\.|<->|<~>)',body.replace('<%>','').replace('<$>',''))
        words=[s.strip() for s in parts[::2]]; separators=parts[1::2]
        for j,t in enumerate(words):
            if not valid(t):
                cover[layer,f,'rejected'][typ]+=1
                if f in EXT:
                    cause['total']+=1
                    if re.search(r'<![^>]*>',t): cause['has_annotation']+=1
                    if valid(re.sub(r'<![^>]*>','',t)): cause['annotation_only_blocks_token']+=1
                    if ',' in t: cause['has_comma']+=1
                    if not t: cause['empty']+=1
                continue
            cover[layer,f,'token'][typ]+=1
            prev=words[j-1] if j>0 and separators[j-1]=='.' and valid(words[j-1]) else ''
            nxt=words[j+1] if j+1<len(words) and separators[j]=='.' and valid(words[j+1]) else ''
            records[layer].append((f,page,page+'.'+loc,j+1,t,prev,nxt,typ))
    return records, cover, cause, excluded,inventories
def split_b(t):
    pos=0
    while pos<len(t):
        if t[pos:pos+3] in ('ckh','cth','cph','cfh'): n=3
        elif t[pos:pos+2] in ('ch','sh'): n=2
        else: n=1
        yield t[pos:pos+n]
        pos+=n
def freq(v,t): return str(v[t]) if t else ''
def gen(name, layer, rows):
    v=Counter(x[4] for x in rows)
    out=[]
    for f,page,loc,slot,t,prev,nxt,typ in rows:
        for mode,units in [('A',list(t)),('B',list(split_b(t)))]:
            off=0
            for u,grp in groupby(units):
                n=len(list(grp)); g=u*n
                if n>1:
                    L,R=t[:off],t[off+len(g):]
                    LR=L+R
                    fs=[freq(v,s) for s in (L,R,LR)]
                    tail=[typ,typ[0]] if layer=='l' else fs
                    out.append([name,mode,section(f),page,loc,str(slot),t,g,str(n),str(off),L,R,LR,*fs,prev,nxt,'NEOVERENO',*tail])
                off+=len(g)
    return out,v
def parse_tsv(p): return list(csv.reader(p.open(encoding='utf-8'),delimiter='\t'))
# Vstupní a výstupní integrita (od kontrolovaného commitu 66313819).
def require(condition, label):
    if not condition: raise SystemExit('NESOULAD: '+label)
locked={
 D/'data/ZL3b-n.txt':'bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc',
 D/'data/IT2a-n.txt':'7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5',
 A/'katalog-opakovanych-skupin-v2-pravidla-zamcena.md':'90daf384ae8d2310fc7f2b67880ab95650a0b513f23f51cd6fb31c8d53730ee1',
 A/'katalog-opakovanych-skupin-v2-whitelist.json':'a0b55005e0a9883fe5318f334b076206df7f45bdc339d99d8243ca6dd50c090c',
 P/'katalog-opakovanych-skupin-v1.tsv':'fbedcbd6c73c6d9f9cfb49a5650066f9192d5eb8551c3271c21782cf97e7ba05',
 P/'katalog-opakovanych-skupin-v2.tsv':'66779d34f42ab32f3920fab82830ef8628406cb80ced2f7993354d0e228f25bc',
 P/'katalog-opakovanych-skupin-v2-stitky.tsv':'3c2e0dd5f83a9fb5154d88726cb831d600eaf8dc97f58e0369f57a36e3195c54',
 P/'katalog-opakovanych-skupin-v2.md':'e266fa095add53691b05fdccdb01b96f7f7b3a762bd21d5701f617fd59763436'
}
for path,sha in locked.items(): require(h(path.read_bytes())==sha,str(path.name)+' SHA-256')
w=json.loads((A/'katalog-opakovanych-skupin-v2-whitelist.json').read_bytes())
historical=w.pop('whitelist_sha256')
require(historical=='1a1ec44aba0b0cad134850a58c8b6fcc5d65ea6b85572bf90e919e7d21383fda','historický otisk uložený v souboru')
require(h(json.dumps(w,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode())=='db870f45d932ef81a5718736ae22d1610386265f77a58ecbd3aee6f84bbfb8b2','nový kanonický otisk')
hold=set(w['hodnotici_folia'])
require(CAL==set(w['kalibracni_folia']) and EXT==set(w['rozsirujici_folia']) and len(hold)==80 and not hold&ALLOW and not CAL&EXT and len(hold|ALLOW)==102 and hold|ALLOW==set(w['vsechna_folia_v_prepisech']),'whitelist')
print('Ověřeno 8 SHA-256, nový kanonický otisk a whitelist 19/80/3.')
manifest=json.loads((P/'katalog-opakovanych-skupin-v2-beh.json').read_bytes())
for name,sha in manifest['vystupy_sha256'].items(): require(h((P/name).read_bytes())==sha,'manifest '+name)
results={}; allrows={'p':[],'l':[]}; covers={}
for name in ['ZL3b','IT2a']:
    records,cover,cause,excluded,inv=load(name)
    require(inv==hold|ALLOW,name+' inventář identifikátorů')
    covers[name]=cover
    results[name]={'inventory':len(inv),'missing_allowed':sorted(ALLOW-inv),'excl':dict(excluded),'ext_reject_causes':dict(cause)}
    for layer in ['p','l']:
        rows,v=gen(name,layer,records[layer]); allrows[layer]+=rows
        results[name][layer]={'catalog_rows':len(rows),'vocab_types':len(v),'vocab_tokens':sum(v.values()),'vocab_sha':h(json.dumps(dict(v),sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()),'coverage':{kind:sum(sum(c.values()) for (la,f,k),c in cover.items() if la==layer and k==kind) for kind in ['rows','token','rejected']},'ext_coverage':{kind:sum(sum(c.values()) for (la,f,k),c in cover.items() if la==layer and k==kind and f in EXT) for kind in ['rows','token','rejected']}}
print(json.dumps(results,indent=2,ensure_ascii=False))
for layer,fn in [('p','v2.tsv'),('l','v2-stitky.tsv')]:
    pub=parse_tsv(P/('katalog-opakovanych-skupin-'+fn)); got=allrows[layer]
    expected=pub[1:]
    changes=sum(x!=y for x,y in zip(expected,got))+abs(len(expected)-len(got))
    print(fn,'expected',len(expected),'computed',len(got),'different rows',changes,'exact sha',h(('\t'.join(pub[0])+'\n'+'\n'.join('\t'.join(x) for x in got)+'\n').encode()))
    if changes:
        for i,(a,b) in enumerate(zip(expected,got)):
            if a!=b: print('first difference',i+2,a,b);break
    require(changes==0,fn+' row comparison')
v1=parse_tsv(P/'katalog-opakovanych-skupin-v1.tsv')[1:]
print('v1 projection exact:',v1==[x[:19] for x in allrows['p']])
require(v1==[x[:19] for x in allrows['p']],'v1 projection')
# Descriptive tables, compare with MD. No new tests.
def groupstats(rows,name,mode,g):
    s=[r for r in rows if r[0]==name and r[1]==mode and r[7]==g]
    oth=[r for r in rows if r[0]!=name and r[1]==mode and r[7]==g]
    pairs=lambda a:Counter((r[4],r[6],r[7]) for r in a)
    return s,oth,pairs(s),pairs(oth)
md=(P/'katalog-opakovanych-skupin-v2.md').read_text(encoding='utf-8')
sectionhead='';subhead='';errs=[];n_table=Counter()
frac=lambda n,d:f'{n}/{d}'
for line in md.splitlines():
    if line.startswith('## '): sectionhead=line[3:];subhead=''
    elif line.startswith('### '): subhead=line[4:]
    elif line.startswith('| ') and not line.startswith('|---'):
        cols=[x.strip() for x in line.strip('|').split('|')]
        if sectionhead.startswith('Tematické rozložení') and subhead.startswith(('ZL3b','IT2a')) and len(cols)>=9 and cols[1] in ('A','B'):
            layer='l' if 'popisků' in sectionhead else 'p'; name=subhead.split()[0]; g,mode=cols[:2]
            s,oth,_,_=groupstats(allrows[layer],name,mode,g)
            secs=['H','B','S58','R']+(['A'] if layer=='l' else [])
            for idx,sec in enumerate(secs,2):
                count=len({(r[4],r[5]) for r in s if r[2]==sec})
                den=sum(sum(c.values()) for (la,f,k),c in covers[name].items() if la==layer and k=='token' and section(f)==sec)
                val=f'{count} ({1000*count/den:.2f})' if den else f'{count} (NaN)'
                if val!=cols[idx]: errs.append((subhead,g,mode,sec,val,cols[idx]))
                n_table['thematic_cells']+=1
            for val,exp in zip([len({(r[4],r[5]) for r in s}),len(s),len({r[6] for r in s})],cols[2+len(secs):]):
                if str(val)!=exp: errs.append((subhead,g,mode,val,exp))
                n_table['thematic_cells']+=1
        elif sectionhead.startswith('Samostatnost') and cols[0] in ('ZL3b','IT2a'):
            layer='l' if 'popisků' in sectionhead else 'p'; name,g=cols[:2];s,oth,a,b=groupstats(allrows[layer],name,'B',g)
            vals=[frac(sum(int(r[j])>0 for r in s if r[j]!=''),sum(r[j]!='' for r in s)) for j in (13,14,15)]
            vals += [frac(len(a.keys()&b.keys()),len(a)), frac(sum((a&b).values()),sum(a.values())) if b else '—',frac(sum(bool(r[16]) for r in s),len(s)),frac(sum(bool(r[17]) for r in s),len(s))]
            for val,exp in zip(vals,cols[2:]):
                if val!=exp:errs.append((sectionhead,name,g,val,exp))
                n_table['context_cells']+=1
        elif sectionhead.startswith('Stratifikace') and cols[0] in ('ZL3b','IT2a'):
            layer='l' if 'popisků' in subhead else 'p';name,g=cols[:2];s,_,_,_=groupstats(allrows[layer],name,'B',g)
            for i,exp in enumerate(cols[2:],1):
                subset=[r for r in s if r[12] and min(len(r[12]),6)==i]
                val=frac(sum(int(r[15])>0 for r in subset),len(subset))
                if val!=exp: errs.append((subhead,name,g,i,val,exp))
                n_table['stratified_cells']+=1
print('table audit',dict(n_table),'errors',len(errs),errs[:10])

require(not errs,'report tables')
# Ověření všech počtů vrstev z manifestu a čtyř slovníků, ne jen TSV.
for name,t in results.items():
    for layer,key in [('p','hlavni_vrstva'),('l','vrstva_popisku')]:
        obs=t[layer]; ref=manifest[key][name]
        if layer=='p':
            require(obs['coverage']=={'rows':ref['radky'],'token':ref['tokeny'],'rejected':ref['vyrazene']},name+' pokrytí prózy')
            vkey='slovnik_v1_sha256'
        else:
            require(obs['coverage']=={'rows':ref['radky'],'token':ref['tokeny'],'rejected':ref['vyrazene']},name+' pokrytí popisků')
            e=ref['folia_71_73']
            require(obs['ext_coverage']=={'rows':e['radky'],'token':e['tokeny'],'rejected':e['vyrazene']},name+' rozšíření')
            vkey='slovnik_popisku_sha256'
        require(obs['vocab_sha']==manifest[key][vkey][name],name+' slovník '+layer)
    require(t['p']['ext_coverage']=={'rows':0,'token':0,'rejected':0},name+' próza 71–73')
    types=Counter()
    for (la,f,k),c in covers[name].items():
        if la=='l' and f in EXT and k=='rows': types.update(c)
    require(types=={'Cc':31,'Lz':254},name+' typy lokusů')
for layer,key in [('p','hlavni_vrstva'),('l','vrstva_popisku')]:
    require(len(allrows[layer])==manifest[key]['datovych_radku'],key+' počet výstupů')
require(n_table=={'thematic_cells':510,'context_cells':245,'stratified_cells':210},'rozsah kontroly tabulek')
print('Manifest: pokrytí, 4 slovníky, nulová próza 71–73, typy lokusů a počty souhlasí.')
