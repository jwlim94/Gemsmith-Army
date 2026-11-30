"""쌍날검(끝이 갈라진 검) 날 모양 기준 그림을 코드로 그린다. 시안 스크린샷이 너무 작고(98px) 금판이 덮여 있어 오려 쓸 수 없어서 직접 그림.
넓은 곧은 날 + 끝만 V 로 갈라진 두 갈래. 손잡이는 없음(등급별 한 벌은 따로 붙임). 쓰는 법: python3 draw_splittip_ref.py → pixbypix-blade-reference-6-splittip.png"""
import numpy as np, cv2
from PIL import Image, ImageDraw
S=4; N=1024*S; cx=512
P=[(cx-66,720),(cx-70,300),(cx-74,235),(cx-66,170),(cx-50,70),(cx-30,150),(cx-12,215),(cx,238),(cx+12,215),(cx+30,150),(cx+50,70),(cx+66,170),(cx+74,235),(cx+70,300),(cx+66,720)]
m=Image.new('L',(N,N),0); ImageDraw.Draw(m).polygon([(x*S,y*S) for x,y in P],fill=255)
m=cv2.GaussianBlur(np.asarray(m),(0,0),3*S)>127                       # 모서리 살짝 둥글게 (끝은 그대로 뾰족)
edge=cv2.dilate(m.astype(np.uint8),np.ones((6*S,6*S),np.uint8))>0
out=np.empty((N,N,3),np.uint8); out[:]=(38,34,44); out[edge]=(22,18,28); out[m]=(198,200,212)
Image.fromarray(out).resize((1024,1024),Image.LANCZOS).save('pixbypix-blade-reference-6-splittip.png'); print('saved')
