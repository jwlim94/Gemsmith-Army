"""한 그림의 날 + 다른 그림의 손잡이 쪽(가드, 손잡이, 자루 끝)을 이어 붙여 빈 틀을 만든다.
'등급은 손잡이 쪽이 정하고 검의 개성은 날이 정한다' 규칙용: 같은 등급의 검은 같은 손잡이 쪽을 쓴다. Leonardo 에 "이 날 + 저 손잡이"를 시키면 날 모양이 바뀌어 버려서 코드로 붙임.
가드 = 검에서 폭이 갑자기 넓어지는 줄. 날은 그 위 전부. 손잡이 쪽을 날 밑동 폭에 맞춰 줄이거나 키워서 아래에 붙인다.
쓰는 법: python3 graft_hilt.py blade.jpg hilt.jpg out.png [--fit 1.0]   (--fit: 손잡이 쪽을 날 밑동에 맞춘 뒤 더 곱할 배율)"""
import argparse, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
ap=argparse.ArgumentParser(); ap.add_argument('blade'); ap.add_argument('hilt'); ap.add_argument('out'); ap.add_argument('--fit',type=float,default=1.0); A=ap.parse_args()
def load(p):
    a=np.asarray(Image.open(p).convert('RGB')); bg=np.median(a[:8,:8].reshape(-1,3),0); m=np.abs(a.astype(int)-bg).max(2)>38
    m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=3)); lab,n=ndi.label(m); m=lab==(1+np.argmax(ndi.sum(m,lab,range(1,n+1)))); return a,bg,m
def guard_top(m):
    wid=m.sum(1); ys=np.where(wid>0)[0]; top,bot=ys.min(),ys.max(); half=top+(bot-top)//2; base=np.median(wid[half-60:half-10])      # blade width just above the middle
    g=half+np.argmax(wid[half:]>base*1.5); return top,g,bot                                                                           # first row clearly wider than the blade
B,bgB,mB=load(A.blade); Hh,bgH,mH=load(A.hilt); tB,gB,_=guard_top(mB); tH,gH,bH=guard_top(mH)
wB=np.median(mB[gB-14:gB-6].sum(1)); wH=np.median(mH[gH-14:gH-6].sum(1)); s=wB/wH*A.fit; print('blade rows',tB,gB,'base width',wB,'| hilt rows',gH,bH,'old blade width',wH,'scale',round(s,3))
cxB=np.mean(np.where(mB[gB-10])[0]); cxH=np.mean(np.where(mH[gH+ (bH-gH)//2])[0])
blade=B[tB-8:gB]; bm=ndi.binary_dilation(mB,iterations=3)[tB-8:gB]                                                                   # the blade with its dark outline
hy0=gH-3; hilt=Hh[hy0:bH+10]; hm=ndi.binary_dilation(mH,iterations=4)[hy0:bH+10]
hilt=cv2.resize(hilt,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); hm=cv2.resize(hm.astype(np.uint8),(hilt.shape[1],hilt.shape[0]),interpolation=cv2.INTER_LINEAR)>0
N=B.shape[0]; out=np.empty((N,N,3),np.uint8); out[:]=bgH.astype(np.uint8); total=blade.shape[0]+hilt.shape[0]; y=(N-total)//2; cx=N//2
def put(img,mask,x_src_c,yy):
    h,w=mask.shape; x0=int(round(cx-x_src_c)); ys,xs=np.where(mask); out[yy+ys,x0+xs]=img[ys,xs]
put(hilt,hm,cxH*s,y+blade.shape[0]-2); put(blade,bm,cxB,y)                                                                           # blade last, so it sits on top of the guard's edge
Image.fromarray(out).save(A.out); print('saved',A.out)
