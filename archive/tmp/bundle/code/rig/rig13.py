# rig13 = rig12 + bigger canvas so the long new swords (2026-11-27, 8 swords) are not cut off in the wind-up and the strike. Sword sprites come from make_sword_sprites.py
# soldier assembled from a parts sheet (head / torso / arm / feet as separate pieces) + sword drawn by the forge code
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, math
from scipy import ndimage as ndi
src=Image.open('/mnt/user-data/uploads/9790981c-image.jpg').convert('RGB')
import os
EYE=int(os.environ.get('EYE','0'))          # move both eyes left by this many px (flat art: just repaint)
if EYE:
    from PIL import ImageDraw as _D0
    d0=_D0.Draw(src); skin0=src.getpixel((205,470))
    for cx,cy in ((185,523),(238,522)): d0.ellipse([cx-15,cy-24,cx+15,cy+24],fill=skin0)
    for cx,cy in ((185,523),(238,522)): d0.ellipse([cx-EYE-9,cy-18,cx-EYE+9,cy+18],fill=(18,16,22))
a=np.asarray(src).astype(int)
bg=a[8:40,8:40].reshape(-1,3).mean(0); d=np.abs(a-bg).sum(2)
lab,n=ndi.label(d<26); m=ndi.binary_fill_holes(lab!=lab[5,5]); m=ndi.binary_opening(m,iterations=2); lab,n=ndi.label(m)
def part(x,y):
    i=lab[y,x]; assert i>0; mm=lab==i; ys,xs=np.where(mm); b=(xs.min()-3,ys.min()-3,xs.max()+4,ys.max()+4)
    al=Image.fromarray((mm*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.9)); im=src.convert('RGBA'); im.putalpha(al); return im.crop(b)
K=.5
PARTS=dict(head=(part(150,540),1.35),helmet=(part(430,520),1.24),torso=(part(680,540),1.43),arm=(part(865,500),1.35),footl=(part(880,640),1.5),footr=(part(960,640),1.5))
pass      # thumb must end up on top when the arm points forward
# sleeve is built from the arm's own outline so it always fits; colour comes from the armour (flat art makes this trivial)
_a=np.asarray(PARTS['arm'][0]).astype(int); _m=_a[...,3]>128; _H,_W=_m.shape
_sk=(_a[...,:3].max(2)-_a[...,:3].min(2)>40)&_m; _wid=_m.sum(1).astype(float)
_cut=int(_H*.46)                                   # just above the wrist
_sm=np.zeros_like(_m); _sm[:_cut]=_m[:_cut]; _sm=ndi.binary_dilation(_sm,iterations=3); _sm[_cut:]=False
_col=np.array(src.getpixel((690,470)),float); _dark=_col*.72
_o=np.zeros((_H,_W,4),np.uint8); _in=ndi.binary_erosion(_sm,iterations=4,border_value=0)
_o[_sm]=(20,18,24,255); _xx=np.arange(_W)[None,:].repeat(_H,0); _cx=np.array([np.where(r_)[0].mean() if r_.any() else 0 for r_ in _sm])[:,None]
_o[_in&(_xx>=_cx-4)]=tuple(_col.astype(int))+(255,); _o[_in&(_xx<_cx-4)]=tuple(_dark.astype(int))+(255,)
_o[_cut-4:_cut][_sm[_cut-4:_cut]]=(20,18,24,255)
PARTS['sleeve']=(Image.fromarray(_o,'RGBA').filter(ImageFilter.GaussianBlur(.5)),PARTS['arm'][1])
import sys
SW=sys.argv[1] if len(sys.argv)>1 else 'sword.png'
import os,json
WID=os.environ['WID']; WM=json.load(open('w_swords.json'))[WID]
sw=Image.open(f'w_sword_{WID}.png').convert('RGBA'); PARTS['sword']=(sw,1.12)
def sc(im,s): return im.resize((max(1,round(im.width*s*K)),max(1,round(im.height*s*K))),Image.LANCZOS)
IM={k:sc(im,s) for k,(im,s) in PARTS.items()}
IM['far']=ImageEnhance.Brightness(IM['arm']).enhance(.78); IM['sleevefar']=ImageEnhance.Brightness(IM['sleeve']).enhance(.78)
TINT=None
CW,CH=1360,1040; GX,GY=640,800      # canvas (already at K), ground point
# anchor inside each piece (fraction of its box) -> where that anchor sits relative to the ground point, in K px
A=dict(torso=((.5,1.0),(0,-14)),head=((.50,.97),(6,-122)),helmet=((.5,1.0),(9,-190)),footl=((.5,1),(-22,0)),footr=((.5,1),(20,-2)),
       arm=((.38,.07),(-2,-108)),far=((.38,.07),(44,-108)),sleeve=((.38,.07),(-2,-108)),sleevefar=((.38,.07),(44,-108)),sword=((WM['fx'],WM['fy']),(0,0)))
