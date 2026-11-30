# 병사용 갑옷 몸통의 참고 그림(옆으로 돌린 판): 병사 몸통 조각의 윤곽 그대로, 앞판과 등판이 이어진 갑옷을 옆에서 본 모습.
# 팔 구멍(강철 고리)을 팔의 회전축 자리에 그린다 -> 팔이 그 구멍에서 나온다. 보석은 앞뒤로 이어진다.
# 사용: WID=n_crown python3 make_armor_side_ref.py <대장간 갑옷 그림> <out.png> <조립 확인 out.jpg> [각도=45]
import sys
from scipy.ndimage import gaussian_filter1d
exec(open('rig13.py',encoding='utf8').read().split('\nN=32')[0])
src_arm,out,chk=sys.argv[1],sys.argv[2],sys.argv[3]; TH=np.radians(float(sys.argv[4]) if len(sys.argv)>4 else 45)
def cut(path):
    im=Image.open(path).convert('RGB'); a=np.asarray(im).astype(int); bgc=a[8:40,8:40].reshape(-1,3).mean(0)
    m=np.abs(a-bgc).sum(2)>52; m=ndi.binary_opening(m,iterations=2); lab,n=ndi.label(m)
    big=1+np.argmax(ndi.sum(m,lab,range(1,n+1))); m=ndi.binary_fill_holes(lab==big)
    ys,xs=np.where(m); o=np.dstack([np.asarray(im),(m*255).astype(np.uint8)]); return o[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.float32)
A_=cut(src_arm); AH,AW=A_.shape[:2]; _sx=float(__import__('os').environ.get('SXCROP','.20')); SX0,SX1=AW*_sx,AW*(1-_sx)           # 어깨 띠를 뺀 가운데(목깃, 가슴판, 허리띠)
T=PARTS['torso'][0]; BH=500; BW=round(T.width*BH/T.height); KS=BH/IM['torso'].height
tm=np.asarray(T.split()[3].resize((BW,BH),Image.LANCZOS).filter(ImageFilter.GaussianBlur(7)))>128
O=np.zeros((BH,BW,4),np.float32)
rows=[y for y in range(BH) if tm[y].sum()>=6]
XL=gaussian_filter1d(np.array([np.where(tm[y])[0][0] for y in rows],float),10,mode='nearest'); XR=gaussian_filter1d(np.array([np.where(tm[y])[0][-1] for y in rows],float),10,mode='nearest')
y0,y1=rows[0],rows[-1]
for y,xl,xr in zip(rows,XL,XR):
    c=(xl+xr)/2; R=(xr-xl)/2; X=np.arange(BW); p2=np.arcsin(np.clip((X-c)/R,-1,1)); p=p2-TH
    pm=np.where(p<-np.pi/2,-np.pi-p,p)                                  # 등 쪽은 앞판 무늬를 거울처럼 이어 붙임(보석이 앞뒤로 이어짐)
    sy=np.clip((y-y0)/(y1-y0)*(AH-1),0,AH-1); sx=np.clip(SX0+(np.sin(pm)+1)/2*(SX1-SX0),0,AW-2)
    x0=np.floor(sx).astype(int); f=(sx-x0)[:,None]; r0=A_[int(sy)]; row=r0[x0]*(1-f)+r0[x0+1]*f
    row[:,:3]*=(.78+.22*np.clip(np.cos(p2-.35),0,1))[:,None]; row[:,3]=255; O[y]=row
