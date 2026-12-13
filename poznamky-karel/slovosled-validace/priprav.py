"""Standard-library extractor. Input filenames correspond to pinned-input.csv."""
from pathlib import Path
import re, html, hashlib, csv, sys
out = Path(sys.argv[1] if len(sys.argv)>1 else 'input')
(Path('clean')).mkdir(exist_ok=True)
pins={
'L1':'836e7880f494c293bfc7e07359cc332eac8e1ecf','L2':'1a507eab4258953bbe5c7b30293ab74121c24fbd',
'E1':'211ac4a8dd6a28cdb804cbf47ca753bb1fba786b','E2':'b054f26cebb97bc8e3922e1dce9862b8834ac22e',
'I1':'376d611e483669f367bd61da39fd70fe497c987f','S1':'a7d61600d904382aeefb26c66414bf7977290987',
'P2':'79310c6515f9c28711ca558d7b58e257c2173c5d','P3':'048bef5971a696bca4a1b2a64355bf4cf5580b54'}
for f in sorted(out.glob('*.raw')):
    id=f.stem
    raw=f.read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    if id in pins and pins[id]!=blob:raise ValueError((id,'unexpected Git blob',blob))
    s=raw.decode('utf-8-sig')
    if id.startswith('G'):
        s=s.split('@H',1)[1]
        s=re.sub(r'^\s*Referenzkorpus Frühneuhochdeutsch[^\n]*', '', s, flags=re.M)
        s=re.sub(r'^\s*F\d{3}-[0-9]+[rv][a-z]?,\d+\s*', '', s, flags=re.M)
        s=re.sub(r'([=\-])\s+(?=[^\W\d_])', '', s)
    elif id=='I2':
        s=s[s.index('Nel mezzo del cammin di nostra vita'):]
        s=s.split('*** END OF THE PROJECT GUTENBERG',1)[0]
        s=re.sub(r'^\s*(?:(?:Inferno|Purgatorio|Paradiso)\s*|Canto\s+[IVXLCDM]+\.?\s*)$', '', s, flags=re.M|re.I)
    elif id=='S2':
        s=s[s.index('<h2>LIBRO DE BUEN AMOR<sup>'):]
        pieces=re.findall(r'<p class="verse(?:ind)?">(.*?)</p>',s,re.S|re.I)
        assert pieces and pieces[0].startswith('Se&ntilde;or Dios')
        s='\n'.join(html.unescape(re.sub(r'<[^>]*>','',re.sub(r'<sup\b[^>]*>.*?</sup>','',p,flags=re.S|re.I))) for p in pieces)
    h=hashlib.sha256(raw).hexdigest()
    print(id,h,blob,len(s),sep=',')
    (Path('clean')/(id+'.txt')).write_text(s,encoding='utf-8')
