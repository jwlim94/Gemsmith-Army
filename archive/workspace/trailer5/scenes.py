# pixbypix story cut — 45 s, 12 shots. Backgrounds: ink+watercolour panels; everything alive on top is ours (soldiers, gems, weapons, enemies).
import math, functools, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageEnhance
from scipy import ndimage as ndi
W,H,FPS=1280,720,30; BAR=54; INK=(236,224,200)
SER=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc',s,index=1)
THIN=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-ExtraLight.otf',s)
E=lambda t:(lambda x:x*x*(3-2*x))(max(0.,min(1.,t)))
def fio(t,t0,t1,fi=.7,fo=.6): return E((t-t0)/fi)*(1-E((t-(t1-fo))/fo))
U='/mnt/user-data/uploads/'; L=lambda p:Image.open(p).convert('RGB')
WB=L(U+'1fd9d9cb-image.jpg'); CR=L(U+'f0140bc0-image.jpg'); TOP=L(U+'57850470-image.jpg'); END=L(U+'58742f25-image.jpg'); MAP=L(U+'ea9bc18f-image.jpg')
BGB=L(U+'1352e66b-image.jpg').crop((10,195,1010,830)); VEIN=L('/home/claude/mapnew/diamond_vein_overlay.png')
def view(src,box,dark=1.0):
    cx,cy,w=box; h=w*H/W; cx=min(max(cx,w/2),src.width-w/2); cy=min(max(cy,h/2),src.height-h/2)
    im=src.resize((W,H),Image.BICUBIC,box=(cx-w/2,cy-h/2,cx+w/2,cy+h/2))
    if dark!=1: im=ImageEnhance.Brightness(im).enhance(dark)
    return im.convert('RGBA'),(cx,cy,w,h)
