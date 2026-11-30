# bow soldier: idle / walk / shoot / hit+fall. The far arm (pole-gripping arm part) holds the bow, the near arm draws the string.
# The string and the arrow are drawn per frame: the string bends to the drawing hand, the arrow is nocked, then flies.
import os, sys, json, math
WID=os.environ.get('WID','hunt'); WM=json.load(open('w_bows.json'))[WID]
src=open('rig11.py').read(); ns={}; sys.argv=sys.argv[:1]; exec(compile(src[:src.index('def frame(')],'rig11','exec'),ns)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
K=ns['K']; A=ns['A']; IM=ns['IM']; put=ns['put']; CW,CH=ns['CW'],ns['CH']; GX,GY=ns['GX'],ns['GY']; ARML=ns['ARML']
GS=1.044; GA=(10/176,10/118); SH=(22,-123); REACH=34; HV=(120*GS*K,40*GS*K)
g0=Image.open('/home/claude/soldier_base/arm_grip_pole.png'); IM['grip']=g0.resize((round(g0.width*GS*K),round(g0.height*GS*K)),Image.LANCZOS); A['grip']=(GA,SH)
GRIP0=IM['grip']; gh=np.asarray(IM['grip']).copy()
_g=np.asarray(GRIP0).astype(int); _c=int(GRIP0.width*.47); _sk=np.where((_g[:,_c,3]>128)&(_g[:,_c,:3].max(1)-_g[:,_c,:3].min(1)>30))[0]; ARM_T,ARM_B=int(_sk.min()),int(_sk.max())
_t=np.asarray(Image.open('/home/claude/soldier_base/armor_basic_torso.png').convert('RGBA')).astype(float); _tg=_t[(_t[...,3]>200)&(_t[...,:3].mean(2)>80)][:,:3]
TUNIC=tuple(int(v) for v in np.percentile(_tg,62,axis=0)); TUNIC_D=tuple(int(v*.80) for v in TUNIC); gh[:,:int(gh.shape[1]*.50),3]=0; IM['griphand']=Image.fromarray(gh,'RGBA'); A['griphand']=(GA,SH)     # the fist only, redrawn on top of the bow
BS=min(1,122/WM['H']); WM['h']*=BS; WM['H']*=BS; WM['B']*=BS      # big bows are scaled so the lower tip stays above the ground
bw=Image.open(f'w_bow_{WID}.png').convert('RGBA'); sc=WM['h']/bw.height; IM['bow']=bw.resize((round(bw.width*sc),round(bw.height*sc)),Image.LANCZOS); A['bow']=((WM['fx'],WM['fy']),(0,0))
NS=(GX+A['arm'][1][0],GY+A['arm'][1][1])                  # near shoulder at rest
OUT=(20,18,24); WOOD=(150,104,66); HEAD=tuple(WM['head']); FLE=tuple(WM['fletch']); ALEN=150; SS=3
NA=WM.get('arrows',1); OFFS=[0] if NA==1 else [-13,0,13]; HEADS=[tuple(h) for h in WM['heads']]; AH=[HEADS[-1]] if NA==1 else [HEADS[min(len(HEADS)-1,k+1)] for k in range(3)]
STRC=tuple(WM['strcol']) if WM.get('strcol') else (238,234,224); BIG=1.3 if WM.get('big') else 1
def rotv(v,deg):
    r=math.radians(deg); return (v[0]*math.cos(r)-v[1]*math.sin(r),v[0]*math.sin(r)+v[1]*math.cos(r))
def draw_string(cv,p0,pm,p1):
    t=Image.new('RGBA',(CW*SS,CH*SS),(0,0,0,0)); d=ImageDraw.Draw(t); P=[(x*SS,y*SS) for x,y in (p0,pm,p1)]
    d.line(P,fill=OUT+(255,),width=int(4.4*SS),joint='curve'); d.line(P,fill=tuple(int(v+(255-v)*.35) for v in STRC)+(255,),width=int((1.9 if not WM.get('strcol') else 3.0)*SS),joint='curve')
    cv.alpha_composite(t.resize((CW,CH),Image.LANCZOS))
