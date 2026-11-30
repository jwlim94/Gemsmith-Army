"""보석 그림 v2: 등급별 무늬 타일(일반 무광 돌 / 희귀 쿠션 컷 / 영웅 별 컷 / 전설 별 컷 + 가운데 빛)로 네모 보석을 다시 만든다.
입력: tile_ruby_0..3.png (루비 색 타일, 대칭으로 다듬은 것). 기본 8종은 색상만 돌리고, 특수 5종은 기존 그림의 색 배치에 타일의 밝기 무늬를 입힌다.
출력: /home/claude/gemtest/final2/ (기존 final 과 같은 파일 이름)."""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
OUT='/home/claude/gemtest/final2/'; os.makedirs(OUT,exist_ok=True); OLD='/home/claude/gemtest/final/'
TK=['1_일반','2_희귀','3_영웅','4_전설']; C=320; S=226; RAD=.21
HUE={'루비':None,'토파즈':(25,.92,1.14,.66),'자수정':(138,.85,1.0,.92),'다이아몬드':(104,.14,1.2,.66),'에메랄드':(73,.95,1.0,.9),'호박':(12,1.0,1.08,.80),'사파이어':(110,.95,1.0,.92),'터키석':(88,.9,1.05,.8)}
SP=['흑요석','오팔','알렉산드라이트','문스톤','라브라도라이트']
TL=[np.asarray(Image.open(f'tile_ruby_{t}.png').resize((S,S),Image.LANCZOS)).astype(np.float32) for t in range(4)]
def rr_mask(size,box,rad,ss=4):
    m=Image.new('L',(size*ss,size*ss),0); ImageDraw.Draw(m).rounded_rectangle([v*ss for v in box],radius=rad*ss,fill=255); return np.asarray(m.resize((size,size),Image.LANCZOS)).astype(np.float32)/255
def recol(a,q):
    if not q: return a
    hsv=cv2.cvtColor(a.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); hsv[...,0]=q[0]; hsv[...,1]=np.clip(hsv[...,1]*q[1],0,255); hsv[...,2]=np.clip(255*np.power(hsv[...,2]/255,q[3])*q[2],0,255)
    return cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)
def special(name,t):
    old=np.asarray(Image.open(f'{OLD}sp_1_{name}.png').convert('RGBA')).astype(np.float32); a=old[...,3]>200; ys,xs=np.where(a)
    col=old[ys.min()+14:ys.max()-13,xs.min()+14:xs.max()-13,:3]; col=cv2.GaussianBlur(cv2.resize(col,(S,S),interpolation=cv2.INTER_AREA),(0,0),7)
    T=TL[t]; lum=T.max(2); k=(lum/np.percentile(lum,60))[...,None]; out=col*np.clip(k,.25,1.9)
    wht=np.clip((T.min(2)-150)/105,0,1)[...,None]**1.2; out=out*(1-wht)+255*wht
    if t==0: out=out*.78+col*.10
    return out
def make(face,t):
    m=rr_mask(C,[(C-S)/2,(C-S)/2,(C+S)/2,(C+S)/2],S*RAD); o=7; mo=rr_mask(C,[(C-S)/2-o,(C-S)/2-o,(C+S)/2+o,(C+S)/2+o],S*RAD+o)
    img=np.zeros((C,C,3),np.float32); x0=(C-S)//2; img[x0:x0+S,x0:x0+S]=face
    edge=cv2.GaussianBlur(m,(0,0),5); img*= (0.72+0.28*np.clip((edge-.5)*2.4,0,1))[...,None]          # the face sinks a little toward its rim
    base=face.reshape(-1,3).mean(0); ink=base*.20+np.array([8,6,12])
    rgb=ink[None,None,:]*(1-m[...,None])+img*m[...,None]; alpha=mo.copy()
    out=np.zeros((C,C,4),np.float32)
    if t>=2:                                                                                            # epic glows softly, legendary glows strongly and whiter
        g=cv2.GaussianBlur(mo,(0,0),13 if t==2 else 19); gc=base+(255-base)*(.25 if t==2 else .5); ga=np.clip(g*(.75 if t==2 else 1.25),0,.95)
        out[...,:3]=gc; out[...,3]=ga*255
    a=alpha[...,None]; out[...,:3]=out[...,:3]*(1-a)+rgb*a; out[...,3]=np.maximum(out[...,3],alpha*255)
    return Image.fromarray(out.clip(0,255).astype(np.uint8),'RGBA')
for g,q in HUE.items():
    for t in range(4): make(recol(TL[t],q),t).save(f'{OUT}병사가 끼우는 보석 (네모 등급 4단계)__{TK[t]}_{g}.png')
for g in SP:
    for t in range(4): make(special(g,t),t).save(f'{OUT}sp_{t+1}_{g}.png')
# 비교 시트
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1); TN=['일반','희귀','영웅','전설']
names=list(HUE)+SP; cw=150; W=110+cw*len(names)+20; H=70+cw*4+70+60
sh=Image.new('RGB',(W,H),(30,24,26)); d=ImageDraw.Draw(sh); d.text((20,14),'네모 보석 v2: 새 등급 무늬 (기본 8종 + 특수 5종)',font=F(26),fill=(255,236,200))
for i,n in enumerate(names):
    d.text((110+i*cw+cw//2,56),n,font=F(15),fill=(230,220,210),anchor='mt')
    for t in range(4):
        fn=f'{OUT}병사가 끼우는 보석 (네모 등급 4단계)__{TK[t]}_{n}.png' if n in HUE else f'{OUT}sp_{t+1}_{n}.png'
        g=Image.open(fn).resize((cw,cw),Image.LANCZOS); sh.paste(g,(110+i*cw,78+t*cw),g)
        sm=Image.open(fn).resize((34,34),Image.LANCZOS); sh.paste(sm,(110+i*cw+8+t*34,78+4*cw+14),sm)
for t in range(4): d.text((24,78+t*cw+cw//2),TN[t],font=F(20),fill=(255,255,255),anchor='lm')
d.text((24,78+4*cw+31),'작게',font=F(18),fill=(255,255,255),anchor='lm')
sh.save('gems_v2_sheet.jpg',quality=90); print(sh.size)
