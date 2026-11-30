# 대장간의 갑옷 그림(정면)을 병사 몸통 조각 자리에 끼워 보는 미리보기.
# 핵심: turn() = 정면 그림을 원통에 감았다고 보고 병사가 보는 쪽으로 돌린다(줄마다 계산). 돌아서 새로 보이는 등 쪽은 강철 띠로 채운다.
# 사용: WID=n_crown python3 armor_on_soldier.py <갑옷 그림> <out.jpg> [각도=28]
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
from scipy import ndimage as ndi
exec(open('rig13.py',encoding='utf8').read().split('\nN=32')[0])
arm_path,out=sys.argv[1],sys.argv[2]; DEG=float(sys.argv[3]) if len(sys.argv)>3 else 28
def cut(path):
    im=Image.open(path).convert('RGB'); a=np.asarray(im).astype(int); bgc=a[8:40,8:40].reshape(-1,3).mean(0)
    m=np.abs(a-bgc).sum(2)>52; m=ndi.binary_opening(m,iterations=2); lab,n=ndi.label(m)
    big=1+np.argmax(ndi.sum(m,lab,range(1,n+1))); m=ndi.binary_fill_holes(lab==big)
    ys,xs=np.where(m); al=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    o=im.convert('RGBA'); o.putalpha(al); return o.crop((xs.min()-3,ys.min()-3,xs.max()+4,ys.max()+4))
def turn(im,deg):
    a=np.asarray(im).astype(np.float32); H,W=a.shape[:2]; m=a[...,3]>128; o=np.zeros_like(a); th=np.radians(deg)
    steel=np.array([120,122,140],np.float32)
    from scipy.ndimage import gaussian_filter1d
    rows=[y for y in range(H) if m[y].sum()>=4]
    XL=gaussian_filter1d(np.array([np.where(m[y])[0][0] for y in rows],float),14,mode='nearest')
    XR=gaussian_filter1d(np.array([np.where(m[y])[0][-1] for y in rows],float),14,mode='nearest')
    seam=np.zeros((H,W),bool)
    for y,xl,xr in zip(rows,XL,XR):          # 줄마다의 좌우 끝은 위아래로 고르게 편 값(들쭉날쭉한 어깨 징 때문에 이음선이 흔들리지 않게)
        c=(xl+xr)/2; R=(xr-xl)/2
        X=np.arange(W); p2=np.arcsin(np.clip((X-c)/R,-1,1)); p=p2-th
        sx=c+R*np.sin(p); vis=p>=-np.pi/2
        x0=np.clip(np.floor(sx).astype(int),0,W-2); f=np.clip(sx-x0,0,1)[:,None]
        row=a[y,x0]*(1-f)+a[y,x0+1]*f
        back=steel*(.55+.35*np.cos((p[:,None]+np.pi/2)*2.2))
        bk=(~vis)|(row[:,3]<128); row[bk,:3]=back[bk]
        shade=.80+.20*np.clip(np.cos(p2-.35),0,1); row[:,:3]*=shade[:,None]
        o[y]=row; j=np.where(~vis&m[y])[0]
        if len(j): seam[y,j[-1]]=True
    seam=ndi.binary_dilation(seam,iterations=2)&m; o[seam,:3]=(26,20,28)
    al=m.astype(np.uint8)*255; edge=m&~ndi.binary_erosion(m,iterations=5)
    o[edge,:3]=(22,16,26); o[...,3]=np.asarray(Image.fromarray(al).filter(ImageFilter.GaussianBlur(1.2)))
    return Image.fromarray(np.clip(o,0,255).astype(np.uint8),'RGBA')
def recolor(im,col):
    a=np.asarray(im).astype(float); lum=a[...,:3].mean(2); k=lum/max(1,np.percentile(lum[a[...,3]>128],80))
    o=a.copy(); o[...,:3]=np.clip(k[...,None]*np.array(col),0,255); return Image.fromarray(o.astype(np.uint8),'RGBA')
def still(): return frame(idle(0))
shots=[('지금 (기본 옷)',still())]
t0=IM['torso']; arm=cut(arm_path); W=round(t0.width*1.16)
fit=lambda im:im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
A['torso']=((.5,1.0),(0,-12)); steel=(150,152,168)
IM['sleeve']=recolor(IM['sleeve'],steel); IM['sleevefar']=recolor(IM['sleevefar'],tuple(int(v*.78) for v in steel))
IM['torso']=fit(arm); shots.append(('정면 그대로 끼움',still()))
tr=turn(arm,DEG); tr.save('/tmp/armor_turned.png'); IM['torso']=fit(tr); shots.append(('병사 방향으로 돌려서 끼움',still()))
crop=lambda f:f.crop((GX-150,GY-330,GX+400,GY+30))
bg=(38,26,22); S=Image.new('RGB',(1920,820),bg); d=ImageDraw.Draw(S)
font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30); k=1.02
for i,(t,f) in enumerate(shots):
    g=crop(f); g2=g.resize((round(g.width*k),round(g.height*k)),Image.LANCZOS); x=20+i*565; S.paste(g2,(x,120),g2); d.text((x+30,36),t,font=font,fill=(240,225,190))
    s=g.resize((round(g.width*.42),round(g.height*.42)),Image.LANCZOS); S.paste(s,(x+150,560),s)
d.text((1720,36),'갑옷 조각',font=font,fill=(240,225,190))
for i,im in enumerate((arm,tr)):
    s=im.resize((190,round(im.height*190/im.width)),Image.LANCZOS); S.paste(s,(1715,140+i*230),s)
d.text((20,760),'아래 작은 그림 = 게임 속 크기',font=font,fill=(170,160,140))
S.save(out,quality=92); print('ok')
