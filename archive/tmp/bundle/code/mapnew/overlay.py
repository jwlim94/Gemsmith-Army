# code-drawn layer on top of the AI tower map: route, nodes, state, labels. Everything here changes with the player's progress.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math
Q=2; src=Image.open('/mnt/user-data/uploads/ea9bc18f-image.jpg').convert('RGB'); W,H=src.size
im=src.resize((W*Q,H*Q),Image.LANCZOS).convert('RGBA')
DK=lambda s:ImageFont.truetype('/home/claude/fonts_dokdo/EastSeaDokdo-Regular.ttf',s*Q)
INK=(58,38,26); RED=(176,40,36); PAPER=(232,214,176)
S=lambda p:(p[0]*Q,p[1]*Q)
# --- unexplored layers fade toward bare parchment sketch (above the diamond layers)
ext=[(250,470,570),(330,448,592),(410,436,604),(490,424,616),(565,414,626),(605,410,630),(655,404,636)]
a=np.asarray(im).astype(np.float32); g=a[...,:3].mean(2,keepdims=True)
for y in range(250*Q,655*Q):
    yy=y/Q; k=max(i for i,e in enumerate(ext) if e[0]<=yy); e0=ext[k]; e1=ext[min(k+1,len(ext)-1)]; u=0 if e1[0]==e0[0] else (yy-e0[0])/(e1[0]-e0[0])
    x0=int((e0[1]+(e1[1]-e0[1])*u)*Q); x1=int((e0[2]+(e1[2]-e0[2])*u)*Q)
    row=a[y,x0:x1,:3]; a[y,x0:x1,:3]=(g[y,x0:x1]*.55+row*.45)*.5+np.array(PAPER)*.5
im=Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA')
ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
def line(pts,dash=False,w=5,col=INK):
    pts=[S(p) for p in pts]
    if not dash: d.line(pts,fill=col+(255,),width=w*Q,joint='curve'); return
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        L=math.hypot(x1-x0,y1-y0); n=max(1,int(L/(16*Q)))
        for i in range(n):
            u0=i/n; u1=u0+.5/n; d.line([(x0+(x1-x0)*u0,y0+(y1-y0)*u0),(x0+(x1-x0)*u1,y0+(y1-y0)*u1)],fill=col+(220,),width=int(w*.7*Q))
def curve(a_,b_,bend=18,n=10):                    # hand-drawn wobble between two nodes
    (x0,y0),(x1,y1)=a_,b_; mx,my=(x0+x1)/2,(y0+y1)/2; dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L,dx/L
    return [(x0+(x1-x0)*t+nx*bend*math.sin(math.pi*t),y0+(y1-y0)*t+ny*bend*math.sin(math.pi*t)) for t in [i/n for i in range(n+1)]]
# --- the route: entrance -> ruby -> diamond -> ... -> summit
N=[((520,932),'camp','done'),((418,856),'node','done'),((622,832),'node','done'),((520,812),'boss','done'),
   ((446,786),'node','done'),((598,772),'node','now'),((520,748),'boss','next'),
   ((452,712),'node','todo'),((586,694),'node','todo'),((520,676),'boss','todo'),
   ((520,628),'boss','todo'),((520,586),'boss','todo'),((520,530),'boss','todo'),((520,455),'boss','todo'),((520,373),'boss','todo'),((520,285),'boss','todo'),((516,150),'top','todo')]
for i,(n0,n1) in enumerate(zip(N,N[1:])):
    done=n1[2] in('done','now'); c=curve(n0[0],n1[0],bend=(14 if i%2 else -14) if abs(n0[0][0]-n1[0][0])>40 else (10 if i%2 else -10))
    if done: line(c,w=9,col=PAPER); line(c,w=5)
    else: line(c,dash=True,w=5)
# side tunnels
for pts,_ in (([(622,832),(676,842),(700,838)],0),([(446,786),(396,776),(372,782)],0)):
    c=curve(pts[0],pts[1],8)+curve(pts[1],pts[2],-6); line(c,w=8,col=PAPER); line(c,w=4)
def circ(p,r,fill,outline=INK,w=3): x,y=S(p); d.ellipse([x-r*Q,y-r*Q,x+r*Q,y+r*Q],fill=fill,outline=outline+(255,),width=w*Q)
def check(p,s=6): x,y=S(p); d.line([(x-s*Q,y),(x-s*.3*Q,y+s*.7*Q),(x+s*Q,y-s*.8*Q)],fill=INK+(255,),width=3*Q,joint='curve')
def hexa(p,r,fill,outline,w=3):
    x,y=S(p); pts=[(x+r*Q*math.cos(math.radians(60*k-90)),y+r*Q*math.sin(math.radians(60*k-90))) for k in range(6)]; d.polygon(pts,fill=fill); d.line(pts+[pts[0]],fill=outline+(255,),width=w*Q,joint='curve')
