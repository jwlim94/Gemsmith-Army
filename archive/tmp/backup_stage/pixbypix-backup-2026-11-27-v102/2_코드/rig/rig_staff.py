# staff soldier: idle / walk / cast / hit+fall. Uses the pole-gripping arm part; the staff is attached to that hand.
import os, sys, json, math
WID=os.environ['WID']; WM=json.load(open('w_staffs.json'))[WID]
src=open('rig11.py').read(); ns={}; sys.argv=sys.argv[:1]; exec(compile(src[:src.index('def frame(')],'rig11','exec'),ns)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
K=ns['K']; A=ns['A']; IM=ns['IM']; put=ns['put']; CW,CH=ns['CW'],ns['CH']; GX,GY=ns['GX'],ns['GY']
import griparm
GRIP_SCALE=1.044; GRIP_ANCHOR=(10/176,10/118); SH=(22,-132); EXT=24; HV=(120*GRIP_SCALE*K+EXT,40*GRIP_SCALE*K); TILT0=8.6
g0=Image.open('/home/claude/soldier_base/arm_grip_pole.png'); IM['grip']=g0.resize((round(g0.width*GRIP_SCALE*K),round(g0.height*GRIP_SCALE*K)),Image.LANCZOS); GS_=griparm.setup(IM['grip']); IM['grip'],_anc=griparm.make(GS_,EXT,GRIP_ANCHOR); A['grip']=(_anc,SH)
_h=Image.new('RGBA',IM['grip'].size,(0,0,0,0)); _h.alpha_composite(GS_['hand'],(EXT,0)); IM['griphand']=_h; A['griphand']=(_anc,SH)
st=Image.open(f'w_staff_{WID}.png').convert('RGBA'); sc=WM['h']/st.height; IM['staff']=st.resize((round(st.width*sc),round(st.height*sc)),Image.LANCZOS)
H0=(GX+SH[0]+HV[0],GY+SH[1]+HV[1]); d0=(GY+1-H0[1])/math.cos(math.radians(TILT0))       # hand -> staff foot at rest (foot on the ground)
ANY=WM['bottom']-d0; A['staff']=((WM['fx'],ANY/WM['h']),(0,0)); ORB=ANY-(WM['top']+22)      # hand -> centre of the staff head
COL=tuple(WM['col']); LITE=tuple(int(v+(255-v)*.6) for v in COL)
def blob(cv,x,y,r,a):
    if a<=.02 or r<1: return
    t=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(t)
    d.ellipse([x-r,y-r,x+r,y+r],fill=COL+(int(150*a),)); t=t.filter(ImageFilter.GaussianBlur(r*.45)); d=ImageDraw.Draw(t)
    d.ellipse([x-r*.45,y-r*.45,x+r*.45,y+r*.45],fill=LITE+(int(255*a),)); cv.alpha_composite(t.filter(ImageFilter.GaussianBlur(1.2)))
