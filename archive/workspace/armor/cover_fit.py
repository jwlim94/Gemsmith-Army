"""넓은 보석 밭에 재질 그림을 '늘리지 않고' 입힌다(시험). build_crystal.py 는 재질을 밭의 윤곽에 줄 단위로 맞춰 늘리는데, 넓은 밭에서는 면이 가로로 길게 찢어져 보인다.
여기서는 판 재질 그림의 한 장(등급마다)을 비율을 지킨 채 밭을 덮을 만큼만 키우고 가운데를 잘라 쓴다(cover). 판의 가장자리 테(빗면)는 조금 잘라 낸다.
쓰는 법: python3 cover_fit.py frame_crystal.json panels.jpg out.json [--inset .1] [--rot] [--common-v 148]"""
import sys, json, io, base64, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
dec=lambda u,m:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(m))
def uri(a):
    b=io.BytesIO(); Image.fromarray(a.clip(0,255).astype(np.uint8)).save(b,'WEBP',quality=92); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
M=json.load(open(sys.argv[1])); src=np.asarray(Image.open(sys.argv[2]).convert('RGB')); out=sys.argv[3]; inset=float(sys.argv[sys.argv.index('--inset')+1]) if '--inset' in sys.argv else .1; cv_=float(sys.argv[sys.argv.index('--common-v')+1]) if '--common-v' in sys.argv else 0; rot='--rot' in sys.argv
bg=np.median(src[:10,:10].reshape(-1,3).astype(int),0); fg=ndi.binary_opening(np.abs(src.astype(int)-bg).max(2)>38,iterations=3); lab,n=ndi.label(fg); ar=ndi.sum(fg,lab,range(1,n+1)); sl=ndi.find_objects(lab)
P=[sl[i] for i in np.argsort(-ar)[:4]]; two=max(p[0].start for p in P)-min(p[0].start for p in P)>src.shape[0]*.2      # 2 x 2 배치면 줄 먼저, 그다음 왼쪽에서 오른쪽
P=sorted(P,key=lambda s:(round(s[0].start/(src.shape[0]*.3)) if two else 0,s[1].start));
if two:   # 2 x 2 배치: 일반 등급 판은 어두워서 바탕과 잘 안 갈리므로, 그림을 네 칸으로 나눠 칸마다 '바탕이 아닌 곳'의 범위를 판으로 본다
    Hh,Ww=src.shape[:2]; f2=ndi.binary_opening(np.abs(src.astype(int)-bg).max(2)>16,iterations=3); P=[]
    for qy in (0,1):
        for qx in (0,1):
            q=f2[qy*Hh//2:(qy+1)*Hh//2,qx*Ww//2:(qx+1)*Ww//2]; ys=np.where(q.sum(1)>q.shape[1]*.3)[0]; xs=np.where(q.sum(0)>q.shape[0]*.3)[0]; P.append((slice(qy*Hh//2+ys[0],qy*Hh//2+ys[-1]+1),slice(qx*Ww//2+xs[0],qx*Ww//2+xs[-1]+1)))
ids=dec(M['ids'],'L'); tex=[dec(u,'RGB').astype(np.float32).copy() for u in M['tex']]
for bi,r in enumerate(M['regions']):
    if r['k']!='blade': continue
    x0,y0,x1,y1=[int(v) for v in r['b']]; fw,fh=x1-x0,y1-y0; m=ids==bi+1
    for t in range(4):
        s=P[t]; ph,pw=s[0].stop-s[0].start,s[1].stop-s[1].start; iy,ix=int(ph*inset),int(pw*inset); p=src[s[0].start+iy:s[0].stop-iy,s[1].start+ix:s[1].stop-ix]
        if rot: p=np.rot90(p)
        if t==0 and cv_: p=np.clip(p.astype(np.float32)*(cv_/max(1,np.percentile(p.max(2),70))),0,255).astype(np.uint8)      # 일반 등급은 기사 검 재질과 같은 밝기 목표로 맞춤
        k=max(fw/p.shape[1],fh/p.shape[0]); q=cv2.resize(p,(int(np.ceil(p.shape[1]*k)),int(np.ceil(p.shape[0]*k))),interpolation=cv2.INTER_CUBIC); oy,ox=(q.shape[0]-fh)//2,(q.shape[1]-fw)//2
        full=tex[t].copy(); full[y0:y1,x0:x1]=q[oy:oy+fh,ox:ox+fw]; tex[t]=np.where(m[...,None],full,tex[t])
M['tex']=[uri(t) for t in tex]; json.dump(M,open(out,'w')); print('saved',out,'판 크기',[(s[1].stop-s[1].start,s[0].stop-s[0].start) for s in P])
