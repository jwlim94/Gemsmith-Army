src=open('all.py').read().split("os.makedirs('out'")[0]
exec(src)
import shutil
WH=np.array([255.,255,255])
# legend table: hard diagonal split, bright upper-left / deeper lower-right
dsplit=np.clip((( (xx-OFF)+(yy-OFF))/U-100)/3+.5,0,1)   # 0 upper-left, 1 lower-right
V_LEG=V*(1-TM)+(.93-.5*dsplit)*TM
RIM_ALL=line_mask(O,.9,blur=.25,closed=True)
H_IN=mask_poly(octa(-2,102,13),blur=4); H_OUT=mask_poly(octa(-7,107,14),blur=11)
def applyV(Vm,stops):
    xs=[s[0] for s in stops]; return np.stack([np.interp(Vm,xs,[s[1][c] for s in stops]) for c in range(3)],axis=-1)
def extras(rgb,g,tier,Vm):
    if g.get('iris'):
        k=g['iris']*(Vm[...,None]**(g.get('irispow',0)) if g.get('irispow') else 1); rgb=rgb*(1-k)+(rgb*.35+IRIS*.75)*k
    return rgb
def col(g,stops,Vm,tier):
    rgb=applyV(Vm,stops(g))
    if g.get('dual'):
        g2=dict(g); g2.update(g['dual']); k=np.clip((DIAG-.3)/.4,0,1)[...,None]; rgb=rgb*(1-k)+applyV(Vm,stops(g2))*k
    return extras(rgb,g,tier,Vm)
def save(out,alpha,name,tier):
    im=Image.fromarray(np.dstack([np.clip(out,0,255),np.clip(alpha,0,1)*255]).astype('uint8'),'RGBA').resize((F,F),Image.LANCZOS)
    im.save(f'out2/{name}_{tier}.png'); return im
def epic2(name,g):   # previous legend look, without the star flare
    rgb=col(g,lambda gg:ramps(gg,'legend'),V,'epic')
    core=mixc(hexc(g['bright']),hexc(g['pale']),.5); halo=hexc(g['halo'])
    rgb=rgb+EDGE[...,None]*255*.26+SPEC[...,None]*255*.4+CORE[...,None]*core*.6
    rgb=rgb+RIM[...,None]*255*.9; rgb=rgb*(1-.4*DRIM)[...,None]
    ha=np.clip(HALO['l']*.8,0,1)*(1-GM)
    return save(rgb*GM[...,None]+halo[None,None,:]*(1-GM[...,None]),np.maximum(GM,ha),name,'epic')
def legend2(name,g):
    def st(gg):
        m,b,p=[hexc(gg[k]) for k in ('mid','bright','pale')]
        if gg.get('dark'): return ramps(gg,'legend')
        return [(0,mixc(m,b,.5)),(.35,mixc(b,p,.3)),(.7,mixc(p,WH,.15)),(1,mixc(p,WH,.7))]
    rgb=col(g,st,V_LEG,'legend')
    halo=hexc(g['halo'])
    rgb=rgb+EDGE[...,None]*255*.2+CORE[...,None]*255*.12+SPEC[...,None]*255*.25
    rgb=rgb+RIM_ALL[...,None]*255*.9
    ao=np.clip(H_OUT*1.15,0,1); ai=np.clip(H_IN*1.1,0,1)
    hc=mixc(halo,WH,.2)[None,None,:]*(1-ai[...,None])+255*ai[...,None]
    a=np.maximum(ao,ai)*(1-GM)
    return save(rgb*GM[...,None]+hc*(1-GM[...,None]),np.maximum(GM,a),name,'legend')
os.makedirs('out2',exist_ok=True)
tiers=['common','rare','epic','legend']
prev=Image.new('RGB',(4*250,len(GEMS)*250),(22,17,19))
for r,(n,g) in enumerate(GEMS):
    for t in ('common','rare'): shutil.copy(f'out/{n}_{t}.png',f'out2/{n}_{t}.png')
    epic2(n,g); legend2(n,g)
    sheet=Image.new('RGBA',(4*F,F),(0,0,0,0))
    for c,t in enumerate(tiers):
        im=Image.open(f'out2/{n}_{t}.png'); sheet.paste(im,(c*F,0)); s=im.resize((250,250),Image.LANCZOS); prev.paste(s,(c*250,r*250),s)
    sheet.save(f'out2/sheet_{n}.png')
prev.crop((0,0,1000,1250)).save('preview2a.jpg',quality=88); prev.crop((0,1750,1000,3250)).save('preview2b.jpg',quality=88)
with zipfile.ZipFile('pixbypix-gem-blocks-v2.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir('out2')): z.write(f'out2/{f}',f)
