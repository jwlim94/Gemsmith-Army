import sys; sys.path.insert(0,'/home/claude/trailer')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import gemsword as GS
P=66; OX=OY=60; S=2
COL={'ruby':('c00a2c','ff3c5c','ffc6ce'),'topaz':('cc8800','ffca28','fff0b4'),'amethyst':('7420c4','ac5cff','e6ccff'),'diamond':('8098b4','d8e8fa','ffffff'),
'emerald':('0a964a','2ede7e','c0ffdc'),'amber':('c85400','ff8c1e','ffdcae'),'sapphire':('0a38c8','3c78ff','c6dcff'),'turquoise':('0a989c','2edcd4','c0fff8'),
'obsidian':('1a1a26','4c4c6c','c4c4ec'),'opal':('aec2dc','e6f0fc','ffffff'),'alexandrite':('0a9a80','34e0b8','c8fff0'),'moonstone':('4c70c8','9cc0ff','f0f6ff'),'labradorite':('17242e','33505c','b8d0d8')}
def h(c): return np.array([int(c[i:i+2],16) for i in (0,2,4)],float)
def mixc(a,b,k): return a*(1-k)+b*k
def tcol(name,tier):
    m,b,p=[h(x) for x in COL[name]]
    if tier=='common': g=m.mean(); return mixc(m,np.array([g,g,g]),.35)*.62
    if tier=='rare': return mixc(m,b,.4)
    if tier=='epic': return mixc(m,b,.85)
    return mixc(b,p,.3)
GW={'common':0,'rare':.12,'epic':.55,'legend':1.0}
def sil(W,H):
    m=Image.new('L',(W*S,H*S),0); d=ImageDraw.Draw(m)
    def pt(c,r): return ((OX+c*P)*S,(OY+r*P)*S)
    d.polygon([pt(2.5,-.75),pt(3.0,.55),pt(2.97,6.2),pt(2.03,6.2),pt(2.0,.55)],fill=255)
    d.polygon([pt(-.12,6.5),pt(.35,6.06),pt(4.65,6.06),pt(5.12,6.5),pt(4.65,6.94),pt(.35,6.94)],fill=255)
    d.rectangle([pt(2.2,6.9),pt(2.8,9.1)],fill=255)
    cx,cy=2.5,9.5; r=.5
    d.polygon([pt(cx,cy-r),pt(cx+r,cy),pt(cx,cy+r),pt(cx-r,cy)],fill=255)
    return m
def seamless(assign,backing=False):
    W,H=5*P+120,10*P+120
    colr=np.zeros((H,W,3)); msk=np.zeros((H,W)); glow=np.zeros((H,W,3))
    for (c,r) in GS.cells:
        a=assign.get((c,r)); x0,y0=OX+c*P,OY+r*P
        col=tcol(*a) if a else np.array([58.,60,68]); w=GW[a[1]] if a else 0
        colr[y0:y0+P,x0:x0+P]=col; msk[y0:y0+P,x0:x0+P]=1; glow[y0:y0+P,x0:x0+P]=(tcol(a[0],'legend') if a else 0)*w
    def blur(arr,rad):
        if arr.ndim==2: return np.asarray(Image.fromarray((arr*255).astype('uint8')).filter(ImageFilter.GaussianBlur(rad)),float)/255
        return np.asarray(Image.fromarray(np.clip(arr,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(rad)),float)
    rad=P*.42; bm=np.maximum(blur(msk,rad),1e-3); field=blur(colr*msk[...,None],rad)/bm[...,None]
    bm2=np.maximum(blur(msk,P*1.2),1e-3); wide=blur(colr*msk[...,None],P*1.2)/bm2[...,None]
    k=np.clip(blur(msk,rad)*4,0,1)[...,None]; field=field*k+wide*(1-k)
    sm=np.asarray(sil(W,H).resize((W,H),Image.LANCZOS),float)/255
    yy,xx=np.mgrid[0:H,0:W].astype(float); cxp=OX+2.5*P
    shade=np.ones((H,W))
    blade=(yy<OY+6.05*P)
    shade=np.where(blade,np.where(xx<cxp,1.18,.74),shade)
    gd=(yy>=OY+6.05*P)&(yy<OY+6.95*P); shade=np.where(gd,np.where(yy<OY+6.5*P,1.15,.76),shade)
    gr=(yy>=OY+6.95*P)&(yy<OY+9.02*P); shade=np.where(gr,.55+.25*np.cos((xx-cxp)/(P*.3)*1.4)+.08*np.sin(yy/7.0),shade)
    pm=(yy>=OY+9.02*P); shade=np.where(pm,np.where((xx-cxp)+(yy-(OY+9.5*P))<0,1.15,.75),shade)
    rgb=field*shade[...,None]
    # ridge highlight + diagonal glints
    ridge=np.exp(-((xx-cxp)/1.6)**2)*blade*(yy>OY-.5*P); rgb+=ridge[...,None]*120
    gl=np.exp(-(((xx-cxp)+ (yy-(OY+1.6*P))*.9)/5.0)**2)*blade*(xx<cxp); rgb+=gl[...,None]*110
    gl2=np.exp(-(((xx-cxp)+ (yy-(OY+4.1*P))*.9)/3.0)**2)*blade*(xx<cxp); rgb+=gl2[...,None]*70
    # edge: erode for rim
    smi=Image.fromarray((sm*255).astype('uint8'))
    inner=np.asarray(smi.filter(ImageFilter.MinFilter(5)),float)/255; rim=np.clip(sm-inner,0,1)
    rgb=rgb*(1-rim[...,None]*.0)+rim[...,None]*np.where((xx<cxp)[...,None],70,-60)
    g=blur(glow,P*.5)*1.25; ga=np.clip(g.max(axis=2)/255,0,1)
    out=np.zeros((H,W,4))
    alpha=np.maximum(sm,ga*.85*(1-sm))
    base=np.where(sm[...,None]>0, rgb+g*.35, 0)
    gcol=g/np.maximum(g.max(axis=2,keepdims=True),1)*255
    out[...,:3]=base*sm[...,None]+gcol*(1-sm[...,None]); out[...,3]=alpha*255
    im=Image.fromarray(np.clip(out,0,255).astype('uint8'),'RGBA')
    # dark outline behind
    ol=smi.filter(ImageFilter.MaxFilter(7)); bg=Image.new('RGBA',(W,H),(14,11,12,0)); bg.putalpha(ol)
    res=Image.new('RGBA',(W,H),(0,0,0,0)); res.alpha_composite(bg); res.alpha_composite(im)
    return res
if __name__=="__main__":
    import equip as EQ
    sets=[('themed',GS.themed),('guard',EQ.guard),('mixed',GS.mixed),('part',GS.part)]
    sh=Image.new('RGB',(4*450,780),(22,17,19))
    for k,(n,a) in enumerate(sets):
        i=seamless(a); i.save(f'bl_{n}.png'); sh.paste(i,(k*450,0),i)
    sh.save('bl_preview.jpg',quality=88)