O[tm&~ndi.binary_erosion(tm,iterations=7),:3]=(22,16,26); O[...,3]=tm*255
body=Image.fromarray(np.clip(O,0,255).astype(np.uint8),'RGBA'); d=ImageDraw.Draw(body)
# 팔 구멍: 팔 회전축의 위치를 몸통 조각 안의 좌표로 옮김
(tfx,tfy),(tox,toy)=A['torso']; (afx,afy),(aox,aoy)=A['arm']; tw,th_=IM['torso'].size
px=(aox-tox)+tw*tfx; py=(aoy-toy)+th_*tfy; cx,cy=px*KS,(py+11)*KS; rx,ry=25*KS,27*KS
import os
# 고리와 이음 띠의 재질: 환경 변수 RING=steel(기본) | cloth(갈색 천 단에 바느질 땀, 이음 띠 대신 가는 바느질 선)
MAT=os.environ.get('RING','steel'); dark=(22,16,26); gold=(214,170,70)
steel=(170,172,190) if MAT=='steel' else (222,178,72) if MAT=='gold' else (128,90,64)      # RING=gold(2026-11-28): 전설 갑옷처럼 고리와 이음 띠가 금인 것
d.ellipse([cx-rx-6,cy-ry-6,cx+rx+6,cy+ry+6],fill=dark); d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=steel)
d.ellipse([cx-rx+16,cy-ry+16,cx+rx-16,cy+ry-16],fill=dark); d.ellipse([cx-rx+22,cy-ry+22,cx+rx-22,cy+ry-22],fill=(46,38,52))
sy1=int(BH*.80)
if MAT in ('steel','gold'):
    for ang in (-150,-90,-30,30,90,150):
        r_=math.radians(ang); qx,qy=cx+(rx-9)*math.cos(r_),cy+(ry-9)*math.sin(r_); d.ellipse([qx-5,qy-5,qx+5,qy+5],fill=(110,112,130) if MAT=='steel' else (150,112,40),outline=dark)
    d.rectangle([cx-13,cy+ry,cx+13,sy1],fill=dark); d.rectangle([cx-8,cy+ry,cx+8,sy1],fill=(140,142,160) if MAT=='steel' else (196,152,58))     # 옆 이음선: 팔 구멍 아래로 허리띠까지 강철 띠
else:
    for ang in range(0,360,24):                                                                              # 바느질 땀
        r0=math.radians(ang); r1=math.radians(ang+11); d.line([cx+(rx-8)*math.cos(r0),cy+(ry-8)*math.sin(r0),cx+(rx-8)*math.cos(r1),cy+(ry-8)*math.sin(r1)],fill=(206,170,130),width=3)
    for yy_ in range(int(cy+ry+10),sy1-6,22): d.line([cx,yy_,cx,yy_+11],fill=(110,112,124),width=3)           # 옆 솔기: 가는 바느질 선
al=body.split()[3]; body.putalpha(Image.fromarray((tm*255).astype(np.uint8)))
S=Image.new('RGBA',(1024,1024),(35,33,47,255)); S.alpha_composite(body,(512-BW//2,512-BH//2)); S.convert('RGB').save(out)
# 조립 확인: 이 몸통을 몸통 조각 자리에 그대로 끼움
def recolor(im,col):
    a=np.asarray(im).astype(float); lum=a[...,:3].mean(2); k=lum/max(1,np.percentile(lum[a[...,3]>128],80))
    o=a.copy(); o[...,:3]=np.clip(k[...,None]*np.array(col),0,255); return Image.fromarray(o.astype(np.uint8),'RGBA')
base=frame(idle(0))
IM['torso']=body.resize(IM['torso'].size,Image.LANCZOS); st=(150,152,168)
IM['sleeve']=recolor(IM['sleeve'],st); IM['sleevefar']=recolor(IM['sleevefar'],tuple(int(v*.78) for v in st))
shots=[('지금 (기본 옷)',base),('옆으로 돌린 갑옷 · 대기',frame(idle(0))),('걷기',frame(walk(.25))),('공격 (내려침)',frame(keys(ATT,.40)))]
bg=(38,26,22); C=Image.new('RGB',(1920,700),bg); dd=ImageDraw.Draw(C); font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30)
XS=[(-150,330),(-150,330),(-150,330),(-150,480)]; x=20; k=.98
for (t,f),(xa,xb) in zip(shots,XS):
    g=f.crop((GX+xa,GY-470,GX+xb,GY+30)); g=g.resize((round(g.width*k),round(g.height*k)),Image.LANCZOS); C.paste(g,(x,150),g); dd.text((x+30,36),t,font=font,fill=(240,225,190)); x+=g.width-10
C.save(chk,quality=92); print('pivot in torso px',px,py)
