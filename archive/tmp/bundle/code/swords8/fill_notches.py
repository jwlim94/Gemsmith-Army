"""빈 틀 그림의 날에서 '안쪽에 갇힌 어두운 홈'과 '날 안의 금색 선'을 둘레의 날 색으로 메운다(원본 그림 자체를 홈 없는 모양으로 만들기 위해).
이렇게 만든 그림을 Leonardo 에 붙여 "그대로 깨끗하게 다시 그려 달라"고 하면, 홈이 없는 원본을 받을 수 있다.
쓰는 법: python3 fill_notches.py in.jpg out.png [--v 80] [--no-gold]"""
import argparse, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--v',type=int,default=80); ap.add_argument('--no-gold',action='store_true'); A=ap.parse_args()
a=np.asarray(Image.open(A.src).convert('RGB')).copy(); h,w=a.shape[:2]; KS=max(h,w)/1024; bg=np.median(a[:10,:10].reshape(-1,3),0)
hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV); fg=np.abs(a.astype(int)-bg).max(2)>30; sil=ndi.binary_fill_holes(ndi.binary_closing(fg,iterations=int(2*KS)))
gold=(hsv[...,1]>70)&(hsv[...,2]>110)&(hsv[...,0]>10)&(hsv[...,0]<45); strong=(hsv[...,1]>90)&gold; rows=np.arange(h)[:,None]
# 손잡이의 금 = 큰 금색 덩어리. 그 맨 윗줄 아래는 건드리지 않는다
lab,n=ndi.label(ndi.binary_closing(strong,iterations=int(3*KS))); big=np.argmax(ndi.sum(strong,lab,range(1,n+1)))+1; hilt=lab==big; htop=np.where(hilt.any(1))[0][0]
inner=ndi.binary_erosion(sil,iterations=int(4*KS))
dark=ndi.binary_opening((hsv[...,2]<A.v)&inner,iterations=int(1*KS))&(rows<htop+40*KS)&~ndi.binary_dilation(hilt,iterations=int(3*KS))
l2,n2=ndi.label(dark); keep=np.isin(l2,[i+1 for i,s_ in enumerate(ndi.sum(dark,l2,range(1,n2+1))) if s_>120*KS*KS]); mask=ndi.binary_dilation(keep,iterations=int(4*KS))
if not A.no_gold: mask|=ndi.binary_dilation(gold&inner&~ndi.binary_dilation(hilt,iterations=int(6*KS))&(rows<htop+40*KS),iterations=int(3*KS))
mask&=sil&~ndi.binary_dilation(hilt,iterations=int(2*KS))
out=cv2.inpaint(a,mask.astype(np.uint8)*255,int(9*KS),cv2.INPAINT_TELEA)
Image.fromarray(out).save(A.out); print('메운 홈',int(keep.any())and len(np.unique(l2[keep])), '개, 메운 넓이',int(mask.sum()))
