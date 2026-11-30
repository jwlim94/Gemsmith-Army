from PIL import Image, ImageDraw
import numpy as np, cv2, pickle
from scipy import ndimage as ndi
im=Image.open('/mnt/user-data/uploads/6e9823a9-image.jpg').convert('RGB'); a=np.asarray(im).astype(np.uint8); H,W=a.shape[:2]
d=np.abs(a.astype(int)-np.array([50,49,53])).sum(2)
lab,n=ndi.label(d<26); bg=lab==lab[5,5]; alpha=ndi.binary_fill_holes(~bg); alpha=ndi.binary_opening(alpha,iterations=2)
lab,n=ndi.label(alpha); alpha=lab==(1+int(np.argmax(ndi.sum(alpha,lab,range(1,n+1)))))
def poly(p):
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(p,fill=255); return np.asarray(m)>0
HEAD=poly([(250,200),(770,200),(770,400),(735,402),(692,430),(688,500),(652,556),(600,582),(520,592),(440,580),(385,557),(349,520),(338,447),(285,445),(250,440)])
NEAR=poly([(366,668),(370,636),(384,604),(410,588),(452,590),(472,610),(475,650),(458,682),(452,700),(470,716),(473,746),(458,774),(420,785),(384,778),(370,752),(374,716),(373,682)])
FAR=poly([(652,590),(668,618),(684,655),(705,690),(712,722),(704,754),(676,764),(654,754)])
FOOTL=poly([(405,804),(512,804),(512,876),(405,876)]); FOOTR=poly([(530,802),(640,802),(640,866),(530,866)])
TORSOFULL=poly([(366,602),(398,558),(470,584),(540,592),(610,580),(650,558),(656,600),(656,762),(642,800),(600,814),(450,817),(390,802),(360,772),(348,742),(348,712),(364,700),(366,640)])
head=alpha&HEAD; near=alpha&NEAR&~HEAD; far=alpha&FAR&~HEAD; fl=alpha&FOOTL; fr=alpha&FOOTR
vis=alpha&~head&~near&~far&~fl&~fr
hole=(TORSOFULL&~vis)|(ndi.binary_dilation(near|head,iterations=5)&TORSOFULL)
hole&=TORSOFULL
filled=cv2.inpaint(cv2.cvtColor(a,cv2.COLOR_RGB2BGR),(hole*255).astype(np.uint8),9,cv2.INPAINT_TELEA); filled=cv2.cvtColor(filled,cv2.COLOR_BGR2RGB)
torso=vis|TORSOFULL
def layer(rgb,m,feather=1.0):
    al=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(feather)))
    return Image.fromarray(np.dstack([rgb,al]),'RGBA')
# feet: extend upward so no gap shows when they move
def extend_up(m,rgb,n=26):
    rgb=rgb.copy(); m=m.copy(); ys,xs=np.where(m); top=ys.min()
    for x in range(xs.min(),xs.max()+1):
        col=np.where(m[:,x])[0]
        if len(col)==0: continue
        t=col.min()
        if t>top+8: continue
        rgb[t-n:t+10,x]=rgb[t+16,x]; m[t-n:t,x]=True
    return m,rgb
flm,flrgb=extend_up(fl,a); frm,frrgb=extend_up(fr,a)
L=dict(head=layer(a,head),near=layer(a,near),far=layer(a,far),footl=layer(flrgb,flm),footr=layer(frrgb,frm),torso=layer(filled,torso))
for k,v in L.items(): v.save(f'p_{k}.png')
# debug sheet
sh=Image.new('RGB',(W*3//2,H),(60,20,60))
for i,k in enumerate(('torso','head','near')):
    t=Image.new('RGB',(W,H),(200,0,200)); t.paste(L[k],(0,0),L[k]); sh.paste(t.resize((W//2,H//2)),(i*W//2,0))
for i,k in enumerate(('far','footl','footr')):
    t=Image.new('RGB',(W,H),(200,0,200)); t.paste(L[k],(0,0),L[k]); sh.paste(t.resize((W//2,H//2)),(i*W//2,H//2))
sh.crop((0,80,W*3//2,H)).save('parts_debug.png')