def put(k,ang=0,at=None,dx=0,dy=0,piv=None):
    im=IM[k]; (fx,fy),(ox,oy)=A[k]; px,py=(GX+ox,GY+oy) if at is None else at
    c=Image.new('RGBA',(CW,CH),(0,0,0,0)); c.alpha_composite(im,(round(px-im.width*fx),round(py-im.height*fy)))
    return c.rotate(-ang,resample=Image.BICUBIC,center=piv or (px,py),translate=(dx,dy))
ARML=IM['arm'].height*.74      # shoulder pivot -> middle of the fist
def frame(p):
    g=lambda k,d=0:p.get(k,d); by=g('by'); cv=Image.new('RGBA',(CW,CH),(0,0,0,0))
    cv.alpha_composite(put('far',g('fa',-18),dy=by)); cv.alpha_composite(put('sleevefar',g('fa',-18),dy=by))
    cv.alpha_composite(put('footr',dx=g('frx'),dy=g('fry'))); cv.alpha_composite(put('footl',dx=g('flx'),dy=g('fly')))
    cv.alpha_composite(put('torso',g('lean')*.4,dy=by))
    cv.alpha_composite(put('head',g('head'),dy=by+g('hy')))
    cv.alpha_composite(put('helmet',g('head'),dy=by+g('hy'),piv=(GX+A['head'][1][0],GY+A['head'][1][1])))
    aa=g('aa',-38); sx_,sy_=GX+A['arm'][1][0],GY+A['arm'][1][1]+by
    r=math.radians(aa); fist=(sx_-ARML*math.sin(r),sy_+ARML*math.cos(r))
    sa=g('sa',50)
    if g('trail')>.05:
        Lb=WM['blade']*.96; a1=sa; a0=a1-110*g('trail'); pts=[]
        for u in range(13): t=math.radians(a0+(a1-a0)*u/12); pts.append((fist[0]+Lb*math.sin(t),fist[1]-Lb*math.cos(t)))
        for u in range(12,-1,-1): t=math.radians(a0+(a1-a0)*u/12); rr=Lb*(.45+.5*(1-u/12)); pts.append((fist[0]+rr*math.sin(t),fist[1]-rr*math.cos(t)))
        t=Image.new('RGBA',(CW,CH),(0,0,0,0)); ImageDraw.Draw(t).polygon(pts,fill=tuple(int(v+(255-v)*.22) for v in WM['col'])+(int(165*min(1,g('trail'))),)); cv.alpha_composite(t.filter(ImageFilter.GaussianBlur(2)))
    cv.alpha_composite(put('sword',sa,at=fist))
    cv.alpha_composite(put('arm',aa,dy=by)); cv.alpha_composite(put('sleeve',aa,dy=by))
    sx,sy=g('sx',1),g('sy',1)
    if sx!=1 or sy!=1: cv=cv.transform(cv.size,Image.AFFINE,(1/sx,0,GX-GX/sx,0,1/sy,GY-GY/sy),resample=Image.BICUBIC)
    if g('brot') or g('bx') or g('bdy'): cv=cv.rotate(-g('brot'),resample=Image.BICUBIC,center=(GX,GY),translate=(g('bx'),g('bdy')))
    if g('flash'):
        w=Image.new('RGBA',cv.size,(255,255,255,0)); w.putalpha(cv.split()[3].point(lambda v:int(v*g('flash')))); cv=Image.alpha_composite(cv,w)
    if g('fade',1)<1: cv.putalpha(cv.split()[3].point(lambda v:int(v*g('fade',1))))
    return cv
DEF=dict(fade=1,sx=1,sy=1,aa=-38,sa=50,fa=-18)
def ease(t): return t*t*(3-2*t)
def keys(Kf,t):
    for (t0,p0),(t1,p1) in zip(Kf,Kf[1:]):
        if t0<=t<=t1:
            u=ease((t-t0)/(t1-t0)) if t1>t0 else 0
            return {k:p0.get(k,DEF.get(k,0))+(p1.get(k,DEF.get(k,0))-p0.get(k,DEF.get(k,0)))*u for k in set(p0)|set(p1)}
    return dict(Kf[-1][1])
def idle(t):
    b=math.sin(t*math.tau); b2=math.sin(t*math.tau-.9)
    return dict(by=-1.6*b,hy=-1.6*b2,aa=-38+2.5*b2,sa=50+3*b,fa=-18-3*b2,head=.9*b2,sy=1+.012*b,sx=1-.008*b)
def walk(t):
    s=math.sin(t*math.tau); c=math.cos(t*math.tau); up=abs(s)
    return dict(flx=9*s,fly=-max(0,c)*7,frx=-9*s,fry=-max(0,-c)*7,by=-up*3.5,hy=-abs(c)*1.5,aa=-34-12*s,sa=46-7*s,fa=-10+24*s,head=2.5*s,lean=4,brot=2*s,sy=1+.02*up,sx=1-.012*up)
