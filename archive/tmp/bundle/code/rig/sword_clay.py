# make the code-drawn sword sit with the clay soldier: same outline weight, same upper-left light, soft rounded volume
from PIL import Image, ImageFilter
import numpy as np
from scipy import ndimage as ndi
def clay(path,out,U=3,glow=(226,50,74)):
    sw=Image.open(path).convert('RGBA'); sw=sw.resize((sw.width*U,sw.height*U),Image.LANCZOS)
    pad=40; big=Image.new('RGBA',(sw.width+pad*2,sw.height+pad*2),(0,0,0,0)); big.alpha_composite(sw,(pad,pad))
    a=np.asarray(big).astype(float); al=a[...,3]/255
    m=ndi.gaussian_filter((al>.86).astype(float),2.0)>.5; m=ndi.binary_fill_holes(m)
    rgb=a[...,:3].copy()
    # the old thin outline is inside the mask: push colour from the interior over it
    inner=ndi.binary_erosion(m,iterations=7); idx=ndi.distance_transform_edt(~inner,return_distances=False,return_indices=True)
    rgb=rgb[idx[0],idx[1]]
    # pillow height from distance to edge -> normals -> light from upper left
    d=ndi.distance_transform_edt(m); R=34.; t=np.clip(d/R,0,1); z=np.sqrt(1-(1-t)**2)*R
    z=ndi.gaussian_filter(z,3); gy,gx=np.gradient(z); n=np.dstack([-gx,-gy,np.ones_like(z)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    L=np.array([-.52,-.62,.59]); L/=np.linalg.norm(L); lam=(n@L)
    sh=.96+.46*(lam-L[2])/ (1-L[2]) ; sh=np.clip(sh,.62,1.4)
    spec=np.clip((lam-.90)/.10,0,1)**2*.35
    rgb=np.clip(rgb*sh[...,None]+255*spec[...,None],0,255)
    # ambient occlusion right at the edge, like the soldier's soft dark rim
    rgb*=(.84+.16*np.clip(d/8,0,1))[...,None]
    om=ndi.binary_dilation(m,iterations=6)                      # outline as heavy as the soldier's
    o=np.zeros(a.shape); o[...,:3]=(22,18,24); o[...,3]=ndi.gaussian_filter(om.astype(float),1.0)*255
    ma=ndi.gaussian_filter(m.astype(float),1.0)[...,None]
    o[...,:3]=o[...,:3]*(1-ma)+rgb*ma
    res=Image.fromarray(o.clip(0,255).astype(np.uint8),'RGBA')
    if glow:
        g=np.zeros(a.shape); g[...,:3]=glow; g[...,3]=ndi.gaussian_filter(om.astype(float),16)*110
        gi=Image.fromarray(g.astype(np.uint8),'RGBA'); gi.alpha_composite(res); res=gi
    res.save(out); return res
clay('sword.png','sword_clay.png')