def draw_arrow(cv,nock,ang=0,alpha=1,streak=0,HEAD=HEAD):
    t=Image.new('RGBA',(CW*SS,CH*SS),(0,0,0,0)); d=ImageDraw.Draw(t)
    def P(x,y):
        v=rotv((x,y),ang); return ((nock[0]+v[0])*SS,(nock[1]+v[1])*SS)
    if streak>0: d.line([P(-streak,0),P(ALEN-30,0)],fill=HEAD+(110,),width=int(7*SS))
    d.line([P(0,0),P(ALEN-18,0)],fill=OUT+(255,),width=int(8*SS)); d.line([P(1,0),P(ALEN-18,0)],fill=WOOD+(255,),width=int(4*SS))
    d.polygon([P(-4,-9),P(14,0),P(-4,9),P(4,0)],fill=OUT+(255,)); d.polygon([P(-1,-6),P(11,0),P(-1,6),P(5,0)],fill=FLE+(255,))
    d.polygon([P(ALEN-24,-13*BIG),P(ALEN+6*BIG,0),P(ALEN-24,13*BIG)],fill=OUT+(255,)); d.polygon([P(ALEN-20,-8.5*BIG),P(ALEN+1*BIG,0),P(ALEN-20,8.5*BIG)],fill=HEAD+(255,))
    d.polygon([P(ALEN-19,-7),P(ALEN-2,-.5),P(ALEN-19,-1)],fill=tuple(int(v+(255-v)*.45) for v in HEAD)+(255,))
    t=t.resize((CW,CH),Image.LANCZOS)
    if alpha<1: t.putalpha(t.split()[3].point(lambda v:int(v*alpha)))
    cv.alpha_composite(t)
def frame(p):
    g=lambda k,d=0:p.get(k,d); by=g('by'); cv=Image.new('RGBA',(CW,CH),(0,0,0,0)); hp=(GX+A['head'][1][0],GY+A['head'][1][1])
    cv.alpha_composite(put('footr',dx=g('frx'),dy=g('fry'))); cv.alpha_composite(put('footl',dx=g('flx'),dy=g('fly')))
    ga=g('ga',-6); gx=g('gx')+REACH; hv=rotv(HV,ga); hand=(GX+SH[0]+gx+hv[0],GY+SH[1]+by*.5+hv[1]); ba=g('ba',6)
    # like the reference: the arm gets longer, and a wide sleeve covers it from the body almost to the fist (only a short bare wrist shows)
    G=GRIP0; c0=int(G.width*.47); e=int(round(gx)); PADY=14
    st_=Image.new('RGBA',(G.width+e,G.height+PADY),(0,0,0,0)); cs=int(G.width*.40); st_.alpha_composite(G.crop((cs,0,c0,G.height)),(cs,0))      # only the bare forearm; the part's own short sleeve is replaced by the drawn one
    st_.alpha_composite(G.crop((c0,0,c0+1,G.height)).resize((1+e,G.height),Image.LANCZOS),(c0,0)); st_.alpha_composite(G.crop((c0+1,0,G.width,G.height)),(c0+1+e,0))
    xc=c0+e-9; sx0,sy0=GA[0]*G.width,GA[1]*G.height
    Q=4; lay=Image.new('RGBA',(st_.width*Q,st_.height*Q),(0,0,0,0)); dq=ImageDraw.Draw(lay)
    top=[(sx0-6,sy0-3),(xc,ARM_T-3)]; bot=[(xc,ARM_B+4),(sx0-6,sy0+ARM_B-ARM_T+20)]
    P_=lambda pts:[(x*Q,y*Q) for x,y in pts]
    dq.polygon(P_(top+bot),fill=TUNIC+(255,))
    dq.polygon(P_([(sx0-6,sy0+(ARM_B-ARM_T+20)*.58),(xc,ARM_T+(ARM_B-ARM_T+7)*.62),(xc,ARM_B+4),(sx0-6,sy0+ARM_B-ARM_T+20)]),fill=TUNIC_D+(255,))
    dq.line(P_([top[0]]+top+bot+[bot[-1]]),fill=OUT+(255,),width=int(4.6*Q),joint='curve')
    for (px_,py_) in P_(top+bot): dq.ellipse([px_-2.3*Q,py_-2.3*Q,px_+2.3*Q,py_+2.3*Q],fill=OUT+(255,))
    st_.alpha_composite(lay.resize(st_.size,Image.LANCZOS))
    IM['grip']=st_; A['grip']=((sx0/st_.width,sy0/st_.height),SH)
    cv.alpha_composite(put('grip',ga,dy=by*.5))
    cv.alpha_composite(put('torso',g('lean')*.4,dy=by))
    cv.alpha_composite(put('head',g('head'),dy=by+g('hy'))); cv.alpha_composite(put('helmet',g('head'),dy=by+g('hy'),piv=hp))
    cv.alpha_composite(put('bow',ba,at=hand))
    t0=rotv((-WM['B'],-WM['H']),ba); t1=rotv((-WM['B'],WM['H']),ba); tip0=(hand[0]+t0[0],hand[1]+t0[1]); tip1=(hand[0]+t1[0],hand[1]+t1[1])
    rest=((tip0[0]+tip1[0])/2,(tip0[1]+tip1[1])/2)                       # middle of the straight string
    grab,pull=g('grab'),g('pull'); full=(GX+30,hand[1]-3+g('ty'))
    T=(rest[0]+(full[0]-rest[0])*pull,rest[1]+(full[1]-rest[1])*pull)
    # near arm: hangs when idle; when it holds the string its hand sits exactly on the pull point (the shoulder slides back as the body turns)
    ny=NS[1]+by; dy_=T[1]-ny; nx_ik=T[0]-math.sqrt(max(1,ARML**2-dy_**2)); aa_ik=math.degrees(math.atan2(-(T[0]-nx_ik),dy_))
    nx=NS[0]+(nx_ik-NS[0])*grab; aa=g('aa',-6)+(aa_ik-g('aa',-6))*grab
    sp=rest if (grab<.98 or g('_free')) else T; sp=(sp[0]+g('sv'),sp[1])
    draw_string(cv,tip0,sp,tip1)
    if g('arrow')>0:
        for o_,h_ in zip(OFFS,AH): draw_arrow(cv,(T[0]+4,T[1]),g('aang')+o_,g('arrow'),HEAD=h_)
    hx_=rotv((gx,0),ga); cv.alpha_composite(put('griphand',ga,dx=hx_[0],dy=by*.5+hx_[1]))
    cv.alpha_composite(put('arm',aa,dx=nx-NS[0],dy=by)); cv.alpha_composite(put('sleeve',aa,dx=nx-NS[0],dy=by))
    sx,sy=g('sx',1),g('sy',1)
    if sx!=1 or sy!=1: cv=cv.transform(cv.size,Image.AFFINE,(1/sx,0,GX-GX/sx,0,1/sy,GY-GY/sy),resample=Image.BICUBIC)
    if g('brot') or g('bx') or g('bdy'): cv=cv.rotate(-g('brot'),resample=Image.BICUBIC,center=(GX,GY),translate=(g('bx'),g('bdy')))
    if g('fly',-1)>=0:                                                   # released arrow
        u=g('fly')
        for o_,h_ in zip(OFFS,AH):
            v_=rotv((u*620,u*u*14),o_); draw_arrow(cv,(g('ax')+v_[0],g('ay')+v_[1]),g('aang')+o_+u*2,min(1,(1-u)*6),streak=40+60*min(1,u*4),HEAD=h_)
    if g('flash'):
        w=Image.new('RGBA',cv.size,(255,255,255,0)); w.putalpha(cv.split()[3].point(lambda v:int(v*g('flash')))); cv=Image.alpha_composite(cv,w)
    if g('fade',1)<1: cv.putalpha(cv.split()[3].point(lambda v:int(v*g('fade',1))))
    return cv,dict(T=T,hand=hand)
