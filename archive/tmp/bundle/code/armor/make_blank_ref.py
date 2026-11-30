# 빈 갑옷(보석 없는 틀)을 받기 위한 참고 그림: 보석이 채워진 정면 갑옷에서 붉은 결정 자리를 회색 강철로 바꾸고(무늬와 명암은 남김), 허리띠 가운데의 붉은 보석은 금으로 바꾼다.
# 모양은 이 그림이 정하고 레오나르도는 가슴판을 "보석 없는 강철 비늘"로 다시 그리기만 한다. 사용: python3 make_blank_ref.py <정면 갑옷 그림> <out.png> [허리띠가 시작되는 높이 비율=0.87] [nofill]
import sys, numpy as np, cv2
src,out=sys.argv[1],sys.argv[2]; BY=float(sys.argv[3]) if len(sys.argv)>3 else .87
im=cv2.imread(src); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32); H,W=im.shape[:2]
red=((hsv[...,0]<12)|(hsv[...,0]>168))&(hsv[...,1]>80)&(hsv[...,2]>60)
bgc=im[8:40,8:40].reshape(-1,3).mean(0); fg=np.abs(im.astype(int)-bgc).sum(2)>52; ys,xs=np.where(fg); y0,y1=ys.min(),ys.max()
belt=np.zeros((H,W),bool); belt[int(y0+(y1-y0)*BY):]=True
o=hsv.copy()
from scipy import ndimage as ndi
NOFILL=len(sys.argv)>4 and sys.argv[4]=='nofill'       # 옆모습 조각처럼 판 안에 강철 고리와 팔 구멍이 있을 때: 구멍을 메우지 않고 붉은 곳(과 그 안의 흰 반짝임)만 바꿈
if NOFILL:
    wide=((hsv[...,0]<14)|(hsv[...,0]>160))&(hsv[...,1]>38)&(hsv[...,2]>60); pl=ndi.binary_closing(wide&~belt,iterations=2)&~belt
else:
    pl=ndi.binary_fill_holes(ndi.binary_closing(red&~belt,iterations=9))&~belt; pl=ndi.binary_dilation(pl,iterations=2)&(hsv[...,2]>45)&~belt   # 결정 안의 흰 반짝임과 분홍 빛도 같이 회색으로
v=hsv[...,2][pl]; o[...,1][pl]=14; o[...,0][pl]=115; o[...,2][pl]=np.clip(60+(v-v.min())/(max(1,v.max()-v.min()))*120,0,255)   # 가슴판: 푸른 기 도는 회색 강철, 밝기 60~180
bb=red&belt; o[...,0][bb]=22; o[...,1][bb]=np.clip(hsv[...,1][bb]*.75,0,255)                                                              # 허리띠 보석 -> 금
cv2.imwrite(out,cv2.cvtColor(np.clip(o,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)); print('plate px',int(pl.sum()),'belt gem px',int(bb.sum()))
