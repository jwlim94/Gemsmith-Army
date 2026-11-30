import sys, json, io, base64, numpy as np
sys.path.insert(0,'/home/claude/gems')
from PIL import Image
import frames2, soldier3 as s3
def export(fid):
    f=frames2.BYID[fid]; cells=list(f['cells']); old=frames2.col
    def lay(colfn,assign):
        frames2.col=colfn
        try: return np.asarray(frames2.sword_layer(f,assign)).astype(np.float32)
        finally: frames2.col=old
    full={c:('g',i) for i,c in enumerate(cells)}
    K=lay(lambda a:(0,0,0),full)
    Rs=[lay(lambda a,i=i:(255,255,255) if a and a[1]==i else (0,0,0),full) for i in range(len(cells))]
    # linearity check against a random colouring
    rng=np.random.default_rng(1); cols=rng.integers(40,255,(len(cells),3))
    T=lay(lambda a:tuple(int(v) for v in cols[a[1]]),full)
    rec=K[...,:3].copy()
    for i,R in enumerate(Rs): rec+= (R[...,:3]-K[...,:3])*cols[i]/255
    err=np.abs(rec-T[...,:3])[T[...,3]>10]; print(fid,'size',K.shape,'cells',len(cells),'recon err mean',err.mean().round(2),'p99',np.percentile(err,99).round(1))
    return f,cells,K,Rs
if __name__=='__main__':
    for fid in sys.argv[1:]: export(fid)

def pack(fid, hmax=620):
    f,cells,K,Rs=export(fid)
    a=K[...,3]; ys,xs=np.where(a>8); x0,y0,x1,y1=xs.min()-4,ys.min()-4,xs.max()+5,ys.max()+5
    sc=min(1.0,hmax/max(y1-y0,x1-x0)); W,H=int((x1-x0)*sc),int((y1-y0)*sc)
    rs=lambda arr,mode:np.asarray(Image.fromarray(arr.clip(0,255).astype(np.uint8),mode).crop((x0,y0,x1,y1)).resize((W,H),Image.LANCZOS))
    Kc=rs(K,'RGBA'); Ds=[rs((R[...,:3]-K[...,:3]).mean(2),'L') for R in Rs]
    def uri(arr,mode):
        b=io.BytesIO(); Image.fromarray(arr,mode).save(b,'PNG',optimize=True); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
    packs=[]
    for i in range(0,len(Ds),3):
        ch=Ds[i:i+3]+[np.zeros((H,W),np.uint8)]*(3-len(Ds[i:i+3])); packs.append(uri(np.dstack(ch),'RGB'))
    part={}
    for k in ('blade','horns','guard','grip','pommel'):
        for c in f.get(k,[]): part[c]=k
    meta=dict(id=fid,name=f['name'],tier=f['tier'],cols=f['cols'],rows=f['rows'],cells=[[c[0],c[1],part[c]] for c in cells],w=W,h=H,sc=sc,x0=int(x0),y0=int(y0),fw=32*s3.S,base=uri(Kc,'RGBA'),packs=packs)
    # preview with a sample colouring
    GEMC=[(226,50,74),(255,218,48),(162,92,224),(214,236,255),(44,190,112),(240,116,32),(54,114,236),(52,206,200)]
    rgb=Kc[...,:3].astype(np.float32)
    for i,D in enumerate(Ds): rgb+=D[...,None].astype(np.float32)*np.array(GEMC[i%8])/255
    Image.fromarray(np.dstack([rgb.clip(0,255).astype(np.uint8),Kc[...,3]]),'RGBA').save(f'/tmp/prev_{fid}.png')
    print(fid,'packed',W,H,'bytes',sum(len(p) for p in packs)+len(meta['base']))
    return meta
if __name__=='__main__' and False: pass
