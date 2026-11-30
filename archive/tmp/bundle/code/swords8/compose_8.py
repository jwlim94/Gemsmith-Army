"""검 8종을 한 줄에 놓고 본다 (검토용). 기존 빈 단검·빈 기사 검 + Leonardo 가 디자인한 여섯 자루.
각 그림에서 검만 오려 내고(배경과 다른 픽셀), 상대 크기에 맞춰 줄여 아래를 맞춰 놓는다.
쓰는 법: python3 compose_8.py → pixbypix-8-swords-lineup-v4.jpg"""
import numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont
U='/mnt/user-data/uploads/'; LINE=U+'4e364499-image.jpg'; X=[(14,170),(170,322),(322,476),(476,646),(646,832),(832,1014)]
def cut(im,box=None):
    a=np.asarray(im.convert('RGB')); bg=np.median(a[:10,:10].reshape(-1,3),0); m=np.abs(a.astype(int)-bg).max(2)>30
    if box: k=np.zeros_like(m); k[:,box[0]:box[1]]=True; m&=k
    m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=3)); lab,n=ndi.label(m); ar=ndi.sum(m,lab,range(1,n+1)); m=np.isin(lab,[i+1 for i in range(n) if ar[i]>ar.max()*.02])
    al=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0); ys,xs=np.where(m); o=np.dstack([a,(al*255).astype(np.uint8)])[ys.min():ys.max()+1,xs.min():xs.max()+1]; return Image.fromarray(o,'RGBA')
L=Image.open(LINE); six=[cut(L,b) for b in X]; hs=[s.size[1] for s in six]; print('heights in the draft',hs)
items=[('단검','일반',cut(Image.open(U+'1251e038-image.jpg')),hs[0]*.72),('보병 검','일반',cut(Image.open(U+'896184e9-image.jpg')),hs[0]),('곡도','희귀',six[1],hs[1]),('불꽃 검','희귀',six[2],hs[2]),
       ('큰 칼','영웅',six[3],hs[3]),('기사 검','영웅',cut(Image.open(U+'3d3902a4-image.jpg')),hs[3]*1.0),('왕의 대검','전설',six[4],hs[4]),('쌍날검','전설',six[5],hs[5])]
K=1.0; W=1900; H=1120; base=980; o=Image.new('RGB',(W,H),(36,32,44)); d=ImageDraw.Draw(o); F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1); TC={'일반':(233,228,245),'희귀':(76,201,255),'영웅':(213,155,255),'전설':(255,210,63)}
ws=[]; ims=[]
for n,t,im,h in items:
    h=int(h*K); im=im.resize((max(1,round(im.size[0]*h/im.size[1])),h),Image.LANCZOS); ims.append(im); ws.append(im.size[0])
gap=(W-sum(ws)-80)/(len(ims)-1); x=40; o2=Image.new('RGB',(W,1069),(36,32,44))   # same picture without name tags, 16:9, to attach to Leonardo
for (n,t,_,_),im in zip(items,ims):
    o.paste(im,(int(x),base-im.size[1]),im); o2.paste(im,(int(x),base-im.size[1]+40),im); cx=x+im.size[0]/2; d.text((cx,base+22),n,font=F(26),fill=(255,255,255),anchor='mt'); d.text((cx,base+62),t,font=F(22),fill=TC[t],anchor='mt'); x+=im.size[0]+gap
o.save('pixbypix-8-swords-lineup-v4.jpg',quality=92); o2.save('pixbypix-8-swords-lineup-v4-nolabel.jpg',quality=93); print(o.size)
