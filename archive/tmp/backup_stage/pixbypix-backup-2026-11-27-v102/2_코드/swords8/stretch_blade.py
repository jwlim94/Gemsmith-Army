"""빈 틀 그림에서 날만 길게(세로 ky 배) 그리고 가늘게/넓게(가로 kx 배) 바꾼다. 손잡이 쪽(금색이 시작되는 줄부터 아래)은 그대로.
날과 손잡이가 만나는 곳 위 60px(1024 기준) 구간에서 배율을 1 로 서서히 되돌려 이음매가 안 생기게 한다. 길어진 만큼 바탕을 늘린 뒤 정사각 1024 로 맞춘다.
Leonardo 는 글보다 붙인 그림을 따르므로, 비율을 바꾸고 싶을 때는 이렇게 만든 그림을 붙이고 "그대로 깨끗하게 다시 그려 달라"고 한다.
쓰는 법: python3 stretch_blade.py in.jpg out.png --kx 0.85 --ky 1.25"""
import argparse, numpy as np, cv2
from PIL import Image
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--kx',type=float,default=1.0); ap.add_argument('--ky',type=float,default=1.25); ap.add_argument('--size',type=int,default=1024); A=ap.parse_args()
a=np.asarray(Image.open(A.src).convert('RGB')); h,w=a.shape[:2]; KS=max(h,w)/1024; bg=np.median(a[:10,:10].reshape(-1,3),0)
fg=np.abs(a.astype(int)-bg).max(2)>30; hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV); gold=(hsv[...,1]>90)&(hsv[...,2]>110)&(hsv[...,0]>12)&(hsv[...,0]<42)
xs=np.where(fg.any(0))[0]; cx=(xs[0]+xs[-1])/2; top=np.where(fg.any(1))[0][0]; gtop=np.where(gold.sum(1)>5*KS)[0][0]; y1=int(gtop-4*KS); y0=int(y1-60*KS); print('날 끝',top,'금색 시작',gtop,'가운데',round(cx))
t=np.clip((np.arange(h)-y0)/max(1,y1-y0),0,1); t=t*t*(3-2*t); fy=A.ky+(1-A.ky)*t; fy[:top]=1; fx=A.kx+(1-A.kx)*t      # 줄마다의 세로·가로 배율
dst=np.concatenate([[0],np.cumsum(fy)]); H=int(np.ceil(dst[-1])); Y=np.arange(H); sy=np.interp(Y,dst[:-1],np.arange(h)).astype(np.float32); kx=np.interp(sy,np.arange(h),fx).astype(np.float32)
mapy=np.repeat(sy[:,None],w,1); mapx=(cx+(np.arange(w,dtype=np.float32)[None,:]-cx)/kx[:,None]).astype(np.float32)
out=cv2.remap(a,mapx,mapy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
S=max(H,w); x0=(S-w)//2; y0_=(S-H)//2; sq=np.pad(out,((y0_,S-H-y0_),(x0,S-w-x0),(0,0)),mode='edge')
Image.fromarray(sq).resize((A.size,A.size),Image.LANCZOS).save(A.out); print('saved',A.out,'원래',(w,h),'늘린 뒤',(w,H))
