from PIL import Image, ImageDraw, ImageFilter
import numpy as np, sys
POLY=[(0,0),(919,0),(919,495),(857,495),(857,552),(869,560),(869,590),(766,644),(56,592),(56,548),(60,545),(60,495),(0,495)]
def strip(n):
    im=Image.open(f'legend_{n}.png').convert('RGBA'); W,H=im.size
    m=Image.new('L',(W*4,H*4),0); ImageDraw.Draw(m).polygon([(x*4,y*4) for x,y in POLY],fill=255)
    m=m.resize((W,H),Image.LANCZOS)
    a=np.asarray(im).copy(); a[...,3]=(a[...,3].astype(float)*np.asarray(m)/255).astype(np.uint8)
    o=Image.fromarray(a,'RGBA'); o.save(f'legend_{n}_noped.png'); return o
c=strip('closed'); o=strip('open'); W,H=c.size
s=Image.new('RGB',(W*2,H),(122,47,240)); s.paste(c,(0,0),c); s.paste(o,(W,0),o)
s.crop((0,400,W*2,H)).save('/tmp/noped.jpg',quality=90)
