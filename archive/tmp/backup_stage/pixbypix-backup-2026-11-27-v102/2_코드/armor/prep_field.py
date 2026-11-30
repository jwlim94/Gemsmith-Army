"""빈 틀 그림에서 '작은 조각이 모인 보석 밭'(비늘, 사슬, 누빔처럼 어두운 선으로 나뉜 면)을 하나의 보석 자리로 만들어 들여오기(import_weapon.py)가 읽을 수 있게 다듬는다.
문제: ① 조각 사이가 검은 선이라 들여오기가 조각 하나하나를 따로 봄 ② 강철 테두리가 보석 자리와 같은 밝은 회색이라 구분이 안 됨.
방법: 어두운 외곽선으로 나뉜 덩어리들 가운데 '조각처럼 생긴 것'(크기가 비슷하고 꽉 찬 덩어리)을 모아 밭으로 삼고, 밭 안의 검은 선은 어두운 회색으로 올린다(선은 남되 경계는 아니게).
밭이 아니고 금 테 안의 보석 자리(구슬, 홈)도 아닌 밝은 금속은 한 단계 어둡게 한다.
쓰는 법: python3 prep_field.py in.jpg out.png [--line-v 92] [--steel .68]   → out.png, out_mask.png(밭 = 빨강, 금 테 안 자리 = 파랑), out_regions.png(영역 번호 그림. import_weapon.py --regions 에 넣음)"""
import argparse, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--line-v',type=int,default=92); ap.add_argument('--steel',type=float,default=.68); ap.add_argument('--rows',type=float,nargs=2,default=[0,1],help='밭이 있을 수 있는 세로 범위(갑옷 높이의 비율). 밑단 판처럼 조각을 닮은 다른 부분을 빼는 힌트'); A=ap.parse_args()
a=np.asarray(Image.open(A.src).convert('RGB')); h,w=a.shape[:2]; KS=max(h,w)/1024; bg=np.median(a[:10,:10].reshape(-1,3),0); hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV).astype(np.float32); S,V=hsv[...,1],hsv[...,2]
fg=ndi.binary_fill_holes(np.abs(a.astype(int)-bg).max(2)>30); gold=(S>90)&(V>110)&(hsv[...,0]>10)&(hsv[...,0]<45)
cell=ndi.binary_opening((V>60)&(S<60)&fg,iterations=max(1,int(KS))); lab,n=ndi.label(cell); sl=ndi.find_objects(lab); ar=ndi.sum(cell,lab,range(1,n+1))
bw=np.array([s[1].stop-s[1].start for s in sl]); bh=np.array([s[0].stop-s[0].start for s in sl]); sol=ar/(bw*bh); asp=bw/bh
like=(sol>.5)&(asp>.5)&(asp<2.2)&(ar>600*KS*KS)&(ar<9000*KS*KS); med=np.median(ar[like]); print('조각 크기(가운데값)',int(med),'조각처럼 생긴 덩어리',int(like.sum()))
# 금 테 안의 자리(구슬, 홈): 둘레가 주로 금색인 덩어리
ring=lambda m:ndi.binary_dilation(m,iterations=int(12*KS))&~ndi.binary_dilation(m,iterations=int(2*KS))
slots=np.zeros((h,w),bool)
for i in np.where((ar>400*KS*KS)&(sol>.45))[0]:
    m=lab==i+1; r=ring(m)
    if gold[r].mean()>.22 and V[m].mean()>170: slots|=m
ys=np.where(fg.any(1))[0]; Y0,Y1=ys[0]+(ys[-1]-ys[0])*A.rows[0],ys[0]+(ys[-1]-ys[0])*A.rows[1]; cyc=np.array([(s_[0].start+s_[0].stop)/2 for s_ in sl]); inr=(cyc>=Y0)&(cyc<=Y1)
ok=like&inr&(ar>.2*med)&(ar<3.2*med); field=np.isin(lab,np.where(ok)[0]+1)&~slots
field=ndi.binary_closing(field,iterations=int(7*KS)); l2,n2=ndi.label(field); field=l2==(1+np.argmax(ndi.sum(field,l2,range(1,n2+1))))     # 가장 큰 한 덩어리 = 밭
# 가장자리의 잘린 조각(작거나 길쭉해서 빠진 것)도 붙임: 밭에 닿아 있고 조각보다 크지 않은 덩어리
near=ndi.binary_dilation(field,iterations=int(8*KS))
for i in range(n):
    m=lab==i+1
    if inr[i] and ar[i]<3.2*med and ar[i]>40*KS*KS and not slots[m].any() and near[m].mean()>.35 and sol[i]>.3 and max(bw[i],bh[i])<2.4*np.sqrt(med): field|=m
field=ndi.binary_fill_holes(ndi.binary_closing(field,iterations=int(7*KS)))&fg&~ndi.binary_dilation(gold,iterations=int(2*KS)); rr=np.arange(h)[:,None]; field&=(rr>=Y0)&(rr<=Y1+10*KS)
out=hsv.copy(); Vn=V.copy(); Vn[field]=np.maximum(V[field],A.line_v)                                  # 밭 안의 검은 선 → 어두운 회색
steel=fg&~field&~ndi.binary_dilation(slots,iterations=int(2*KS))&(S<70); k=np.clip((V-90)/60,0,1)*steel; Vn=Vn*(1-k*(1-A.steel))     # 밭 밖의 밝은 금속을 한 단계 어둡게
out[...,2]=Vn; res=cv2.cvtColor(out.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2RGB); Image.fromarray(res).save(A.out)
# 영역 번호 그림: 금 테 안 자리(큰 것만)와 밭을 위에서 아래 순서로 1, 2, 3 …  → import_weapon.py --regions
l3,n3=ndi.label(slots); parts=[(l3==i+1) for i in range(n3) if (l3==i+1).sum()>1500*KS*KS]; slots=np.any(parts,0) if parts else slots&False; parts=[('slot',p) for p in parts]+[('field',field)]
parts.sort(key=lambda kp:np.where(kp[1].any(1))[0].mean()); rm=np.zeros((h,w),np.uint8)
for i,(k_,p) in enumerate(parts): rm[p&(rm==0)]=i+1
Image.fromarray(rm).save(A.out.replace('.png','_regions.png')); print('영역 순서(위에서 아래):',[k_ for k_,_ in parts])
mk=a.copy().astype(np.float32); mk[field]=mk[field]*.4+np.array([255,0,80])*.6; mk[slots]=mk[slots]*.4+np.array([0,200,255])*.6; Image.fromarray(mk.astype(np.uint8)).save(A.out.replace('.png','_mask.png'))
print('밭 넓이',int(field.sum()),'= 갑옷의',round(field.sum()/fg.sum()*100),'%, 금 테 안 자리',int(slots.sum()))
