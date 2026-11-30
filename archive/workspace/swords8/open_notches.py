"""날 밑동에 '안쪽에 갇힌 어두운 홈'으로 그려진 것을 바깥으로 터진 진짜 홈으로 바꾼다.
이유: 갇힌 홈은 검 실루엣 안이라 보석을 입히면 묻히거나 검은 얼룩으로 남는다. 바깥으로 터져 있으면 윤곽의 일부가 되어, 보석이 차도 홈과 그 아래 돌기가 그대로 보인다.
방법: 실루엣 안에 갇힌 어두운 덩어리를 찾고(날 구간, 일정 크기 이상), 덩어리가 있는 줄마다 그 안쪽 가장자리보다 바깥에 있는 것을 전부 바탕색으로 지운다.
쓰는 법: python3 open_notches.py in.jpg out.png [--v 80] [--min-area 120]"""
import argparse, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--v',type=int,default=80); ap.add_argument('--min-area',type=float,default=120); A=ap.parse_args()
a=np.asarray(Image.open(A.src).convert('RGB')).copy(); h,w=a.shape[:2]; KS=max(h,w)/1024; bg=np.median(a[:10,:10].reshape(-1,3),0)
hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV); fg=np.abs(a.astype(int)-bg).max(2)>30; sil=ndi.binary_fill_holes(ndi.binary_closing(fg,iterations=int(2*KS)))
gold=(hsv[...,1]>90)&(hsv[...,2]>110)&(hsv[...,0]>12)&(hsv[...,0]<42); gtop=np.where(gold.sum(1)>5*KS)[0][0]; xs=np.where(sil.any(0))[0]; cx=(xs[0]+xs[-1])/2
dark=ndi.binary_opening((hsv[...,2]<A.v)&ndi.binary_erosion(sil,iterations=int(3*KS)),iterations=int(1*KS)); dark[int(gtop+25*KS):]=False
lab,n=ndi.label(dark); loc=cv2.blur(np.where(sil[...,None],0,a).astype(np.float32),(81,81))/np.maximum(cv2.blur((~sil).astype(np.float32),(81,81)),1e-3)[...,None]
X=np.arange(w); cnt=0
for i in range(1,n+1):
    m=lab==i
    if m.sum()<A.min_area*KS*KS: continue
    side=1 if X[m.any(0)].mean()>cx else -1; cnt+=1
    for y in np.where(m.any(1))[0]:
        xin=X[m[y]].min() if side>0 else X[m[y]].max()
        sel=(X>=xin) if side>0 else (X<=xin); a[y,sel]=np.where(sil[y,sel,None],loc[y,sel] if False else bg,a[y,sel]).astype(np.uint8)
print('터 준 홈',cnt,'개'); Image.fromarray(a).save(A.out)
