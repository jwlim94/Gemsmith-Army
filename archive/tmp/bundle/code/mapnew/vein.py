# code layer on the AI diamond-vein map: our enemies in the rooms, progress state, fog on unseen rooms, name tags and notes
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, math
from scipy import ndimage as ndi
Q=2; src=Image.open('/mnt/user-data/uploads/d372a666-image.jpg').convert('RGB'); W,H=src.size
im=src.resize((W*Q,H*Q),Image.LANCZOS).convert('RGBA')
DK=lambda s:ImageFont.truetype('/home/claude/fonts_dokdo/EastSeaDokdo-Regular.ttf',int(s*Q))
INK=(58,38,26); RED=(176,40,36); PAPER=(236,220,184)
def cut(path,x,y):                                  # one creature from a design sheet, background and ground shadow removed
    s=Image.open(path).convert('RGB'); a=np.asarray(s).astype(int); bg=a[8:40,8:40].reshape(-1,3).mean(0); d=np.abs(a-bg).sum(2)
    lab,n=ndi.label(d<26); m=ndi.binary_fill_holes(lab!=lab[5,5]); m=ndi.binary_opening(m,structure=np.ones((23,1),bool)); lab,n=ndi.label(m); k=lab[y,x]; assert k>0
    mm=lab==k; ys,xs=np.where(mm); o=s.convert('RGBA'); o.putalpha(Image.fromarray((mm*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))); return o.crop((xs.min()-2,ys.min()-2,xs.max()+3,ys.max()+3))
G='/mnt/user-data/uploads/db390eb5-image.jpg'; B='/mnt/user-data/uploads/45bf46f8-image.jpg'
EN=dict(hexa=cut(G,160,190),ball=cut(G,420,500),turtle=cut(G,170,560),dome=cut(G,420,780),wall=cut(B,530,300),arma=cut(B,190,770),crab=cut(B,850,300))
ov=Image.new('RGBA',im.size,(0,0,0,0))
def fog(c,rx,ry,a=.62):
    global ov
    x,y=c; pts=[((x+rx*math.cos(math.radians(45*k+22.5))*1.08)*Q,(y+ry*math.sin(math.radians(45*k+22.5))*1.08)*Q) for k in range(8)]
    t=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(t).polygon(pts,fill=(22,26,40,int(255*a))); ov.alpha_composite(t.filter(ImageFilter.GaussianBlur(5*Q)))
def place(name,x,floor,h,dim=1.0,flip=False):
    e=EN[name]; s=h*Q/e.height; e=e.resize((max(1,int(e.width*s)),int(h*Q)),Image.LANCZOS)
    if flip: e=e.transpose(Image.FLIP_LEFT_RIGHT)
    if dim<1: r,g,b,al=e.split(); e=Image.merge('RGBA',(*ImageEnhance.Brightness(Image.merge('RGB',(r,g,b))).enhance(dim).split(),al))
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse([x*Q-e.width*.42,floor*Q-5*Q,x*Q+e.width*.42,floor*Q+5*Q],fill=(0,0,0,90)); ov.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2*Q)))
    ov.alpha_composite(e,(int(x*Q-e.width/2),int(floor*Q-e.height)))
def S(p): return (p[0]*Q,p[1]*Q)
def check(p):
    d=ImageDraw.Draw(ov); x,y=S(p); d.ellipse([x-15*Q,y-15*Q,x+15*Q,y+15*Q],fill=PAPER+(255,),outline=INK+(255,),width=3*Q); d.line([(x-8*Q,y),(x-2.5*Q,y+6*Q),(x+8*Q,y-7*Q)],fill=INK+(255,),width=4*Q,joint='curve')