def crown(p,col,s=7):
    x,y=S(p); d.polygon([(x-s*Q,y+s*.6*Q),(x-s*Q,y-s*.5*Q),(x-s*.45*Q,y),(x,y-s*.8*Q),(x+s*.45*Q,y),(x+s*Q,y-s*.5*Q),(x+s*Q,y+s*.6*Q)],fill=col+(255,))
for p,kind,st in N:
    if kind=='camp': continue
    if kind=='top': continue
    if kind=='node':
        if st=='done': circ(p,11,PAPER+(255,)); check(p)
        elif st=='now':
            gl=Image.new('RGBA',im.size,(0,0,0,0)); x,y=S(p); ImageDraw.Draw(gl).ellipse([x-34*Q,y-34*Q,x+34*Q,y+34*Q],fill=(255,170,90,150)); ov.alpha_composite(gl.filter(ImageFilter.GaussianBlur(10*Q))); d=ImageDraw.Draw(ov)
            x,y=S(p); pts=[(x+(15+2.2*(k%2))*Q*math.cos(k*math.pi/9),y+(15+2.2*(k%2))*Q*math.sin(k*math.pi/9)) for k in range(18)]; d.polygon(pts,fill=RED+(255,)); circ(p,9,(150,30,28,255),outline=(120,22,20),w=2); crown(p,(240,200,170),5)
        else: circ(p,9,PAPER+(170,),outline=(110,86,62),w=2)
    if kind=='boss':
        if st=='done': hexa(p,17,PAPER+(255,),INK); crown((p[0],p[1]-1),INK); 
        elif st=='next': hexa(p,18,PAPER+(235,),INK); crown((p[0],p[1]-1),RED)
        else: hexa(p,15,PAPER+(150,),(110,86,62),2); d.text(S((p[0],p[1]-1)),'?',font=DK(22),fill=(110,86,62,255),anchor='mm')
# anvil mark (forge found) and sleeping soldier mark at the side tunnels
circ((706,838),13,PAPER+(255,)); x,y=S((706,838)); d.polygon([(x-8*Q,y-5*Q),(x+9*Q,y-5*Q),(x+4*Q,y),(x+4*Q,y+3*Q),(x+8*Q,y+6*Q),(x-8*Q,y+6*Q),(x-4*Q,y+3*Q),(x-4*Q,y),(x-11*Q,y-2*Q)],fill=INK+(255,))
circ((366,782),13,PAPER+(255,)); x,y=S((366,782)); d.polygon([(x,y-8*Q),(x+7*Q,y-2*Q),(x+5*Q,y+8*Q),(x-5*Q,y+8*Q),(x-7*Q,y-2*Q)],outline=INK+(255,),width=2*Q); d.ellipse([x-2.5*Q,y-1*Q,x+2.5*Q,y+4*Q],fill=INK+(255,))
def label(p,s,size=30,col=INK,anchor='lm',halo=True):
    if halo:
        t=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(t).text(S(p),s,font=DK(size),fill=PAPER+(255,),anchor=anchor,stroke_width=5*Q,stroke_fill=PAPER+(255,)); ov.alpha_composite(t.filter(ImageFilter.GaussianBlur(2*Q)))
    ImageDraw.Draw(ov).text(S(p),s,font=DK(size),fill=col+(255,),anchor=anchor)
def lead(a_,b_): ImageDraw.Draw(ov).line([S(a_),S(b_)],fill=INK+(200,),width=2*Q)
label((54,70),'보석탑 단면도',56,halo=False); ImageDraw.Draw(ov).line([S((54,102)),S((300,102))],fill=INK+(255,),width=3*Q); label((56,126),'갇힌 지 열이레째, 다시 고쳐 그림',26,halo=False)
lead((560,96),(640,120)); label((648,116),'꼭대기.',30); label((648,146),'우리를 가둔 것이 여기 있다',28)
lead((668,860),(740,884)); label((748,880),'루비 광맥',34,RED); label((748,912),'한 방이 무겁다',26)
lead((650,772),(736,752)); label((744,742),'다이아 광맥',34,(60,90,130)); label((744,774),'보호막이 찬다. 뚫을 것이 필요',26)
lead((720,838),(742,820)); label((728,806),'버려진 대장간',24)
lead((352,780),(300,760)); label((290,748),'수정 속에',26,anchor='rm'); label((290,776),'누가 있다',26,anchor='rm')
lead((404,560),(320,540)); label((310,528),'여기서부터는',26,anchor='rm'); label((310,556),'소리만 들었다',26,anchor='rm')
label((610,792),'지금 갈 곳',24,RED,anchor='lm')
im.alpha_composite(ov); out=im.resize((W,H),Image.LANCZOS).convert('RGB'); out.save('tower_map_overlay.png'); im.convert('RGB').save('tower_map_overlay_2x.jpg',quality=92)
o=Image.new('RGB',(W*2+20,H),(30,30,30)); o.paste(src,(0,0)); o.paste(out,(W+20,0)); o.save('tower_map_before_after.jpg',quality=90); print('ok')