R={}
ATT=[(0,R),(.10,dict(aa=-30,sa=44,fa=-30,sy=.95,sx=1.04,by=3,brot=-3)),
     (.25,dict(aa=42,sa=-62,fa=-60,brot=-10,bx=-9,head=-6,sy=1.04,sx=.97,by=-2)),
     (.32,dict(aa=50,sa=-72,fa=-66,brot=-11,bx=-10,head=-7,sy=1.05,sx=.97,by=-3)),
     (.38,dict(aa=-74,sa=96,fa=28,brot=12,bx=26,head=8,frx=14,sy=.95,sx=1.05,by=3,trail=1)),
     (.45,dict(aa=-80,sa=108,fa=34,brot=13,bx=28,head=9,frx=14,sy=.94,sx=1.05,by=3,trail=.6)),
     (.54,dict(aa=-80,sa=106,fa=32,brot=13,bx=28,head=9,frx=14,sy=.95,sx=1.04,by=3)),
     (.74,dict(aa=-56,sa=74,fa=0,brot=6,bx=18,head=4,frx=14)),(1,R)]
DIE=[(0,R),(.06,dict(aa=-80,sa=10,fa=-60,brot=-14,bx=-16,flash=.9,head=-10,sx=.94,sy=1.05)),(.2,dict(brot=-4,bx=-7,head=-3)),(.32,R),(.44,R),
     (.5,dict(aa=-100,sa=0,fa=-70,brot=-18,bx=-12,flash=.9,head=-12)),
     (.70,dict(aa=-130,sa=-30,fa=-90,brot=-94,bx=120,bdy=-18,head=-14)),(.76,dict(aa=-124,sa=-34,fa=-84,brot=-88,bx=118,bdy=-8,head=-9)),
     (.9,dict(aa=-126,sa=-36,fa=-86,brot=-90,bx=118,bdy=-10,head=-11)),(1,dict(aa=-126,sa=-36,fa=-86,brot=-90,bx=118,bdy=-10,head=-11,fade=0))]
N=32
# 칸마다 필요한 만큼만 자른다(대기·걷기는 좁게, 공격·쓰러짐은 넓게). 가장 긴 왕의 대검이 그리는 범위를 재서 정함: 땅 위의 기준점에서의 x 범위, y 범위(공통)
XR=[(-110,420),(-110,420),(-530,590),(-500,410)]; YR=(-600,210); HDR=70; RW=sum(b-a for a,b in XR); RH=YR[1]-YR[0]
font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',44)
anims=((WM['name']+' ('+WM['tier']+') · 대기',idle),('걷기',walk),('공격',lambda t:keys(ATT,t)),('피격, 쓰러짐',lambda t:keys(DIE,t)))
frames=[]; BB=[None]*4
for i in range(N):
    t=i/N; row=Image.new('RGBA',(RW,RH+HDR),(38,26,22,255)); dr=ImageDraw.Draw(row); x0=0
    for j,(nm,fn) in enumerate(anims):
        p=fn(t); f0=frame(p); bb=f0.getbbox(); BB[j]=bb if BB[j] is None else (min(BB[j][0],bb[0]),min(BB[j][1],bb[1]),max(BB[j][2],bb[2]),max(BB[j][3],bb[3]))
        cw=XR[j][1]-XR[j][0]; f=f0.crop((GX+XR[j][0],GY+YR[0],GX+XR[j][1],GY+YR[1]))
        sh=Image.new('RGBA',(cw,RH),(0,0,0,0)); down=p.get('brot',0)<-45
        gx=-XR[j][0]+p.get('bx',0)-(110 if down else 0); gy=-YR[0]; w=60 if not down else 110
        ImageDraw.Draw(sh).ellipse([gx-w,gy-9,gx+w,gy+9],fill=(0,0,0,95))
        if p.get('fade',1)<1: sh.putalpha(sh.split()[3].point(lambda v:int(v*p.get('fade',1))))
        row.alpha_composite(sh,(x0,HDR)); row.alpha_composite(f,(x0,HDR)); dr.text((x0+26,14),nm,font=font,fill=(240,225,190)); x0+=cw
    frames.append(row.convert('RGB').resize((1600,round((RH+HDR)*1600/RW)),Image.LANCZOS))
frames[0].save(f'sword_anim_{WID}.gif',save_all=True,append_images=frames[1:],duration=50,loop=0)
pick=[0,8,10,12,14,24]; o=Image.new('RGB',(frames[0].width,frames[0].height*len(pick)))
for n_,i in enumerate(pick): o.paste(frames[i],(0,n_*frames[0].height))
o.save(f'chk_sw_{WID}.png'); print('bbox rel ground',[(b[0]-GX,b[1]-GY,b[2]-GX,b[3]-GY) for b in BB]); print('ok')
