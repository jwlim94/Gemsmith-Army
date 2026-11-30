# 2번(큰 결정판) 위에 1번(비늘) 의 굴곡을 검과 같은 식으로 얹어 보는 미리보기
# 사용: python3 mock_relief_m2.py [RELIEF=.75]
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
RELIEF=float(sys.argv[1]) if len(sys.argv)>1 else .75
im=cv2.imread('/mnt/user-data/uploads/71d480c8-image.jpg')
x0,x1,y0,y1=342,684,268,772
B=im[y0:y1,x0:x1].astype(np.float32)
# 1번 위치 찾기: 2번의 목깃 띠를 본으로 왼쪽에서 찾음
tpl=im[y0+20:y0+110,x0+60:x1-60]
res=cv2.matchTemplate(im[200:520,0:360],tpl,cv2.TM_CCOEFF_NORMED)
_,sc,_,loc=cv2.minMaxLoc(res); ax=loc[0]-60; ay=200+loc[1]-20
print('match',round(sc,3),'offset',ax,ay)
A=im[ay:ay+(y1-y0),ax:ax+(x1-x0)].astype(np.float32)
def hsv(a): return cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32)
def red(a):
    h=hsv(a); return ((h[...,0]<12)|(h[...,0]>165))&(h[...,1]>110)&(h[...,2]>60)
m=(red(A)&red(B)).astype(np.uint8)
H=m.shape[0]; m[int(H*.60):]=0            # 허리띠 아래(치마 조각)는 그대로 둠
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
mf=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.5)
lum=lambda a:.11*a[...,0]+.59*a[...,1]+.30*a[...,2]
la=cv2.GaussianBlur(lum(A),(0,0),.8); ref=max(40,np.percentile(la[m>0],70))
rel=np.clip(la/ref,.45,1.25); gl=lum(B)
k=np.where(rel<=1,1+RELIEF*(rel-1),1+RELIEF*(rel-1)*1.6*np.maximum(0,1-gl/235))
O=B*(1+(k-1)*mf)[...,None]; O=np.clip(O,0,255).astype(np.uint8)
cv2.imwrite('m2_relief_%02d.png'%round(RELIEF*100),O)
