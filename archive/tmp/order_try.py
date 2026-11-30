"""검 8종 최종 실루엣 한 줄 (기획서용). 빈 틀이 확정된 검은 그 그림으로, 아직인 검은 디자인 시안(v5)에서 오린 것을 어둡게 해서 '예정'으로 놓는다.
새 검이 확정되면 SW 의 그 줄에서 src 를 새 빈 틀 그림으로, done 을 True 로 바꾸고 다시 실행.
쓰는 법: python3 final_lineup.py → pixbypix-8-swords-final-lineup.jpg"""
import numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
U='/mnt/user-data/uploads/'; V='/home/claude/swords8/v5/pixbypix-shape-reference-'
#     이름(임시 포함)  등급   칸  그림                         확정  줄에서의 높이
SW=[('단검','일반',6,U+'1251e038-image.jpg',True,430),
    ('보병 검','일반',8,U+'c618853b-image.jpg',True,585),
    ('곡도','희귀',11,U+'0b22de2c-image.jpg',True,660),
    ('불꽃 검','희귀',12,U+'8791a919-image.jpg',True,740),
    ('톱니 대검','영웅',13,'/tmp/c_barb.png',None,800),
    ('쌍날검','영웅',17,'/tmp/c_split.png',None,870),
    ('화살촉 검','전설',22,U+'b47a5d8d-image.jpg',None,930),
    ('왕의 대검','전설',20,'/tmp/c_king.png',None,960)]
def cut(p):
    a=np.asarray(Image.open(p).convert('RGB')); bg=np.median(a[:10,:10].reshape(-1,3),0); m=np.abs(a.astype(int)-bg).max(2)>30
    m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=3)); lab,n=ndi.label(m); ar=ndi.sum(m,lab,range(1,n+1)); m=np.isin(lab,[i+1 for i in range(n) if ar[i]>ar.max()*.02])
    al=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0); ys,xs=np.where(m); return Image.fromarray(np.dstack([a,(al*255).astype(np.uint8)])[ys.min():ys.max()+1,xs.min():xs.max()+1],'RGBA')
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1); TC={'일반':(233,228,245),'희귀':(76,201,255),'영웅':(213,155,255),'전설':(255,210,63)}
W,H,base=1900,1200,1000; o=Image.new('RGB',(W,H),(36,32,44)); d=ImageDraw.Draw(o); ims=[]
for n,t,c,p,done,h in SW:
    im=cut(p); im=im.resize((max(1,round(im.size[0]*h/im.size[1])),h),Image.LANCZOS)
    if done is False: r,g,b,a=im.split(); im=Image.merge('RGBA',(*ImageEnhance.Brightness(Image.merge('RGB',(r,g,b)).convert('L').convert('RGB')).enhance(.42).split(),a.point(lambda v:int(v*.8))))   # pending: grey and dim
    ims.append(im)
gap=(W-sum(i.size[0] for i in ims)-80)/(len(ims)-1); x=40
for (n,t,c,p,done,h),im in zip(SW,ims):
    o.paste(im,(int(x),base-im.size[1]),im); cx=x+im.size[0]/2; col=(255,255,255)
    d.text((cx,base+20),n,font=F(26),fill=col,anchor='mt'); d.text((cx,base+58),t,font=F(22),fill=TC[t],anchor='mt'); d.text((cx,base+92),f'{c}칸',font=F(20),fill=(190,185,195),anchor='mt')
    d.text((cx,base+124),'확정' if done else '후보 (시안 그림)',font=F(19),fill=(120,230,150) if done else (255,200,90),anchor='mt'); x+=im.size[0]+gap
d.text((40,24),"순서 제안 (임시): 영웅 2 + 전설 2",font=F(30),fill=(255,236,200))
o.save('/home/claude/swords8/pixbypix-order-proposal-epic-legend.jpg',quality=92); print(o.size)
