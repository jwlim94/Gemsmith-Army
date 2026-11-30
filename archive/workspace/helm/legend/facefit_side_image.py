# 옆모습 원본 그림을 병사 얼굴형에 맞게 깎기 (2026-11-29) → Leonardo 정리용. 볼판과 목 가리개 사이 빈틈은 남색으로 메우고 아랫선 금테를 이어 그림.
import json,io,base64,numpy as np,cv2
from PIL import Image
from scipy import ndimage as ndi
src=cv2.imread('side_v2_up.jpg'); prep=cv2.imread('v2_prep.png'); bgc=prep[5,5].astype(int)
fg=ndi.binary_fill_holes(np.abs(prep.astype(int)-bgc).max(2)>20); fg=ndi.binary_opening(fg,iterations=2); lab,n=ndi.label(fg); ar=ndi.sum(fg,lab,range(1,n+1)); fg=lab==np.argmax(ar)+1
op=cv2.imread('v2_opening.png',0)>128; PL=cv2.imread('v2_prep_regions.png',0)>0
ys,xs=np.where(fg); Y0,X0=ys.min(),xs.min(); front=xs.max(); s=0.278
brow=np.where(op)[0].min(); ox=88-(front-X0)*s; oy=-197-(brow-Y0)*s
R=json.load(open('/home/claude/armor/rig_soldier.json'))['parts']['head']
hd=Image.open(io.BytesIO(base64.b64decode(R['src'].split(',')[1]))).convert('RGBA')
hd=np.asarray(hd.resize((round(R['w']/s),round(R['h']/s)),Image.LANCZOS))[...,3]/255.
hx=X0+(R['ox']-R['w']*R['fx']-ox)/s; hy=Y0+(R['oy']-R['h']*R['fy']-oy)/s
H,W=fg.shape; Hm=np.zeros((H,W)); x0,y0=int(round(hx)),int(round(hy))
Hm[max(0,y0):y0+hd.shape[0],max(0,x0):x0+hd.shape[1]]=hd[max(0,-y0):H-y0,max(0,-x0):W-x0]
head=Hm>.5; hxs=np.where(head)[1]; cx=(hxs.min()+hxs.max())/2
dist=ndi.distance_transform_edt(~head)*s
yy,xx=np.mgrid[0:H,0:W]; band=Y0+(-197-oy)/s; low=yy>band+3/s
hb=np.full(W,-1.)
for x in range(W):
    c=np.where(head[:,x])[0]
    if len(c): hb[x]=c.max()
valid=hb>0; hb[~valid]=np.interp(np.where(~valid)[0],np.where(valid)[0],hb[valid])
bottom=yy<=hb[None,:]+7/s
keep=~low|np.where(xx>cx,dist<=2,bottom)
keep=cv2.GaussianBlur(keep.astype(np.float32),(0,0),6)>.5
newfg=fg&keep
# 앞 막대: 자르지 않고 세로로 눌러서 띠 아래 34px에서 원래 끝 모양 그대로 끝나게 (금테 유지)
PLd=ndi.binary_dilation(PL,iterations=int(6/s)); Z=fg&low&(xx>cx+4/s)&~PLd&~op
zc=np.where(Z.any(0))[0]; zc=zc[[not op[:,x].any() for x in zc]]
yt=int(band+34/s); src2=src.copy()
for x in zc:
    rows=np.where(Z[:,x])[0]; yb0=rows.max(); y0b=int(band)
    if yb0<=yt: continue
    for y in range(y0b,yb0+1):
        if y<=yt: sy=int(round(y0b+(y-y0b)*(yb0-y0b)/(yt-y0b))); src2[y,x]=src[sy,x]; newfg[y,x]=fg[sy,x]
        else: newfg[y,x]=False
src=src2
# 빈틈(볼판-목 가리개 사이 홈) 메우기: 아래쪽을 크게 닫아서 생기는 곳, 단 머리 아랫선 안쪽만
disk=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
cl=cv2.morphologyEx((newfg|op).astype(np.uint8),cv2.MORPH_CLOSE,disk(60))>0
gap=cl&~newfg&low&~op&(dist<=8)
lab,n=ndi.label(gap); ar=ndi.sum(gap,lab,range(1,n+1)); gap=np.isin(lab,[i+1 for i in range(n) if ar[i]>500])
# 얼굴 구멍: 머리 안쪽 아래는 어둠으로 채워 아랫선이 턱 곡선을 따르게, 머리 밖으로 나온 어둠은 지움
solid0=newfg&~op
pr=np.full(H,-1)
for y in range(H):
    r=np.where(PL[y])[0]
    if len(r): pr[y]=r.max()
vy=np.where(pr>=0)[0]; pr[vy.max():]=pr[vy.max()]; pr[:vy.min()]=pr[vy.min()]
RIMW=30
barx=zc.min()-3 if len(zc) else W
chin=head&low&(xx>pr[:,None]+RIMW)&(xx<barx)
opn=(op|chin|(head&low&~solid0&(xx>cx-6/s)))&head
opn=cv2.morphologyEx(opn.astype(np.uint8),cv2.MORPH_OPEN,disk(6))>0; opn=cv2.GaussianBlur(opn.astype(np.float32),(0,0),4)>.5
opn&=~(solid0&~chin)
op=opn; newfg=solid0|op
barcols=np.zeros(W,bool); barcols[zc]=True
stray=newfg&low&~head&(xx>pr[:,None]+RIMW)&~(barcols[None,:]&(yy<=yt))&(yy>band+8/s)
newfg&=~stray; op&=~stray
cv2.imwrite('ff_opening_src.png',(op*255).astype(np.uint8))
o=src.copy(); bgfill=np.median(src[:80,:80].reshape(-1,3),0).astype(np.uint8)
o[fg&~newfg]=bgfill; o[op]=(40,10,6); o[gap]=(80,15,6)
newfg=newfg|gap
solid=newfg&~op
cut=solid&~ndi.binary_erosion(solid,iterations=1)&(~ndi.binary_erosion(keep,iterations=2)|ndi.binary_dilation(gap,iterations=3))&low&~ndi.binary_dilation(op,iterations=4)&(xx<cx+4/s)   # 얼굴 구멍·앞 막대 쪽엔 새 금테 안 그림
gold=ndi.binary_dilation(cut,iterations=14)&solid; outl=ndi.binary_dilation(cut,iterations=5)&newfg
o[gold]=(80,165,205); o[outl]=(25,20,24)
cv2.imwrite('side_v2_facefit.jpg',o,[cv2.IMWRITE_JPEG_QUALITY,96]); print('gap px',int(gap.sum()))
#cv2.imwrite('/tmp/v/gap.jpg',np.concatenate([src[1050:1400,760:1300],o[1050:1400,760:1300]],1))