def tf(bx,p): cx,cy,w,h=bx; return ((p[0]-(cx-w/2))/w*W,(p[1]-(cy-h/2))/h*H)
lerp=lambda a,b,u:tuple(x+(y-x)*u for x,y in zip(a,b))
yy,xx=np.mgrid[0:H,0:W]; _r=np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2)); VIG=Image.fromarray((np.clip(1.06-_r**2.4*.55,0,1)*255).astype(np.uint8))
_gy=np.clip((np.arange(H)-(H-BAR-170))/140,0,1)**1.3; SHADE=Image.fromarray(np.repeat((_gy*200).astype(np.uint8)[:,None],W,1))
_rng=np.random.default_rng(5); GRAIN=[Image.fromarray((128+_rng.standard_normal((H//2,W//2))*7).clip(0,255).astype(np.uint8)).resize((W,H),Image.BILINEAR) for _ in range(6)]
def tracked(d,xy,s,font,fill,track):
    w=sum(d.textlength(c,font=font) for c in s)+track*(len(s)-1); x=xy[0]-w/2
    for c in s: d.text((x,xy[1]),c,font=font,fill=fill,anchor='lm'); x+=d.textlength(c,font=font)+track
def finish(im,f,cap=None,a=1,fade=1.0,shade=True):
    if shade and cap and a>0: im.paste((0,0,0),(0,0),SHADE.point(lambda v:int(v*min(1,a*1.5))))
    if cap and a>.01:
        t=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(t); tracked(d,(W/2+2,H-BAR-50+2),cap,SER(34),(0,0,0,200),4); t=t.filter(ImageFilter.GaussianBlur(3)); d=ImageDraw.Draw(t)
        tracked(d,(W/2,H-BAR-50),cap,SER(34),INK+(255,),4); t.putalpha(t.split()[3].point(lambda v:int(v*a))); im.alpha_composite(t)
    im=im.convert('RGB'); im=ImageChops.multiply(im,Image.merge('RGB',(VIG,)*3)); im=Image.blend(im,ImageChops.overlay(im,Image.merge('RGB',(GRAIN[f%6],)*3)),.4)
    if fade<1: im=Image.blend(Image.new('RGB',(W,H),(0,0,0)),im,max(0,fade))
    d=ImageDraw.Draw(im); d.rectangle([0,0,W,BAR],fill=(0,0,0)); d.rectangle([0,H-BAR,W,H],fill=(0,0,0)); return im
@functools.lru_cache(maxsize=None)
def glow(col,r,a):
    t=Image.new('RGBA',(r*4,r*4),(0,0,0,0)); ImageDraw.Draw(t).ellipse([r,r,r*3,r*3],fill=tuple(col)+(int(255*a),)); return t.filter(ImageFilter.GaussianBlur(r*.5))
def put(im,sp,cx,cy,a=1):
    if a<=0: return
    if a<1: sp=sp.copy(); sp.putalpha(sp.split()[3].point(lambda v:int(v*a)))
    im.alpha_composite(sp,(int(cx-sp.width/2),int(cy-sp.height/2)))
def white(sp,k):
    w=Image.new('RGBA',sp.size,(255,255,255,0)); w.putalpha(sp.split()[3].point(lambda v:int(v*k))); o=sp.copy(); o.alpha_composite(w); return o
@functools.lru_cache(maxsize=None)
def spr(name,sc):
    im=Image.open(f'/home/claude/trailer5/spr/{name}.png').convert('RGBA'); return im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
def soldier(im,kind,anim,t,x,y,sc=1.1,a=1,loop=1.6,flash=0,cold=0):
    i=int((t%loop)/loop*32)%32 if anim!='unarmed' else 0; s=spr('unarmed' if anim=='unarmed' else f'{kind}_{anim}_{i:02d}',sc)
    if cold>0:
        ar=np.asarray(s).astype(np.float32); lum=ar[...,:3].mean(2,keepdims=True); c=lum*np.array([.55,.80,1.0])+np.array([20,40,60]); ar[...,:3]=ar[...,:3]*(1-cold)+c*cold; ar[...,3]*=(1-.25*cold); s=Image.fromarray(ar.clip(0,255).astype(np.uint8),'RGBA')
    if flash>0: s=white(s,flash)
    if a<1: s=s.copy(); s.putalpha(s.split()[3].point(lambda v:int(v*a)))
    im.alpha_composite(s,(int(x-260*sc),int(y-480*sc)))
def shadow(im,x,y,w,a=.35):
    t=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(t).ellipse([x-w,y-w*.16,x+w,y+w*.16],fill=(0,0,0,int(255*a))); im.alpha_composite(t.filter(ImageFilter.GaussianBlur(4)))
def cut(path,x,y):
    s=Image.open(path).convert('RGB'); a=np.asarray(s).astype(int); bg=a[8:40,8:40].reshape(-1,3).mean(0); d=np.abs(a-bg).sum(2)
    lab,n=ndi.label(d<26); m=ndi.binary_fill_holes(lab!=lab[5,5]); m=ndi.binary_opening(m,structure=np.ones((23,1),bool)); lab,n=ndi.label(m); k=lab[y,x]; mm=lab==k; ys,xs=np.where(mm)
    o=s.convert('RGBA'); o.putalpha(Image.fromarray((mm*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))); return o.crop((xs.min()-2,ys.min()-2,xs.max()+3,ys.max()+3))
G_=U+'db390eb5-image.jpg'; B_=U+'45bf46f8-image.jpg'
ENR=dict(hexa=cut(G_,160,190),ball=cut(G_,420,500),turtle=cut(G_,170,560),wall=cut(B_,530,300))
@functools.lru_cache(maxsize=None)
def enemy(name,h,sx=1.0,sy=1.0):
    e=ENR[name]; s=h/e.height; return e.resize((max(1,int(e.width*s*sx)),max(1,int(h*sy))),Image.LANCZOS)
def gem(name,size): return Image.open(f'/home/claude/forge/g/{name}.png').convert('RGBA').resize((size,size),Image.LANCZOS)
RUBY=(226,50,74); DIA=(190,225,255)
# 1 — darkness, one lantern (3 s)
def s1(f):
    t=f/FPS; fl=.9+.1*math.sin(t*9)+.05*math.sin(t*23); im,bx=view(WB,lerp((230,330,560),(250,340,520),E(t/3)),dark=.55*E(t/1.6)*fl)
    return finish(im,f,'눈을 떴을 때, 빛은 없었다.',fio(t,.4,2.9),fade=1-E((t-2.6)/.4))
# 2 — the tower (4 s)
def s2(f):
    t=f/FPS; im,bx=view(MAP,lerp((512,650,700),(512,300,700),E(t/4)),dark=.82)
    return finish(im,f,'나는 세공사다. 보석으로 된 탑의 맨 밑바닥에 갇혔다.',fio(t,.3,3.8),fade=E(t/.5)*(1-E((t-3.6)/.4)))
# 3 — cracking the geode (4 s)
G3=gem('ruby_epic',170)
def s3(f):
    t=f/FPS; im,bx=view(WB,lerp((512,505,1000),(480,505,880),E(t/4)),dark=.9); p=tf(bx,(335,505)); q=tf(bx,(715,505))
    k=(t-1.1)/.35
    if k>0:
        s=1+.5*math.sin(min(1,k)*math.pi)*(1-.3*min(1,k)); pul=.75+.25*math.sin(t*4)
        put(im,glow(RUBY,150,.75),p[0],p[1],min(1,k)*pul); put(im,G3.resize((int(170*s),int(170*s)),Image.BILINEAR),p[0],p[1]-6*math.sin(t*2.2),min(1,k*2))
        put(im,glow(RUBY,90,.35),q[0],q[1],min(1,k)*.6)
    fl=max(0,1-abs(t-1.1)/.16)
    if fl>0: im=Image.blend(im,Image.new('RGBA',(W,H),(255,244,230,255)),fl*.75)
    return finish(im,f,'가진 것은 망치 하나.',fio(t,.2,3.8),fade=E(t/.4)*(1-E((t-3.6)/.4)))
# 4 — gems into the frame, a sword comes out (4 s)
WOOD=WB.crop((60,262,960,768)).resize((W//8,H//8),Image.BICUBIC).filter(ImageFilter.GaussianBlur(9)).resize((W,H),Image.BICUBIC); WOOD=ImageEnhance.Brightness(WOOD).enhance(.38).convert('RGBA')
CELLS=[(1,0,'b'),(1,1,'b'),(1,2,'b'),(1,3,'b'),(0,4,'g'),(1,4,'g'),(2,4,'g'),(1,5,'h')]; EDGE=dict(b=(120,130,150),g=(190,150,74),h=(140,94,60))
G4=gem('ruby_rare',62); SWD=Image.open('/home/claude/rig/w_sword_short.png').convert('RGBA'); SWD=SWD.resize((int(SWD.width*460/SWD.height),460),Image.LANCZOS)
def s4(f):
    t=f/FPS; im=WOOD.copy(); d=ImageDraw.Draw(im); ox,oy,c=330,170,70
    for cx_,cy_,p in CELLS:
        x,y=ox+cx_*c,oy+cy_*c; d.rounded_rectangle([x,y,x+c-6,y+c-6],radius=10,fill=(18,14,14,255),outline=EDGE[p]+(255,),width=4)
    for n,(cx_,cy_,p) in enumerate(CELLS):
        k=(t-.35-n*.22)/.22
        if k<=0: continue
        x,y=ox+cx_*c+(c-6)/2,oy+cy_*c+(c-6)/2; s=1+.45*math.sin(min(1,k)*math.pi) if k<1 else 1; dy=-40*(1-E(k))
        put(im,glow(RUBY,44,.5),x,y,min(1,k)); put(im,G4.resize((int(62*s),int(62*s)),Image.BILINEAR),x,y+dy,min(1,k*2))
    r=E((t-2.35)/.7)
    if r>0:
        put(im,glow(RUBY,260,.5),880,H/2-20,r); sw=SWD.copy(); al=np.asarray(sw.split()[3]).copy(); al[:int(sw.height*(1-r))]=0; sw.putalpha(Image.fromarray(al)); put(im,sw,880,H/2-20)
        ar=Image.new('RGBA',(W,H),(0,0,0,0)); da=ImageDraw.Draw(ar); da.line([(600,H/2-20),(700,H/2-20)],fill=INK+(int(200*r),),width=3); da.polygon([(700,H/2-32),(722,H/2-20),(700,H/2-8)],fill=INK+(int(200*r),)); im.alpha_composite(ar)
    return finish(im,f,'캐낸 것을 틀에 끼운다.',fio(t,.2,3.8),fade=E(t/.4)*(1-E((t-3.6)/.4)))
# 5 — someone asleep in the crystal (4 s)
def s5(f):
    t=f/FPS; im,bx=view(CR,lerp((512,520,1024),(512,540,900),E(t/4)),dark=.95); p=tf(bx,(512,740)); sc=.74*1024/bx[2]; wake=E((t-2.3)/.5)
    put(im,glow((150,210,255),170,.35),p[0],p[1]-150,(1-wake)*(.7+.3*math.sin(t*2)))
    soldier(im,'','unarmed',0,p[0]+6,p[1]+8*wake,sc*(1+.06*wake),a=.72+.28*wake,cold=1-wake)
    if 1.5<t<2.6:                                          # cracks spread over the crystal face
        k=E((t-1.5)/.8); cl=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(cl); rng=np.random.default_rng(7); c0=tf(bx,(512,520))
        for j in range(7):
            ang=rng.uniform(0,6.28); x,y=c0; pts=[(x,y)]
            for s_ in range(5): ang+=rng.uniform(-.7,.7); x+=math.cos(ang)*46*k; y+=math.sin(ang)*46*k; pts.append((x,y))
            d.line(pts,fill=(255,255,255,int(235*(1-E((t-2.3)/.3)))),width=3,joint='curve')
        im.alpha_composite(cl)
    fl=max(0,1-abs(t-2.3)/.2)
    if fl>0: im=Image.blend(im,Image.new('RGBA',(W,H),(235,246,255,255)),fl*.8)
    return finish(im,f,'수정 속에 누군가 잠들어 있었다.',fio(t,.2,3.8),fade=E(t/.4)*(1-E((t-3.6)/.4)))
def stage(dark=.86,z=0):
    im,bx=view(BGB,(500,330,1000-z),dark=dark); return im
GY=612
# 6 — arming them one by one (4 s)
def s6(f):
    t=f/FPS; im=stage(z=40*E(t/4))
    for n,(kind,x) in enumerate((('bow',380),('staff',640),('swordr',900))):
        k=(t-.3-n*.8)/.5
        if k<=0: continue
        shadow(im,x,GY,70,.3*min(1,k)); fl=max(0,1-abs(k-.5)*2.4)
        if fl>0: put(im,glow((255,236,200),130,.6),x,GY-110,fl)
        soldier(im,kind,'idle',t,x,GY,.78,a=min(1,k*1.6),flash=fl*.7)
    return finish(im,f,'하나씩 깨워, 내가 만든 것을 쥐여 주었다.',fio(t,.2,3.8),fade=E(t/.4)*(1-E((t-3.6)/.4)))
# 7 — every floor has its own keepers (3 s)
def s7(f):
    t=f/FPS; im,bx=view(VEIN,lerp((330,740,640),(700,300,640),E(t/3)),dark=.95)
    return finish(im,f,'층마다 지키는 것이 달랐다.',fio(t,.2,2.8),fade=E(t/.4)*(1-E((t-2.6)/.4)))
ARMY=(('bow',170,.0),('staff',310,.55),('swordr',450,.25))
def army(im,t,anim='att'):
    for kind,x,off in ARMY: shadow(im,x,GY,48); soldier(im,kind,anim,t+off*1.6,x,GY,.62)
def burst(im,x,y,k,col=(255,255,255)):
    if not 0<k<1: return
    l=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(l); r=20+70*k; a=int(255*(1-k))
    d.ellipse([x-r,y-r,x+r,y+r],outline=col+(a,),width=5)
    for j in range(8): an=j*math.pi/4+.3; d.line([(x+math.cos(an)*r*.5,y+math.sin(an)*r*.5),(x+math.cos(an)*r*1.25,y+math.sin(an)*r*1.25)],fill=col+(a,),width=4)
    im.alpha_composite(l)
# 8 — clash (5 s)
FOES=(('hexa',760,112,1.9),('ball',900,98,3.2),('turtle',1050,104,4.4))
def s8(f):
    t=f/FPS; im=stage(dark=.84)
    for name,x,h,die in FOES:
        k=(t-die)/.45; hop=abs(math.sin(t*3.2+x))*10; adv=min(t,die)*-16
        hit=max([0]+[1-abs(t-ht)/.09 for ht in np.arange(.7,die+.01,.55)])
        if k>=1: continue
        sx,sy=(1+.5*E(k),1-.6*E(k)) if k>0 else (1,1); e=enemy(name,h,round(sx,2),round(sy,2)); e=white(e,max(0,hit)*.85) if hit>0 else e
        shadow(im,x+adv,GY,h*.42,.3*(1-max(0,k))); put(im,e,x+adv,GY-e.height/2-(hop if k<=0 else 0),1-max(0,k))
        for ht in np.arange(.7,die+.01,.55): burst(im,x+adv-10,GY-h*.5,(t-ht)/.22,(255,250,230))
    army(im,t)
    return finish(im,f,'부딪히고,',fio(t,.2,4.8),fade=E(t/.35)*(1-E((t-4.6)/.4)))
# 9 — read the guardian, re-forge, break it (5.5 s)
def _sw(p,h=330):
    im=Image.open(p).convert('RGBA'); return im.resize((int(im.width*h/im.height),h),Image.LANCZOS).rotate(-90,expand=True)
SW_R=_sw('/home/claude/rig/w_sword_long.png'); SW_D=_sw('/home/claude/rig/w_sword_longd.png'); G9a=gem('ruby_epic',84); G9b=gem('diamond_epic',84)
T_BOUNCE,T_SWAP,T_BREAK=1.0,2.75,4.25
def s9(f):
    t=f/FPS; im=stage(dark=.80); bx_=1010+260*(1-E(t/.5)); brk=t-T_BREAK
    sh=math.sin(t*60)*7*max(0,1-abs(brk-.12)/.3) if brk>0 else 0; b=enemy('wall',310); fl=max(0,1-abs(brk)/.15) if brk>-.15 else 0
    if brk>.3: b=b.rotate(-5*E((brk-.3)/.4),resample=Image.BICUBIC,expand=True)          # staggered
    shadow(im,bx_,GY,150); put(im,white(b,fl*.9) if fl>0 else b,bx_+sh,GY-b.height/2)
    if brk<0:                                               # the shield holds; the ruby blade rings off it
        k=max(0,1-abs(t-T_BOUNCE)/.3); l=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(l); R=(215,235)
        d.ellipse([bx_-R[0],GY-170-R[1],bx_+R[0],GY-170+R[1]],fill=DIA+(int(30+90*k),),outline=(235,246,255,int(140+115*k)),width=5+int(4*k)); im.alpha_composite(l.filter(ImageFilter.GaussianBlur(1.5)))
        burst(im,bx_-205,GY-150,(t-T_BOUNCE)/.35,(190,225,255)); burst(im,bx_-205,GY-150,(t-T_BOUNCE-.08)/.45,(255,255,255))
    else:
        k=brk/.7
        if k<1:
            l=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(l); rng=np.random.default_rng(3)
            for j in range(26):
                an=rng.uniform(0,6.28); r0=rng.uniform(120,230); r=r0+280*k; x,y=bx_+math.cos(an)*r,GY-170+math.sin(an)*r*1.05+150*k*k; s_=rng.uniform(8,22)
                d.polygon([(x,y-s_),(x+s_*.7,y),(x,y+s_),(x-s_*.7,y)],fill=(225,242,255,int(240*(1-k))))
            im.alpha_composite(l)
        burst(im,bx_-10,GY-185,brk/.4,(255,255,255)); burst(im,bx_-10,GY-185,(brk-.1)/.5,(200,230,255))
    # the army: strike, stop and wait while the smith works, strike again
    for kind,x,off in (('bow',170,-.15),('staff',310,-.3),('sword',450,0)):
        shadow(im,x,GY,48)
        if t<1.55: anim,tt=('att',t-.35+off)
        elif t<T_BREAK-.65: anim,tt=('idle',t)
        else: anim,tt=('att',t-(T_BREAK-.65)+off*.5)
        if kind=='sword':
            swapped=t>=T_SWAP; fl_s=max(0,1-abs(t-T_SWAP)/.22)
            if fl_s>0: put(im,glow((255,255,255),110,.7),x+60,GY-110,fl_s)
            soldier(im,'swordd' if swapped else 'swordr',anim,max(0,tt),x,GY,.62,flash=fl_s*.8)
        else: soldier(im,kind,anim,max(0,tt),x,GY,.62)
    a=fio(t,1.45,3.55,.3,.3)                                  # the smith's answer
    if a>0:
        c=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(c); x0,y0,x1,y1=360,92,920,316
        d.rounded_rectangle([x0+5,y0+7,x1+5,y1+7],radius=16,fill=(0,0,0,110)); d.rounded_rectangle([x0,y0,x1,y1],radius=16,fill=(236,220,184,250),outline=(58,38,26,255),width=3)
        u=E((t-(T_SWAP-.45))/.5); put(c,SW_R,640,152,1-u); put(c,SW_D,640,152,u)
        put(c,G9a,470-70*u,246,1-u); gx=770-180*u; put(c,G9b,gx,246,.35+.65*u)
        tx=Image.new('RGBA',(W,H),(0,0,0,0)); d2=ImageDraw.Draw(tx)
        if u<.98: tracked(d2,(560,250),'힘',SER(30),(176,40,36,255),4); tx.putalpha(tx.split()[3].point(lambda v:int(v*(1-u)))); c.alpha_composite(tx)
        tx=Image.new('RGBA',(W,H),(0,0,0,0)); d2=ImageDraw.Draw(tx); tracked(d2,(gx+100,250),'뚫음',SER(30),(40,80,130,255),4); tx.putalpha(tx.split()[3].point(lambda v:int(v*(.35+.65*u)))); c.alpha_composite(tx)
        c.putalpha(c.split()[3].point(lambda v:int(v*a))); im.alpha_composite(c)
    return finish(im,f,'보고, 다시 벼렸다.',fio(t,.2,5.3),fade=E(t/.35)*(1-E((t-5.1)/.4)))
# 10 — the summit (4 s)
def s10(f):
    t=f/FPS; im,bx=view(TOP,lerp((512,520,980),(512,500,620),E(t/4)),dark=.92); pul=.5+.5*math.sin(t*3.0)
    for ex in (500,538): p=tf(bx,(ex,512)); put(im,glow((255,255,255),int(14*1024/bx[2]),.9),p[0],p[1],.35+.65*pul*E(t/2))
    return finish(im,f,'꼭대기에, 우리를 가둔 것이 있었다.',fio(t,.3,3.8),fade=E(t/.5)*(1-E((t-3.6)/.4)))
# 11 — the gate opens: the tower was not the only one (4 s)
TINY={k:spr(f'{k}_idle_00',.16) for k in ('swordr','staff','bow')}
def s11(f):
    t=f/FPS; im,bx=view(END,lerp((512,600,860),(512,588,1024),E(t/4))); sc=1024/bx[2]
    for gx,gy,dx,ph in ((318,655,1,0),(700,655,-1,.4)):
        for j in range(5):
            u=((t*.16+j*.2+ph)%1); p=tf(bx,(gx+dx*u*70,gy+u*34)); s=TINY[('swordr','staff','bow')[j%3]]; s=s if dx>0 else s.transpose(Image.FLIP_LEFT_RIGHT)
            a=min(1,u*5)*min(1,(1-u)*4)*E(t/1.2); im.alpha_composite(Image.merge('RGBA',(*ImageEnhance.Brightness(s.convert('RGB')).enhance(.7).split(),s.split()[3].point(lambda v:int(v*a)))),(int(p[0]-41*1),int(p[1]-77)))
    for kind,x in (('bow',520),('staff',640),('swordd',760)): shadow(im,x,640,40,.3); soldier(im,kind,'idle',t,x,640,.5)
    return finish(im,f,'문이 열렸을 때 알았다. 탑은 하나가 아니었다.',fio(t,.3,3.8),fade=E(t/.5)*(1-E((t-3.6)/.4)))
# 12 — title (2 s)
G12=gem('ruby_legend',66)
def s12(f):
    t=f/FPS; im=Image.new('RGBA',(W,H),(8,6,6,255)); a=E((t-.1)/.6)
    put(im,glow(RUBY,130,.55),W/2,250,a); put(im,G12,W/2,250,a)
    l=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(l); tracked(d,(W/2,372),'pixbypix',THIN(92),INK+(255,),22); d.line([(W/2-70,442),(W/2+70,442)],fill=INK+(120,),width=1); tracked(d,(W/2,484),'캐고, 벼리고, 오른다',SER(26),(204,190,164,255),9)
    l.putalpha(l.split()[3].point(lambda v:int(v*E((t-.3)/.6)))); im.alpha_composite(l)
    return finish(im,f,fade=E(t/.4)*(1-E((t-1.7)/.3)),shade=False)
# 3b — every kind of stone, and what cutting does to it (3 s)
GEMS8=['ruby','topaz','amethyst','diamond','emerald','amber','sapphire','turquoise']; TIERS4=['common','rare','epic','legend']
GCOL=dict(ruby=(226,50,74),topaz=(255,218,48),amethyst=(162,92,224),diamond=(214,236,255),emerald=(44,190,112),amber=(240,116,32),sapphire=(54,114,236),turquoise=(52,206,200))
GI8={(g,t_):gem(f'{g}_{t_}',118) for g in GEMS8 for t_ in TIERS4}
WORD=dict(ruby='힘',topaz='빠름',amethyst='급소',diamond='뚫음',emerald='흡수',amber='불',sapphire='얼음',turquoise='제압')
def s3b(f):
    t=f/FPS; im=WOOD.copy(); y=H/2-34
    for c,g in enumerate(GEMS8):
        x=150+c*140; k=(t-.15-c*.07)/.22
        if k<=0: continue
        tier=0; fl=0
        for n,tw in enumerate((1.05,1.55,2.05)):
            kk=(t-tw-c*.045)/.16
            if kk>0: tier=n+1; fl=max(fl,1-kk) if kk<1 else fl
        s_=1+.4*math.sin(min(1,k)*math.pi) if k<1 else 1+.22*fl; pul=.8+.2*math.sin(t*5+c)
        if tier>=1: put(im,glow(GCOL[g],[0,62,84,112][tier],[0,.32,.55,.8][tier]),x,y,pul)
        gi=GI8[(g,TIERS4[tier])]; n_=int(118*s_); gi=gi.resize((n_,n_),Image.BILINEAR) if n_!=118 else gi
        put(im,white(gi,fl*.8) if fl>0 else gi,x,y-10*math.sin(min(1,k)*math.pi)*(k<1),min(1,k*2))
    tl=Image.new('RGBA',(W,H),(0,0,0,0)); dl=ImageDraw.Draw(tl)
    for c,g in enumerate(GEMS8):
        a_=E((t-.45-c*.07)/.35)
        if a_>0: tracked(dl,(150+c*140,y+104),WORD[g],SER(25),tuple(int(v+(236-v)*.45) for v in GCOL[g])+(int(235*a_),),3)
    im.alpha_composite(tl)
    return finish(im,f,'돌마다 결이 달랐다. 깎을수록, 빛났다.',fio(t,.2,2.85,.5,.45),fade=E(t/.35)*(1-E((t-2.7)/.3)))
def sp(fn,orig,new): return lambda f:fn(int(f*orig/new))
SCENES=[('s01',sp(s1,3,2.5),2.5),('s02',sp(s2,4,3.5),3.5),('s03',sp(s3,4,3.5),3.5),('s03b',s3b,3),('s04',s4,4),('s05',sp(s5,4,3.5),3.5),('s06',sp(s6,4,3.5),3.5),('s07',sp(s7,3,2.5),2.5),('s08',sp(s8,5,4.5),4.5),('s09',s9,5.5),('s10',sp(s10,4,3.5),3.5),('s11',sp(s11,4,3.5),3.5),('s12',s12,2)]
