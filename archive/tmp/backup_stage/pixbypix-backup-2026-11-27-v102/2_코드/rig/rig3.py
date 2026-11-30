from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
K=.5
def ld(k):
    im=Image.open(f'q_{k}.png'); return im.resize((int(im.width*K),int(im.height*K)),Image.LANCZOS)
CW,CH,OX,OY=1000,720,240,150
def place(im):
    c=Image.new('RGBA',(CW,CH),(0,0,0,0)); c.alpha_composite(im,(OX,OY)); return c
P=lambda x,y:(x*K+OX,y*K+OY)
def layers(sword): return {k:place(ld(k if k!='handsw' else sword)) for k in ('head','near','arm','handsw','footl','footr','torso')}
PIV=dict(near=P(356,612),sh=P(610,630),fist=P(760,632),head=P(470,586),ground=P(472,874))
def rot(im,deg,c,dx=0,dy=0): return im.rotate(-deg,resample=Image.BICUBIC,center=c,translate=(dx,dy))
def rp(pt,deg,c):
    a=math.radians(deg); x,y=pt[0]-c[0],pt[1]-c[1]; return (c[0]+x*math.cos(a)-y*math.sin(a),c[1]+x*math.sin(a)+y*math.cos(a))
def frame(L,p):
    g=lambda k,d=0:p.get(k,d); by=g('by'); wa=g('wa',4); wr=g('wr')
    cv=Image.new('RGBA',(CW,CH),(0,0,0,0))
    cv.alpha_composite(rot(L['footr'],0,(0,0),g('frx'),g('fry'))); cv.alpha_composite(rot(L['footl'],0,(0,0),g('flx'),g('fly')))
    cv.alpha_composite(rot(L['torso'],0,(0,0),0,by))
    cv.alpha_composite(rot(L['arm'],wa,PIV['sh'],0,by))
    cv.alpha_composite(rot(L['head'],g('head'),PIV['head'],0,by+g('hy')))
    fist=rp(PIV['fist'],wa,PIV['sh']); tr=g('trail')
    if tr>.05:
        Lb=265; pts=[]; a1=wa+wr; a0=a1-80*tr
        for u in range(13): a=math.radians(a0+(a1-a0)*u/12); pts.append((fist[0]+Lb*math.sin(a),fist[1]+by-Lb*math.cos(a)))
        for u in range(12,-1,-1): a=math.radians(a0+(a1-a0)*u/12); r=Lb*(.45+.5*(1-u/12)); pts.append((fist[0]+r*math.sin(a),fist[1]+by-r*math.cos(a)))
        t=Image.new('RGBA',(CW,CH),(0,0,0,0)); ImageDraw.Draw(t).polygon(pts,fill=(255,240,240,int(160*min(1,tr)))); cv.alpha_composite(t.filter(ImageFilter.GaussianBlur(2.5)))
    h=rot(L['handsw'],wr,PIV['fist']); cv.alpha_composite(rot(h,wa,PIV['sh'],0,by))
    cv.alpha_composite(rot(L['near'],g('near'),PIV['near'],0,by))
    sx,sy=g('sx',1),g('sy',1)
    if sx!=1 or sy!=1:
        gx,gy=PIV['ground']; cv=cv.transform(cv.size,Image.AFFINE,(1/sx,0,gx-gx/sx,0,1/sy,gy-gy/sy),resample=Image.BICUBIC)
    if g('brot') or g('bx') or g('bdy'): cv=rot(cv,g('brot'),PIV['ground'],g('bx'),g('bdy'))
    if g('flash'):
        w=Image.new('RGBA',cv.size,(255,255,255,0)); w.putalpha(cv.split()[3].point(lambda v:int(v*g('flash')))); cv=Image.alpha_composite(cv,w)
    if g('fade',1)<1: cv.putalpha(cv.split()[3].point(lambda v:int(v*g('fade',1))))
    return cv
DEF=dict(fade=1,sx=1,sy=1,wa=4)
def ease(t): return t*t*(3-2*t)
def keys(Kf,t):
    for (t0,p0),(t1,p1) in zip(Kf,Kf[1:]):
        if t0<=t<=t1:
            u=ease((t-t0)/(t1-t0)) if t1>t0 else 0
            return {k:p0.get(k,DEF.get(k,0))+(p1.get(k,DEF.get(k,0))-p0.get(k,DEF.get(k,0)))*u for k in set(p0)|set(p1)}
    return dict(Kf[-1][1])
