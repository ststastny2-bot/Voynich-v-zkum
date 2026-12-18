#!/usr/bin/env python3
"""Build a CSV from manual image annotations and evaluate pilot coverage.
Run: python pilot.py ZL3b-n.txt bounds.txt measurements.csv > counts.json
Only the fixed f103r/f104r 1–6, physically adjacent slots, no bridging.
"""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys
from collections import Counter

source, bounds, out = map(Path, sys.argv[1:])
sha = hashlib.sha256(source.read_bytes()).hexdigest()
assert sha == 'bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc', sha
mask = {'?': 'EVA_unclear', 'S': 'stain_or_overlap', 'G': 'uncertain_EVA_space',
        'V': 'uncertain_image_boundary'}
ids = {'f103r': (1006254,2688), 'f104r': (1006256,2677)}
source_rows = {}
for line in source.read_text(encoding="latin-1").splitlines():
    m = re.match(r'^<(f10[34]r)\.([1-6]),[^>]*P0>\s+(.+)$', line)
    if m:
        f, j, s = m.groups()
        source_rows[f, int(j)] = re.split(r'([.,])', re.sub(r'<[%$]>', '', s.strip()))

def lev(a, b):
    row = list(range(len(b)+1))
    for i, ca in enumerate(a, 1):
        col = [i]
        for j, cb in enumerate(b, 1):
            col.append(min(row[j]+1, col[-1]+1, row[j-1]+(ca != cb)))
        row = col
    return row[-1]

data = []
summary = {}
for line in bounds.read_text().splitlines():
    f, j, *cells = line.split()
    image, width = ids[f]
    seq = source_rows[f,int(j)]
    words = seq[::2]
    assert len(words) == len(cells), (f,j,words,cells)
    last = -1
    prev = None
    Q = summary.setdefault(f, Counter())
    for i,(w,v) in enumerate(zip(words,cells)):
        left = seq[2*i-1] if i else ''
        right = seq[2*i+1] if 2*i+1<len(seq) else ''
        assert not (',' in (left,right) and v != 'G'), (f,j,i,v)
        assert not (set('?[{') & set(w) and v not in {'?','S','G'} and '?' in w), (f,j,i,w)
        lo=hi=span=''
        cls=''
        reason=mask.get(v,'')
        Q['slots']+=1
        if not reason:
            lo,hi=map(int,v.split('-'))
            assert last < lo <= hi < width,(f,j,i,last,lo,hi)
            last=hi
            span=hi-lo+1
            Q['measured']+=1
            if prev is not None:
                if not (re.fullmatch(r'[a-z]+',prev) and re.fullmatch(r'[a-z]+',w)):
                    cls='EVA_shape_ambiguous'
                else:
                    d=lev(prev,w)
                    cls='identical' if d==0 else 'edit_1' if d==1 else 'edit_ge_2'
                Q['adjacent_'+cls]+=1
            prev=w
        else:
            Q[reason]+=1
            prev=None
        data.append([f,j,i+1,w,left,right,image,lo,hi,span,reason,cls])
assert len(source_rows)==12
assert len({(r[0],r[1]) for r in data})==12
with out.open('w',encoding='utf-8',newline='') as h:
    writer=csv.writer(h,lineterminator='\n')
    writer.writerow('folio row slot eva separator_left separator_right yale_iiif x_min_px x_max_px width_px exclusion prev_pair_class'.split())
    writer.writerows(data)
print(json.dumps({**summary,'total':sum(summary.values(),Counter())},indent=2,sort_keys=True))
