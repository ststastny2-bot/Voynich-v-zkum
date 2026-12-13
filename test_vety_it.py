"""Vetny test Marlandova klice: tvori dekodovany text na held-out foliich italske vety?
Datum: 10.12.2026. Stejny core dekoder jako test_marland.py (publik. klic §3.1-3.3).
Nezavisla kontrola: italsky slovnik 60 000 slov (napolux/paroleitaliane, GitHub),
funkcni slova, bigramy, a pozitivni kontrola = skutecny italsky text z Wikipedie
(Erboristeria + Pianta officinale + Farmacia, stazeno 10.12.2026 pres API).
Kontroly: zamichane poradi tokenu ve foliu, nahodny klic (seed 7, 20 pokusu).
"""
import re, collections, random, pathlib, json, unicodedata
random.seed(7)
base = pathlib.Path.home()/"workspace/voynich/data"
W = pathlib.Path.home()/"workspace/voynich"

ONSET = {'cth':'co','ckh':'go','cph':'vo','cfh':'mo','pch':'pe','dch':'de','tsh':'de','tch':'de',
         'lch':'al','lk':'al','ch':'p','sh':'p','qo':'qu','ol':'lo','ot':'to','ok':'no'}
ROOT_SINGLE = {'l':'e','n':'e','k':'a','e':'e','o':'l','t':'t','r':'r','d':'d','i':'n','y':'s','s':'l','a':'o'}

def decode_core(word, onset_map=ONSET, root_map=ROOT_SINGLE):
    w=word; out=""; onset=""
    for k in sorted(onset_map, key=len, reverse=True):
        if w.startswith(k):
            onset=onset_map[k]; w=w[len(k):]; break
    out+=onset; i=0; root_out=""; first_root=True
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
            root_out+=('e' if (ch=='r' and i==len(w)-1) else root_map[ch]); i+=1; first_root=False; continue
        if ch=='c':
            if w[i:i+2]=='ch':
                root_out+='cc'; i+=2; first_root=False; continue
            return None
        return None
    out+=root_out
    return out if out else None

def parse_lines(path):
    """-> list of (folio, [eva words]) per IVTFF line"""
    lines=[]
    for raw in open(path, encoding='utf-8', errors='ignore'):
        if not raw.startswith('<f'): continue
        m=re.match(r'<(f\d+[rv][0-9]*)', raw); folio=m.group(1) if m else '?'
        _bm=re.match(r'(f\d+[rv])', folio); bf=_bm.group(1) if _bm else folio
        txt=raw.split('>',1)[1] if '>' in raw else ''
        txt=re.sub(r'<[^>]*>',' ',txt); txt=re.sub(r'\{[^}]*\}','',txt); txt=re.sub(r'\[[^\]]*\]','',txt)
        txt=re.sub(r'@\d+;','',txt); txt=re.sub(r'[!%$,]',' ',txt)
        words=[w.lower() for w in re.split(r'[.\s]+', txt.strip()) if re.fullmatch(r'[a-z]+', w)]
        if words: lines.append((bf, words))
    return lines

def strip_acc(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c)!='Mn')

# independent Italian lexicon
lex=set()
for line in open(W/'italian_60000.txt', encoding='utf-8'):
    w=strip_acc(line.strip().lower())
    if re.fullmatch(r'[a-z]+', w): lex.add(w)
print(f"Nezavisly italsky slovnik: {len(lex)} slov")

# Marland own 173 list (from test_marland.py)
MARLAND=set("""lo leone pone que quale pele pelle qua done sta sale se sa la co cole poco poca loco or al go aloe alle nol poche pochi de pe po no e le o doe lone tone nole ele none pomo one pa a to te ale dele ore poe tole quae noele ne ole orle elle coe ala ste stele goe quelle gole del qual ta pedone delle pela pell tele ora peco pede loche nolle tolle da stelle ela vole ed pete nola et mole telle sala pale dol pepe logo dell dole pese toela pepa quase tose colle tosa col core donne per pel om toele loa el pole vo rone dee noelle tom ra lola pota dom sto dora nom rom eone re do tola lea eta nora quo pesa sone alone ca leale lor quel peone pelone sor volle pedo aele pego toelle del peta mo tol tale toole pelta orone orora peste qule torne gola eroe orla tolone alea cale nor pesta rota salone tolto tor asta mola oca onne pala pera por sleale so stole toro vola colla colmo colore dose fora ha nonne palmo paone polme polva vos""".split())

FUNC=set("""di che e la il lo le gli a da in con su per tra fra non si un una uno del della al ai sono era piu anche come ma se o ne ci lui lei noi voi loro questo questa quello molto tutto tutti quando dove perche dopo prima senza contro verso fino""".split())
# 'e' is in lex too; function list is standard top Italian function words (no accents)

# positive control: real Italian Wikipedia text
ctrl_text=""
for fn in ['italian_control.json','c1.json','c2.json']:
    d=json.load(open(W/fn, encoding='utf-8'))
    for p in d['query']['pages'].values():
        ctrl_text += " " + (p.get('extract') or '')
ctrl=[strip_acc(w.lower()) for w in re.findall(r"[A-Za-zÀ-ÿ]+", ctrl_text)]
ctrl=[w for w in ctrl if re.fullmatch(r'[a-z]+', w)]
print(f"Pozitivni kontrola (Wikipedia IT): {len(ctrl)} tokenu")

