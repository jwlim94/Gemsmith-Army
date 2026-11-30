"""세로로 긴 판 네 장으로 나온 재질 그림에서, 가로로 넓은 판 네 장(2 x 2)짜리 기준 그림을 만든다. 판마다 가운데를 4:3 으로 잘라 키운 것이라 조금 흐림.
Leonardo 에 이 한 장만 붙이고 "배치와 비율은 그대로, 깨끗하게 다시 그리기 + 바꿀 것 몇 가지"를 시킨다(비율은 글이 아니라 그림으로 정한다는 규칙).
순서: 왼쪽 위 일반, 오른쪽 위 희귀, 왼쪽 아래 영웅, 오른쪽 아래 전설. 쓰는 법: python3 make_wide_panel_ref.py in.jpg out.png"""
import sys, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw
src=np.asarray(Image.open(sys.argv[1]).convert('RGB')); bg=np.median(src[:10,:10].reshape(-1,3).astype(int),0); fg=ndi.binary_opening(np.abs(src.astype(int)-bg).max(2)>38,iterations=3); lab,n=ndi.label(fg); ar=ndi.sum(fg,lab,range(1,n+1)); sl=ndi.find_objects(lab)
P=sorted([sl[i] for i in np.argsort(-ar)[:4]],key=lambda s:s[1].start); W,H,G=440,330,44; S=3; BG=tuple(int(v) for v in bg); o=Image.new('RGB',(1024,1024),BG); x0=(1024-2*W-G)//2; y0=(1024-2*H-G)//2
for t,s in enumerate(P):
    ph,pw=s[0].stop-s[0].start,s[1].stop-s[1].start; ix=int(pw*.1); p=src[s[0].start:s[0].stop,s[1].start+ix:s[1].stop-ix]; ch=int(p.shape[1]*H/W); cy=p.shape[0]//2; p=p[cy-ch//2:cy-ch//2+ch]
    q=Image.fromarray(cv2.resize(p,(W,H),interpolation=cv2.INTER_CUBIC)); x=x0+(t%2)*(W+G); y=y0+(t//2)*(H+G)
    m=Image.new('L',(W*S,H*S),0); ImageDraw.Draw(m).rounded_rectangle([0,0,W*S-1,H*S-1],radius=34*S,fill=255); m=m.resize((W,H),Image.LANCZOS)
    b=Image.new('L',((W+12)*S,(H+12)*S),0); ImageDraw.Draw(b).rounded_rectangle([0,0,(W+12)*S-1,(H+12)*S-1],radius=40*S,fill=255); b=b.resize((W+12,H+12),Image.LANCZOS); o.paste((18,14,22),(x-6,y-6),b); o.paste(q,(x,y),m)
o.save(sys.argv[2]); print('saved',sys.argv[2])
