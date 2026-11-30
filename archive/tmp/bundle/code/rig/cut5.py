# body (head/torso/feet) from the arms-spread image C, weapon arm + sword + far hand from image B, B warped into C's frame
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, json
from scipy import ndimage as ndi
def load(p):
    a=np.asarray(Image.open(p).convert('RGB')).astype(np.uint8); H,W=a.shape[:2]
    bgc=a[8:40,8:40].reshape(-1,3).mean(0); d=np.abs(a.astype(int)-bgc).sum(2)
    lab,n=ndi.label(d<26); bg=lab==lab[5,5]; al=ndi.binary_fill_holes(~bg); al=ndi.binary_opening(al,iterations=2)
    lab,n=ndi.label(al); al=lab==(1+int(np.argmax(ndi.sum(al,lab,range(1,n+1))))); return a,al
W=H=1024
def poly(p):
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(p,fill=255); return np.asarray(m)>0
def layer(rgb,m):
    al=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))); return Image.fromarray(np.dstack([rgb,al]),'RGBA')
# ---------- C : body
c,ca=load('/mnt/user-data/uploads/cf74ad13-image.jpg')
HEAD=poly([(280,225),(745,225),(745,405),(700,425),(686,430),(684,500),(668,540),(640,566),(580,582),(500,588),(420,578),(366,552),(346,500),(342,440),(300,440),(280,430)])
NEAR=poly([(200,540),(358,540),(358,576),(400,566),(440,570),(462,588),(474,618),(468,648),(446,666),(410,676),(372,678),(358,690),(200,720)])
FAR=poly([(631,556),(636,580),(646,615),(660,648),(667,662),(860,720),(860,520)])
FOOTL=poly([(405,809),(515,809),(515,885),(405,885)]); FOOTR=poly([(528,804),(645,804),(645,870),(528,870)])
head=ca&HEAD; fl=ca&FOOTL; fr=ca&FOOTR
torso=ca&~head&~NEAR&~FAR&~fl&~fr
torso=ndi.binary_opening(torso,iterations=2); torso[814:]=False
f=c.astype(float).copy()
# rebuild what the near sleeve hid, using the real edge profile from just below the sleeve
def left(y,m): return int(np.where(m[y])[0].min())
bodyL={y:left(y,ca&~head) for y in range(672,696)}
e_top=left(569,ca&~head); e_bot=bodyL[672]
ref=np.zeros((130,3)); 
for y,e in bodyL.items(): ref+=c[y,e:e+130].astype(float)
ref/=len(bodyL)
hole=np.zeros((H,W),bool)
SHADOW=poly([(356,655),(476,640),(486,700),(356,700)])     # the sleeve's cast shadow on the tunic is relit too
allL={y:left(y,ca&~head) for y in range(672,700)}
for y in range(566,700):
    if y<672:
        u=(y-569)/(672-569); e=e_top+(e_bot-e_top)*u-2.5*np.sin(np.pi*np.clip(u,0,1))
    else: e=float(allL[y])
    xs=np.arange(int(e)-2,int(e)+140); k=xs-e
    src=np.stack([np.interp(k,np.arange(130),ref[:,j]) for j in range(3)],1)
    need=NEAR[y,xs]|SHADOW[y,xs]|(~torso[y,xs]&(xs<470))
    need&=~head[y,xs]
    if y>=672: need&=(k>6)            # below the sleeve the real outline is already there
    if not need.any(): continue
    xr=xs[need].max()
    g=c[y,xr+14:xr+24].astype(float).mean(0)
    inner=g[None,:]*(0.93+0.07*np.clip((k-6)/30,0,1))[:,None]
    w=np.clip((k-7)/5,0,1)[:,None]; src=src*(1-w)+inner*w
    sel=need&(xs<=xr); f[y,xs[sel]]=src[sel]; hole[y,xs[sel]]=True
torso|=hole
low=ndi.binary_opening(torso,structure=np.ones((1,41),bool)); torso[800:]=low[800:]
inside=ndi.binary_erosion(torso,iterations=7)
for it,(sg,r) in enumerate(((5,8),(2.5,4))):
    sm=np.dstack([ndi.gaussian_filter(f[...,k],sg) for k in range(3)]); rim=ndi.binary_dilation(hole,iterations=r)&~ndi.binary_erosion(hole,iterations=r)&inside; f[rim]=sm[rim]
# torso continues a little under the head so the head can bob
tm=torso.copy()
for x in range(376,636):
    col=np.where(torso[:,x])[0]
    if len(col)==0: continue
    t=col.min(); f[t-22:t+6,x]=f[t+12,x]; tm[t-22:t,x]=True
