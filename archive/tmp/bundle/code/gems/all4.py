exec(open('all3.py').read().split("os.makedirs('out3'")[0])
def tintmap(pal_ring1,pal_ring2,table):
    im=Image.new('RGB',(W,W),(128,128,128)); d=ImageDraw.Draw(im)
    for i in range(8):
        d.polygon([px(p) for p in (O[i],O[(i+1)%8],M[(i+1)%8],M[i])],fill=tuple(int(v) for v in hexc(pal_ring1[i%len(pal_ring1)])))
        d.polygon([px(p) for p in (M[i],M[(i+1)%8],T[(i+1)%8],T[i])],fill=tuple(int(v) for v in hexc(pal_ring2[i%len(pal_ring2)])))
    a,b=hexc(table[0]),hexc(table[1]); tg=np.clip(((xx-px((27,27))[0])+(yy-px((27,27))[1]))/(2*46*U),0,1)[...,None]
    arr=np.asarray(im,float); arr=arr*(1-TM[...,None])+(a*(1-tg)+b*tg)*TM[...,None]
    return np.asarray(Image.fromarray(arr.astype('uint8')).filter(ImageFilter.GaussianBlur(2.2*U)),float)
SHEEN=np.asarray(Image.fromarray((mask_poly([(10,34),(34,10),(74,10),(10,74)])*255).astype('uint8')).filter(ImageFilter.GaussianBlur(9*U)),float)/255
def extras(rgb,g,tier,Vm):
    low=tier=='common'
    if g.get('soft'):
        bl=np.asarray(Image.fromarray(np.clip(rgb,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(3*U)),float); rgb=rgb*(1-g['soft'])+bl*g['soft']
    if g.get('tint') is not None:
        k=g['tk']*(.5 if low else 1)
        k=k*(Vm[...,None]**g['tpow']) if g.get('tpow') else k
        rgb=rgb*(1-k)+g['tint']*(.5+.6*Vm[...,None])*k
    if g.get('sheen'):
        rgb=rgb+SHEEN[...,None]*hexc(g['sheen'])*(.18 if low else .55)
    return rgb
def low(name,g,tier):
    t=TP[tier]; rgb=col(g,lambda gg:ramps(gg,tier),V,tier)
    rgb=rgb+EDGE[...,None]*255*t['edge']+SPEC[...,None]*255*t['spec']
    if t['cloud']:
        gr=rgb.mean(axis=2,keepdims=True); rgb=rgb*.85+gr*.15; rgb=rgb*(.8+.3*NOISE)[...,None]
    rgb=rgb+RIM[...,None]*255*t['rim']; rgb=rgb*(1-.45*DRIM)[...,None]
    alpha=GM.copy(); out=rgb
    if t['halo']:
        ha=np.clip(HALO['s']*t['halo'],0,1)*(1-GM); out=rgb*GM[...,None]+hexc(g['halo'])[None,None,:]*(1-GM[...,None]); alpha=np.maximum(alpha,ha)
    return save(out,alpha,name,tier)
NEW={
 'opal':dict(deep='#4c5c78',mid='#aec2dc',bright='#e6f0fc',pale='#ffffff',halo='#bcd4ff',
    tint=tintmap(['#ff9ec8','#8ef0c8','#b8a0ff','#ffc890','#86d4ff','#f4f09a','#ff9ec8','#8ef0c8'],['#86d4ff','#ffb0d8','#a8f0b0','#c8a8ff','#ffd8a0','#90e8e0','#f0a0e0','#a0c8ff'],('#ffc0e0','#a0e4ff')),tk=.42),
 'moonstone':dict(deep='#14224e',mid='#4c70c8',bright='#9cc0ff',pale='#f0f6ff',halo='#6c9cff',soft=.55,sheen='#bcdcff'),
 'labradorite':dict(deep='#05090f',mid='#17242e',bright='#33505c',pale='#b8d0d8',halo='#30b0d8',
    tint=tintmap(['#18c8d0','#2c70ff','#18c8d0','#f0c038','#38e098','#2c70ff','#18c8d0','#f0c038'],['#2c70ff','#18c8d0','#f0c038','#2c70ff','#18c8d0','#38e098','#2c70ff','#18c8d0'],('#30d8e0','#3070ff')),tk=1.0,tpow=1.5),
}
GEMS=[(n,NEW.get(n,g)) for n,g in GEMS]
tiers=['common','rare','epic','legend']
prev=Image.new('RGB',(4*250,3*250),(22,17,19)); r=0
for n,g in GEMS:
    if n in NEW:
        low(n,g,'common'); low(n,g,'rare'); epic2(n,g); legend2(n,g)
        sheet=Image.new('RGBA',(4*F,F),(0,0,0,0))
        for c,t in enumerate(tiers):
            im=Image.open(f'out3/{n}_{t}.png'); sheet.paste(im,(c*F,0)); s=im.resize((250,250),Image.LANCZOS); prev.paste(s,(c*250,r*250),s)
        sheet.save(f'out3/sheet_{n}.png'); r+=1
prev.save('p5.jpg',quality=88)
with zipfile.ZipFile('pixbypix-gem-blocks-v4.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir('out3')): z.write(f'out3/{f}',f)