def idle(t):
    b=math.sin(t*math.tau); b2=math.sin(t*math.tau-.9)
    return dict(by=-1.6*b,hy=-2*b2,near=2.5*b,wa=4+2.2*b2,wr=1.5*b,head=.9*b2,sy=1+.012*b,sx=1-.008*b)
def walk(t):
    s=math.sin(t*math.tau); c=math.cos(t*math.tau); up=abs(s)
    return dict(flx=9*s,fly=-max(0,c)*7,frx=-9*s,fry=-max(0,-c)*7,by=-up*3.5,hy=-abs(c)*1.5,near=15*s,wa=8-6*s,wr=-4*s,head=2.5*s,brot=2*s,sy=1+.02*up,sx=1-.012*up)
R={}
ATT=[(0,R),(.10,dict(wa=10,sy=.95,sx=1.04,by=3,brot=-3)),
     (.24,dict(wa=-62,wr=-22,near=22,brot=-10,bx=-10,head=-7,sy=1.04,sx=.97,by=-3)),
     (.31,dict(wa=-68,wr=-26,near=24,brot=-11,bx=-11,head=-8,sy=1.05,sx=.97,by=-3)),
     (.37,dict(wa=38,wr=34,near=-26,brot=13,bx=30,head=9,frx=14,sy=.95,sx=1.05,by=3,trail=1)),
     (.44,dict(wa=42,wr=38,near=-28,brot=14,bx=32,head=10,frx=14,sy=.94,sx=1.05,by=3,trail=.6)),
     (.52,dict(wa=42,wr=38,near=-28,brot=14,bx=32,head=10,frx=14,sy=.95,sx=1.04,by=3)),
     (.70,dict(wa=26,wr=18,near=-16,brot=7,bx=22,head=5,frx=14)),(1,R)]
DIE=[(0,R),(.06,dict(wa=-12,brot=-14,bx=-16,flash=.9,head=-10,sx=.94,sy=1.05,near=-20)),(.2,dict(wa=0,brot=-4,bx=-7,head=-3)),(.32,R),(.44,R),
     (.5,dict(wa=-25,wr=-10,brot=-18,bx=-12,flash=.9,head=-12,near=-35)),
     (.70,dict(wa=-50,wr=-20,brot=-94,bx=150,bdy=-22,head=-16,near=-55)),(.76,dict(wa=-46,wr=-20,brot=-88,bx=148,bdy=-12,head=-10,near=-50)),
     (.9,dict(wa=-46,wr=-20,brot=-90,bx=148,bdy=-14,head=-12,near=-50)),(1,dict(wa=-46,wr=-20,brot=-90,bx=148,bdy=-14,head=-12,near=-50,fade=0))]
N=32; S=440; CROP=(OX-10,OY-110,OX-10+720,OY-110+720)
font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24)
anims=(('대기',idle),('걷기',walk),('공격',lambda t:keys(ATT,t)),('피격, 쓰러짐',lambda t:keys(DIE,t)))
LG=layers('handsw'); LRb=layers('handsw_ruby')
frames=[]
for i in range(N):
    t=i/N; row=Image.new('RGBA',(S*4,S+50),(38,26,22,255)); d=ImageDraw.Draw(row)
    for j,(nm,fn) in enumerate(anims):
        p=fn(t); f=frame(LRb if j>=1 else LG,p).crop(CROP).resize((S,S),Image.LANCZOS)
        sh=Image.new('RGBA',(S,S),(0,0,0,0)); k=S/720; gx=(PIV['ground'][0]-CROP[0]+p.get('bx',0)-(150 if p.get('brot',0)<-45 else 0))*k; gy=(PIV['ground'][1]-CROP[1])*k
        w=(62 if p.get('brot',0)>-45 else 105)*k; ImageDraw.Draw(sh).ellipse([gx-w,gy-7,gx+w,gy+7],fill=(0,0,0,95))
        if p.get('fade',1)<1: sh.putalpha(sh.split()[3].point(lambda v:int(v*p.get('fade',1))))
        row.alpha_composite(sh,(j*S,46)); row.alpha_composite(f,(j*S,46)); d.text((j*S+16,10),nm,font=font,fill=(240,225,190))
    frames.append(row.convert('RGB').resize((1320,int((S+50)*1320/(S*4))),Image.LANCZOS))
frames[0].save('soldier_motion3.gif',save_all=True,append_images=frames[1:],duration=50,loop=0)
pick=[0,6,9,11,12,15,25]; o=Image.new('RGB',(frames[0].width,frames[0].height*len(pick)))
for n,i in enumerate(pick): o.paste(frames[i],(0,n*frames[0].height))
o.resize((o.width*3//4,o.height*3//4)).save('chk3.png'); print('ok')
