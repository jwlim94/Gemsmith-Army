"""디자인 시안에서 오린 검 그림 → '날만 있는' 모양 기준 그림. 손잡이 쪽을 지우고(등급별 한 벌은 따로 정하므로 시안의 가드를 따라 그리면 안 됨),
날은 금 띠·가운데 선 없이 평평한 밝은 회색 + 어두운 외곽선으로 다시 칠한다. --bend 로 한쪽으로 더 휘게, --wide 로 더 통통하게 할 수 있다.
쓰는 법: python3 blade_only.py in.png out.png [--bend 0.0] [--wide 1.0]"""
import argparse, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--bend',type=float,default=0); ap.add_argument('--wide',type=float,default=1.0); A=ap.parse_args()
a=np.asarray(Image.open(A.src).convert('RGB')); bg=np.median(a[:10,:10].reshape(-1,3),0); S=3
m=np.abs(a.astype(int)-bg).max(2)>24; m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=5)); lab,n=ndi.label(m); m=lab==(1+np.argmax(ndi.sum(m,lab,range(1,n+1))))
wid=m.sum(1); ys=np.where(wid>0)[0]; top,bot=ys.min(),ys.max(); half=top+(bot-top)//2; base=np.median(wid[half-80:half-20]); g=half+np.argmax(wid[half:]>base*1.45)       # guard = first row clearly wider than the blade
while g>top and wid[g-1]>base*1.12: g-=1
b=m.copy(); b[g-2:]=False; ys,xs=np.where(b); b=b[ys.min():ys.max()+1,xs.min():xs.max()+1]; h,w=b.shape; print('blade',w,'x',h)
big=cv2.resize(b.astype(np.float32),(int(w*S*A.wide),h*S),interpolation=cv2.INTER_CUBIC); H,W=big.shape; pad=int(abs(A.bend)*H)+40; canvas=np.zeros((H,W+2*pad),np.float32); canvas[:,pad:pad+W]=big
yy,xx=np.mgrid[0:H,0:W+2*pad].astype(np.float32); t=1-yy/H; canvas=cv2.remap(canvas,xx-A.bend*H*t**2,yy,cv2.INTER_LINEAR)                                            # bend: shift grows toward the tip
canvas=cv2.GaussianBlur((cv2.GaussianBlur(canvas,(0,0),7*S)>.5).astype(np.float32),(0,0),4*S)>.5                                                                                                                    # smooth the outline
ys,xs=np.where(canvas); canvas=canvas[ys.min():ys.max()+1,xs.min():xs.max()+1]; k=min(610*S/canvas.shape[0],520*S/canvas.shape[1])   # the blade takes the upper part of the picture; the hilt will be drawn below it; canvas=cv2.resize(canvas.astype(np.uint8),None,fx=k,fy=k,interpolation=cv2.INTER_LINEAR)>0
N=1024*S; out=np.empty((N,N,3),np.uint8); out[:]=(38,34,44); y0=70*S; x0=(N-canvas.shape[1])//2; M=np.zeros((N,N),bool); M[y0:y0+canvas.shape[0],x0:x0+canvas.shape[1]]=canvas
out[ndi.binary_dilation(M,iterations=2*S)]=(24,18,30); out[ndi.binary_erosion(M,iterations=3*S)]=(196,198,210)
Image.fromarray(out).resize((1024,1024),Image.LANCZOS).save(A.out); print('saved',A.out)
