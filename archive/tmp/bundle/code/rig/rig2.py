from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
K=.5
def ld(k): 
    im=Image.open(f'p_{k}.png'); return im.resize((int(im.width*K),int(im.height*K)),Image.LANCZOS)
RAW={k:ld(k) for k in ('head','near','far','footl','footr','torso')}
CW,CH,OX,OY=900,640,190,90
def place(im):
    c=Image.new('RGBA',(CW,CH),(0,0,0,0)); c.alpha_composite(im,(OX,OY)); return c
P=lambda x,y:(x*K+OX,y*K+OY)
# far arm: keep the sleeve only, the weapon fist is drawn separately
far=RAW['far'].copy(); px=far.load()
for y in range(int(676*K),far.height):
    for x in range(far.width): px[x,y]=(0,0,0,0)
RAW['far']=far
fist=Image.open('p_near.png').crop((362,690,482,792)); fist=fist.resize((int(fist.width*K*1.04),int(fist.height*K*1.04)),Image.LANCZOS)
L={k:place(v) for k,v in RAW.items()}
PIV=dict(near=P(420,612),far=P(664,612),head=P(520,586),ground=P(515,868))
HAND0=P(706,706)
SWH=int(590*K); sw=Image.open('sword.png'); sw=sw.resize((int(sw.width*SWH/sw.height),SWH),Image.LANCZOS); GRIP=(sw.width/2,SWH*.845)
def rot(im,deg,c,dx=0,dy=0): return im.rotate(-deg,resample=Image.BICUBIC,center=c,translate=(dx,dy))
def frame(p,trail=None):
    g=lambda k,d=0:p.get(k,d); by=g('by')
    cv=Image.new('RGBA',(CW,CH),(0,0,0,0))
    cv.alpha_composite(rot(L['far'],g('far'),PIV['far'],0,by))
    cv.alpha_composite(rot(L['footr'],0,(0,0),g('frx'),g('fry'))); cv.alpha_composite(rot(L['footl'],0,(0,0),g('flx'),g('fly')))
    cv.alpha_composite(rot(L['torso'],0,(0,0),0,by))
    cv.alpha_composite(rot(L['head'],g('head'),PIV['head'],0,by+g('hy')))
    cv.alpha_composite(rot(L['near'],g('near'),PIV['near'],0,by))
    hx,hy=HAND0[0]+g('hx'),HAND0[1]+g('hyy')+by; sa=g('sa',18)
    tr=g('trail')
    if tr>.05:
        Lb=GRIP[1]; pts=[]; a1=sa; a0=sa-75*tr
        for u in range(13): a=math.radians(a0+(a1-a0)*u/12); pts.append((hx+Lb*math.sin(a),hy-Lb*math.cos(a)))
        for u in range(12,-1,-1): a=math.radians(a0+(a1-a0)*u/12); r=Lb*(.5+.45*(1-u/12)); pts.append((hx+r*math.sin(a),hy-r*math.cos(a)))
        t=Image.new('RGBA',(CW,CH),(0,0,0,0)); ImageDraw.Draw(t).polygon(pts,fill=(255,235,235,int(170*min(1,tr)))); cv.alpha_composite(t.filter(ImageFilter.GaussianBlur(2.5)))
    s=Image.new('RGBA',(CW,CH),(0,0,0,0)); s.alpha_composite(sw,(int(hx-GRIP[0]),int(hy-GRIP[1]))); cv.alpha_composite(rot(s,sa,(hx,hy)))
    f=Image.new('RGBA',(CW,CH),(0,0,0,0)); f.alpha_composite(fist,(int(hx-fist.width/2),int(hy-fist.height/2))); cv.alpha_composite(rot(f,sa*.35,(hx,hy)))
    sx,sy=g('sx',1),g('sy',1)
    if sx!=1 or sy!=1:
        gx,gy=PIV['ground']; cv=cv.transform(cv.size,Image.AFFINE,(1/sx,0,gx-gx/sx,0,1/sy,gy-gy/sy),resample=Image.BICUBIC)
    if g('brot') or g('bx') or g('bdy'): cv=rot(cv,g('brot'),PIV['ground'],g('bx'),g('bdy'))
    if g('flash'):
        w=Image.new('RGBA',cv.size,(255,255,255,0)); w.putalpha(cv.split()[3].point(lambda v:int(v*g('flash')))); cv=Image.alpha_composite(cv,w)
    if g('fade',1)<1: cv.putalpha(cv.split()[3].point(lambda v:int(v*g('fade',1))))
    return cv
DEF=dict(fade=1,sx=1,sy=1,sa=18)
def ease(t): return t*t*(3-2*t)
def keys(Kf,t):
    for (t0,p0),(t1,p1) in zip(Kf,Kf[1:]):
        if t0<=t<=t1:
            u=ease((t-t0)/(t1-t0)) if t1>t0 else 0; ks=set(p0)|set(p1)
            return {k:p0.get(k,DEF.get(k,0))+(p1.get(k,DEF.get(k,0))-p0.get(k,DEF.get(k,0)))*u for k in ks}
    return dict(Kf[-1][1])
