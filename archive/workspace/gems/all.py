import numpy as np, math, colorsys, zipfile, os
from PIL import Image, ImageDraw, ImageFilter
F=320; SS=3; W=F*SS; G=200*SS; OFF=60*SS; U=G/100
def px(p): return (OFF+p[0]*U, OFF+p[1]*U)
def octa(a,b,c): return [(a+c,a),(b-c,a),(b,a+c),(b,b-c),(b-c,b),(a+c,b),(a,b-c),(a,a+c)]
def hexc(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
def mixc(a,b,k): return a*(1-k)+b*k
def sv(c,s,v):
    h,ss,vv=colorsys.rgb_to_hsv(*(c/255)); return np.array(colorsys.hsv_to_rgb(h,min(1,ss*s),min(1,vv*v)))*255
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
NORM=[(0,-1),(.707,-.707),(1,0),(.707,.707),(0,1),(-.707,.707),(-1,0),(-.707,-.707)]
def lit(i,L): n=NORM[i]; return .5+.5*(n[0]*L[0]+n[1]*L[1])/math.hypot(*L)
O=octa(0,100,13); M=octa(13,87,9); T=octa(27,73,5)
# ---- geometry maps (computed once) ----
V=np.zeros((W,W))
def facet(P,Q,i,v):
    m=mask_poly([P[i],P[(i+1)%8],Q[(i+1)%8],Q[i]])
    ox,oy=px(((P[i][0]+P[(i+1)%8][0])/2,(P[i][1]+P[(i+1)%8][1])/2)); ix,iy=px(((Q[i][0]+Q[(i+1)%8][0])/2,(Q[i][1]+Q[(i+1)%8][1])/2))
    dx,dy=ix-ox,iy-oy; tt=np.clip(((xx-ox)*dx+(yy-oy)*dy)/(dx*dx+dy*dy),0,1)
    V[:]=V*(1-m)+(v-.09+.18*tt)*m
for i in range(8): facet(O,M,i,.12+.62*lit(i,(-.6,-.8)))
for i in range(8): facet(M,T,i,.2+.66*lit(i,(.25,-1)))
TM=mask_poly(T); tx=np.clip(((xx-px((27,27))[0])+(yy-px((27,27))[1]))/(2*46*U),0,1)
V=V*(1-TM)+(.66-.30*tx)*TM; V=np.clip(V,0,1)
EDGE=np.zeros((W,W))
for P in (M,T): EDGE=np.maximum(EDGE,line_mask(P,.5,closed=True))
for i in range(8):
    EDGE=np.maximum(EDGE,line_mask([O[i],M[i]],.45)); EDGE=np.maximum(EDGE,line_mask([M[i],T[i]],.45))
SPEC=(mask_poly([(27,32),(27,27),(50,27),(31,50),(27,50)],blur=1.2)+.6*mask_poly([(58,27),(64,27),(27,66),(27,60)],blur=1))*TM
CORE=radial((50,50),44); GM=mask_poly(O)
RIM=line_mask([O[6],O[7],O[0],O[1],O[2]],.9,blur=.25); DRIM=line_mask([O[2],O[3],O[4],O[5],O[6]],.9,blur=.25)
HALO={k:mask_poly(octa(-3,103,13),blur=b) for k,b in (('s',9),('l',13))}
FLARE=np.clip(np.maximum(line_mask([(8,31),(54,31)],.5,blur=.5),line_mask([(31,8),(31,54)],.5,blur=.5))+radial((31,31),9),0,1)
rnd=np.random.default_rng(3).random((W//16,W//16))
NOISE=np.asarray(Image.fromarray((rnd*255).astype('uint8')).resize((W,W),Image.BICUBIC).filter(ImageFilter.GaussianBlur(4*U)),float)/255
DIAG=np.clip(((xx-OFF)+(yy-OFF))/(2*G),0,1)
hue=((xx-OFF)*.9+(yy-OFF)*1.4)/G*1.3+ .25*np.sin((xx-yy)/G*9)
IRIS=np.stack([.5+.5*np.cos(2*np.pi*(hue+o)) for o in (0,.33,.66)],axis=-1)*255
TP={'common':dict(edge=.06,spec=0,core=0,rim=.18,halo=0,cloud=1),'rare':dict(edge=.14,spec=.2,core=0,rim=.5,halo=.12,cloud=0),
    'epic':dict(edge=.2,spec=.3,core=.3,rim=.7,halo=.42,cloud=0),'legend':dict(edge=.28,spec=.42,core=.65,rim=.95,halo=.8,cloud=0)}
def ramps(g,tier):
    d,m,b,p=[hexc(g[k]) for k in ('deep','mid','bright','pale')]; wh=np.array([255.,255,255]); bk=np.zeros(3)
    if tier=='common': return [(0,sv(d,.8,.6)),(.5,sv(m,.72,.5)),(1,sv(b,.5,.62))]
    if tier=='rare': return [(0,mixc(d,bk,.2)),(.45,sv(m,1,.82)),(.8,sv(b,1,.92)),(1,mixc(b,p,.6))]
    if tier=='epic': return [(0,d),(.4,m),(.75,b),(1,p)]
    return [(0,mixc(d,m,.15)),(.35,mixc(m,b,.35)),(.7,mixc(b,p,.3)),(1,mixc(p,wh,.75))]
def apply(stops):
    xs=[s[0] for s in stops]; return np.stack([np.interp(V,xs,[s[1][c] for s in stops]) for c in range(3)],axis=-1)
def render(name,g,tier):
    t=TP[tier]
    rgb=apply(ramps(g,tier))
    if g.get('dual'):
        g2=dict(g); g2.update(g['dual']); rgb2=apply(ramps(g2,tier)); k=np.clip((DIAG-.3)/.4,0,1)[...,None]; rgb=rgb*(1-k)+rgb2*k
    if g.get('iris'):
        k=g['iris']*(0.5 if tier=='common' else 1)*(V[...,None]**(g.get('irispow',0)) if g.get('irispow') else 1)
        rgb=rgb*(1-k)+(rgb*.35+IRIS*.75)*k
    halo=hexc(g['halo']); core=mixc(hexc(g['bright']),hexc(g['pale']),.5)
    rgb=rgb+EDGE[...,None]*255*t['edge']+SPEC[...,None]*255*t['spec']+CORE[...,None]*core*(t['core']+g.get('milk',0)*(0 if tier=='common' else .25))
    if t['cloud']:
        gr=rgb.mean(axis=2,keepdims=True); rgb=rgb*.85+gr*.15; rgb=rgb*(.8+.3*NOISE)[...,None]
    rgb=rgb+RIM[...,None]*255*t['rim']; rgb=rgb*(1-.45*DRIM)[...,None]
    alpha=GM.copy(); out=rgb
    if t['halo']:
        ha=np.clip(HALO['l' if tier=='legend' else 's']*t['halo'],0,1)*(1-GM)
        out=np.where(GM[...,None]>.5,rgb,halo[None,None,:]*np.ones_like(rgb)); alpha=np.maximum(alpha,ha)
        out=rgb*GM[...,None]+halo[None,None,:]*(1-GM[...,None])
    if tier=='legend':
        out=out*(1-FLARE[...,None])+255*FLARE[...,None]; alpha=np.maximum(alpha,FLARE)
    im=Image.fromarray(np.dstack([np.clip(out,0,255),np.clip(alpha,0,1)*255]).astype('uint8'),'RGBA').resize((F,F),Image.LANCZOS)
    im.save(f'out/{name}_{tier}.png'); return im
GEMS=[
 ('ruby',dict(deep='#30000a',mid='#c00a2c',bright='#ff3c5c',pale='#ffc6ce',halo='#ff2e54')),
 ('topaz',dict(deep='#3c2000',mid='#cc8800',bright='#ffca28',pale='#fff0b4',halo='#ffbe1e')),
 ('amethyst',dict(deep='#1a0636',mid='#7420c4',bright='#ac5cff',pale='#e6ccff',halo='#9c40ff')),
 ('diamond',dict(deep='#1e2a3a',mid='#8098b4',bright='#d8e8fa',pale='#ffffff',halo='#bcd8ff')),
 ('emerald',dict(deep='#002414',mid='#0a964a',bright='#2ede7e',pale='#c0ffdc',halo='#1ee070')),
 ('amber',dict(deep='#3a1000',mid='#c85400',bright='#ff8c1e',pale='#ffdcae',halo='#ff7a10')),
 ('sapphire',dict(deep='#000e3a',mid='#0a38c8',bright='#3c78ff',pale='#c6dcff',halo='#2e68ff')),
 ('turquoise',dict(deep='#002a2e',mid='#0a989c',bright='#2edcd4',pale='#c0fff8',halo='#1ed4cc')),
 ('obsidian',dict(dark=1,deep='#030306',mid='#1a1a26',bright='#4c4c6c',pale='#c4c4ec',halo='#7c5ccc')),
 ('opal',dict(deep='#34424e',mid='#9cbccc',bright='#e4f4fc',pale='#ffffff',halo='#c8e8ff',iris=.55)),
 ('alexandrite',dict(deep='#002a24',mid='#0a9a80',bright='#34e0b8',pale='#c8fff0',halo='#b050e0',dual=dict(deep='#2a0030',mid='#a01c9c',bright='#f050d0',pale='#ffd0f4'))),
 ('moonstone',dict(deep='#262c4c',mid='#8494cc',bright='#ccd8ff',pale='#ffffff',halo='#9cb4ff',milk=1)),
 ('labradorite',dict(deep='#060e18',mid='#1c3a4e',bright='#2c94ac',pale='#e8f090',halo='#38b8dc',iris=.7,irispow=1.6)),
]
os.makedirs('out',exist_ok=True); tiers=['common','rare','epic','legend']
prev=Image.new('RGB',(4*250,len(GEMS)*250),(22,17,19))
for r,(n,g) in enumerate(GEMS):
    sheet=Image.new('RGBA',(4*F,F),(0,0,0,0))
    for c,t in enumerate(tiers):
        im=render(n,g,t); sheet.paste(im,(c*F,0)); s=im.resize((250,250),Image.LANCZOS); prev.paste(s,(c*250,r*250),s)
    sheet.save(f'out/sheet_{n}.png')
prev.save('preview.jpg',quality=88)
with zipfile.ZipFile('pixbypix-gem-blocks.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir('out')): z.write(f'out/{f}',f)
