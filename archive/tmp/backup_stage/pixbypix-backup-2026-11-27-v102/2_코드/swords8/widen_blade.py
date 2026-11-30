"""빈 틀 그림에서 날만 가로로 넓힌다(손잡이 쪽은 그대로). Leonardo 는 글보다 붙인 그림을 따르므로, "날을 넓혀 달라"고 쓰는 대신 넓힌 그림을 붙인다.
y0 위쪽은 전부 k 배, y0~y1 사이는 k 에서 1 로 서서히 줄여 가드와 자연스럽게 이어지게 한다. 가운데(cx)를 기준으로 늘린다.
쓰는 법: python3 widen_blade.py in.jpg out.png --k 1.4 --y0 600 --y1 690 [--cx 512]"""
import argparse, numpy as np, cv2
from PIL import Image
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--k',type=float,default=1.4); ap.add_argument('--y0',type=int,required=True); ap.add_argument('--y1',type=int,required=True); ap.add_argument('--cx',type=float,default=None); A=ap.parse_args()
a=np.asarray(Image.open(A.src).convert('RGB')); h,w=a.shape[:2]; cx=A.cx if A.cx is not None else w/2
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); t=np.clip((yy-A.y0)/max(1,A.y1-A.y0),0,1); t=t*t*(3-2*t); k=A.k+(1-A.k)*t
mapx=(cx+(xx-cx)/k).astype(np.float32)
out=cv2.remap(a,mapx,yy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
Image.fromarray(out).save(A.out); print('saved',A.out)
