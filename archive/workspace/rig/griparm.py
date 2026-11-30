# the far "weapon arm": pole-gripping arm part, shoulder hidden inside the body, drawn BEHIND the torso,
# forearm lengthened by e px, and a wide sleeve drawn from the body to just before the fist (colour from the armour).
from PIL import Image, ImageDraw
import numpy as np
OUT=(20,18,24)
def setup(G):
    g=np.asarray(G).astype(int); c=int(G.width*.47); sk=np.where((g[:,c,3]>128)&(g[:,c,:3].max(1)-g[:,c,:3].min(1)>30))[0]
    t=np.asarray(Image.open('/home/claude/soldier_base/armor_basic_torso.png').convert('RGBA')).astype(float); tg=t[(t[...,3]>200)&(t[...,:3].mean(2)>80)][:,:3]
    tun=tuple(int(v) for v in np.percentile(tg,62,axis=0)); h=np.asarray(G).copy(); h[:,:int(h.shape[1]*.50),3]=0
    return dict(G=G,T=int(sk.min()),B=int(sk.max()),tun=tun,tund=tuple(int(v*.80) for v in tun),hand=Image.fromarray(h,'RGBA'))
def make(S,e,GA):
    G=S['G']; c0=int(G.width*.47); cs=int(G.width*.40); e=int(round(e)); T,B=S['T'],S['B']
    st=Image.new('RGBA',(G.width+e,G.height+14),(0,0,0,0)); st.alpha_composite(G.crop((cs,0,c0,G.height)),(cs,0))
    st.alpha_composite(G.crop((c0,0,c0+1,G.height)).resize((1+e,G.height),Image.LANCZOS),(c0,0)); st.alpha_composite(G.crop((c0+1,0,G.width,G.height)),(c0+1+e,0))
    xc=c0+e-9; sx0,sy0=GA[0]*G.width,GA[1]*G.height; Q=4; lay=Image.new('RGBA',(st.width*Q,st.height*Q),(0,0,0,0)); d=ImageDraw.Draw(lay)
    top=[(sx0-6,sy0-3),(xc,T-3)]; bot=[(xc,B+4),(sx0-6,sy0+B-T+20)]; P=lambda pts:[(x*Q,y*Q) for x,y in pts]
    d.polygon(P(top+bot),fill=S['tun']+(255,)); d.polygon(P([(sx0-6,sy0+(B-T+20)*.58),(xc,T+(B-T+7)*.62),(xc,B+4),(sx0-6,sy0+B-T+20)]),fill=S['tund']+(255,))
    d.line(P([top[0]]+top+bot+[bot[-1]]),fill=OUT+(255,),width=int(4.6*Q),joint='curve')
    for px,py in P(top+bot): d.ellipse([px-2.3*Q,py-2.3*Q,px+2.3*Q,py+2.3*Q],fill=OUT+(255,))
    st.alpha_composite(lay.resize(st.size,Image.LANCZOS)); return st,(sx0/st.width,sy0/st.height)
