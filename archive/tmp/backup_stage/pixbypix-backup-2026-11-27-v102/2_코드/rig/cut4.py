from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from scipy import ndimage as ndi
im=Image.open('/mnt/user-data/uploads/1cc1f62b-image.jpg').convert('RGB'); a=np.asarray(im).astype(np.uint8); H,W=a.shape[:2]
bgc=a[8:40,8:40].reshape(-1,3).mean(0)
d=np.abs(a.astype(int)-bgc).sum(2)
lab,n=ndi.label(d<26); bg=lab==lab[5,5]; alpha=ndi.binary_fill_holes(~bg); alpha=ndi.binary_opening(alpha,iterations=2)
lab,n=ndi.label(alpha); alpha=lab==(1+int(np.argmax(ndi.sum(alpha,lab,range(1,n+1)))))
def poly(p):
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(p,fill=255); return np.asarray(m)>0
HEAD=poly([(190,190),(690,190),(690,372),(668,384),(634,398),(634,470),(628,500),(606,538),(560,562),(480,570),(380,557),(310,522),(278,472),(272,402),(220,404),(190,395)])
ARMP=poly([(352,662),(356,610),(378,584),(410,574),(448,580),(476,604),(486,636),(520,638),(560,648),(602,680),(608,722),(592,752),(560,768),(534,764),(500,748),(468,730),(420,702),(384,692),(360,682)])
SWP=poly([(498,600),(530,570),(576,594),(590,580),(638,486),(700,386),(800,230),(884,192),(896,204),(892,274),(804,426),(704,586),(674,642),(686,668),(662,702),(602,670),(588,692),(544,742),(540,778),(516,798),(484,792),(472,766),(490,738),(520,720),(546,680),(560,642),(520,616)])
FOOTL=poly([(350,816),(460,816),(460,878),(350,878)]); FOOTR=poly([(474,812),(586,812),(586,866),(474,866)])
TORSOFULL=poly([(286,600),(300,560),(330,545),(380,557),(480,570),(560,562),(600,546),(612,600),(614,700),(610,760),(586,796),(540,814),(330,810),(294,782),(282,740),(282,700)])
head=alpha&HEAD; weap=alpha&(ARMP|SWP)&~head
fl=alpha&FOOTL; fr=alpha&FOOTR
vis=alpha&~head&~weap&~fl&~fr
ff0=a.astype(float); sat=ff0.max(2)-ff0.min(2); lum0=ff0.mean(2)
skin=alpha&(sat>45)&(lum0>120)
farhand=ndi.binary_dilation(skin&poly([(594,694),(664,694),(664,782),(594,782)])&~weap,iterations=5)&alpha&~weap&poly([(588,688),(668,688),(668,786),(588,786)])
cloth=vis&~farhand&(sat<30)&(lum0>62)&ndi.binary_erosion(vis,iterations=3)      # clean gray tunic pixels only
hole=TORSOFULL&~cloth
f=a.astype(float).copy()
for y in range(H):
    hx=np.where(hole[y])[0]
    if len(hx)==0: continue
    gx=np.where(cloth[y])[0]
    if len(gx)<3: continue
    for c in range(3): f[y,hx,c]=np.interp(hx,gx,f[y,gx,c])
# rows with no clean pixels: take the nearest filled row
rows=[y for y in range(H) if hole[y].any() and cloth[y].sum()>=3]
for y in range(H):
    if hole[y].any() and cloth[y].sum()<3 and rows:
        yy=min(rows,key=lambda r:abs(r-y)); hx=np.where(hole[y])[0]; f[y,hx]=f[yy,np.clip(hx,np.where(TORSOFULL[yy])[0].min(),np.where(TORSOFULL[yy])[0].max())]
# soft round shading so the fill is not flat: darker toward the right edge and bottom
yy,xx=np.mgrid[:H,:W]; shade=1-.22*np.clip((xx-470)/150,0,1)**1.5-.10*np.clip((yy-700)/110,0,1)
f[hole]=f[hole]*shade[hole][:,None]
sm=np.dstack([ndi.gaussian_filter(f[...,c],(2.5,4)) for c in range(3)]); f[hole]=sm[hole]
# redraw the dark outline along the rebuilt edge
om=Image.new('L',(W,H),0); ImageDraw.Draw(om).line([(286,600),(300,560),(330,545),(380,557),(480,570),(560,562),(600,546),(612,600),(614,700),(610,760),(586,796),(540,814),(330,810),(294,782),(282,740),(282,700),(286,600)],fill=255,width=7,joint='curve')
om=(np.asarray(om)>0)&ndi.binary_dilation(hole&~ndi.binary_dilation(vis,iterations=2),iterations=6)&~ndi.binary_dilation(cloth,iterations=3)
f[om]=(22,18,24)
filled=f.clip(0,255).astype(np.uint8); torso=(vis&~farhand)|TORSOFULL
def layer(rgb,m):
    al=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))); return Image.fromarray(np.dstack([rgb,al]),'RGBA')
def extend_up(m,rgb,n=26):
    rgb=rgb.copy(); m=m.copy(); ys,xs=np.where(m); top=ys.min()
    for x in range(xs.min(),xs.max()+1):
        col=np.where(m[:,x])[0]
        if len(col)==0 or col.min()>top+8: continue
        t=col.min(); rgb[t-n:t+10,x]=rgb[t+16,x]; m[t-n:t,x]=True
    return m,rgb
flm,flrgb=extend_up(fl,a); frm,frrgb=extend_up(fr,a)
arm=weap&poly([(340,560),(500,560),(500,720),(340,720)])&ARMP
handsw=weap&~poly([(340,560),(476,560),(476,720),(340,720)])
def tint_sword(col):
    ff=a.astype(float); sat=ff.max(2)-ff.min(2); lum=ff.mean(2)/255
    g=handsw&SWP&(sat<26); g=ndi.binary_opening(g,iterations=1)
    lo,hi=np.percentile(lum[g],[3,99]); L=np.clip((lum-lo)/(hi-lo),0,1)[...,None]; c=np.array(col)/255.
    out=np.where(L<.55,c*.2+(c-c*.2)*(L/.55),c+(1-c)*np.clip((L-.55)/.45,0,1)**1.3)*255
    r=a.copy(); r[g]=out[g].astype(np.uint8); return r
Lr=dict(farhand=layer(a,farhand),head=layer(a,head),arm=layer(a,arm),handsw=layer(a,handsw),handsw_ruby=layer(tint_sword((226,50,74)),handsw),footl=layer(flrgb,flm),footr=layer(frrgb,frm),torso=layer(filled,torso))
for k,v in Lr.items(): v.save(f'r_{k}.png')
sh=Image.new('RGB',(W*2,H//2),(200,0,200))
for i,k in enumerate(('torso','head','farhand','handsw_ruby')):
    t=Image.new('RGB',(W,H),(200,0,200)); t.paste(Lr[k],(0,0),Lr[k]); sh.paste(t.resize((W//2,H//2)),(i*W//2,0))
sh.save('parts4.png')