def frame(p):
    g=lambda k,d=0:p.get(k,d); by=g('by'); cv=Image.new('RGBA',(CW,CH),(0,0,0,0)); hp=(GX+A['head'][1][0],GY+A['head'][1][1])
    cv.alpha_composite(put('footr',dx=g('frx'),dy=g('fry'))); cv.alpha_composite(put('footl',dx=g('flx'),dy=g('fly')))
    ga=g('ga'); cv.alpha_composite(put('grip',ga,dy=by*.5))          # far arm: behind the torso
    cv.alpha_composite(put('torso',g('lean')*.4,dy=by))
    r=math.radians(ga); hand=(GX+SH[0]+HV[0]*math.cos(r)-HV[1]*math.sin(r),GY+SH[1]+by*.5+HV[0]*math.sin(r)+HV[1]*math.cos(r))
    sa=g('st',TILT0); cv.alpha_composite(put('staff',sa,at=hand)); cv.alpha_composite(put('griphand',ga,dy=by*.5))
    cv.alpha_composite(put('head',g('head'),dy=by+g('hy'))); cv.alpha_composite(put('helmet',g('head'),dy=by+g('hy'),piv=hp))
    aa=g('aa',-6); cv.alpha_composite(put('arm',aa,dy=by)); cv.alpha_composite(put('sleeve',aa,dy=by))
    rs=math.radians(sa); orb=(hand[0]+ORB*math.sin(rs),hand[1]-ORB*math.cos(rs))
    blob(cv,orb[0],orb[1],26+30*g('fx'),g('fx'))
    sx,sy=g('sx',1),g('sy',1)
    if sx!=1 or sy!=1: cv=cv.transform(cv.size,Image.AFFINE,(1/sx,0,GX-GX/sx,0,1/sy,GY-GY/sy),resample=Image.BICUBIC)
    if g('brot') or g('bx') or g('bdy'): cv=cv.rotate(-g('brot'),resample=Image.BICUBIC,center=(GX,GY),translate=(g('bx'),g('bdy')))
    if g('pj')>0:                                         # the bolt leaves the staff head and flies at the enemy
        u=g('pj'); x0,y0=g('ox'),g('oy'); x1,y1=x0+380,y0+70; e=1-(1-u)**1.6
        for k_ in range(7)[::-1]: uu=max(0,e-k_*.04); blob(cv,x0+(x1-x0)*uu,y0+(y1-y0)*uu,(34-k_*3.6),(1-k_*.13)*min(1,(1-u)*5))
    if g('flash'):
        w=Image.new('RGBA',cv.size,(255,255,255,0)); w.putalpha(cv.split()[3].point(lambda v:int(v*g('flash')))); cv=Image.alpha_composite(cv,w)
    if g('fade',1)<1: cv.putalpha(cv.split()[3].point(lambda v:int(v*g('fade',1))))
    return cv
DEF=dict(fade=1,sx=1,sy=1,ga=0,st=TILT0,aa=-6)
ease=lambda t:t*t*(3-2*t)
def keys(Kf,t):
    for (t0,p0),(t1,p1) in zip(Kf,Kf[1:]):
        if t0<=t<=t1:
            u=ease((t-t0)/(t1-t0)) if t1>t0 else 0
            return {k:p0.get(k,DEF.get(k,0))+(p1.get(k,DEF.get(k,0))-p0.get(k,DEF.get(k,0)))*u for k in set(p0)|set(p1)}
    return dict(Kf[-1][1])
def idle(t):
    b=math.sin(t*math.tau); b2=math.sin(t*math.tau-.9)
    return dict(by=-1.6*b,hy=-1.6*b2,aa=-6+2.5*b2,head=.9*b2,sy=1+.012*b,sx=1-.008*b,fx=.16+.08*b)
def walk(t):
    s=math.sin(t*math.tau); c=math.cos(t*math.tau); up=abs(s)
    return dict(flx=9*s,fly=-max(0,c)*7,frx=-9*s,fry=-max(0,-c)*7,by=-up*3.5,hy=-abs(c)*1.5,ga=-7-5*up,st=TILT0+4*s,aa=-6-14*s,head=2.5*s,lean=4,brot=2*s,sy=1+.02*up,sx=1-.012*up,fx=.12)
R={}
ATT=[(0,R),(.10,dict(ga=3,st=7,sy=.96,sx=1.03,by=3,brot=-2,fx=.2)),
     (.28,dict(ga=-26,st=-8,brot=-8,bx=-7,head=-6,aa=-22,sy=1.04,sx=.97,by=-3,fx=.8)),
     (.38,dict(ga=-30,st=-12,brot=-9,bx=-8,head=-7,aa=-26,sy=1.05,sx=.97,by=-3,fx=1.15)),
     (.44,dict(ga=8,st=24,brot=10,bx=18,head=7,aa=14,frx=12,sy=.95,sx=1.05,by=3,fx=1.3)),
     (.52,dict(ga=9,st=27,brot=11,bx=20,head=8,aa=16,frx=12,sy=.95,sx=1.04,by=3,fx=.5)),
     (.64,dict(ga=9,st=27,brot=11,bx=20,head=8,aa=16,frx=12,by=3,fx=.2)),
     (.84,dict(ga=3,st=15,brot=5,bx=12,head=3,aa=4,frx=12,fx=.16)),(1,R)]
