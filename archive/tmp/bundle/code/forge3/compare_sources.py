"""같은 틀에 서로 다른 등급 그림을 입힌 결과를 나란히 본다 (등급별로 전부 채운 모습, 루비). 전설에는 게임과 같은 식의 빛을 하나 얹는다.
쓰는 법: python3 compare_sources.py out.jpg "줄 이름=art_a.json" "줄 이름=art_b.json" ..."""
import sys, json, io, base64, numpy as np
from PIL import Image, ImageDraw, ImageFont
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1)
dec=lambda u,mode:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(mode))
def render(M,t):
    w,h=M['w'],M['h']; metal=dec(M['metal'],'RGBA').astype(np.float32); ids=dec(M['ids'],'L'); soft=dec(M['soft'],'L').astype(np.float32)/255; tex=dec(M['tex'][t],'RGB').astype(np.float32)
    k=(soft*(ids>0))[...,None]; out=metal[...,:3]*(1-k)+tex*k
    if t==3:
        B=[r for r in M['regions'] if r['k']=='blade'][0]['b']; cx,cy=(B[0]+B[2])/2,(B[1]+B[3])/2; s=(B[2]-B[0])*.9; yy,xx=np.mgrid[0:h,0:w]; r=np.hypot(xx-cx,yy-cy); ang=np.arctan2(yy-cy,xx-cx)
        L=np.exp(-(r/(s*.3))**2)+.35*np.exp(-(r/(s*.9))**2)+np.clip(np.cos(ang)**2,0,1)**.5*0+np.exp(-((xx-cx)/(s*.06))**2)*np.exp(-(np.abs(yy-cy)/(s*2.2))**2)*.9+np.exp(-((yy-cy)/(s*.05))**2)*np.exp(-(np.abs(xx-cx)/(s*.9))**2)*.8
        out=out+(255-out)*(np.clip(L,0,1)*(metal[...,3]>40))[...,None]
    im=Image.fromarray(np.dstack([out.clip(0,255),metal[...,3]]).astype(np.uint8),'RGBA'); ring=Image.open(io.BytesIO(base64.b64decode(M['ring'].split(',')[1]))).convert('RGBA'); c=Image.new('RGBA',ring.size,(0,0,0,0)); c.alpha_composite(ring); c.alpha_composite(im,(M['pad'],M['pad'])); return c
rows=[a.split('=') for a in sys.argv[2:]]; Ms=[json.load(open(p)) for _,p in rows]; H=700; ims=[[render(M,t) for t in range(4)] for M in Ms]
cw=max(int(i.size[0]*H/i.size[1]) for r in ims for i in r)+30; S=Image.new('RGB',(260+cw*4,60+(H+30)*len(rows)),(96,44,200)); d=ImageDraw.Draw(S)
for t,l in enumerate(('일반','희귀','영웅','전설')): d.text((260+t*cw+cw//2,12),l,font=F(30),fill=(255,255,255),anchor='mt',stroke_width=5,stroke_fill=(27,16,53))
for r,((lab,_),row) in enumerate(zip(rows,ims)):
    d.multiline_text((20,60+r*(H+30)+H//2),lab.replace('\\n','\n'),font=F(26),fill=(255,255,255),anchor='lm',stroke_width=5,stroke_fill=(27,16,53))
    for t,i in enumerate(row):
        i=i.resize((int(i.size[0]*H/i.size[1]),H),Image.LANCZOS); S.paste(i,(260+t*cw+(cw-i.size[0])//2,60+r*(H+30)),i)
S.save(sys.argv[1],quality=90); print(S.size)
