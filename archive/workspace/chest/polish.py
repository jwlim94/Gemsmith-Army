"""Bake the 'sticker' look into the chest parts: tier colour lift + white ring + thin ink ring. Output: final/<tier>_<closed|open>.png + final/<tier>.json"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, cv2, json
PAD=18; WHITE=9; INK=4
#        sat   gamma(<1 lifts mids)  hue shift (cv units, only on the body colour)  tint for the grey metal (r,g,b gains)
TUNE=dict(green=dict(sat=1.55,gam=.80,hue=(22,52,+9),metal=(1.00,1.06,1.00)),
          blue =dict(sat=1.30,gam=.80,hue=None,       metal=(.96,1.02,1.16)),
          purple=dict(sat=1.12,gam=.84,hue=None,      metal=(1.04,.98,1.18)),
          gold =dict(sat=1.00,gam=1.0,hue=None,       metal=(1,1,1)))
def tune(rgb,t):
    hsv=cv2.cvtColor(rgb,cv2.COLOR_RGB2HSV).astype(np.float32); H,S,V=hsv[...,0],hsv[...,1],hsv[...,2]
    keep=np.clip((V-38)/40,0,1)                                   # leave the dark outline alone
    if t['hue']:
        lo,hi,sh=t['hue']; m=((H>=lo)&(H<=hi)&(S>35)).astype(np.float32); H=H+sh*m*keep
    grey=np.clip((60-S)/40,0,1)*keep                              # low-saturation pixels = metal
    S2=np.clip(S*(1+(t['sat']-1)*keep),0,255); V2=255*np.power(V/255,1-(1-t['gam'])*keep)
    out=cv2.cvtColor(np.dstack([H,S2,np.clip(V2,0,255)]).astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)
    for c in range(3): out[...,c]=out[...,c]*(1+(t['metal'][c]-1)*grey)
    return np.clip(out,0,255).astype(np.uint8)
def ring(rgba):
    h,w=rgba.shape[:2]; big=np.zeros((h+2*PAD,w+2*PAD,4),np.uint8); big[PAD:PAD+h,PAD:PAD+w]=rgba
    a=big[...,3]; solid=(a>90).astype(np.uint8)*255
    k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
    wm=cv2.GaussianBlur(cv2.dilate(solid,k(WHITE)),(0,0),.9); im_=cv2.GaussianBlur(cv2.dilate(solid,k(WHITE+INK)),(0,0),.9)
    out=np.zeros_like(big,dtype=np.float32)
    def over(col,al):
        al=al.astype(np.float32)/255; 
        for c in range(3): out[...,c]=col[c]*al+out[...,c]*(1-al)
        out[...,3]=255*(al+out[...,3]/255*(1-al))
    over((27,16,53),im_); over((255,255,255),wm)
    al=a.astype(np.float32)/255
    for c in range(3): out[...,c]=big[...,c]*al+out[...,c]*(1-al)
    out[...,3]=np.maximum(out[...,3],a)
    return out.astype(np.uint8)
for n,t in TUNE.items():
    m=json.load(open(f'{n}.json'))
    for kd in ('closed','open'):
        im=np.asarray(Image.open(f'{n}_{kd}.png').convert('RGBA')).copy(); im[...,:3]=tune(im[...,:3],t)
        o=ring(im); Image.fromarray(o,'RGBA').save(f'final/{n}_{kd}.png')
    W,H=Image.open(f'{n}_closed.png').size; cw=W/m['s']; py=H-m['pool']*H; W2,H2=W+2*PAD,H+2*PAD
    json.dump(dict(s=W2/cw,pool=(H2-(py+PAD))/H2),open(f'final/{n}.json','w'))
# before / after on an A2-like background
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1)
T=[('green',.62),('blue',.72),('purple',.84),('gold',1.0)]; W,H=1600,820
bg=Image.new('RGB',(W,H)); px=np.zeros((H,W,3),np.float32); yy,xx=np.mgrid[0:H,0:W]; tt=(xx/W*.6+yy/H*.4)
c0,c1,c2=np.array([255,77,157]),np.array([138,61,245]),np.array([43,107,255])
for c in range(3): px[...,c]=np.where(tt<.5,c0[c]+(c1[c]-c0[c])*tt*2,c1[c]+(c2[c]-c1[c])*(tt-.5)*2)
bg=Image.fromarray(px.astype(np.uint8)); d=ImageDraw.Draw(bg)
for row,(folder,lab) in enumerate((('.','전: 받은 그대로'),('final','후: 색 보정 + 흰 테두리'))):
    base=350+row*400; d.text((30,base-330),lab,font=F(26),fill=(255,255,255),stroke_width=5,stroke_fill=(27,16,53))
    for i,(n,sc) in enumerate(T):
        p=Image.open(f'{folder}/{n}_closed.png'); p=p.crop(p.getbbox()); w=int(330*sc*(1.04 if row else 1)); h=int(w*p.size[1]/p.size[0]); p=p.resize((w,h),Image.LANCZOS)
        cx=200+i*400; bg.paste(p,(cx-w//2,base-h),p)
bg.save('polish_before_after.jpg',quality=90)