def metrics(tokens, label):
    dec=[decode_core(w) for w in tokens] if label!='italian' else tokens[:]
    dec=[d for d in dec if d]
    n=len(tokens)
    cov_lex=sum(1 for d in dec if d in lex)/n if n else 0
    cov_mar=sum(1 for d in dec if d in MARLAND)/n if n else 0
    func=sum(1 for d in dec if d in FUNC)/n if n else 0
    # repeated bigram rate: fraction of adjacent pairs whose bigram occurs >=2x in the sequence
    pairs=list(zip(dec, dec[1:]))
    bc=collections.Counter(pairs)
    rep=sum(1 for p in pairs if bc[p]>=2)/len(pairs) if pairs else 0
    # sentence-like lines are computed outside; here per-token only
    top=collections.Counter(dec).most_common(12)
    return dict(n=n, decoded=len(dec), cov_lex=round(cov_lex,3), cov_marland=round(cov_mar,3),
                func_rate=round(func,3), repeated_bigram=round(rep,3), top=top)

def italian_metrics(tokens):
    n=len(tokens)
    return dict(n=n, cov_lex=round(sum(1 for d in tokens if d in lex)/n,3),
                cov_marland=round(sum(1 for d in tokens if d in MARLAND)/n,3),
                func_rate=round(sum(1 for d in tokens if d in FUNC)/n,3),
                repeated_bigram=round(sum(1 for p in zip(tokens,tokens[1:]) if collections.Counter(zip(tokens,tokens[1:]))[p]>=2)/max(1,len(tokens)-1),3),
                top=collections.Counter(tokens).most_common(12))

print("\n== POZITIVNI KONTROLA (skutecna italstina) ==")
print(italian_metrics(ctrl))
# chunk control to folio size ~200 tokens for fair bigram comparison
chunk=ctrl[:200]
print("  prvnich 200 tokenu:", italian_metrics(chunk))

lines=parse_lines(base/'IT2a-n.txt')
by_folio=collections.defaultdict(list)
folio_lines=collections.defaultdict(list)
for f, ws in lines:
    by_folio[f].extend(ws); folio_lines[f].append(ws)

results={}
for folio in ['f34r','f99r','f78r','f68r','f101r','f72r']:
    toks=by_folio[folio]
    m=metrics(toks, 'dec')
    # sentence-like lines: >=50% tokens in independent lexicon
    dec_lines=[]
    for ws in folio_lines[folio]:
        d=[decode_core(w) for w in ws]; d=[x for x in d if x]
        dec_lines.append(d)
    sent_like=sum(1 for d in dec_lines if d and sum(1 for x in d if x in lex)/len(d)>=0.5)
    m['lines']=len(dec_lines); m['sentence_like_lines']=sent_like
    m['sentence_like_pct']=round(sent_like/len(dec_lines),3) if dec_lines else 0
    # shuffled control: same tokens, order shuffled -> bigram repetition should collapse if syntax is real
    sh=toks[:]; random.shuffle(sh)
    m_sh=metrics(sh,'dec')
    m['shuffled_repeated_bigram']=m_sh['repeated_bigram']
    m['shuffled_cov_lex']=m_sh['cov_lex']
    results[folio]=m
    print(f"\n== {folio} (ZL3b) n={m['n']} radku={m['lines']} ==")
    print(f"  pokryti nezavisly slovnik: {m['cov_lex']}  Marland slovnik: {m['cov_marland']}  funkcni slova: {m['func_rate']}")
    print(f"  opakovane bigramy: {m['repeated_bigram']}  (zamichano: {m['shuffled_repeated_bigram']})")
    print(f"  vety-podobne radky (>=50% slov v nezav. slovniku): {sent_like}/{m['lines']} = {m['sentence_like_pct']}")
    print(f"  TOP dekodovano: {m['top']}")
    # verbatim first 5 lines
    for ws in folio_lines[folio][:5]:
        d=[decode_core(w) for w in ws]
        print(f"    EVA: {' '.join(ws)}")
        print(f"    DEC: {' '.join(x or '?' for x in d)}")

# whole corpus
all_toks=[w for _,ws in lines for w in ws]
print("\n== CELY KORPUS ZL3b ==")
print(metrics(all_toks,'dec'))

# random key control on f34r+f101r
onset_vals=list(ONSET.values()); root_vals=list(ROOT_SINGLE.values())
for folio in ['f34r','f101r']:
    toks=by_folio[folio]; covs=[]; funcs=[]
    for trial in range(20):
        r_on=dict(zip(ONSET.keys(), random.sample(onset_vals, len(onset_vals))))
        r_ro=dict(zip(ROOT_SINGLE.keys(), random.sample(root_vals, len(root_vals))))
        dec=[decode_core(w, r_on, r_ro) for w in toks]; dec=[d for d in dec if d]
        covs.append(sum(1 for d in dec if d in lex)/len(toks))
        funcs.append(sum(1 for d in dec if d in FUNC)/len(toks))
    print(f"Nahodny klic {folio}: pokryti nezav. slovnik prumer {sum(covs)/len(covs):.3f} max {max(covs):.3f}; funkcni slova prumer {sum(funcs)/len(funcs):.3f} (realny klic: lex {results[folio]['cov_lex']}, func {results[folio]['func_rate']})")

# Italian control sentence-like lines (split control into pseudo-lines of ~7 words like Voynich lines)
pseudo=[ctrl[i:i+7] for i in range(0, len(ctrl), 7)]
sl=sum(1 for d in pseudo if sum(1 for x in d if x in lex)/len(d)>=0.5)
print(f"\nPozitivni kontrola: vety-podobne 'radky' (7 slov): {sl}/{len(pseudo)} = {sl/len(pseudo):.3f}")

with open(W/'vety_IT2a.json','w',encoding='utf-8') as f:
    json.dump({k:{kk:vv for kk,vv in v.items() if kk!='top'} for k,v in results.items()}, f, indent=2, ensure_ascii=False)
print("\nUlozeno: vety_IT2a.json")
