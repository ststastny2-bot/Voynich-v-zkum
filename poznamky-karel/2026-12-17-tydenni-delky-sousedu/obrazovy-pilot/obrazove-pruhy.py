from PIL import Image,ImageDraw,ImageFont
import numpy as np
from pathlib import Path
xc=[350,700,1050,1400,1750,2100,2450]
base={1006254:[[254,251,242,242,247,247,255],[315,316,311,319,316,318,322],[368,370,370,378,380,374,385],[411,417,424,424,428,430,432],[469,478,483,483,476,472,490],[515,531,540,538,536,527,539]],1006256:[[290,278,266,244,227,211,198],[344,336,318,300,285,276,268],[411,398,381,372,355,345,343],[461,453,439,427,417,405,397],[522,511,498,488,476,466,454],[577,570,561,554,542,531,521]]}
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for n,L in base.items():
 im=np.asarray(Image.open(Path(__file__).parent/(str(n)+'.jpg')))
 for side,(a,b) in enumerate([(320,1360),(1360,2550)]):
  panel=Image.new('RGB',(b-a,128*6),'white')
  d=ImageDraw.Draw(panel)
  x=np.arange(a,b)
  for j,Y in enumerate(L):
   base_y=np.interp(x,xc,Y).round().astype(int)
   crop=Image.fromarray(im[base_y[None,:]+np.arange(-87,26)[:,None],x])
   panel.paste(crop,(0,j*128+15))
   d.text((0,j*128),str(j+1),font=font,fill='black')
   for p in range((a//25+1)*25,b,25):
    q=p-a
    if p%50==0:d.text((q+1,j*128),str(p),font=font,fill=(10,40,120))
    d.line((q,j*128+15,q,j*128+21),fill=(45,110,220),width=1)
    d.line((q,j*128+122,q,j*128+127),fill=(45,110,220),width=1)
  for line in (Path(__file__).parent/"meze.txt").read_text().splitlines():
   f, j, *slots=line.split(); j=int(j)-1
   if (f=="f103r")!=(n==1006254): continue
   for k,v in enumerate(slots,1):
    if "-" not in v: continue
    u,w=map(int,v.split("-"))
    for z,col in ((u,"#168050"),(w,"#ca4428")):
     if a<=z<b:
      d.line((z-a,j*128+48,z-a,j*128+116),fill=col,width=1)
      d.text((z-a,j*128+35),str(k) if z==u else "",font=font,fill=col,stroke_width=1,stroke_fill="white")
  panel.save(Path(__file__).parent/f'{n}-s{side}.png')
