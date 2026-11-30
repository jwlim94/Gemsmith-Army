import sys, numpy as np
sys.path.insert(0,'/home/claude/gems')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as ndi
from soldier3 import GEM
W3=np.array([.299,.587,.114])
def finish(lum,al):
    alpha=np.asarray(Image.fromarray((al*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))).astype(float)/255
    ys,xs=np.where(al); box=(xs.min()-14,ys.min()-14,xs.max()+15,ys.max()+15)
    lo,hi=np.percentile(lum[al],[2,98]); L=np.clip((lum-lo)/(hi-lo),0,1)
    return L,alpha,box,al
def load_outlined(path):
    a=np.asarray(Image.open(path).convert('RGB')).astype(float)/255; lum=a@W3
    lab,_=ndi.label(lum>.45); al=ndi.binary_fill_holes(~(lab==lab[2,2]))
    lab2,n=ndi.label(al); al=lab2==(1+int(np.argmax(ndi.sum(al,lab2,range(1,n+1)))))
    return finish(lum,al)
def load_dark(path,th=.16):
    a=np.asarray(Image.open(path).convert('RGB')).astype(float)/255; lum=a@W3
    bg=np.median(np.r_[a[:20,:20].reshape(-1,3),a[:20,-20:].reshape(-1,3),a[-20:,:20].reshape(-1,3)],0)
    dist=np.sqrt(((a-bg)**2).sum(2)); m=(dist>th)&(lum>bg@W3)
    m=ndi.binary_opening(m,iterations=2); lab,n=ndi.label(m); m=lab==(1+int(np.argmax(ndi.sum(m,lab,range(1,n+1)))))
    m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=4)); m=ndi.binary_erosion(m,iterations=2)
    return finish(lum,m)
def tint(src,col,outline=False,ow=11):
    L,alpha,box,al=src; c=np.array(col[:3])/255.; dk=c*.2; t=L[...,None]
    hi=np.clip((t-.55)/.45,0,1)**1.3
    out=np.where(t<.55, dk+(c-dk)*(t/.55), c+(1-c)*hi)
    if outline:
        dout=ndi.distance_transform_edt(~al); din=ndi.distance_transform_edt(al)
        r=np.clip(ow+.5-dout,0,1)*np.clip(2.5-din,0,1)*(din<3)+np.clip(ow+.5-dout,0,1)*(~al)
        r=np.clip(r,0,1)
        out=out*(1-r[...,None])+(c*.16)[None,None,:]*r[...,None]; alpha=np.maximum(alpha,r)
    return Image.fromarray((np.dstack([out,alpha])*255).astype('uint8'),'RGBA').crop(box)
NAMES=[('ruby','루비'),('topaz','토파즈'),('amethyst','자수정'),('diamond','다이아몬드'),('emerald','에메랄드'),('amber','호박'),('sapphire','사파이어'),('turquoise','터키석')]
F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',20); F2=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',16)
def sheet(rows,out,sock=None):
    S=132; GAP=36; X0=170; W=X0+8*(S+GAP)+20; H=60+len(rows)*170+(100 if sock else 0)
    sh=Image.new('RGBA',(W,H),(38,26,22,255)); d=ImageDraw.Draw(sh)
    for r,(lab,src,ol) in enumerate(rows):
        y=60+r*170; d.multiline_text((26,y+S/2-14),lab,font=F,fill=(240,225,190),spacing=4)
        for i,(k,nm) in enumerate(NAMES):
            g=tint(src,GEM[k],ol).resize((S,S),Image.LANCZOS); x=X0+i*(S+GAP); sh.alpha_composite(g,(x,y))
            if r==0: d.text((x+S/2,36),nm,font=F2,fill=(220,205,175),anchor='mm')
    if sock:
        y=60+len(rows)*170; d.multiline_text((26,y+4),'실제 칸\n크기',font=F,fill=(240,225,190),spacing=4)
        for i,(k,nm) in enumerate(NAMES):
            x=X0+i*(S+GAP)
            for j,(src,ol) in enumerate(sock):
                d.rounded_rectangle([x+j*68,y,x+j*68+62,y+62],8,fill=(20,16,20),outline=(143,155,181),width=3)
                g=tint(src,GEM[k],ol).resize((52,52),Image.LANCZOS); sh.alpha_composite(g,(x+j*68+5,y+5))
    sh.convert('RGB').save(out)
