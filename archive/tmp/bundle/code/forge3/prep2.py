import numpy as np, cv2, json, io, base64
from PIL import Image
from scipy import ndimage as ndi
U='/mnt/user-data/uploads/'
B=json.load(open('blank.json')); lab=np.load('blank_lab.npy'); im=np.asarray(Image.open('blank.png')); A=im[...,:3]; al=im[...,3]>0
H,W=al.shape; V=cv2.cvtColor(A,cv2.COLOR_RGB2HSV)[...,2]; yy,xx=np.mgrid[0:H,0:W]
c=B['comps']; blade_c,strip_c,grip_c,cab_c=c[0],c[1],c[2],c[3]
fill=lambda m:ndi.binary_fill_holes(ndi.binary_closing(m,iterations=4))
R={}
R['blade']=ndi.binary_erosion(fill(al&(V>70)&(yy<blade_c[4]+3)&(xx>blade_c[1]-12)&(xx<blade_c[3]+12)),iterations=1)
for k,cc in (('strip',strip_c),('grip',grip_c),('cab',cab_c)): R[k]=fill(lab==cc[5])
ids=np.zeros((H,W),np.uint8); bbox={}
for n,k in enumerate(('blade','strip','grip','cab'),1):
    ids[R[k]]=n; ys,xs=np.where(R[k]); bbox[k]=[int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1]
print('regions',bbox)
T=np.asarray(Image.open(U+'8c68d2bc-image.jpg').convert('RGB')); lab2=np.load('ruby_lab.npy'); RC=json.load(open('ruby.json'))
swords=[sorted(RC[i:i+4] if False else [], key=lambda v:v) for i in range(0)]
cols=[[],[],[],[]]
for cc in RC: cols[min(3,int(((cc[1]+cc[3])/2)/256))].append(cc)
tex=[]
for t,cs in enumerate(cols):
    assert len(cs)==4,(t,len(cs)); cs.sort(key=lambda v:v[2]); parts=dict(blade=cs[0],strip=cs[1],grip=cs[2],cab=cs[3])
    out=np.zeros((H,W,3),np.float32)
    for k,cc in parts.items():
        _,x0,y0,x1,y1,li=cc; m=lab2[y0:y1,x0:x1]==li; patch=T[y0:y1,x0:x1].copy()
        idx=ndi.distance_transform_edt(~ndi.binary_erosion(m,iterations=7),return_distances=False,return_indices=True); patch=patch[idx[0],idx[1]]   # push ruby colour out past the edge
        bx0,by0,bx1,by1=bbox[k]; pr=np.asarray(Image.fromarray(patch).resize((bx1-bx0,by1-by0),Image.LANCZOS)).astype(np.float32)
        sel=R[k][by0:by1,bx0:bx1]; out[by0:by1,bx0:bx1][sel]=pr[sel]
    tex.append(out)
sc=640/H; w,h=int(W*sc),640
rs=lambda a,mode,res=Image.LANCZOS:Image.fromarray(a,mode).resize((w,h),res)
def uri(img,fmt,**kw):
    b=io.BytesIO(); img.save(b,fmt,**kw); return f'data:image/{fmt.lower()};base64,'+base64.b64encode(b.getvalue()).decode()
meta=dict(w=w,h=h,metal=uri(rs(im,'RGBA'),'PNG',optimize=True),ids=uri(rs(ids,'L',Image.NEAREST),'PNG',optimize=True),
          soft=uri(rs((ndi.gaussian_filter((ids>0).astype(np.float32),1.0)*255).astype(np.uint8),'L'),'PNG',optimize=True),
          tex=[uri(rs(t.clip(0,255).astype(np.uint8),'RGB'),'WEBP',quality=92) for t in tex],
          regions=[dict(k=k,b=[v*sc for v in bbox[k]],cols=cl,rows=rw,base=bs) for k,cl,rw,bs in (('blade',2,5,0),('strip',4,1,10),('grip',1,2,14),('cab',1,1,16))])
json.dump(meta,open('art_knight.json','w')); print('canvas',w,h,'bytes',len(json.dumps(meta)))
# preview: the four grade textures laid over the blank frame
sheet=Image.new('RGB',(W*5+60,H+20),(122,47,240)); base=Image.fromarray(im,'RGBA'); sheet.paste(base,(10,10),base)
for t in range(4):
    comp=im.copy(); comp[...,:3][ids>0]=tex[t][ids>0]; ci=Image.fromarray(comp,'RGBA'); sheet.paste(ci,(10+(t+1)*(W+10),10),ci)
sheet.resize((sheet.size[0]*2//3,sheet.size[1]*2//3)).save('/tmp/art_prev.jpg',quality=90)