def idle(t):
    b=math.sin(t*math.tau); b2=math.sin(t*math.tau-.9)
    return dict(by=-1.6*b,hy=-2.2*b2,near=2.5*b,far=-2*b,sa=18+2.5*b2,head=.9*b2,sy=1+.012*b,sx=1-.008*b,hyy=-1*b2)
def walk(t):
    s=math.sin(t*math.tau); c=math.cos(t*math.tau); up=abs(s)
    return dict(flx=9*s,fly=-max(0,c)*7,frx=-9*s,fry=-max(0,-c)*7,by=-up*3.5,hy=-abs(c)*1.5,near=14*s,far=-10*s,head=2.5*s,sa=18-7*s,hx=3*s,hyy=-up*2,brot=2*s,sy=1+.02*up,sx=1-.012*up)
R=dict(sa=18)
ATT=[(0,R),(.10,dict(sa=12,sy=.95,sx=1.04,by=3,brot=-3)),
     (.24,dict(sa=-58,hx=-6,hyy=-30,far=-40,near=20,brot=-10,bx=-10,head=-7,sy=1.04,sx=.97,by=-3)),
     (.31,dict(sa=-64,hx=-7,hyy=-32,far=-42,near=22,brot=-11,bx=-11,head=-8,sy=1.05,sx=.97,by=-3)),
     (.37,dict(sa=108,hx=20,hyy=4,far=34,near=-26,brot=13,bx=34,head=9,frx=14,sy=.95,sx=1.05,by=3,trail=1)),
     (.44,dict(sa=114,hx=21,hyy=5,far=35,near=-28,brot=14,bx=36,head=10,frx=14,sy=.94,sx=1.05,by=3,trail=.7)),
     (.52,dict(sa=114,hx=21,hyy=5,far=35,near=-28,brot=14,bx=36,head=10,frx=14,sy=.95,sx=1.04,by=3)),
     (.68,dict(sa=92,hx=16,hyy=4,far=28,near=-18,brot=8,bx=28,head=5,frx=14)),(1,R)]
DIE=[(0,R),(.06,dict(sa=4,brot=-14,bx=-18,flash=.9,head=-10,sx=.94,sy=1.05,near=-20)),(.2,dict(sa=14,brot=-4,bx=-8,head=-3)),(.32,R),(.44,R),
     (.5,dict(sa=-10,brot=-18,bx=-14,flash=.9,head=-12,near=-35,far=30,hyy=-10)),
     (.70,dict(sa=-70,brot=-94,bx=118,bdy=-26,head=-16,near=-55,far=50,hx=-10,hyy=-16)),(.76,dict(sa=-72,brot=-88,bx=116,bdy=-16,head=-10,near=-50,far=50,hx=-10,hyy=-16)),
     (.9,dict(sa=-72,brot=-90,bx=116,bdy=-18,head=-12,near=-50,far=50,hx=-10,hyy=-16)),(1,dict(sa=-72,brot=-90,bx=116,bdy=-18,head=-12,near=-50,far=50,hx=-10,hyy=-16,fade=0))]
def tip(p):
    hx,hy=HAND0[0]+p.get('hx',0),HAND0[1]+p.get('hyy',0); a=math.radians(p.get('sa',18)); Lb=GRIP[1]; 
    def pt(r): return (hx+r*math.sin(a),hy-r*math.cos(a))
    return pt(Lb),pt(Lb*.35)
N=32; S=440; CROP=(OX-40,OY-70,OX-40+680,OY-70+680)
font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24)
anims=(('대기',idle),('걷기',walk),('공격',lambda t:keys(ATT,t)),('피격, 쓰러짐',lambda t:keys(DIE,t)))
frames=[]
for i in range(N):
    t=i/N; row=Image.new('RGBA',(S*4,S+50),(38,26,22,255)); d=ImageDraw.Draw(row)
    for j,(nm,fn) in enumerate(anims):
        p=fn(t); tr=None
        f=frame(p).crop(CROP).resize((S,S),Image.LANCZOS)
        sh=Image.new('RGBA',(S,S),(0,0,0,0)); k=S/680; gx=(PIV['ground'][0]-CROP[0]+p.get('bx',0)-(150 if p.get('brot',0)<-45 else 0))*k; gy=(PIV['ground'][1]-CROP[1])*k
        w=(52 if p.get('brot',0)>-45 else 92)*k; ImageDraw.Draw(sh).ellipse([gx-w,gy-7,gx+w,gy+7],fill=(0,0,0,95))
        if p.get('fade',1)<1: sh.putalpha(sh.split()[3].point(lambda v:int(v*p.get('fade',1))))
        row.alpha_composite(sh,(j*S,46)); row.alpha_composite(f,(j*S,46)); d.text((j*S+16,10),nm,font=font,fill=(240,225,190))
    frames.append(row.convert('RGB').resize((1320,int((S+50)*1320/(S*4))),Image.LANCZOS))
frames[0].save('soldier_motion2.gif',save_all=True,append_images=frames[1:],duration=50,loop=0)
pick=[0,6,9,11,12,15,25]; o=Image.new('RGB',(frames[0].width,frames[0].height*len(pick)))
for n,i in enumerate(pick): o.paste(frames[i],(0,n*frames[0].height))
o.resize((o.width*3//4,o.height*3//4)).save('chk2.png'); print('ok')
