"""빈 틀에서 가드의 보석 홈이 '어두운 구멍'으로 그려졌을 때, 그 자리를 밝은 회색 보석 자리로 고쳐 그린다 (다시 뽑지 않고 코드로 수선).
가드 안에서 배경에 닿지 않는 어두운 덩어리를 찾아, 가드 폭의 --wide 배, 가드 높이의 --tall 배 크기의 둥근 네모로 바꾼다 (어두운 외곽선 + 평평한 밝은 회색).
쓰는 법: python3 fix_slot.py in.jpg out.png [--wide .72] [--tall .46]"""
import argparse, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--wide',type=float,default=.72); ap.add_argument('--tall',type=float,default=.46); A=ap.parse_args()
im=Image.open(A.src).convert('RGB'); a=np.asarray(im); K=max(im.size)/1024; hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV).astype(int); bg=np.median(a[:8,:8].reshape(-1,3),0)
obj=ndi.binary_fill_holes(ndi.binary_closing(np.abs(a.astype(int)-bg).max(2)>38,iterations=int(3*K)))                 # the whole sword
dark=obj&(hsv[...,2]<80)&ndi.binary_erosion(obj,iterations=int(6*K))                                                   # dark pixels well inside it
lab,n=ndi.label(ndi.binary_opening(dark,iterations=max(1,int(1.5*K)))); sl=ndi.find_objects(lab); ar=ndi.sum(dark,lab,range(1,n+1))
# the slot: a wide, flat dark shape (much wider than tall)
c=[(ar[i],sl[i]) for i in range(n) if (sl[i][1].stop-sl[i][1].start)>3.5*(sl[i][0].stop-sl[i][0].start) and ar[i]>150*K*K]; assert c,'no slot-like dark shape found'
s=max(c,key=lambda t:t[0])[1]; cy=(s[0].start+s[0].stop)/2; cx=(s[1].start+s[1].stop)/2
row=obj[int(cy)]; xs=np.where(row)[0]; run=xs[(xs>cx-600*K)&(xs<cx+600*K)]; gl,gr=run.min(),run.max()                    # guard width on that row
col=obj[:,int(cx)]; y0=int(cy)
while a[y0-1,int(cx)].max()>60 and hsv[y0-1,int(cx),2]<170 and y0>0: y0-=1
gt=s[0].start; gb=s[0].stop
iron=(hsv[...,2]>95)&(hsv[...,2]<165)&obj; colx=int(gl+(gr-gl)*.12); ys=np.where(iron[:,colx])[0]; ys=ys[(ys>cy-80*K)&(ys<cy+80*K)]; gh=ys.max()-ys.min()+1 if len(ys) else (gb-gt)*3   # guard height near its end
w=(gr-gl)*A.wide; h=max(gh*A.tall,(gb-gt)); x0,x1=cx-w/2,cx+w/2; t,b=cy-h/2,cy+h/2; print('guard',gl,gr,'height',gh,'new slot',[round(v) for v in (x0,t,x1,b)])
S=4; big=im.resize((im.size[0]*S,im.size[1]*S),Image.LANCZOS); d=ImageDraw.Draw(big); ow=3.2*K
d.rounded_rectangle((x0*S,t*S,x1*S,b*S),radius=h*S*.32,fill=(30,25,37)); d.rounded_rectangle(((x0+ow)*S,(t+ow)*S,(x1-ow)*S,(b-ow)*S),radius=(h-2*ow)*S*.3,fill=(193,195,207))
big.resize(im.size,Image.LANCZOS).save(A.out); print('saved',A.out)
