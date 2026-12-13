import re, collections, math, json, pathlib
base = pathlib.Path.home()/"workspace/voynich/data"

def parse(path):
    tokens=[]; lines=[]; per_folio=collections.defaultdict(list)
    folio_re=re.compile(r'<(f\d+[rv][0-9]*)')
    for raw in open(path, encoding='utf-8', errors='ignore'):
        if not raw.startswith('<f'):
            continue
        m=folio_re.search(raw)
        if not m: continue
        folio=m.group(1)
        # text after first >
        try:
            txt=raw.split('>',1)[1]
        except: continue
        # remove markup: <...>, {...}, [...], @123; , <!...>, <%>, <$>
        txt=re.sub(r'<[^>]*>', ' ', txt)
        txt=re.sub(r'\{[^}]*\}', '', txt)
        txt=re.sub(r'\[[^\]]*\]', '', txt)
        txt=re.sub(r'@\d+;', '', txt)
        txt=re.sub(r'[!%$,]', ' ', txt)
        # ? is uncertain char, keep? remove ? and keep rest? For stats, drop tokens containing ?
        # split on . and whitespace
        parts=re.split(r'[.\s]+', txt.strip())
        words=[p.strip().lower() for p in parts if p.strip()]
        # filter empty, and tokens with ? or weird chars - keep note
        clean=[w for w in words if re.fullmatch(r'[a-z]+', w)]
        lines.append((folio, clean))
        tokens.extend(clean)
        per_folio[folio].extend(clean)
    return tokens, lines, per_folio

def section_of(folio):
    m=re.match(r'f(\d+)([rv])', folio)
    if not m: return 'neznámá'
    n=int(m.group(1))
    if 1 <= n <= 66: return 'Herbal'
    if 67 <= n <= 73: return 'Astronomická'
    if 75 <= n <= 84: return 'Biologická / balneologická'
    if 85 <= n <= 86: return 'Kosmologická'
    if 87 <= n <= 102: return 'Farmaceutická'
    if 103 <= n <= 116: return 'Recepty'
    if n==74: return 'chybí / 74'
    return 'jiná'

results={}
for name, fname in [('ZL3b','ZL3b-n.txt'),('IT2a','IT2a-n.txt'),('RF1b','RF1b-er.txt')]:
    tokens, lines, per_folio = parse(base/fname)
    cnt=collections.Counter(tokens)
    lens=[len(w) for w in tokens]
    # Zipf: top 20 freq vs rank
    most=cnt.most_common(20)
    # hapax
    hapax=sum(1 for c in cnt.values() if c==1)
    # words per line
    wpl=[len(l[1]) for l in lines]
    results[name]={
        'tokens': len(tokens),
        'types': len(cnt),
        'ttr': len(cnt)/len(tokens) if tokens else 0,
        'hapax_types': hapax,
        'hapax_share_types': hapax/len(cnt) if cnt else 0,
        'lines': len(lines),
        'folios': len(per_folio),
        'avg_word_len': sum(lens)/len(lens) if lens else 0,
        'avg_words_per_line': sum(wpl)/len(wpl) if wpl else 0,
        'most_common': most,
        'len_dist': sorted(collections.Counter(lens).items()),
    }
    print(f"\n=== {name} {fname} ===")
    print(f"tokeny: {len(tokens)}  typy: {len(cnt)}  TTR: {len(cnt)/len(tokens):.4f}")
    print(f"hapax legomena (typy 1x): {hapax} ({hapax/len(cnt)*100:.1f}% typů)")
    print(f"řádky: {len(lines)}  folia: {len(per_folio)}  prům. délka slova: {sum(lens)/len(lens):.2f}  prům. slov/řádek: {sum(wpl)/len(wpl):.2f}")
    print("TOP20:", most)
    print("délka slova:", sorted(collections.Counter(lens).items()))

# per-section for ZL
tokens, lines, per_folio = parse(base/'ZL3b-n.txt')
sec_tokens=collections.defaultdict(list)
for folio, words in per_folio.items():
    sec_tokens[section_of(folio)].extend(words)
print("\n=== ZL3b podle sekcí ===")
for sec, toks in sorted(sec_tokens.items()):
    cnt=collections.Counter(toks)
    print(f"{sec}: tokeny {len(toks)} typy {len(cnt)} TTR {len(cnt)/len(toks):.3f} TOP5 {cnt.most_common(5)}")

# ZL vs IT line agreement (exact after clean join)
def line_map(path):
    d={}
    for raw in open(path, encoding='utf-8', errors='ignore'):
        if not raw.startswith('<f'): continue
        m=re.match(r'<([^,>]+)', raw)
        if not m: continue
        key=m.group(1)
        txt=raw.split('>',1)[1] if '>' in raw else ''
        txt=re.sub(r'<[^>]*>',' ',txt); txt=re.sub(r'\{[^}]*\}','',txt); txt=re.sub(r'\[[^\]]*\]','',txt); txt=re.sub(r'@\d+;','',txt)
        txt=re.sub(r'[!%$,]',' ',txt)
        words=[p for p in re.split(r'[.\s]+', txt.strip()) if p]
        d[key]='.'.join(words)
    return d
zl=line_map(base/'ZL3b-n.txt'); it=line_map(base/'IT2a-n.txt')
common=set(zl)&set(it)
exact=sum(1 for k in common if zl[k]==it[k])
print(f"\n=== Srovnání ZL vs IT ===")
print(f"společné lokusy: {len(common)}  přesná shoda řádku: {exact} ({exact/len(common)*100:.1f}%)  neshoda: {len(common)-exact} ({(len(common)-exact)/len(common)*100:.1f}%)")
print(f"ZL jen: {len(set(zl)-set(it))}  IT jen: {len(set(it)-set(zl))}")

# Save json
with open(pathlib.Path.home()/"workspace/voynich/vysledky.json","w",encoding='utf-8') as f:
    json.dump(results,f,ensure_ascii=False,indent=2)
print("\nuloženo vysledky.json")