tm&=torso|ndi.binary_erosion(head,iterations=5)
crgb=f.clip(0,255).astype(np.uint8)
def extend_up(m,rgb,n=26):
    rgb=rgb.copy(); m=m.copy(); ys,xs=np.where(m); top=ys.min()
    for x in range(xs.min(),xs.max()+1):
        col=np.where(m[:,x])[0]
        if len(col)==0 or col.min()>top+8: continue
        t=col.min(); rgb[t-n:t+10,x]=rgb[t+16,x]; m[t-n:t,x]=True
    return m,rgb
flm,flrgb=extend_up(fl,c); frm,frrgb=extend_up(fr,c)
out=dict(head=layer(c,head),torso=layer(crgb,tm),footl=layer(flrgb,flm),footr=layer(frrgb,frm),
         freenear=layer(c,ca&NEAR&~head),freefar=layer(c,ca&FAR&~head))
# ---------- B : weapon arm, sword, far hand
a,alpha=load('/mnt/user-data/uploads/1cc1f62b-image.jpg')
BHEAD=poly([(190,190),(690,190),(690,372),(668,384),(634,398),(634,470),(628,500),(606,538),(560,562),(480,570),(380,557),(310,522),(278,472),(272,402),(220,404),(190,395)])
ARMP=poly([(352,662),(356,610),(378,584),(410,574),(448,580),(476,604),(486,636),(520,638),(560,648),(602,680),(608,722),(592,752),(560,768),(534,764),(500,748),(468,730),(420,702),(384,692),(360,682)])
SWP=poly([(498,600),(530,570),(576,594),(590,580),(638,486),(700,386),(800,230),(884,192),(896,204),(892,274),(804,426),(704,586),(674,642),(686,668),(662,702),(602,670),(588,692),(544,742),(540,778),(516,798),(484,792),(472,766),(490,738),(520,720),(546,680),(560,642),(520,616)])
bh=alpha&BHEAD; weap=alpha&(ARMP|SWP)&~bh
ff0=a.astype(float); sat=ff0.max(2)-ff0.min(2); lum0=ff0.mean(2)
skin=alpha&(sat>45)&(lum0>120)
farhand=ndi.binary_dilation(skin&poly([(594,694),(664,694),(664,782),(594,782)])&~weap,iterations=5)&alpha&~weap&poly([(588,688),(668,688),(668,786),(588,786)])
arm=weap&poly([(340,560),(500,560),(500,720),(340,720)])&ARMP
handsw=weap&~poly([(340,560),(476,560),(476,720),(340,720)])
def tint_sword(col):
    lum=ff0.mean(2)/255; g=handsw&SWP&(sat<26); g=ndi.binary_opening(g,iterations=1)
    lo,hi=np.percentile(lum[g],[3,99]); L=np.clip((lum-lo)/(hi-lo),0,1)[...,None]; cc=np.array(col)/255.
    o=np.where(L<.55,cc*.2+(cc-cc*.2)*(L/.55),cc+(1-cc)*np.clip((L-.55)/.45,0,1)**1.3)*255
    r=a.copy(); r[g]=o[g].astype(np.uint8); return r
S=.95; SHB=(412,622); SHC=(478,628)
def toC(im): return im.transform((W,H),Image.AFFINE,(1/S,0,SHB[0]-SHC[0]/S,0,1/S,SHB[1]-SHC[1]/S),resample=Image.BICUBIC)
def pt(x,y): return (SHC[0]+(x-SHB[0])*S,SHC[1]+(y-SHB[1])*S)
out.update(arm=toC(layer(a,arm)),handsw=toC(layer(a,handsw)),handsw_ruby=toC(layer(tint_sword((226,50,74)),handsw)),farhand=toC(layer(a,farhand)))
for k,v in out.items(): v.save(f's_{k}.png')
json.dump(dict(sh=SHC,fist=pt(540,702),fh=pt(610,700),head=(505,580),ground=(525,868)),open('s_piv.json','w'))
# check sheet
bgc=(150,60,150)
def comp(keys):
    t=Image.new('RGBA',(W,H),bgc+(255,))
    for k in keys: t.alpha_composite(out[k])
    return t.convert('RGB')
sh=Image.new('RGB',(W*3,H))
sh.paste(comp(['torso']),(0,0)); sh.paste(comp(['footr','footl','torso','head']),(W,0)); sh.paste(comp(['footr','footl','torso','farhand','head','arm','handsw_ruby']),(W*2,0))
sh.crop((0,180,W*3,900)).resize((W*3*2//3,720*2//3),Image.LANCZOS).save('parts5.png'); print('ok')
