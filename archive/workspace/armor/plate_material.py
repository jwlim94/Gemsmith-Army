"""넓은 판(갑옷의 가슴판)에 보석 네 등급 재질을 입힌다. 재질은 '같은 갑옷에 네 등급을 그린 2 x 2 그림'(왼쪽 위 일반, 오른쪽 위 희귀, 왼쪽 아래 영웅, 오른쪽 아래 전설)에서 가져온다.
그림 속 갑옷과 틀이 같은 갑옷이므로, 그림의 판을 틀의 판에 상자째 그대로 맞춘다(모양이 같아 거의 늘어나지 않음. 결정의 깎인 면이 판의 가장자리를 따라가는 모습이 그대로 남는다).
판의 위치는 영웅(왼쪽 아래)의 붉은 자리에서 찾고, 네 벌이 칸마다 같은 자리에 있다고 보고 나머지 칸에도 같은 자리를 쓴다(일반은 검붉은 돌, 희귀는 색이 달라 색으로는 못 찾음).
--rare fix  : 희귀 칸이 색이 빠진 흰 수정으로 나왔을 때, 그 그림의 면 모양은 살리고 색만 붉은 젖빛으로 입힌다(임시. 제대로 된 희귀 그림을 받으면 빼기)
쓰는 법: python3 plate_material.py <틀.json> <네 등급 2x2 그림> <out.json> [--rare fix] [--common-v 120] [--strip 4.5]"""
import sys, json, io, base64, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
dec=lambda u,m:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(m))
def uri(a):
    b=io.BytesIO(); Image.fromarray(a.clip(0,255).astype(np.uint8)).save(b,'WEBP',quality=93); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
arg=lambda k,d:sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
M=json.load(open(sys.argv[1])); T=np.asarray(Image.open(sys.argv[2]).convert('RGB')); out=sys.argv[3]; RARE=arg('--rare',''); CV=float(arg('--common-v',0)); STRIP=float(arg('--strip',0))
H,W=T.shape[:2]; qh,qw=H//2,W//2; K=W/1024; hsv=cv2.cvtColor(T,cv2.COLOR_RGB2HSV).astype(int)
red=((hsv[...,0]<12)|(hsv[...,0]>166))&(hsv[...,1]>90)&(hsv[...,2]>70)
q=red[qh:,:qw].copy(); q=ndi.binary_fill_holes(ndi.binary_closing(q,iterations=int(6*K))); q=ndi.binary_opening(q,iterations=int(4*K)); lab,n=ndi.label(q); pm=lab==(1+np.argmax(ndi.sum(q,lab,range(1,n+1))))
ys,xs=np.where(pm); py0=ys.min(); belt=py0+int((ys.max()-py0)*.93)                        # 허리띠의 붉은 띠가 판에 붙어 잡히면 잘라 냄
rw=pm.sum(1); cut=[y for y in range(py0+int((ys.max()-py0)*.6),ys.max()) if rw[y]<rw[py0+int((ys.max()-py0)*.5)]*.55]
if cut: pm[cut[0]:]=False
ys,xs=np.where(pm); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; pmc=pm[y0:y1,x0:x1]; print('판(영웅 칸 안에서)',(x0,y0,x1,y1),'크기',x1-x0,'x',y1-y0)
ids=dec(M['ids'],'L'); tex=[dec(u,'RGB').astype(np.float32).copy() for u in M['tex']]
ALL='--all-regions' in sys.argv   # 2026-11-29: 투구 볼판처럼 자리가 여러 개(좌·우)일 때 모든 영역에 입힘. 영역 모양(가로:세로)에 맞춰 판 재질 가운데를 잘라 씀
BIS=list(range(len(M['regions']))) if ALL else [[i for i,r in enumerate(M['regions']) if r['k']=='blade'][0]]
tm=np.isin(ids,[b+1 for b in BIS])
idx=ndi.distance_transform_edt(~ndi.binary_erosion(pmc,iterations=int(13*K)),return_distances=False,return_indices=True)      # 판 가장자리 바깥으로 안쪽 색을 밀어내 빈틈을 없앰
for bi in BIS:
  tx0,ty0,tx1,ty1=[int(round(v)) for v in M['regions'][bi]['b']]; tmi=ids==bi+1
  for t,(qy,qx) in enumerate(((0,0),(0,1),(1,0),(1,1))):
    p=T[qy*qh+y0:qy*qh+y1,qx*qw+x0:qx*qw+x1].copy()
    if t==1 and RARE=='fix':
        h=cv2.cvtColor(p,cv2.COLOR_RGB2HSV).astype(np.float32); v=h[...,2]/255
        h[...,0]=176; h[...,1]=np.clip(255*(.86-.34*v*v),0,255); h[...,2]=np.clip(255*(.30+.62*v),0,255); p=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2RGB)
    p=p[idx[0],idx[1]]
    if ALL:
        ar=(tx1-tx0)/max(1,ty1-ty0); ph,pw=p.shape[:2]
        if pw/ph>ar: cw=int(ph*ar); p=p[:,(pw-cw)//2:(pw-cw)//2+cw]
        else: ch=int(pw/ar); p=p[(ph-ch)//2:(ph-ch)//2+ch]
    elif STRIP:                                                                                  # --strip A: 좁고 긴 자리(허리띠)에 입힐 때, 판 재질의 가운데에서 가로:세로 = A:1 인 띠만 떼어 씀(통째로 눌러 넣으면 깎인 면이 납작해짐)
        sh=max(8,int(p.shape[1]/STRIP)); p=p[(p.shape[0]-sh)//2:(p.shape[0]-sh)//2+sh]
    pr=cv2.resize(p,(tx1-tx0,ty1-ty0),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    if t==0 and CV:
        h=cv2.cvtColor(pr.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); h[...,2]=np.clip(h[...,2]*CV/max(1,np.median(h[...,2])),0,235); pr=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)
    if W<1500: pr=np.clip(pr+(pr-cv2.GaussianBlur(pr,(0,0),2.2))*.6,0,255)                      # 1024 그림을 키운 것일 때만 조금 또렷하게(업스케일본은 그대로)
    sel=tmi[ty0:ty1,tx0:tx1]; tex[t][ty0:ty1,tx0:tx1][sel]=pr[sel]
M['tex']=[uri(t) for t in tex]; M['style']='plate'; json.dump(M,open(out,'w'))
metal=dec(M['metal'],'RGBA'); w,h=M['w'],M['h']; S=Image.new('RGB',(w*4+50,h+20),(35,33,47))
for t in range(4):
    c=metal.copy(); c[...,:3][tm]=tex[t][tm].clip(0,255).astype(np.uint8); S.paste(Image.fromarray(c),(10+t*(w+10),10),Image.fromarray(c))
S.save(out.replace('.json','_preview.jpg'),quality=90); print('saved',out)
