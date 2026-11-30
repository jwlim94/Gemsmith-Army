import json, io, base64, numpy as np
from PIL import Image, ImageFilter
M=json.load(open('frames.json'))['knight']; w,h=M['w'],M['h']
dec=lambda u:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))))
K=dec(M['base']).astype(np.float32); D=[]
for p in M['packs']:
    a=dec(p); D+= [a[...,c].astype(np.float32) for c in range(3)]
D=D[:len(M['cells'])]
GD='/home/claude/gemtest/final/병사가 끼우는 보석 (네모 등급 4단계)__%s_%s.png'; TK=['1_일반','2_희귀','3_영웅','4_전설']
GEMC=dict(루비=(226,50,74),토파즈=(255,218,48),자수정=(162,92,224),다이아몬드=(214,236,255),에메랄드=(44,190,112),호박=(240,116,32),사파이어=(54,114,236),터키석=(52,206,200))
def flat(assign):
    rgb=K[...,:3].copy()
    for i,(g,t) in enumerate(assign): rgb+=D[i][...,None]*np.array(GEMC[g])*(.8 if t==0 else 1)/255
    return rgb
def tex(assign,crop=.60,grow=1.5):
    rgb=K[...,:3].copy()
    for i,(g,t) in enumerate(assign):
        if D[i].max()<8: continue
        sp=Image.open(GD%(TK[t],g)).convert('RGB'); W=sp.size[0]; m=int(W*(1-crop)/2); sp=sp.crop((m,m,W-m,W-m))
        ys,xs=np.where(D[i]>max(8,D[i].max()*.4)); cx,cy=xs.mean(),ys.mean(); s=int(max(xs.max()-xs.min(),ys.max()-ys.min())*grow)
        layer=np.zeros((h,w,3),np.float32); t_=np.asarray(sp.resize((s,s),Image.LANCZOS)).astype(np.float32)
        x0,y0=int(cx-s/2),int(cy-s/2); xa,ya=max(0,x0),max(0,y0); xb,yb=min(w,x0+s),min(h,y0+s)
        layer[:]=t_.mean((0,1)); layer[ya:yb,xa:xb]=t_[ya-y0:yb-y0,xa-x0:xb-x0]
        rgb+=D[i][...,None]*layer/255*1.08
    return rgb
def finish(rgb,assign):
    a=K[...,3]; im=Image.fromarray(np.dstack([rgb.clip(0,255),a]).astype(np.uint8),'RGBA')
    pad=40; big=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0))
    sil=Image.new('L',(w+2*pad,h+2*pad),0); sil.paste(Image.fromarray((a>60).astype(np.uint8)*255),(pad,pad))
    ink=sil.filter(ImageFilter.MaxFilter(21)); wh=sil.filter(ImageFilter.MaxFilter(15))
    tavg=np.mean([t for _,t in assign])
    if tavg>.6:
        gl=Image.new('RGBA',big.size,(0,0,0,0)); gl.paste(im,(pad,pad),im); gl=gl.filter(ImageFilter.GaussianBlur(14)); ga=np.asarray(gl).copy(); ga[...,3]=(ga[...,3]*min(1,.35+tavg*.3)).astype(np.uint8); big.alpha_composite(Image.fromarray(ga))
    big.paste(Image.new('RGBA',big.size,(27,16,53,255)),(0,0),ink); big.paste(Image.new('RGBA',big.size,(255,255,255,255)),(0,0),wh); big.alpha_composite(im,(pad,pad)); return big
sets={'일반만':[('루비',0)]*10+[('토파즈',0)]*4+[('에메랄드',0)]*3,
      '희귀':[('루비',1)]*10+[('토파즈',1)]*4+[('에메랄드',1)]*3,
      '영웅':[('루비',2)]*10+[('토파즈',2)]*4+[('에메랄드',2)]*3,
      '전설':[('루비',3)]*10+[('토파즈',3)]*4+[('에메랄드',3)]*3,
      '섞음':[('루비',3),('루비',2),('자수정',2),('자수정',1),('사파이어',3),('사파이어',1),('터키석',2),('터키석',0),('에메랄드',1),('에메랄드',3),('토파즈',2),('다이아몬드',3),('다이아몬드',1),('토파즈',0),('호박',2),('호박',3),('루비',3)]}
from PIL import ImageDraw, ImageFont
F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',26,index=1)
cw=w+110; sheet=Image.new('RGB',(cw*5+40,(h+120)*2+40),(110,50,220)); d=ImageDraw.Draw(sheet)
for r,(fn,lab) in enumerate(((flat,'지금: 색만 칠함'),(tex,'바꾼 것: 보석 그림을 검 안에 입힘'))):
    d.text((20,12+r*(h+120)),lab,font=F,fill=(255,255,255),stroke_width=5,stroke_fill=(27,16,53))
    for c,(name,asg) in enumerate(sets.items()):
        im=finish(fn(asg),asg); sheet.paste(im,(20+c*cw,50+r*(h+120)),im)
        if r==0: d.text((20+c*cw+cw//2-20,(h+120)-30),name,font=F,fill=(255,255,255),anchor='mt',stroke_width=5,stroke_fill=(27,16,53))
sheet.save('mock_compare.jpg',quality=88); print(sheet.size)
