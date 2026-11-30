# 정면 빈 갑옷(업스케일본)에서 보석 자리(가슴판)를 찾아 영역 번호 그림을 만든다. 보석은 판에만 들어가므로 영역은 하나(1 = 판).
# 판 = 테두리보다 밝고 채도가 낮은 회색 비늘 밭. 비늘 사이의 중간 회색 선은 닫아서 한 덩어리로 묶는다. 목깃 구슬의 색(보라)은 빼서 진주빛으로 만든다(보석처럼 보이지 않게).
# 사용: python3 make_plate_regions.py <빈 갑옷.jpg> <out_prep.png> [보석이 채워진 목표 그림] [허리띠가 시작되는 높이 비율=.87]   → out_prep.png(구슬 색을 뺀 빈 갑옷), out_prep_regions.png, out_prep_check.jpg
import sys, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
src,out=sys.argv[1],sys.argv[2]; a=np.asarray(Image.open(src).convert('RGB')).copy(); H,W=a.shape[:2]; K=W/1024
hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV).astype(np.float32); bg=np.median(a[:20,:20].reshape(-1,3).astype(int),0); fg=ndi.binary_fill_holes(np.abs(a.astype(int)-bg).max(2)>40)
lab,n=ndi.label(fg); fg=lab==(1+np.argmax(ndi.sum(fg,lab,range(1,n+1)))); ys,xs=np.where(fg); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
# 판의 자리: 색만으로는 비늘 줄 사이의 그늘에서 끊긴다. 그래서 '보석이 채워진 목표 그림'(이 빈 틀을 만든 바탕)의 붉은 자리를 밑그림으로 쓰고,
# 빈 틀에서 판처럼 보이는 곳(채도 낮고 어둡지 않음)으로만 조금 넓히거나 줄여 맞춘다. 셋째 인자 = 목표 그림(없으면 색만으로 찾음)
prior=None
if len(sys.argv)>3:
    t=np.asarray(Image.open(sys.argv[3]).convert('RGB').resize((W,H),Image.LANCZOS)); th=cv2.cvtColor(t,cv2.COLOR_RGB2HSV).astype(int)
    red=((th[...,0]<12)|(th[...,0]>168))&(th[...,1]>80)&(th[...,2]>60); red=ndi.binary_fill_holes(ndi.binary_closing(red,iterations=int(8*K)))
    belt=np.zeros((H,W),bool); belt[int(y0+(y1-y0)*(float(sys.argv[4]) if len(sys.argv)>4 else .87)):]=True; red&=~belt
    lab,n=ndi.label(red); prior=lab==(1+np.argmax(ndi.sum(red,lab,range(1,n+1))))
like=(hsv[...,1]<50)&(hsv[...,2]>48)&fg                                          # 판처럼 보이는 곳. 재 본 값: 비늘 면 채도 11~20 밝기 180~215, 비늘 사이 선 채도 36~45 밝기 54~106, 테두리 강철 채도 60~85, 외곽선 채도 100 이상 밝기 45 이하
if prior is not None: like&=ndi.binary_dilation(prior,iterations=int(16*K))      # 밑그림에서 너무 먼 곳(테두리의 흰 반사)으로는 새지 않게
c=ndi.binary_opening(like,iterations=int(1.5*K)); lab,n=ndi.label(c); m=lab==(1+np.argmax(ndi.sum(c,lab,range(1,n+1))))
m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=int(4*K))); m=ndi.binary_opening(m,iterations=int(7*K)); lab,n=ndi.label(m); m=lab==(1+np.argmax(ndi.sum(m,lab,range(1,n+1))))
ys,xs=np.where(m); print('판 넓이',int(m.sum()),'갑옷의',round(m.sum()/fg.sum()*100),'%','bbox',xs.min(),ys.min(),xs.max(),ys.max())
# 목깃 구슬: 갑옷 위쪽 30% 안의 보라색 → 채도를 빼고 조금 밝게
top=np.zeros((H,W),bool); top[y0:int(y0+(y1-y0)*.34)]=True
jw=(hsv[...,0]>128)&(hsv[...,0]<158)&(hsv[...,1]>70)&(hsv[...,2]>120)&top&fg&(np.abs(np.arange(W)[None,:]-(x0+x1)/2)<(x1-x0)*.09); jw=ndi.binary_dilation(ndi.binary_opening(jw,iterations=int(2*K)),iterations=int(3*K)); print('구슬 픽셀',int(jw.sum()))
h2=hsv.copy(); h2[...,1][jw]*=.12; b=cv2.cvtColor(np.clip(h2,0,255).astype(np.uint8),cv2.COLOR_HSV2RGB)
Image.fromarray(b).save(out); Image.fromarray(m.astype(np.uint8)).save(out.replace('.png','_regions.png'))
c=b.copy(); c[m]=(c[m]*.45+np.array([255,40,40])*.55).astype(np.uint8); Image.fromarray(c).crop((x0-20,y0-20,x1+20,y1+20)).resize((900,round(900*(y1-y0+40)/(x1-x0+40)))).save(out.replace('.png','_check.jpg'),quality=88)
