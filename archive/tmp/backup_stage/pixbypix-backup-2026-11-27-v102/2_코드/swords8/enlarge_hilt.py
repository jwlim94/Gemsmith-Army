"""빈 틀 그림에서 손잡이 쪽(가드, 고리, 손잡이, 자루 끝)만 키운다. 날은 그대로. 키운 그림을 Leonardo 에 붙여 "그대로 깨끗하게 다시 그려 달라"고 한다.
손잡이 쪽 = y_cut 아래의 전부 + 그 위로 솟은 금색 부분(날개 끝, 왕관). 가드 윗선 가운데(cx, y_cut)를 기준으로 k 배. 아래로 넘치면 바탕을 늘린 뒤 정사각으로 맞춘다.
쓰는 법: python3 enlarge_hilt.py in.jpg out.png --y-cut 712 --k 1.3"""
import argparse, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--y-cut',type=int,required=True); ap.add_argument('--k',type=float,default=1.3); ap.add_argument('--cx',type=float,default=None); ap.add_argument('--up',type=int,default=60,help='가드 윗선 위로 손잡이 쪽이 솟은 높이'); ap.add_argument('--side',type=int,default=78,help='날 밑동의 반폭. 이보다 바깥에 있으면 날개로 봄'); A=ap.parse_args()
a=np.asarray(Image.open(A.src).convert('RGB')); h,w=a.shape[:2]; cx=A.cx if A.cx is not None else w/2; bg=np.median(a[:10,:10].reshape(-1,3),0)
fg=np.abs(a.astype(int)-bg).max(2)>30; hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV); gold=(hsv[...,1]>90)&(hsv[...,2]>110)&(hsv[...,0]>12)&(hsv[...,0]<42)
rows=np.arange(h)[:,None]; cols=np.abs(np.arange(w)[None,:]-cx); fgd=ndi.binary_dilation(fg,iterations=2)
# 손잡이 쪽 = 가드 윗선 아래 전부 + 그 위로 솟은 것 중 날 밑동 바깥쪽(날개 끝: 외곽선까지 통째로) + 날 위에 얹힌 금색(왕관)
hilt=(fgd&(rows>=A.y_cut))|(fgd&(rows<A.y_cut)&(rows>A.y_cut-A.up)&(cols>A.side))|(ndi.binary_dilation(ndi.binary_opening(gold,iterations=1),iterations=4)&(rows<A.y_cut)&(rows>A.y_cut-A.up)&(cols<=A.side))
hilt=ndi.binary_fill_holes(hilt)
H=int(max(h,A.y_cut+(h-A.y_cut)*A.k+30)); base=np.pad(a,((0,H-h),(0,0),(0,0)),mode='edge')   # 바탕은 가장자리 색을 그대로 늘려 이음매가 안 보이게
# 원래 손잡이 지우기: 날 위에 얹힌 금색(왕관)은 둘레의 날 색으로 메우고, 나머지는 바탕색
er=ndi.binary_dilation(hilt,iterations=3); tmp=cv2.inpaint(a,(er&(rows<A.y_cut)).astype(np.uint8)*255,7,cv2.INPAINT_TELEA); onblade=er&(rows<A.y_cut)&(cols<=A.side)
loc=cv2.blur(np.where(fg[...,None],0,a).astype(np.float32),(61,61))/np.maximum(cv2.blur((~fg).astype(np.float32),(61,61)),1e-3)[...,None]   # 그 자리 둘레의 바탕색
(base[:h])[er]=loc[er].clip(0,255).astype(np.uint8); (base[:h])[onblade]=tmp[onblade]
M=np.float32([[A.k,0,cx*(1-A.k)],[0,A.k,A.y_cut*(1-A.k)]])
lay=cv2.warpAffine(a,M,(w,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); msk=cv2.warpAffine(hilt.astype(np.float32),M,(w,H),flags=cv2.INTER_LINEAR)
msk=cv2.GaussianBlur(msk,(0,0),.8)[...,None]; out=(base*(1-msk)+lay*msk).astype(np.uint8)
S=max(H,w); x0=(S-w)//2; y0=(S-H)//2; sq=np.pad(out,((y0,S-H-y0),(x0,S-w-x0),(0,0)),mode='edge')
Image.fromarray(sq).resize((1024,1024),Image.LANCZOS).save(A.out); print('saved',A.out,'canvas',S)