DIE=[(0,R),(.06,dict(ga=-10,st=2,aa=-40,brot=-14,bx=-16,flash=.9,head=-10,sx=.94,sy=1.05)),(.2,dict(brot=-4,bx=-7,head=-3)),(.32,R),(.44,R),
     (.5,dict(ga=-14,st=0,aa=-50,brot=-18,bx=-12,flash=.9,head=-12)),
     (.70,dict(ga=-24,st=-14,aa=-70,brot=-94,bx=120,bdy=-18,head=-14)),(.76,dict(ga=-22,st=-12,aa=-64,brot=-88,bx=118,bdy=-8,head=-9)),
     (.9,dict(ga=-22,st=-12,aa=-66,brot=-90,bx=118,bdy=-10,head=-11)),(1,dict(ga=-22,st=-12,aa=-66,brot=-90,bx=118,bdy=-10,head=-11,fade=0))]
FIRE=.44
def attack(t):
    p=keys(ATT,t)
    if t>=FIRE:
        q=keys(ATT,FIRE); r=math.radians(q['ga']); hx=GX+SH[0]+HV[0]*math.cos(r)-HV[1]*math.sin(r); hy=GY+SH[1]+HV[0]*math.sin(r)+HV[1]*math.cos(r); rs=math.radians(q['st'])
        ox,oy=hx+ORB*math.sin(rs),hy-ORB*math.cos(rs); br=math.radians(q.get('brot',0)); dx,dy=ox-GX,oy-GY
        p['ox']=GX+dx*math.cos(br)-dy*math.sin(br)+q.get('bx',0); p['oy']=GY+dx*math.sin(br)+dy*math.cos(br); p['pj']=min(1,(t-FIRE)/.40)
    return p
N=32; S=480; CROP=(GX-250,GY-480,GX+450,GY+220)
font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24)
anims=((WM['name']+' · 대기',idle),('걷기',walk),('공격',attack),('피격, 쓰러짐',lambda t:keys(DIE,t)))
frames=[]
for i in range(N):
    t=i/N; row=Image.new('RGBA',(S*4,S+50),(38,26,22,255)); dr=ImageDraw.Draw(row)
    for j,(nm,fn) in enumerate(anims):
        p=fn(t); f=frame(p).crop(CROP).resize((S,S),Image.LANCZOS); k=S/700
        sh=Image.new('RGBA',(S,S),(0,0,0,0)); down=p.get('brot',0)<-45
        gx=(GX-CROP[0]+p.get('bx',0)-(110 if down else 0))*k; gy=(GY-CROP[1])*k; w=(60 if not down else 110)*k
        ImageDraw.Draw(sh).ellipse([gx-w,gy-7,gx+w,gy+7],fill=(0,0,0,95))
        if p.get('fade',1)<1: sh.putalpha(sh.split()[3].point(lambda v:int(v*p.get('fade',1))))
        row.alpha_composite(sh,(j*S,46)); row.alpha_composite(f,(j*S,46)); dr.text((j*S+16,10),nm,font=font,fill=(240,225,190))
    frames.append(row.convert('RGB').resize((1600,int((S+50)*1600/(S*4))),Image.LANCZOS))
frames[0].save(f'staff_anim_{WID}.gif',save_all=True,append_images=frames[1:],duration=50,loop=0)
pick=[0,8,12,14,16,20,26]; o=Image.new('RGB',(frames[0].width,frames[0].height*len(pick)))
for n_,i in enumerate(pick): o.paste(frames[i],(0,n_*frames[0].height))
o.save(f'chk_st_{WID}.png'); print('ok')