DEF=dict(fade=1,sx=1,sy=1,ga=-6,ba=6,aa=-6)
ease=lambda t:t*t*(3-2*t)
def keys(Kf,t):
    for (t0,p0),(t1,p1) in zip(Kf,Kf[1:]):
        if t0<=t<=t1:
            u=ease((t-t0)/(t1-t0)) if t1>t0 else 0
            return {k:p0.get(k,DEF.get(k,0))+(p1.get(k,DEF.get(k,0))-p0.get(k,DEF.get(k,0)))*u for k in set(p0)|set(p1)}
    return dict(Kf[-1][1])
def idle(t):
    b=math.sin(t*math.tau); b2=math.sin(t*math.tau-.9)
    return dict(by=-1.6*b,hy=-1.6*b2,aa=-6+2.5*b2,ga=-6+1.2*b2,ba=6+1.0*b,head=.9*b2,sy=1+.012*b,sx=1-.008*b)
def walk(t):
    s=math.sin(t*math.tau); c=math.cos(t*math.tau); up=abs(s)
    return dict(flx=9*s,fly=-max(0,c)*7,frx=-9*s,fry=-max(0,-c)*7,by=-up*3.5,hy=-abs(c)*1.5,ga=-8-4*up,ba=6+3*s,aa=-6-14*s,head=2.5*s,lean=4,brot=2*s,sy=1+.02*up,sx=1-.012*up)
