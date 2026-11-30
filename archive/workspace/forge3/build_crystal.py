"""장비의 보석 자리(기사 검의 날)를 '하나로 이어진 결정' 네 등급 그림으로 채운다. 보석 모양(별·쿠션)을 따르지 않는 방식 (2026-11-27 확정).

입력
  --frame  틀 json. import_weapon.py 로 만든 것 (금속 그림, 영역 지도, 테두리, 날 외 자리의 예전 질감)
  --src    Leonardo 그림. 같은 검 네 자루가 왼쪽부터 일반, 희귀, 영웅, 전설. 날은 하나로 이어진 결정
           2048px 로 업스케일한 것을 쓸 것 (Leonardo Upscaler: Pro, Precise, 2x, Fix AI Image Artifacts 켬). 1024px 원본은 날이 가로 110px 라 흐림
  --out    결과 json (틀과 같은 구조, tex 네 장의 날 부분만 교체, style='crystal')
  --common-v  일반 등급 날의 밝기 중앙값 목표 (기본 148. Leonardo 원본은 약 99로 검붉게 죽어 보석과 다른 색으로 보임. 희귀는 약 180)

하는 일
  1. 그림을 가로 4등분, 배경과 다른 픽셀로 날을 오림 (전설은 거의 흰색이라 '붉은 픽셀'로 찾으면 안 됨)
  2. 틀의 날 모양에 '줄 단위'로 맞춤 (상자째 늘리면 끝과 어깨에서 줄무늬가 생김). 날 양 끝 위치는 행 방향으로 다듬어 곧은 선이 물결치지 않게
  3. 전설 그림에 그려진 흰 빛을 지움 (위쪽 줄을 내려 덮음). 빛은 게임 코드가 '붙어 있는 전설 칸 덩어리'마다 하나씩 얹음
  4. 일반 등급은 밝기를 올려 보석 색 그대로의 무광으로
  5. 날 외 자리(가드 띠, 손잡이, 구슬)도 같은 그림의 같은 검에서 오려 같은 규칙으로 채움. 검마다 날 아래의 보석색 덩어리를 위에서부터 틀의 영역 순서와 짝지음.
     그림에 그 자리가 비어 있으면(전설의 가드 띠와 손잡이는 회색) 한 등급 아래 것을 x1.06+6 으로 밝혀 씀
숫자는 1024px 그림 기준이고 그림 크기에 맞춰 자동으로 늘어남.

쓰는 법
  python3 build_crystal.py --frame art_knight_hd.json --src knight_crystal_4tiers_2048.jpg --out art_knight_crystal.json
"""
import argparse, json, io, base64, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
ap=argparse.ArgumentParser(); ap.add_argument('--frame',default='art_knight_hd.json'); ap.add_argument('--src',default='/mnt/user-data/uploads/a9be17b8-image.jpg'); ap.add_argument('--out',default='art_knight_crystal.json'); ap.add_argument('--common-v',type=float,default=148); ap.add_argument('--no-light-fix',action='store_true',help='전설 그림에 그려진 빛이 없을 때(넓은 판 재질 등): 빛 지우기를 건너뜀'); ap.add_argument('--small-from',default=None,help='날(밭)이 아닌 작은 자리(구슬, 홈, 손잡이)의 그림을 가져올 다른 결과 파일(art_*_crystal.json). 재질 그림에 그런 자리가 없을 때 씀')
A=ap.parse_args()
M=json.load(open(A.frame)); w,h=M['w'],M['h']
dec=lambda u,mode:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(mode))
def uri(a):
    b=io.BytesIO(); Image.fromarray(a.clip(0,255).astype(np.uint8),'RGB').save(b,'WEBP',quality=93); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
