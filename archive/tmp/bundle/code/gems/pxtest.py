import sys; sys.path.insert(0,'/home/claude/trailer')
from PIL import Image, ImageDraw
import numpy as np
from sprites import sprite
import gemsword as GS, blend as BL, equip as EQ
def soldier(assign,scale,pal='knight',tilt=-14,pixel=True):
    cell=scale*2.1; f=cell/66
    sw=BL.seamless(assign); sw=sw.resize((int(sw.width*f),int(sw.height*f)),Image.LANCZOS)
    hx,hy=225*f,(60+8*66)*f
    big=Image.new('RGBA',(sw.width*3,sw.height*3),(0,0,0,0)); big.alpha_composite(sw,(int(big.width/2-hx),int(big.height/2-hy)))
    big=big.rotate(tilt,resample=Image.BICUBIC)
    spr=sprite('human',pal,scale)
    W=(spr.width+int(cell*8))//scale*scale; H=(spr.height+int(cell*7))//scale*scale
    sx=int(cell*2)//scale*scale; sy=H-spr.height
    px,py=sx+14.5*scale,sy+13.5*scale
    layer=Image.new('RGBA',(W,H),(0,0,0,0)); layer.alpha_composite(big,(int(px-big.width/2),int(py-big.height/2)))
    if pixel:
        small=layer.resize((W//scale,H//scale),Image.BOX); a=np.asarray(small).copy()
        al=a[...,3].astype(int); solid=al>150; g=(al>40)&~solid
        rgb=a[...,:3].astype(float)
        rgb=np.where(solid[...,None],np.clip((rgb/ np.maximum(al[...,None],1)*255) if False else rgb,0,255),rgb)
        # quantize colours a little for a pixel-art feel
        rgb=(np.round(rgb/24)*24).clip(0,255)
        a[...,:3]=rgb.astype('uint8'); a[...,3]=np.where(solid,255,np.where(g,90,0)).astype('uint8')
        # dark outline around solid pixels
        o=np.zeros_like(solid)
        o[1:,:]|=solid[:-1,:]; o[:-1,:]|=solid[1:,:]; o[:,1:]|=solid[:,:-1]; o[:,:-1]|=solid[:,1:]
        ol=o&~solid; a[ol]=(23,17,15,255)
        layer=Image.fromarray(a,'RGBA').resize((W,H),Image.NEAREST)
    im=Image.new('RGBA',(W,H),(0,0,0,0)); im.alpha_composite(spr,(sx,sy)); im.alpha_composite(layer)
    d=ImageDraw.Draw(im); hxp=int(px//scale*scale); hyp=int(py//scale*scale)
    d.rectangle([hxp-scale,hyp-scale,hxp+scale-1,hyp+scale-1],fill=(18,12,10,255)); d.rectangle([hxp-scale+ (scale//3),hyp-scale+(scale//3),hxp+scale-1-(scale//3),hyp+scale-1-(scale//3)],fill=(222,180,140,255))
    return im
a=soldier(GS.themed,16,pixel=False); b=soldier(GS.themed,16,pixel=True)
cmp=Image.new('RGBA',(a.width+b.width+60,max(a.height,b.height)),(0,0,0,0)); cmp.alpha_composite(a,(0,0)); cmp.alpha_composite(b,(a.width+60,0)); cmp.save('px_compare.png')
items=[(GS.themed,8,'knight'),(EQ.guard,8,'hero'),(GS.mixed,8,'berserker'),(GS.part,8,'ember'),(GS.themed,5,'knight'),(EQ.guard,5,'hero')]
ims=[soldier(x,s,p) for x,s,p in items]; W=sum(i.width for i in ims)+30*(len(ims)-1); H=max(i.height for i in ims)
out=Image.new('RGBA',(W,H),(0,0,0,0)); x=0
for i in ims: out.alpha_composite(i,(x,H-i.height)); x+=i.width+30
out.save('px_builds.png'); print(cmp.size,out.size)
sh=Image.new('RGB',(max(cmp.width,out.width),cmp.height+out.height+20),(22,17,19)); sh.paste(cmp,(0,0),cmp); sh.paste(out,(0,cmp.height+20),out); sh.save('px_preview.jpg',quality=88)