R={}; REL=.50
ATT=[(0,R),(.06,dict(sy=.97,sx=1.02,by=2)),
     (.16,dict(grab=1,ga=-7,gx=8,ba=3,arrow=1,head=-1)),
     (.40,dict(grab=1,pull=1,ga=-8,gx=22,ba=1,arrow=1,brot=-4,bx=-4,head=-3,flx=-6,sy=1.02,sx=.99,by=-1)),
     (.495,dict(grab=1,pull=1,ga=-8,gx=22,ba=1,arrow=1,brot=-5,bx=-5,head=-3,flx=-6,sy=1.02,sx=.99,by=-1,ty=-1)),
     (.50,dict(grab=1,pull=1,ga=-8,gx=23,ba=2,arrow=0,brot=-2,bx=-1,head=-1,flx=-6)),
     (.56,dict(grab=1,pull=1.12,ga=-7,gx=24,ba=5,brot=2,bx=3,head=1,flx=-6)),
     (.70,dict(grab=1,pull=1.05,ga=-7,gx=20,ba=5,brot=1,bx=2,flx=-4)),
     (.90,dict(grab=0,pull=.3,ga=-7,gx=4,ba=6)),(1,R)]
def attack(t):
    p=keys(ATT,t)
    if t>=REL:                                                           # string is free again: straight, with a short twang
        p['grab_draw']=p.get('grab',0); u=(t-REL)/.22
        p['free']=1; p['sv']=10*math.exp(-u*5)*math.cos(u*22) if u<1.2 else 0
        q=keys(ATT,REL-.005); _,info=frame(dict(q,arrow=0)); p['ax'],p['ay']=info['T'][0]+4+q.get('bx',0),info['T'][1]; p['aang']=q.get('brot',0)*.3; p['fly']=min(1,(t-REL)/.20) if t<REL+.20 else -1
    return p
DIE=[(0,R),(.06,dict(ga=-14,ba=0,aa=-40,brot=-14,bx=-16,flash=.9,head=-10,sx=.94,sy=1.05)),(.2,dict(brot=-4,bx=-7,head=-3)),(.32,R),(.44,R),
     (.5,dict(ga=-18,ba=-4,aa=-50,brot=-18,bx=-12,flash=.9,head=-12)),
     (.70,dict(ga=-26,ba=-14,aa=-70,brot=-94,bx=120,bdy=-18,head=-14)),(.76,dict(ga=-24,ba=-12,aa=-64,brot=-88,bx=118,bdy=-8,head=-9)),
     (.9,dict(ga=-24,ba=-12,aa=-66,brot=-90,bx=118,bdy=-10,head=-11)),(1,dict(ga=-24,ba=-12,aa=-66,brot=-90,bx=118,bdy=-10,head=-11,fade=0))]
_frame=frame
def frame(p):
    if p.get('free'):                                                    # after release the near hand stays back but the string is not attached to it
        p=dict(p); 
        cv,info=_frame(dict(p,_free=1)); return cv,info
    return _frame(p)

N=32; S=480; CROP=(GX-250,GY-450,GX+430,GY+230)
font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24)
anims=((WM['name']+' · 대기',idle),('걷기',walk),('공격',attack),('피격, 쓰러짐',lambda t:keys(DIE,t)))
frames=[]
for i in range(N):
    t=i/N; row=Image.new('RGBA',(S*4,S+50),(38,26,22,255)); dr=ImageDraw.Draw(row)
    for j,(nm,fn) in enumerate(anims):
        p=fn(t); f=frame(p)[0].crop(CROP).resize((S,S),Image.LANCZOS); k=S/680
        sh=Image.new('RGBA',(S,S),(0,0,0,0)); down=p.get('brot',0)<-45
        gx=(GX-CROP[0]+p.get('bx',0)-(110 if down else 0))*k; gy=(GY-CROP[1])*k; w=(60 if not down else 110)*k
        ImageDraw.Draw(sh).ellipse([gx-w,gy-7,gx+w,gy+7],fill=(0,0,0,95))
        if p.get('fade',1)<1: sh.putalpha(sh.split()[3].point(lambda v:int(v*p.get('fade',1))))
        row.alpha_composite(sh,(j*S,46)); row.alpha_composite(f,(j*S,46)); dr.text((j*S+16,10),nm,font=font,fill=(240,225,190))
    frames.append(row.convert('RGB').resize((1600,int((S+50)*1600/(S*4))),Image.LANCZOS))
frames[0].save(f'bow_anim_{WID}.gif',save_all=True,append_images=frames[1:],duration=50,loop=0)
big=[]
for t in (0,.16,.30,.45,.52,.58):
    f=frame(attack(t) if t else idle(0))[0].crop((GX-190,GY-380,GX+330,GY+60)); b=Image.new('RGBA',f.size,(38,26,22,255)); b.alpha_composite(f); big.append(b.convert('RGB'))
o=Image.new('RGB',(520*3,440*2))
for n_,im in enumerate(big): o.paste(im,((n_%3)*520,(n_//3)*440))
o.save(f'chk_bow_{WID}.png'); print('ok')