def seal(p,r=17):
    gl=Image.new('RGBA',im.size,(0,0,0,0)); x,y=S(p); ImageDraw.Draw(gl).ellipse([x-44*Q,y-44*Q,x+44*Q,y+44*Q],fill=(255,170,90,170)); ov.alpha_composite(gl.filter(ImageFilter.GaussianBlur(12*Q)))
    d=ImageDraw.Draw(ov); pts=[(x+(r+2.4*(k%2))*Q*math.cos(k*math.pi/9),y+(r+2.4*(k%2))*Q*math.sin(k*math.pi/9)) for k in range(18)]; d.polygon(pts,fill=RED+(255,)); d.ellipse([x-10*Q,y-10*Q,x+10*Q,y+10*Q],fill=(146,28,26,255))
    s=6*Q; d.polygon([(x-s,y+s*.6),(x-s,y-s*.5),(x-s*.45,y),(x,y-s*.8),(x+s*.45,y),(x+s,y-s*.5),(x+s,y+s*.6)],fill=(244,206,176,255))
def qmark(p,size=40): ImageDraw.Draw(ov).text(S(p),'?',font=DK(size),fill=(200,214,236,235),anchor='mm',stroke_width=2*Q,stroke_fill=(24,28,44,255))
def tag(p,s,size=24,col=INK,anchor='mm',rot=0):
    f=DK(size); d0=ImageDraw.Draw(ov); l,t,r,b=d0.textbbox((0,0),s,font=f); w,h=r-l+18*Q,b-t+10*Q
    t_=Image.new('RGBA',(w+8*Q,h+8*Q),(0,0,0,0)); d=ImageDraw.Draw(t_); d.rounded_rectangle([4*Q,4*Q,w+4*Q,h+4*Q],radius=5*Q,fill=PAPER+(246,),outline=INK+(255,),width=2*Q)
    d.text(((w+8*Q)/2,(h+8*Q)/2-1*Q),s,font=f,fill=col+(255,),anchor='mm')
    if rot: t_=t_.rotate(rot,resample=Image.BICUBIC,expand=True)
    x,y=S(p); ax=dict(l=0,m=.5,r=1)[anchor[0]]; ov.alpha_composite(t_,(int(x-t_.width*ax),int(y-t_.height/2)))
def note(p,s,size=26,col=INK,anchor='lm'): ImageDraw.Draw(ov).text(S(p),s,font=DK(size),fill=col+(255,),anchor=anchor)
# ---- state: entrance and three rooms cleared, the mirror room is next
for c,rx,ry,a in (((320,348),66,58,.60),((518,240),46,42,.62),((805,572),92,76,.78),((190,548),72,60,.42),((525,402),82,52,.30),((770,236),118,98,.40)): fog(c,rx,ry,a)
check((175,800)); check((410,738)); check((265,690)); check((630,668))
place('hexa',372,598,46); place('hexa',436,598,46); place('ball',404,600,40); seal((405,500))
place('turtle',168,598,44,.8); place('hexa',214,598,40,.8)
place('ball',500,428,38,.85); place('dome',556,428,40,.85)
place('arma',318,388,62,.55); qmark((320,318),34)
qmark((518,238),38)
place('wall',770,292,128,.78)
qmark((805,560),54)
tag((405,640),'거울 방',24); tag((405,470),'지금 갈 곳',22,RED)
tag((770,118),'수호자의 방',26,RED); tag((805,668),'벽 너머에서 망치 소리',20)
tag((190,470),'곁방',20); tag((318,266),'큰 놈이 잔다',20); tag((175,905),'들어온 곳',20)
note((80,42),'다이아 광맥',48); note((300,46),'예순 길부터 여든 길까지, 지나온 대로 그림',24)
note((512,985),'아래는 루비 광맥',24,(150,40,36),'mm'); note((944,42),'위는 아직 모름',24,(120,96,30),'rm')
im.alpha_composite(ov); out=im.resize((W,H),Image.LANCZOS).convert('RGB'); out.save('diamond_vein_overlay.png')
o=Image.new('RGB',(W*2+20,H),(30,30,30)); o.paste(src,(0,0)); o.paste(out,(W+20,0)); o.save('diamond_vein_before_after.jpg',quality=90); print({k:v.size for k,v in EN.items()})
