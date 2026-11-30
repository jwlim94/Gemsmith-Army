from PIL import Image
import numpy as np, cv2, json, sys
def cut(path):
    a=np.asarray(Image.open(path).convert('RGB')).copy(); h,w=a.shape[:2]
    mask=np.zeros((h+2,w+2),np.uint8); bg=a.copy()
    for seed in [(3,3),(w-4,3),(3,h-4),(w-4,h-4),(w//2,3),(w//2,h-4),(3,h//2),(w-4,h//2)]:
        cv2.floodFill(bg,mask,seed,(255,0,255),(14,14,14),(22,18,14),flags=cv2.FLOODFILL_FIXED_RANGE|(255<<8)|4)
    m=(mask[1:-1,1:-1]==0).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m); big=1+np.argmax(st[1:,4]); m=(lab==big).astype(np.uint8)*255
    return np.dstack([a,cv2.GaussianBlur(m,(0,0),1.2)])
def base(rgba):                      # body landmarks from the lowest 140 rows: left x, right x, bottom y
    ys,xs=np.where(rgba[...,3]>128); b=ys.max(); sel=ys>b-140; return xs[sel].min(),xs[sel].max(),b
def run(name,closed,opened):
    C=cut(closed); O=cut(opened); lc,rc,bc_=base(C); lo,ro,bo_=base(O)
    sc=(rc-lc)/(ro-lo); PAD=220
    M=np.float32([[sc,0,(lc+rc)/2-(lo+ro)/2*sc+PAD],[0,sc,bc_-bo_*sc+PAD]])
    Ow=cv2.warpAffine(O,M,(1024+2*PAD,1024+2*PAD),flags=cv2.INTER_LANCZOS4,borderValue=(0,0,0,0))
    Cw=np.zeros_like(Ow); Cw[PAD:PAD+1024,PAD:PAD+1024]=C
    def bb(a): ys,xs=np.where(a[...,3]>20); return xs.min(),ys.min(),xs.max(),ys.max()
    b1,b2=bb(Cw),bb(Ow); box=(min(b1[0],b2[0])-6,min(b1[1],b2[1])-6,max(b1[2],b2[2])+6,max(b1[3],b2[3])+6)
    c=Image.fromarray(Cw).crop(box); o=Image.fromarray(Ow).crop(box); c.save(f'{name}_closed.png'); o.save(f'{name}_open.png')
    W,H=c.size; oa=np.asarray(o); lum=oa[...,:3].mean(2)*(oa[...,3]>200)
    ctop=b1[1]-box[1]; cbot=b1[3]-box[1]                      # closed chest spans ctop..cbot; the pool sits around the closed lid seam
    rows=cv2.GaussianBlur(lum[:,W//4:3*W//4].mean(1).reshape(-1,1).astype(np.float32),(1,41),0).ravel()
    lo_,hi_=int(ctop+(cbot-ctop)*.30),int(ctop+(cbot-ctop)*.62); py=lo_+int(np.argmax(rows[lo_:hi_]))
    meta=dict(s=float(W/(b1[2]-b1[0])),pool=float((H-py)/H)); json.dump(meta,open(f'{name}.json','w'))
    print(name,'scale',round(float(sc),4),'size',(W,H),'poolY',py,meta)
    s=Image.new('RGB',(W*3,H),(122,47,240)); s.paste(c,(0,0),c); s.paste(o,(W,0),o); bl=Image.blend(c,o,.5); s.paste(bl,(W*2,0),bl); s.resize((W*3//2,H//2)).save(f'/tmp/al_{name}.jpg',quality=88)
U='/mnt/user-data/uploads/'
run('gold',U+'c282620c-image.jpg',U+'0ef76152-image.jpg')
run('purple',U+'78d449f2-image.jpg',U+'cb34d4fb-image.jpg')