ids=dec(M['ids'],'L'); tex=[dec(u,'RGB').astype(np.float32).copy() for u in M['tex']]
BL=[rg for rg in M['regions'] if rg['k']=='blade'][0]; bx0,by0,bx1,by1=[int(round(v)) for v in BL['b']]; bm=ids==1+M['regions'].index(BL)
def spans(mask): return np.argmax(mask,1).astype(np.float32),(mask.shape[1]-1-np.argmax(mask[:,::-1],1)).astype(np.float32)
T=np.asarray(Image.open(A.src).convert('RGB')); Q=T.shape[1]//4; K=T.shape[1]/1024; px=lambda v:int(round(v*K))      # K: picture size relative to 1024
notbg=(np.abs(T.astype(int)-np.median(T[:8,:8].reshape(-1,3),0)).max(2)>38)
BOT=[]; UP=3 if K<1.5 else 2          # enlarge before fitting so the fit samples smoothly
tm=bm[by0:by1,bx0:bx1]; tL,tR=[ndi.gaussian_filter1d(v,2,mode='nearest') for v in spans(tm)]; H_,W_=tm.shape
for t in range(4):
    r=notbg[:,t*Q:(t+1)*Q].copy(); ys=np.where(r.sum(1)>px(20))[0]; top=ys.min(); cs=r[top+px(60):top+px(400)].mean(0); xs_=np.where(cs>.6)[0]; xa,xb=xs_.min(),xs_.max()+1
    out_=r[:,:max(xa-px(6),0)].sum(1)+r[:,xb+px(6):].sum(1); bot=top+px(100)+np.argmax(out_[top+px(100):]>px(6))-px(4)
    if t<3: BOT.append(bot)
    else: bot=int(np.median(BOT))          # the legendary blade's glow spills sideways, so its lower end is taken from the other three
    r[:,:xa]=False; r[:,xb:]=False
    m=np.zeros_like(r); m[top:bot]=r[top:bot]; m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=px(3))); lab,n=ndi.label(m); m=lab==(1+np.argmax(ndi.sum(m,lab,range(1,n+1))))
    ys,xs=np.where(m); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; print('blade',t,(t*Q+x0,y0,t*Q+x1,y1),'size',x1-x0,'x',y1-y0)
    patch=cv2.resize(T[y0:y1,t*Q+x0:t*Q+x1],None,fx=UP,fy=UP,interpolation=cv2.INTER_CUBIC); mm=cv2.resize(m[y0:y1,x0:x1].astype(np.uint8),None,fx=UP,fy=UP,interpolation=cv2.INTER_LINEAR)>0
    g=K*UP/3; sL,sR=[ndi.gaussian_filter1d(ndi.median_filter(v,int(9*g)|1,mode='nearest'),4*g,mode='nearest') for v in spans(mm)]      # smooth the drawn blade's edges from row to row
    sy=np.linspace(0,mm.shape[0]-1,H_); syi=np.round(sy).astype(int); ins=7*g                                                           # start a little inside the drawn outline
    u=np.clip((np.arange(W_)[None,:]-tL[:,None])/np.maximum(tR-tL,1)[:,None],0,1); mx=(sL[syi][:,None]+ins+u*(sR[syi]-sL[syi]-2*ins)[:,None]).astype(np.float32); my=np.repeat(sy[:,None],W_,1).astype(np.float32)
    pr=cv2.remap(patch,mx,my,cv2.INTER_AREA if patch.shape[1]>W_*1.5 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    if t==3 and not A.no_light_fix:   # take the painted light out: find it, then cover that band with the rows above it
        wht=cv2.GaussianBlur(pr.min(2),(0,0),10); cy,cx=[int(v) for v in np.unravel_index(wht.argmax(),wht.shape)]; R=int(.17*H_); SH=int(.30*H_); print('painted light at',cx,cy)
        yy=np.arange(H_)[:,None]; mk=np.clip(1-np.abs(yy-cy)/R,0,1); mk=(mk*mk*(3-2*mk))**.6; src=pr[np.clip(np.arange(H_)-SH,0,H_-1)]; pr=pr*(1-mk[...,None])+src*mk[...,None]
    if t==0:   # common: keep it matte and plain but bring it up to the gem's own colour
        hv=cv2.cvtColor(pr.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); v=hv[...,2]; hv[...,2]=np.clip(v*A.common_v/max(np.median(v),1),0,235); pr=cv2.cvtColor(hv.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)
    pr=np.clip(pr+(pr-cv2.GaussianBlur(pr,(0,0),1.6))*(.5 if K<1.5 else .25),0,255)        # a little sharpening; less is needed with the large picture
    sel=bm[by0:by1,bx0:bx1]; tex[t][by0:by1,bx0:bx1][sel]=pr[sel]
# ---- the other gem areas (guard strip, grip, pommel gem): same rule, taken from the same four swords
# In each sword the gem-coloured patches below the blade are, top to bottom, the frame's regions after the blade. A sword that lacks some
# (Leonardo left the legendary strip and grip grey) borrows the grade below it, slightly brighter.
hsvT=cv2.cvtColor(T,cv2.COLOR_RGB2HSV).astype(int); gemc=((hsvT[...,0]<=4)|(hsvT[...,0]>=160))&(hsvT[...,1]>110)&(hsvT[...,2]>55)      # crimson only: the gold trim's shadows are orange-brown and must not come along
gemc=ndi.binary_opening(ndi.binary_fill_holes(ndi.binary_closing(gemc,iterations=px(2))),iterations=px(5))   # a strong opening cuts thin red lines along the trim
OTH=[(i,rg) for i,rg in enumerate(M['regions']) if rg['k']!='blade']
def fit_small(patch,mm,tm_,ins):
    """row-by-row fit of a small patch (mask mm) onto the target mask tm_"""
    tL_,tR_=spans(tm_); sL_,sR_=[ndi.gaussian_filter1d(v,1.2,mode='nearest') for v in spans(mm)]; Hh,Ww=tm_.shape
    sy_=np.linspace(ins,mm.shape[0]-1-ins,Hh); si=np.round(sy_).astype(int); u_=np.clip((np.arange(Ww)[None,:]-tL_[:,None])/np.maximum(tR_-tL_,1)[:,None],0,1)
    mx_=(sL_[si][:,None]+ins+u_*np.maximum(sR_[si]-sL_[si]-2*ins,1)[:,None]).astype(np.float32); my_=np.repeat(sy_[:,None],Ww,1).astype(np.float32)
    return cv2.remap(patch,mx_,my_,cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
got={}
for t in range(4):
    lab,n=ndi.label(gemc[:,t*Q:(t+1)*Q]); sl=ndi.find_objects(lab); ar=ndi.sum(gemc[:,t*Q:(t+1)*Q],lab,range(1,n+1))
    cs=sorted([(sl[i],i+1) for i in range(n) if ar[i]>700*K*K],key=lambda c:c[0][0].start)[1:]            # drop the first: that is the blade
    asp=lambda c:(c[0][1].stop-c[0][1].start)/(c[0][0].stop-c[0][0].start); rasp=lambda rg:(rg['b'][2]-rg['b'][0])/(rg['b'][3]-rg['b'][1])
    if len(cs)==len(OTH): pairs=list(zip(OTH,cs))
    else:   # the frame and the drawn sword have different gem areas (e.g. this frame has no pommel gem): regions and drawn patches are paired by shape (width/height).
            # (Matching the other way round let the round pommel gem overwrite a grip.)
        # best pairs first; each region and each patch is used once; shapes that differ too much are not paired (that region borrows the grade below)
        cand=sorted(((abs(np.log(asp(c)/rasp(o[1]))),oi,ci) for oi,o in enumerate(OTH) for ci,c in enumerate(cs)),key=lambda t:t[0]); uo=set(); uc=set(); pairs=[]
        for dist,oi,ci in cand:
            if dist<1.0 and oi not in uo and ci not in uc: pairs.append((OTH[oi],cs[ci])); uo.add(oi); uc.add(ci)
    for (ri,rg),(sl_,li) in pairs:
        x0,y0,x1,y1=[int(round(v)) for v in rg['b']]; tm_=(ids==ri+1)[y0:y1,x0:x1]; mm=ndi.binary_erosion(lab[sl_]==li,iterations=px(2)); patch=T[sl_[0],slice(t*Q+sl_[1].start,t*Q+sl_[1].stop)]
        if rg['cols']*rg['rows']==1:   # a single round gem: row-by-row fitting tears a circle (its edges jitter from row to row), so stretch the whole box instead
            idx=ndi.distance_transform_edt(~ndi.binary_erosion(mm,iterations=px(2)),return_distances=False,return_indices=True); pr=cv2.resize(patch[idx[0],idx[1]],(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype(np.float32)
        else: pr=fit_small(patch,mm,tm_,ins=1.5*K)
        if t==0:
            hv=cv2.cvtColor(pr.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); v=hv[...,2]; hv[...,2]=np.clip(v*A.common_v/max(np.median(v),1),0,235); pr=cv2.cvtColor(hv.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)
        tex[t][y0:y1,x0:x1][tm_]=pr[tm_]; got[(t,ri)]=1; print('grade',t,rg['k'],'from',(t*Q+sl_[1].start,sl_[0].start,t*Q+sl_[1].stop,sl_[0].stop))
for t in range(1,4):
    for ri,rg in OTH:
        if (t,ri) not in got:
            m_=ids==ri+1; tex[t][m_]=np.clip(tex[t-1][m_]*1.06+6,0,255); print('grade',t,rg['k'],'borrowed from grade',t-1)
if A.small_from:   # 날(밭) 밖의 자리는 다른 결과의 그림으로 덮음
    O=json.load(open(A.small_from)); bid=[i+1 for i,r in enumerate(M['regions']) if r['k']=='blade']; keep=np.isin(ids,bid)[...,None]
    tex=[np.where(keep,t,dec(u,'RGB').astype(np.float32)) for t,u in zip(tex,O['tex'])]
M['tex']=[uri(t) for t in tex]; M['style']='crystal'; json.dump(M,open(A.out,'w'))
k_=(ids>0)[...,None]; pv=np.hstack([np.where(k_,t,30)[:, max(min(int(r['b'][0]) for r in M['regions'])-10,0):max(int(r['b'][2]) for r in M['regions'])+10] for t in tex]); Image.fromarray(pv.clip(0,255).astype(np.uint8)).save(A.out.replace('.json','_preview.jpg'),quality=92); print(pv.shape)
