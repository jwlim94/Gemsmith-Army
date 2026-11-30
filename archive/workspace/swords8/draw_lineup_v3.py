"""검 8종의 실루엣 시안 v3 (모양 참고 그림). v2 에 "검마다 눈에 띄는 특징 하나"를 더함: 곡도의 손 보호 고리, 팔치온의 등 쪽 갈고리, 기사 검의 삽 모양 끝과 아래로 휜 뿔 가드, 왕의 대검의 날 밑 돌기.
등급이 오를수록 특징이 과감해짐(일반은 단순, 전설은 극적). 아이디어는 판타지 검 실루엣 모음을 보고 얻은 일반적인 종류(홈, 갈고리, 뿔, 삽 끝)이고 특정 검을 베끼지 않음.
(v2 설명) 예전 한 줄 그림은 곧은 검이 다섯 자루라 서로 비슷했음 → 여덟 자루가 전부 다른 윤곽이 되게 다시 그림.
보석 자리는 밝은 회색, 금속은 등급별 색(무쇠 / 강철+황동 / 강철+금 / 금). Leonardo 에 모양 기준으로 붙이는 용도이고 게임 그림이 아님.
쓰는 법: python3 draw_lineup.py → pixbypix-8-swords-silhouettes-v3.png (+ 이름표 붙은 _labeled.jpg)"""
import math
from PIL import Image, ImageDraw, ImageFont
S=2; W,H=1800,720; BG=(38,34,40); OUT=(24,18,30); GEM=(186,188,200); GEMHI=(214,216,226)
IRON=(112,112,126); STEEL=(142,146,162); BRASS=(176,140,70); GOLD=(222,176,58)
im=Image.new('RGB',(W*S,H*S),BG); d=ImageDraw.Draw(im); P=lambda pts:[(x*S,y*S) for x,y in pts]; BASE=670
def poly(pts,fill): d.polygon(P(pts),fill=fill); d.line(P(pts+[pts[0]]),fill=OUT,width=5*S,joint='curve')
def rrect(x0,y0,x1,y1,r,fill): d.rounded_rectangle((x0*S,y0*S,x1*S,y1*S),radius=r*S,fill=fill,outline=OUT,width=5*S)
def circ(cx,cy,r,fill): d.ellipse(((cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S),fill=fill,outline=OUT,width=5*S)
def hilt(cx,metal,gripw,griph,pom='ball',pr=16,gem_pom=True,band=None):
    """grip + pommel, returns y of the top of the grip (where the guard sits)"""
    py=BASE-pr; gy1=py-pr+4; gy0=gy1-griph
    rrect(cx-gripw/2,gy0,cx+gripw/2,gy1,4,GEM)
    if band:
        for k in range(1,4): rrect(cx-gripw/2-3,gy0+griph*k/4-4,cx+gripw/2+3,gy0+griph*k/4+4,2,band)
    if pom=='ball': circ(cx,py,pr,metal); (circ(cx,py,pr*.55,GEM) if gem_pom else None)
    elif pom=='ring': circ(cx,py,pr,metal); circ(cx,py,pr*.6,GEM)
    else: poly([(cx,py-pr-6),(cx+pr+4,py),(cx,py+pr),(cx-pr-4,py)],metal); poly([(cx,py-pr*.5),(cx+pr*.5,py),(cx,py+pr*.5),(cx-pr*.5,py)],GEM)
    return gy0
def slot(cx,y,w,h): rrect(cx-w/2,y-h/2,cx+w/2,y+h/2,h/2,GEM)
def side(cx,gy,h,wf,n=40,off=lambda t:0):
    """outline of a blade: half-width wf(t) and sideways shift off(t), t from 0 (guard) to 1 (tip)"""
    L=[(cx+off(t)-wf(t),gy-h*t) for t in [i/n for i in range(n+1)]]; R=[(cx+off(t)+wf(t),gy-h*t) for t in [i/n for i in range(n,-1,-1)]]; return L+R
# 1 단검: 작은 세모
cx=95; gy=hilt(cx,IRON,20,56,pr=13); rrect(cx-36,gy-20,cx+36,gy,8,IRON); slot(cx,gy-10,40,8)
poly(side(cx,gy-20,150,lambda t:24*(1-t)**.75),GEM)
# 2 보병 검: 잎 모양
cx=255; gy=hilt(cx,IRON,24,62,pr=17,gem_pom=False); rrect(cx-58,gy-24,cx+58,gy,12,IRON); slot(cx,gy-12,78,9)
leaf=lambda t:(24-9*math.sin(min(t/.45,1)*math.pi)*.9+18*math.exp(-((t-.68)/.2)**2))*(1 if t<.8 else max(0,(1-t)/.2)**.7)
poly(side(cx,gy-24,235,leaf),GEM)
# 3 곡도: 크게 휘고 끝이 넓어짐
cx=440; gy=hilt(cx,STEEL,22,66,pr=15); rrect(cx-44,gy-20,cx+44,gy,9,STEEL); slot(cx,gy-10,50,8); rrect(cx-47,gy-14,cx-39,gy-6,2,BRASS); rrect(cx+39,gy-14,cx+47,gy-6,2,BRASS)
poly(side(cx,gy-20,320,lambda t:(20+17*t)*(1 if t<.86 else max(0,(1-t)/.14)**.6),off=lambda t:95*t**2.1),GEM)
d.arc(((cx-78)*S,(gy-22)*S,(cx-8)*S,(BASE-6)*S),90,270,fill=OUT,width=15*S); d.arc(((cx-74)*S,(gy-18)*S,(cx-12)*S,(BASE-10)*S),90,270,fill=STEEL,width=7*S)   # knuckle bow from the guard round to the pommel
# 4 양손검: 물결 날 + V자 가드 + 긴 손잡이
cx=660; gy=hilt(cx,STEEL,22,170,pr=16,band=BRASS)
poly([(cx-92,gy+26),(cx-80,gy+8),(cx,gy-26),(cx+80,gy+8),(cx+92,gy+26),(cx+70,gy+30),(cx,gy+2),(cx-70,gy+30)],STEEL); circ(cx-86,gy+24,9,BRASS); circ(cx+86,gy+24,9,BRASS)
poly(side(cx,gy-22,400,lambda t:(21+6*math.sin(t*math.pi*9))*(1 if t<.9 else max(0,(1-t)/.1)**.8),n=90),GEM)
# 5 팔치온: 등은 곧고 앞날이 끝으로 갈수록 넓어지는 큰 칼
cx=880; gy=hilt(cx,STEEL,26,70,pr=17); rrect(cx-62,gy-26,cx+62,gy,8,STEEL); slot(cx,gy-13,70,9); rrect(cx-66,gy-30,cx-52,gy+4,3,GOLD); rrect(cx+52,gy-30,cx+66,gy+4,3,GOLD)
fb=gy-26; poly([(cx-30,fb),(cx-30,fb-215),(cx-66,fb-262),(cx-30,fb-250),(cx-30,fb-330),(cx+20,fb-345),(cx+92,fb-300),(cx+104,fb-235),(cx+70,fb-120),(cx+30,fb)],GEM)
# 6 기사 검: 넓고 곧은 정석
cx=1115; gy=hilt(cx,STEEL,30,84,pom='ring',pr=22); poly([(cx-100,gy-36),(cx+100,gy-36),(cx+138,gy-20),(cx+150,gy+34),(cx+112,gy+2),(cx-112,gy+2),(cx-150,gy+34),(cx-138,gy-20)],STEEL); slot(cx,gy-17,150,12); poly([(cx-150,gy+34),(cx-134,gy+6),(cx-120,gy+12)],GOLD); poly([(cx+150,gy+34),(cx+134,gy+6),(cx+120,gy+12)],GOLD)
poly(side(cx,gy-36,390,lambda t:(46+20*math.exp(-((t-.78)/.07)**2))*(1 if t<.8 else max(0,(1-t)/.2)**.9)),GEM); d.line(P([(cx,gy-60),(cx,gy-330)]),fill=(150,152,166),width=4*S)
# 7 왕의 대검: 아주 넓은 날 + 위로 솟은 날개 가드
cx=1362; gy=hilt(cx,GOLD,32,92,pom='dia',pr=22); rrect(cx-128,gy-40,cx+128,gy,10,GOLD); slot(cx,gy-20,170,12)
poly([(cx-128,gy-34),(cx-158,gy-130),(cx-88,gy-40)],GOLD); poly([(cx+128,gy-34),(cx+158,gy-130),(cx+88,gy-40)],GOLD); poly([(cx,gy-52),(cx+26,gy-20),(cx,gy+12),(cx-26,gy-20)],GEMHI)
poly(side(cx,gy-40,430,lambda t:(58+10*math.sin(min(t/.7,1)*math.pi)+26*math.exp(-((t-.13)/.035)**2))*(1 if t<.72 else max(0,(1-t)/.28))),GEM)
# 8 쌍날검: 두 갈래
cx=1668; gy=hilt(cx,GOLD,30,92,pom='dia',pr=22); rrect(cx-104,gy-36,cx+104,gy,10,GOLD); slot(cx,gy-18,130,12)
poly([(cx-104,gy-30),(cx-124,gy-70),(cx-84,gy-36)],GOLD); poly([(cx+104,gy-30),(cx+124,gy-70),(cx+84,gy-36)],GOLD)
b=gy-36; poly([(cx-62,b),(cx-66,b-230),(cx-70,b-400),(cx-46,b-470),(cx-20,b-400),(cx-14,b-250),(cx,b-222),(cx+14,b-250),(cx+20,b-400),(cx+46,b-470),(cx+70,b-400),(cx+66,b-230),(cx+62,b)],GEM); circ(cx,b-150,22,GOLD); circ(cx,b-150,13,GEMHI)
im=im.resize((W,H),Image.LANCZOS); im.save('pixbypix-8-swords-silhouettes-v3.png')
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1)
o=Image.new('RGB',(W,H+140),BG); o.paste(im,(0,0)); dd=ImageDraw.Draw(o); TC={'일반':(233,228,245),'희귀':(76,201,255),'영웅':(213,155,255),'전설':(255,210,63)}
for x,n,t,hook in [(95,'단검','일반','작은 세모'),(255,'보병 검','일반','잎 모양'),(455,'곡도','희귀','휜 날, 손 보호 고리'),(660,'양손검','희귀','물결 날, V자 가드'),(905,'팔치온','영웅','넓적한 날, 등 갈고리'),(1115,'기사 검','영웅','삽 모양 끝, 뿔 가드'),(1362,'왕의 대검','전설','날개 가드, 날 밑 돌기'),(1668,'쌍날검','전설','두 갈래')]:
    dd.text((x,H+10),n,font=F(26),fill=(255,255,255),anchor='mt'); dd.text((x,H+50),t,font=F(22),fill=TC[t],anchor='mt'); dd.text((x,H+86),hook,font=F(20),fill=(190,185,195),anchor='mt')
o.save('pixbypix-8-swords-silhouettes-v3_labeled.jpg',quality=92); print(o.size)
