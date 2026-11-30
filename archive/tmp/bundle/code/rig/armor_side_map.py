# 옆모습 갑옷 조각에서 판(보석 자리)을 찾고, 판의 각 픽셀이 정면 틀의 어느 자리에서 색을 가져올지(sx, sy)를 계산한다. armor_dress_from_forge.py 와 export_armor_wear.py 가 같이 씀.
# 색 규칙: 앞쪽 반(팔 구멍 중심의 오른쪽) = 정면 판의 왼쪽 가장자리 → 가운데, 뒤쪽 반 = 가운데 → 오른쪽 가장자리, 위아래는 그대로(줄마다 정면 판의 좌우 끝에 맞춤)
import json, io, base64, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
def side_map(P,hx,hy,hr,frame_json,check=None,seam=.23):
    # seam = 팔 구멍 아래의 이음 띠 폭의 절반(구멍 반지름의 배수). 강철 이음 띠가 있는 갑옷은 .23, 띠가 없는 갑옷(천)은 0
    M=json.load(open(frame_json)); dec=lambda u,m:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(m))
    FM=dec(M['ids'],'L')==1; fys,fxs=np.where(FM); FY0,FY1=fys.min(),fys.max()
    FL=np.array([np.where(FM[y])[0].min() if FM[y].any() else 0 for y in range(FM.shape[0])],np.float32); FR_=np.array([np.where(FM[y])[0].max() if FM[y].any() else 0 for y in range(FM.shape[0])],np.float32)
    pa=np.asarray(P).astype(np.float32); hsv=cv2.cvtColor(pa[...,:3].astype(np.uint8),cv2.COLOR_RGB2HSV).astype(int); KP=P.height/504
    # 판의 무늬 선(비늘 사이, 바느질)은 테두리와 채도가 겹칠 수 있다. 그래서 '판이 아닌 것'을 뺀다:
    # 넓게 이어진 색 있는 곳(강철, 금, 갈색 천, 밧줄. 가는 선은 열기로 사라짐)과 어두운 외곽선·팔 구멍
    sil=pa[...,3]>200; it=lambda v:max(1,int(round(v*KP)))
    col=(hsv[...,1]>44)&(hsv[...,2]>62)&sil; col=ndi.binary_dilation(ndi.binary_opening(col,iterations=it(4)),iterations=it(5))
    gold=(hsv[...,0]>=10)&(hsv[...,0]<=40)&(hsv[...,1]>24)&(hsv[...,2]>110)&sil; col|=ndi.binary_dilation(ndi.binary_opening(gold,iterations=it(1)),iterations=it(4))   # 밝은 금(채도가 낮아도 누런 것)
    dark=(hsv[...,2]<62)&sil; dark=ndi.binary_dilation(ndi.binary_opening(dark,iterations=it(1.5)),iterations=it(2))
    pm=sil&~col&~dark; pm=ndi.binary_opening(pm,iterations=it(3)); lab,k=ndi.label(pm); sz=ndi.sum(pm,lab,range(1,k+1)); cy=ndi.center_of_mass(pm,lab,range(1,k+1))
    pm=np.isin(lab,[i+1 for i in range(k) if sz[i]>sz.max()*.06 and cy[i][0]<P.height*.88])     # 아래 단(허리띠 밑의 천)은 판이 아님
    pm[:int(hy-hr*1.9)]=False                                                                     # 목깃 위쪽은 판이 아님
    pm=ndi.binary_closing(pm,iterations=it(2))
    # 가장자리의 그늘진 무늬가 '색 있는 곳'으로 잘못 빠진 것을 메움: 팔 구멍 아래쪽은 줄마다 판의 왼쪽 끝에서 오른쪽 끝까지 채우고,
    # 팔 구멍 둘레의 단(구멍 반지름의 1.75배 안의 색 있는 곳), 그 아래의 이음 띠(구멍 폭 안의 색 있는 곳), 어두운 곳만 뺌
    PH,PW=pm.shape; Y_,X_=np.mgrid[0:PH,0:PW]; ys_=np.where(pm.any(1))[0]; fill=np.zeros_like(pm)
    for y in ys_:
        xs_=np.where(pm[y])[0]; fill[y,xs_.min():xs_.max()+1]=True
    D_=np.hypot(X_-hx,Y_-hy); ring=(D_<hr*1.34)|((D_<hr*1.75)&col); seam_=(np.abs(X_-hx)<hr*seam)&(Y_>hy) if seam>0 else np.zeros_like(pm)
    low=Y_>hy-hr*1.05; pm=np.where(low,fill&sil&~dark&~ring&~seam_,pm); pm[ys_.max()-it(2):]=False
    if check:
        Image.fromarray((np.dstack([pa[...,:3]*(1-.5*pm[...,None])+np.array([255,40,40])*.5*pm[...,None],pa[...,3]])).astype(np.uint8),'RGBA').save(check)
    ys,xs=np.where(pm); PY0,PY1=ys.min(),ys.max(); yy,xx=np.mgrid[0:PH,0:PW].astype(np.float32)
    rowl=np.array([np.where(pm[y])[0].min() if pm[y].any() else 0 for y in range(PH)],np.float32)[:,None]; rowr=np.array([np.where(pm[y])[0].max() if pm[y].any() else PW-1 for y in range(PH)],np.float32)[:,None]
    fu=np.where(xx>=hx,(xx-hx)/np.maximum(1,rowr-hx)*.5,.5+(xx-rowl)/np.maximum(1,hx-rowl)*.5); fv=np.clip((yy-PY0)/(PY1-PY0),0,1)
    sy=FY0+fv*(FY1-FY0); syi=np.clip(sy.round().astype(int),0,FM.shape[0]-1); sx=FL[syi]+2+np.clip(fu,0,1)*(FR_[syi]-FL[syi]-4)
    lum=pa[...,:3].mean(2); ref=np.percentile(lum[pm],70); rel=np.clip(lum/ref,.55,1.12)
    return pm,sx.astype(np.float32),sy.astype(np.float32),rel.astype(np.float32),M
