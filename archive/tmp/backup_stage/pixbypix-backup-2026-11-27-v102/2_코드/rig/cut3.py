from PIL import Image, ImageDraw, ImageFilter
import numpy as np, cv2
from scipy import ndimage as ndi
im=Image.open('/mnt/user-data/uploads/a1473ee5-image.jpg').convert('RGB'); a=np.asarray(im).astype(np.uint8); H,W=a.shape[:2]
bgc=a[8:40,8:40].reshape(-1,3).mean(0); print(bgc)
d=np.abs(a.astype(int)-bgc).sum(2)
lab,n=ndi.label(d<26); bg=lab==lab[5,5]; alpha=ndi.binary_fill_holes(~bg); alpha=ndi.binary_opening(alpha,iterations=2)
lab,n=ndi.label(alpha); alpha=lab==(1+int(np.argmax(ndi.sum(alpha,lab,range(1,n+1)))))
def poly(p):
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(p,fill=255); return np.asarray(m)>0
HEAD=poly([(200,180),(698,180),(698,404),(672,410),(640,432),(640,484),(618,542),(572,577),(500,590),(400,578),(330,548),(298,502),(292,442),(236,440),(200,430)])
NEAR=poly([(298,668),(303,630),(320,598),(350,584),(396,588),(418,612),(420,650),(410,682),(404,700),(408,730),(410,762),(396,792),(360,806),(320,798),(300,772),(299,720),(304,690)])
SLEEVE=poly([(600,574),(664,588),(668,600),(668,688),(604,682)])
RIGHT=poly([(664,90),(860,90),(860,760),(664,760)])
FOOTL=poly([(360,814),(470,814),(470,884),(360,884)]); FOOTR=poly([(480,812),(590,812),(590,870),(480,870)])
TORSOFULL=poly([(300,600),(330,548),(400,578),(500,590),(570,578),(602,558),(614,600),(630,690),(632,742),(616,792),(576,814),(400,817),(330,802),(300,772),(290,742),(290,712),(300,700)])
head=alpha&HEAD; near=alpha&NEAR&~HEAD
wright=alpha&RIGHT&~HEAD            # forearm + fist + sword
sleeve=alpha&SLEEVE&~HEAD&~wright
arm=(wright&poly([(664,560),(724,560),(724,700),(664,700)]))|sleeve   # sleeve + forearm
handsw=wright&poly([(700,90),(860,90),(860,760),(700,760)])
fl=alpha&FOOTL; fr=alpha&FOOTR
vis=alpha&~head&~near&~wright&~sleeve&~fl&~fr
hole=TORSOFULL&(~vis|ndi.binary_dilation(near|head|sleeve,iterations=5))
filled=cv2.cvtColor(cv2.inpaint(cv2.cvtColor(a,cv2.COLOR_RGB2BGR),(hole*255).astype(np.uint8),9,cv2.INPAINT_TELEA),cv2.COLOR_BGR2RGB)
torso=vis|TORSOFULL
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
# tinted sword: gray (unsaturated) pixels of the hand+sword layer take a gem colour
def tint_sword(col):
    f=a.astype(float); sat=f.max(2)-f.min(2); lum=f.mean(2)/255
    g=handsw&(sat<26); g=ndi.binary_opening(g,iterations=1)
    lo,hi=np.percentile(lum[g],[3,99]); L=np.clip((lum-lo)/(hi-lo),0,1)[...,None]; c=np.array(col)/255.
    out=np.where(L<.55,c*.2+(c-c*.2)*(L/.55),c+(1-c)*np.clip((L-.55)/.45,0,1)**1.3)*255
    r=a.copy(); r[g]=out[g].astype(np.uint8); return r
Lr=dict(head=layer(a,head),near=layer(a,near),arm=layer(a,arm),handsw=layer(a,handsw),handsw_ruby=layer(tint_sword((226,50,74)),handsw),footl=layer(flrgb,flm),footr=layer(frrgb,frm),torso=layer(filled,torso))
for k,v in Lr.items(): v.save(f'q_{k}.png')
sh=Image.new('RGB',(W*2,H),(200,0,200))
for i,k in enumerate(('torso','head','near','arm','handsw_ruby','footl')):
    t=Image.new('RGB',(W,H),(200,0,200)); t.paste(Lr[k],(0,0),Lr[k]); sh.paste(t.resize((W*2//3,H*2//3)).crop((100,40,100+W*2//3-100,40+H//2)),((i%3)*(W*2//3),(i//3)*(H//2)))
sh.save('parts3.png')
