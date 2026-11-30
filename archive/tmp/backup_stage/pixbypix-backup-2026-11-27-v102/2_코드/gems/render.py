import numpy as np, math, random
from PIL import Image, ImageDraw, ImageFilter
F=320; SS=4; W=F*SS; G=200*SS; OFF=60*SS; U=G/100
def px(p): return (OFF+p[0]*U, OFF+p[1]*U)
def octa(a,b,c): return [(a+c,a),(b-c,a),(b,a+c),(b,b-c),(b-c,b),(a+c,b),(a,b-c),(a,a+c)]
def hexc(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
def ramp(stops):
    def f(v):
        v=min(1,max(0,v))
        for (a,ca),(b,cb) in zip(stops,stops[1:]):
            if v<=b: t=(v-a)/(b-a) if b>a else 0; return hexc(ca)*(1-t)+hexc(cb)*t
        return hexc(stops[-1][1])
    return f
def mask_poly(pts,blur=0):
    m=Image.new('L',(W,W),0); ImageDraw.Draw(m).polygon([px(p) for p in pts],fill=255)
    if blur: m=m.filter(ImageFilter.GaussianBlur(blur*U))
    return np.asarray(m,float)/255
def line_mask(pts,width,blur=0,closed=False):
    m=Image.new('L',(W,W),0); d=ImageDraw.Draw(m); q=[px(p) for p in pts]
    if closed: q=q+[q[0]]
    d.line(q,fill=255,width=max(1,int(width*U)),joint='curve')
    if blur: m=m.filter(ImageFilter.GaussianBlur(blur*U))
    return np.asarray(m,float)/255
yy,xx=np.mgrid[0:W,0:W].astype(float)
def radial(c,r):
    cx,cy=px(c); d=np.sqrt((xx-cx)**2+(yy-cy)**2)/(r*U); return np.clip(1-d,0,1)**2
def save(rgb,a,name):
    out=np.dstack([np.clip(rgb,0,255),np.clip(a,0,1)*255]).astype('uint8')
    Image.fromarray(out,'RGBA').resize((F,F),Image.LANCZOS).save(name)
NORM=[(0,-1),(.707,-.707),(1,0),(.707,.707),(0,1),(-.707,.707),(-1,0),(-.707,-.707)]
def lit(i,L):
    n=NORM[i]; l=math.hypot(*L); return .5+.5*(n[0]*L[0]+n[1]*L[1])/l

# ---------- Style A: crystal ----------
A={'common':dict(r=[(0,'#1e070b'),(.5,'#641a28'),(1,'#a04654')],edge=.06,spec=.0,core=0,rim=.18,halo=0,cloud=.5),
   'rare':dict(r=[(0,'#26000a'),(.45,'#9c0a24'),(.8,'#ea2c4c'),(1,'#ff9aa8')],edge=.14,spec=.2,core=0,rim=.5,halo=.12,cloud=0),
   'epic':dict(r=[(0,'#2c000a'),(.4,'#c00a2c'),(.75,'#ff3c5c'),(1,'#ffc6ce')],edge=.2,spec=.3,core=.3,rim=.7,halo=.42,cloud=0),
   'legend':dict(r=[(0,'#46000e'),(.35,'#e40c36'),(.7,'#ff5e78'),(1,'#fff2f4')],edge=.28,spec=.42,core=.65,rim=.95,halo=.8,cloud=0)}
def styleA(tier):
    t=A[tier]; R=ramp(t['r'])
    O=octa(0,100,13); M=octa(13,87,9); T=octa(27,73,5)
    rgb=np.zeros((W,W,3))
    def facet(P,Q,i,v):
        pts=[P[i],P[(i+1)%8],Q[(i+1)%8],Q[i]]
        m=mask_poly(pts)
        # gradient from outer edge to inner edge
        ox,oy=px(((P[i][0]+P[(i+1)%8][0])/2,(P[i][1]+P[(i+1)%8][1])/2)); ix,iy=px(((Q[i][0]+Q[(i+1)%8][0])/2,(Q[i][1]+Q[(i+1)%8][1])/2))
        dx,dy=ix-ox,iy-oy; L2=dx*dx+dy*dy
        tt=np.clip(((xx-ox)*dx+(yy-oy)*dy)/L2,0,1)
        c0=R(v-.09); c1=R(v+.09)
        col=c0[None,None,:]*(1-tt[...,None])+c1[None,None,:]*tt[...,None]
        rgb[:]=rgb*(1-m[...,None])+col*m[...,None]
    for i in range(8): facet(O,M,i,.12+.62*lit(i,(-.6,-.8)))
    for i in range(8): facet(M,T,i,.2+.66*lit(i,(.25,-1)))
    m=mask_poly(T); tx=np.clip(((xx-px((27,27))[0])+(yy-px((27,27))[1]))/(2*46*U),0,1)
    c0=R(.66); c1=R(.36); col=c0[None,None,:]*(1-tx[...,None])+c1[None,None,:]*tx[...,None]
    rgb[:]=rgb*(1-m[...,None])+col*m[...,None]
    # facet edges
    e=np.zeros((W,W))
    for P in (M,T): e=np.maximum(e,line_mask(P,.5,closed=True))
    for i in range(8):
        e=np.maximum(e,line_mask([O[i],M[i]],.45)); e=np.maximum(e,line_mask([M[i],T[i]],.45))
    rgb+= e[...,None]*255*t['edge']
    # specular streaks on table
    if t['spec']:
        s=mask_poly([(27,32),(27,27),(50,27),(31,50),(27,50)],blur=1.2)*mask_poly(T)
        s+= .6*mask_poly([(58,27),(64,27),(27,66),(27,60)],blur=1)*mask_poly(T)
        rgb+= s[...,None]*255*t['spec']
    if t['core']: rgb+= radial((50,50),44)[...,None]*np.array([255,130,140])*t['core']
    if t['cloud']:
        rnd=np.random.default_rng(3).random((W//16,W//16)); n=np.asarray(Image.fromarray((rnd*255).astype('uint8')).resize((W,W),Image.BICUBIC).filter(ImageFilter.GaussianBlur(4*U)),float)/255
        g=rgb.mean(axis=2,keepdims=True); rgb=rgb*.85+g*.15; rgb*= (.8+.3*n)[...,None]
    gm=mask_poly(O)
    rim=line_mask([O[6],O[7],O[0],O[1],O[2]],.9,blur=.25); rgb+= rim[...,None]*255*t['rim']
    drim=line_mask([O[2],O[3],O[4],O[5],O[6]],.9,blur=.25); rgb*= (1-.45*drim)[...,None]
    out=rgb*gm[...,None]; alpha=gm.copy()
    if t['halo']:
        h=mask_poly(octa(-3,103,13),blur=9 if tier!='legend' else 13)
        ha=np.clip(h*t['halo'],0,1)*(1-gm)
        out+= ha[...,None]*np.array([255,46,84]); alpha=np.maximum(alpha,ha)
    premult=out; rgbf=np.where(alpha[...,None]>0,premult/np.maximum(alpha[...,None],1e-3),0)
    if tier=='legend':
        fl=np.maximum(line_mask([(8,31),(54,31)],.5,blur=.5),line_mask([(31,8),(31,54)],.5,blur=.5))+radial((31,31),9)
        fl=np.clip(fl,0,1); rgbf=rgbf*(1-fl[...,None])+255*fl[...,None]; alpha=np.maximum(alpha,fl)
    save(rgbf,alpha,f'A_{tier}.png')

# ---------- Style B: pixel ----------
BP={'common':dict(out='#1e0a0e',tones=['#32121a','#4a1a24','#622430','#7c323e','#96505a'],gl=0,rim=None,sp=0,glow=0),
    'rare':dict(out='#30040e',tones=['#5e061a','#8c0c26','#bc1636','#e42e4e','#ff6c82'],gl=1,rim=None,sp=0,glow=0),
    'epic':dict(out='#3a0410',tones=['#6a061c','#a00c2c','#d4183e','#fa3c5e','#ff94a4'],gl=2,rim='#e8b440',sp=1,glow=0),
    'legend':dict(out='#4a0612',tones=['#84082a','#c20e36','#f02850','#ff6c86','#ffd2d8'],gl=3,rim='#ffe07a',sp=3,glow=1)}
def pip(p,poly):
    x,y=p; c=False
    for i in range(len(poly)):
        x1,y1=poly[i]; x2,y2=poly[(i+1)%len(poly)]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
def styleB(tier):
    t=BP[tier]; N=24; PAD=6; S=N+2*PAD; sc=F//S
    grid=[[None]*S for _ in range(S)]
    O=octa(0,100,13); M=octa(14,86,9); T=octa(29,71,5)
    tones=t['tones']
    def q(v): return tones[min(len(tones)-1,max(0,int(v*len(tones))))]
    for y in range(N):
        for x in range(N):
            p=((x+.5)*100/N,(y+.5)*100/N)
            if not pip(p,O): continue
            if pip(p,T): col=q(.7 if p[0]+p[1]<96 else .45)
            else:
                col=None
                for P,Q,L,b0,b1 in ((M,T,(.25,-1),.18,.7),(O,M,(-.6,-.8),.05,.8)):
                    for i in range(8):
                        if pip(p,[P[i],P[(i+1)%8],Q[(i+1)%8],Q[i]]): col=q(b0+b1*lit(i,L)); break
                    if col: break
                col=col or tones[1]
            grid[y+PAD][x+PAD]=col
    gl=[(8,8),(9,8),(8,9),(10,8),(8,10),(11,8)][:[0,2,4,6][t['gl']]]
    for x,y in gl: grid[y+PAD][x+PAD]='#ffffff'
    if t['gl']>=2: grid[15+PAD][15+PAD]='#ffffff'
    occ=[[grid[y][x] is not None for x in range(S)] for y in range(S)]
    def ring(col,src):
        add=[(x,y) for y in range(S) for x in range(S) if not src[y][x] and any(0<=y+dy<S and 0<=x+dx<S and src[y+dy][x+dx] for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)))]
        for x,y in add: grid[y][x]=col
        return [[grid[y][x] is not None for x in range(S)] for y in range(S)]
    occ=ring(t['out'],occ)
    if t['rim']: occ=ring(t['rim'],occ); occ=ring(t['out'],occ)
    im=Image.new('RGBA',(S,S),(0,0,0,0)); p=im.load()
    for y in range(S):
        for x in range(S):
            if grid[y][x]: p[x,y]=tuple(int(v) for v in hexc(grid[y][x]))+(255,)
    sp=[(3,4),(32,6),(31,31)][:t['sp']]
    for x,y in sp:
        arms=((0,0),(1,0),(-1,0),(0,1),(0,-1))+(((2,0),(-2,0),(0,2),(0,-2)) if tier=='legend' and (x,y)==(32,6) else ())
        for dx,dy in arms:
            if 0<=x+dx<S and 0<=y+dy<S: p[x+dx,y+dy]=(255,246,206,255)
    big=im.resize((S*sc,S*sc),Image.NEAREST)
    if t['glow']:
        al=big.split()[3].filter(ImageFilter.GaussianBlur(14)); g=Image.new('RGBA',big.size,(255,50,90,0)); g.putalpha(al.point(lambda v:int(v*.75)))
        big=Image.alpha_composite(g,big)
    out=Image.new('RGBA',(F,F),(0,0,0,0)); out.paste(big,((F-S*sc)//2,(F-S*sc)//2)); out.save(f'B_{tier}.png')

# ---------- Style C: deco ----------
CP={'common':dict(c=['#84404a','#5e2630','#70323c'],line=None,n=0,orn=False,glow=0),
    'rare':dict(c=['#d02642','#8c1028','#ac1a34'],line='#cfd6de',n=1,orn=False,glow=0),
    'epic':dict(c=['#e62c4a','#940c28','#bc1636'],line='#e6c878',n=2,orn=False,glow=.25),
    'legend':dict(c=['#ff4664','#a00a2a','#d41a3e'],line='#ffe6a0',n=2,orn=True,glow=.6)}
def styleC(tier):
    t=CP[tier]; O=octa(8,92,12); T=octa(30,70,6)
    rgb=np.zeros((W,W,3)); a=np.zeros((W,W))
    gm=mask_poly(O)
    hi=mask_poly([(0,0),(100,0),(0,100)])*gm
    rgb+= gm[...,None]*hexc(t['c'][1]); rgb=rgb*(1-hi[...,None])+hi[...,None]*hexc(t['c'][0])
    tmk=mask_poly(T); rgb=rgb*(1-tmk[...,None])+tmk[...,None]*hexc(t['c'][2])
    if tier!='common':
        e=line_mask([T[6],T[7],T[0],T[1]],.9); rgb=rgb*(1-e[...,None])+e[...,None]*(hexc(t['c'][0])*.5+127)
        for i in (0,2,4,6):
            pass
        d=np.zeros((W,W))
        for i in range(8): d=np.maximum(d,line_mask([O[i],T[i]],.5))
        rgb=rgb*(1-.35*d[...,None])+ .35*d[...,None]*hexc(t['c'][0])
    a=gm.copy()
    if t['glow']:
        h=mask_poly(octa(0,100,14),blur=10)*t['glow']*(1-gm)
        rgb+= h[...,None]*np.array([255,60,96]); a=np.maximum(a,h)
        rgb=np.where(a[...,None]>0,rgb/np.maximum(a[...,None],1e-3)*np.where(gm[...,None]>0,a[...,None],1),0)
        rgb=np.where(gm[...,None]>.5,rgb,np.array([255,60,96])[None,None,:]*np.ones_like(rgb))
    if t['line']:
        L=np.zeros((W,W))
        offs=[(3,14.5)] if t['n']==1 else [(3,14.5),(-2.5,17)]
        for o,c in offs: L=np.maximum(L,line_mask(octa(o,100-o,c),.9,closed=True))
        if t['orn']:
            for cx,cy in [(50,-2.5),(102.5,50),(50,102.5),(-2.5,50)]:
                L=np.maximum(L,mask_poly([(cx,cy-4.5),(cx+4.5,cy),(cx,cy+4.5),(cx-4.5,cy)]))
            for cx,cy in [(4,4),(96,4),(96,96),(4,96)]:
                L=np.maximum(L,mask_poly([(cx,cy-2.2),(cx+2.2,cy),(cx,cy+2.2),(cx-2.2,cy)]))
        rgb=rgb*(1-L[...,None])+L[...,None]*hexc(t['line']); a=np.maximum(a,L)
    save(rgb,a,f'C_{tier}.png')

tiers=['common','rare','epic','legend']
for t in tiers: styleA(t); styleB(t); styleC(t)
sheet=Image.new('RGB',(4*330+10,3*330+10),(22,17,19))
for r,s in enumerate('ABC'):
    for c,t in enumerate(tiers):
        im=Image.open(f'{s}_{t}.png'); sheet.paste(im,(10+c*330,10+r*330),im)
        sm=im.resize((64,64),Image.LANCZOS if s!='B' else Image.NEAREST); sheet.paste(sm,(10+c*330,10+r*330),sm)
sheet.save('sheet.png')
