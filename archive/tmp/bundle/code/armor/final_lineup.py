"""갑옷 4종 최종본 한 컷 (기획서용). 등급 순서 왼쪽 → 오른쪽, 등급마다 정면 + 옆모습(둘 다 빈 띠).
새 갑옷이 확정되면 AR 목록의 그림을 바꾸고 다시 실행. 쓰는 법: python3 final_lineup.py → pixbypix-4-armors-final-lineup.jpg"""
import numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont
A='/home/claude/armor/'
#     이름          등급   칸  정면 그림                               옆모습 그림
AR=[('누비 천 갑옷','일반',4,'cloth_belt_blank_2048.jpg','cloth_side_belt_blank_2048.jpg'),
    ('가죽 갑옷','희귀',5,'leather_rare_belt_blank_lift_2048.jpg','leather_rare_side_belt_blank_lift_2048.png'),   # 코드로 밝게 한 것(원본은 leather_rare_*_2048)
    ('은빛 판금 갑옷','영웅',6,'epic_plate_belt_blank_2048.jpg','epic_side_belt_blank_2048.jpg'),
    ('금장 판금 갑옷','전설',7,'legend_belt_blank_2048.jpg','legend_side_blank_2048.jpg')]
def cut(p,T=30):
    a=np.asarray(Image.open(A+p).convert('RGB')).astype(int); b=np.concatenate([a[:40].reshape(-1,3),a[-40:].reshape(-1,3),a[:,:40].reshape(-1,3),a[:,-40:].reshape(-1,3)]); bg=np.median(b,0)
    m=np.abs(a-bg).max(2)>T; m=ndi.binary_opening(m,iterations=2); lab,n=ndi.label(m); ar=ndi.sum(m,lab,range(1,n+1)); ed=set(np.unique(np.concatenate([lab[:5].ravel(),lab[-5:].ravel(),lab[:,:5].ravel(),lab[:,-5:].ravel()])))   # 테두리에 닿은 덩어리(배경 무늬)는 버림
    m=np.isin(lab,[i+1 for i in range(n) if ar[i]>ar.max()*.03 and (i+1) not in ed])
    m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=10)); m=ndi.binary_erosion(m,iterations=2)
    al=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2); ys,xs=np.where(m); a=a.astype(np.uint8)
    return Image.fromarray(np.dstack([a,(al*255).astype(np.uint8)])[ys.min():ys.max()+1,xs.min():xs.max()+1],'RGBA')
def cut_flood(p):   # 배경 천 무늬가 진한 그림: 테두리에서부터 '파란 배경 같은 곳'만 채워 나가 배경으로 봄(검은 윤곽선에서 멈춤)
    a=np.asarray(Image.open(A+p).convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    c=(b-np.maximum(r,g)>22)&(a.max(2)>45)&(a.max(2)<170); lab,n=ndi.label(c)
    ed=np.unique(np.concatenate([lab[:3].ravel(),lab[-3:].ravel(),lab[:,:3].ravel(),lab[:,-3:].ravel()])); bg=np.isin(lab,ed[ed>0])
    m=ndi.binary_fill_holes(ndi.binary_opening(~bg,iterations=2)); lab,n=ndi.label(m); ar=ndi.sum(m,lab,range(1,n+1)); m=lab==(np.argmax(ar)+1)
    al=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2); ys,xs=np.where(m); a=a.astype(np.uint8)
    return Image.fromarray(np.dstack([a,(al*255).astype(np.uint8)])[ys.min():ys.max()+1,xs.min():xs.max()+1],'RGBA')
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1); TC={'일반':(233,228,245),'희귀':(76,201,255),'영웅':(213,155,255),'전설':(255,210,63)}
K=0.36; cols=[]
for n,t,c,f,s in AR:   # 영웅 정면은 배경 천 무늬가 진해 cut_flood
    fr=cut_flood(f) if 'epic_plate' in f else cut(f); sd=cut(s); fr=fr.resize((round(fr.size[0]*K),round(fr.size[1]*K)),Image.LANCZOS); sd=sd.resize((round(sd.size[0]*K*.82),round(sd.size[1]*K*.82)),Image.LANCZOS); cols.append((fr,sd))
gap_in,gap_out,pad=24,70,50; cw=[f.size[0]+gap_in+s.size[0] for f,s in cols]; ih=max(max(f.size[1],s.size[1]) for f,s in cols)
W=sum(cw)+gap_out*3+pad*2; top=90; base=top+ih; H=base+170
o=Image.new('RGB',(W,H),(36,32,44)); d=ImageDraw.Draw(o); x=pad
for (n,t,c,f,s),(fr,sd),w in zip(AR,cols,cw):
    o.paste(fr,(x,base-fr.size[1]),fr); o.paste(sd,(x+fr.size[0]+gap_in,base-sd.size[1]),sd)
    d.text((x+fr.size[0]/2,base+14),'정면',font=F(17),fill=(150,144,160),anchor='mt'); d.text((x+fr.size[0]+gap_in+sd.size[0]/2,base+14),'옆모습',font=F(17),fill=(150,144,160),anchor='mt')
    cx=x+w/2; d.text((cx,base+52),n,font=F(30),fill=(255,255,255),anchor='mt'); d.text((cx,base+94),t,font=F(24),fill=TC[t],anchor='mt'); d.text((cx,base+130),f'허리띠 보석 {c}칸',font=F(20),fill=(200,194,210),anchor='mt'); x+=w+gap_out
d.text((pad,28),'갑옷 4종 최종본 (빈 띠): 일반 → 희귀 → 영웅 → 전설',font=F(32),fill=(255,236,200))
o.save(A+'pixbypix-4-armors-final-lineup.jpg',quality=92); print(o.size)
