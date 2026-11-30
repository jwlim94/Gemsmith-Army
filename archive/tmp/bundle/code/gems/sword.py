import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
SS=3; P=76; SL=66
def hexc(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def grad_fill(img,pts,stops,vertical=False):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; x0,x1,y0,y1=int(min(xs)),int(max(xs))+1,int(min(ys)),int(max(ys))+1
    w,h=x1-x0,y1-y0; t=np.linspace(0,1,h if vertical else w)
    cols=np.stack([np.interp(t,[s[0] for s in stops],[hexc(s[1])[c] for s in stops]) for c in range(3)],axis=-1)
    arr=np.repeat(cols[:,None,:],w,axis=1) if vertical else np.repeat(cols[None,:,:],h,axis=0)
    g=Image.fromarray(arr.astype('uint8'),'RGB'); m=Image.new('L',(w,h),0)
    ImageDraw.Draw(m).polygon([(x-x0,y-y0) for x,y in pts],fill=255); img.paste(g,(x0,y0),m)
def octa(x,y,s,c): return [(x+c,y),(x+s-c,y),(x+s,y+c),(x+s,y+s-c),(x+s-c,y+s),(x+c,y+s),(x,y+s-c),(x,y+c)]
STEEL=[(0,'#4a525c'),(.3,'#aab4be'),(.5,'#e4eaef'),(.52,'#8e98a4'),(1,'#3e454e')]
BRASS=[(0,'#e6c878'),(.5,'#a8843a'),(1,'#5c4418')]
def sword(gems):
    """gems: dict slot->(name,tier). slots b0..b4 (top->bottom), g0,g1,g2"""
    Wd,Hd=340,800; S=SS
    im=Image.new('RGBA',(Wd*S,Hd*S),(0,0,0,0)); d=ImageDraw.Draw(im)
    cx=Wd//2; top=30; bw=104
    by0=top+70; by1=by0+5*P+8
    def sc(pts): return [(x*S,y*S) for x,y in pts]
    OUT=(14,11,12,255)
    blade=[(cx,top),(cx+bw/2,by0),(cx+bw/2,by1),(cx-bw/2,by1),(cx-bw/2,by0)]
    def outlined(pts,stops,vertical=False,o=4):
        d.line(sc(pts+[pts[0]]),fill=OUT,width=o*2*S,joint='curve'); d.polygon(sc(pts),fill=OUT); grad_fill(im,sc(pts),stops,vertical)
    outlined(blade,STEEL)
    d.line(sc([(cx,top+6),(cx,by0)]),fill=(255,255,255,90),width=S)
    gy=by1-2; gw=3*P+34; gh=P+22
    guard=[(cx-gw/2+14,gy),(cx+gw/2-14,gy),(cx+gw/2,gy+14),(cx+gw/2,gy+gh-14),(cx+gw/2-14,gy+gh),(cx-gw/2+14,gy+gh),(cx-gw/2,gy+gh-14),(cx-gw/2,gy+14)]
    outlined(guard,BRASS,True)
    d.line(sc([(cx-gw/2+16,gy+3),(cx+gw/2-16,gy+3)]),fill=(255,244,200,150),width=S)
    hy=gy+gh; hh=120; hw=40
    grip=[(cx-hw/2,hy),(cx+hw/2,hy),(cx+hw/2,hy+hh),(cx-hw/2,hy+hh)]
    outlined(grip,[(0,'#2e1c10'),(.45,'#7a5030'),(1,'#24160c')])
    for k in range(1,8):
        y=hy+k*hh/8; d.line(sc([(cx-hw/2,y+5),(cx+hw/2,y-5)]),fill=(20,12,8,200),width=2*S)
    py=hy+hh-2; pm=octa(cx-30,py,60,16); outlined(pm,BRASS,True)
    slots={f'b{i}':(cx-SL/2,by0+6+i*P+(P-SL)/2-2) for i in range(5)}
    for i in range(3): slots[f'g{i}']=(cx-SL/2+(i-1)*P,gy+(gh-SL)/2)
    for k,(x,y) in slots.items():
        d.polygon(sc(octa(x-3,y-3,SL+6,11)),fill=(10,8,9,255)); grad_fill(im,sc(octa(x,y,SL,9)),[(0,'#0c0a0b'),(1,'#2a2528')],True)
        d.line(sc([(x+9,y+SL),(x+SL-9,y+SL),(x+SL,y+SL-9)]),fill=(255,255,255,40),width=S)
    im=im.resize((Wd,Hd),Image.LANCZOS)
    glow=Image.new('RGBA',(Wd,Hd),(0,0,0,0))
    for k,(name,tier) in gems.items():
        x,y=slots[k]; g=Image.open(f'out3/{name}_{tier}.png'); f=SL/200*1.0; n=int(320*f); g=g.resize((n,n),Image.LANCZOS)
        glow.alpha_composite(g,(int(x+SL/2-n/2),int(y+SL/2-n/2)))
    im.alpha_composite(glow); return im
A=sword({})
B=sword({'b4':('ruby','common'),'b3':('ruby','rare'),'b2':('topaz','common'),'g1':('emerald','common')})
C=sword({'b0':('ruby','epic'),'b1':('ruby','rare'),'b2':('obsidian','rare'),'b3':('topaz','rare'),'b4':('ruby','rare'),'g0':('diamond','rare'),'g1':('opal','legend'),'g2':('emerald','epic')})
for n,i in (('empty',A),('starter',B),('full',C)): i.save(f'sword_{n}.png')
sh=Image.new('RGB',(1020,800),(22,17,19))
for k,i in enumerate((A,B,C)): sh.paste(i,(k*340,0),i)
sh.save('sword_preview.jpg',quality=88)
