# 병사용 갑옷 부품 그림의 참고 그림을 코드로 만든다: (1) 병사 몸통 조각의 윤곽 그대로, 대장간 갑옷 그림을 병사 방향으로 돌려 채운 몸통 (2) 어깨 덮개 한 개
# 모양과 방향은 이 그림이 정하고, 레오나르도는 깨끗하게 다시 그리기만 한다.
# 사용: WID=n_crown python3 make_armor_parts_ref.py <대장간 갑옷 그림> <out.png> [각도=24]
import sys
from scipy.ndimage import gaussian_filter1d
exec(open('rig13.py',encoding='utf8').read().split('\nimport sys\nSW=')[0])
src_arm,out=sys.argv[1],sys.argv[2]; TH=np.radians(float(sys.argv[3]) if len(sys.argv)>3 else 24)
def cut(path):
    im=Image.open(path).convert('RGB'); a=np.asarray(im).astype(int); bgc=a[8:40,8:40].reshape(-1,3).mean(0)
    m=np.abs(a-bgc).sum(2)>52; m=ndi.binary_opening(m,iterations=2); lab,n=ndi.label(m)
    big=1+np.argmax(ndi.sum(m,lab,range(1,n+1))); m=ndi.binary_fill_holes(lab==big)
    ys,xs=np.where(m); o=np.dstack([np.asarray(im),(m*255).astype(np.uint8)]); return o[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.float32)
A_=cut(src_arm); AH,AW=A_.shape[:2]; SX0,SX1=AW*.115,AW*.885          # 양옆 어깨 띠는 빼고 가운데(목깃, 가슴판, 허리띠)만 씀
T=PARTS['torso'][0]; BH=500; BW=round(T.width*BH/T.height)
tm=np.asarray(T.split()[3].resize((BW,BH),Image.LANCZOS).filter(ImageFilter.GaussianBlur(7)))>128
steel=np.array([126,128,146],np.float32); O=np.zeros((BH,BW,4),np.float32); seam=np.zeros((BH,BW),bool)
rows=[y for y in range(BH) if tm[y].sum()>=6]
XL=gaussian_filter1d(np.array([np.where(tm[y])[0][0] for y in rows],float),10,mode='nearest'); XR=gaussian_filter1d(np.array([np.where(tm[y])[0][-1] for y in rows],float),10,mode='nearest')
y0,y1=rows[0],rows[-1]
for y,xl,xr in zip(rows,XL,XR):
    c=(xl+xr)/2; R=(xr-xl)/2; X=np.arange(BW); p2=np.arcsin(np.clip((X-c)/R,-1,1)); p=p2-TH; vis=p>=-np.pi/2
    sy=np.clip((y-y0)/(y1-y0)*(AH-1),0,AH-1); sx=np.clip(SX0+(np.sin(p)+1)/2*(SX1-SX0),0,AW-2)
    x0=np.floor(sx).astype(int); f=(sx-x0)[:,None]; r0=A_[int(sy)]; row=r0[x0]*(1-f)+r0[x0+1]*f
    back=steel*(.55+.40*np.cos((p[:,None]+np.pi/2)*2.0)); bk=(~vis)|(row[:,3]<128); row[bk,:3]=back[bk]
    row[:,:3]*=(.80+.20*np.clip(np.cos(p2-.35),0,1))[:,None]; row[:,3]=255; O[y]=row
    j=np.where(~vis&tm[y])[0]
    if len(j): seam[y,j[-1]]=True
O[ndi.binary_dilation(seam,iterations=3)&tm,:3]=(24,18,26)
O[tm&~ndi.binary_erosion(tm,iterations=7),:3]=(22,16,26); O[...,3]=tm*255
body=Image.fromarray(np.clip(O,0,255).astype(np.uint8),'RGBA')
def cap(w,h,steel=(168,170,188),gold=(214,170,70),s=2):
    im=Image.new('RGBA',(w*s,h*s),(0,0,0,0)); d=ImageDraw.Draw(im); t=7*s
    d.ellipse([0,0,w*s-1,h*s*1.3],fill=(22,16,26,255)); d.ellipse([t,t,w*s-1-t,h*s*1.3-t],fill=steel+(255,))
    d.ellipse([w*s*.16,h*s*.12,w*s*.60,h*s*.52],fill=tuple(min(255,int(v*1.16)) for v in steel)+(255,))
    im=im.crop((0,0,w*s,h*s)); d=ImageDraw.Draw(im)
    d.rectangle([0,h*s-30*s,w*s,h*s],fill=(22,16,26,255)); d.rectangle([t,h*s-24*s,w*s-t,h*s-t],fill=gold+(255,))
    for fx in (.30,.70): d.ellipse([w*s*fx-11*s,h*s*.56-11*s,w*s*fx+11*s,h*s*.56+11*s],fill=(96,98,116,255),outline=(22,16,26,255),width=4*s)
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).ellipse([0,0,w*s-1,h*s*1.3],fill=255); im.putalpha(Image.composite(im.split()[3],Image.new('L',im.size,0),m)); return im.resize((w,h),Image.LANCZOS)
S=Image.new('RGBA',(1024,1024),(35,33,47,255)); S.alpha_composite(body,(330-BW//2,512-BH//2)); c=cap(230,170); S.alpha_composite(c,(690,400))
S.convert('RGB').save(out); print('body',BW,BH)
