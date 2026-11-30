import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
import blend as BL, gemsword as GS, equip as EQ
OUT=(23,17,15,255); OW=9
def hx(h,a=255):
    if isinstance(h,tuple): return tuple(h[:3])+(a,)
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))+(a,)
def mix(a,b,t): A=hx(a);B=hx(b); return tuple(int(A[i]*(1-t)+B[i]*t) for i in range(3))+(255,)
def circ(d,c,r,fill): d.ellipse([c[0]-r-OW,c[1]-r-OW,c[0]+r+OW,c[1]+r+OW],fill=OUT); d.ellipse([c[0]-r,c[1]-r,c[0]+r,c[1]+r],fill=fill)
def rrect(d,b,r,fill): d.rounded_rectangle([b[0]-OW,b[1]-OW,b[2]+OW,b[3]+OW],radius=r+OW,fill=OUT); d.rounded_rectangle(b,radius=r,fill=fill)
def pol(d,pts,fill):
    d.line(pts+[pts[0]],fill=OUT,width=OW*2,joint='curve'); d.polygon(pts,fill=OUT); d.polygon(pts,fill=fill)
def glow(im,layer,col,blur=18,amt=1.0):
    a=layer.split()[3].filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(min(255,v*amt)))
    g=Image.new('RGBA',im.size,hx(col,0)); g.putalpha(a); im.alpha_composite(g)
SKIN='#e6b88e'
def unit(cls,accent,weapon,armor='#aab4be',flip=False,ring=None,cols=None):
    W=H=560; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    cx=230; gy=500
    if ring: d.ellipse([cx-120,gy-22,cx+120,gy+26],fill=hx(ring,90)); d.ellipse([cx-120,gy-22,cx+120,gy+26],outline=hx(ring,230),width=7)
    tn=.08 if cls=='warrior' else .25
    body=mix(armor,accent,tn); dark=mix(mix(armor,'#000000',.35),accent,tn)
    back=Image.new('RGBA',(W,H),(0,0,0,0))
    # legs
    if cls!='mage':
        rrect(d,[cx-34,gy-58,cx-8,gy-4],8,hx('#2c2422')); rrect(d,[cx+8,gy-58,cx+34,gy-4],8,hx('#3a302c'))
    # body
    if cls=='mage': pol(d,[(cx-44,gy-170),(cx+44,gy-170),(cx+74,gy-6),(cx-74,gy-6)],body)
    else: rrect(d,[cx-(56 if cls=='warrior' else 46),gy-170,cx+(56 if cls=='warrior' else 46),gy-50],26,body)
    d.rectangle([cx-(54 if cls=='warrior' else 44),gy-84,cx+(54 if cls=='warrior' else 44),gy-70],fill=dark) if cls!='mage' else None
    d.polygon([(cx+8,gy-150),(cx+30,gy-125),(cx+8,gy-100),(cx-14,gy-125)],fill=hx(accent)); d.line([(cx+8,gy-150),(cx+30,gy-125),(cx+8,gy-100),(cx-14,gy-125),(cx+8,gy-150)],fill=OUT,width=4)
    hc=(cx+4,gy-262); R=102
    if cls=='warrior':
        pol(d,[(hc[0]-60,hc[1]-R+10),(hc[0]-120,hc[1]-R-70),(hc[0]+10,hc[1]-R-50),(hc[0]+30,hc[1]-R+6)],hx(accent))
        circ(d,hc,R,hx(SKIN))
        hl=Image.new('RGBA',(W,H),(0,0,0,0)); hd=ImageDraw.Draw(hl); hd.ellipse([hc[0]-R-4,hc[1]-R-4,hc[0]+R+4,hc[1]+R+4],fill=body); hd.rectangle([0,hc[1]-4,W,H],fill=(0,0,0,0)); im.alpha_composite(hl); d=ImageDraw.Draw(im)
        d.rectangle([hc[0]-R-8,hc[1]-22,hc[0]+R+8,hc[1]+4],fill=OUT); d.rectangle([hc[0]-R-2,hc[1]-16,hc[0]+R+2,hc[1]-2],fill=dark)
    elif cls=='archer':
        pol(d,[(hc[0]-70,hc[1]-70),(hc[0]-150,hc[1]+30),(hc[0]-60,hc[1]+70)],body)
        circ(d,(hc[0]-10,hc[1]-4),R+8,body); d.ellipse([hc[0]-50,hc[1]-70,hc[0]+R+2,hc[1]+86],fill=OUT); d.ellipse([hc[0]-42,hc[1]-62,hc[0]+R-6,hc[1]+78],fill=hx(SKIN))
    else:
        circ(d,hc,R-6,hx(SKIN))
        d.ellipse([hc[0]-150-OW,hc[1]-70-OW,hc[0]+150+OW,hc[1]-14+OW],fill=OUT)
        pol(d,[(hc[0]-92,hc[1]-44),(hc[0]+92,hc[1]-44),(hc[0]+40,hc[1]-170),(hc[0]-70,hc[1]-236)],body)
        d.ellipse([hc[0]-150,hc[1]-70,hc[0]+150,hc[1]-14],fill=body)
        d.polygon([(hc[0]-84,hc[1]-74),(hc[0]+86,hc[1]-74),(hc[0]+78,hc[1]-98),(hc[0]-82,hc[1]-98)],fill=hx(accent))
    ex=hc[0]+(24 if cls!='archer' else 26); ey=hc[1]+(28 if cls!='mage' else 34)
    for dx in (0,44): d.rounded_rectangle([ex+dx-9,ey-18,ex+dx+9,ey+18],radius=8,fill=OUT)
    for dx in (0,44): d.ellipse([ex+dx-4,ey-14,ex+dx+3,ey-6],fill=(255,255,255,255))
    hand=(cx+92,gy-112)
    wl=Image.new('RGBA',(W,H),(0,0,0,0)); wd=ImageDraw.Draw(wl)
    if weapon=='sword':
        sw=BL.seamless(cols); f=.56; sw=sw.resize((int(sw.width*f),int(sw.height*f)),Image.LANCZOS)
        big=Image.new('RGBA',(1200,1200),(0,0,0,0)); big.alpha_composite(sw,(int(600-225*f),int(600-(60+8*66)*f))); big=big.rotate(-24,resample=Image.BICUBIC)
        wl.alpha_composite(big,(hand[0]-600,hand[1]-600))
    elif weapon=='bow':
        n=120; pts=[]
        for i in range(n+1):
            t=i/n; y=hand[1]-140+280*t; x=hand[0]+6+58*math.sin(math.pi*t); pts.append((x,y))
        for p in pts: wd.ellipse([p[0]-20,p[1]-20,p[0]+20,p[1]+20],fill=OUT)
        for i in range(n):
            t=i/n; k=t*(len(cols)-1); a=int(k); c=mix(cols[a],cols[min(a+1,len(cols)-1)],k-a); wd.ellipse([pts[i][0]-12,pts[i][1]-12,pts[i][0]+12,pts[i][1]+12],fill=c)
        wd.line([(p[0]-5,p[1]) for p in pts[6:-6]],fill=(255,255,255,110),width=4)
        wd.line([pts[0],(hand[0]+6,hand[1]),pts[-1]],fill=(240,232,220,255),width=4)
        g=Image.new('RGBA',(W,H),(0,0,0,0)); glow(g,wl,cols[len(cols)//2],22,.9); g.alpha_composite(wl); wl=g
    else:
        sx=hand[0]+8
        wd.rectangle([sx-11-OW,gy-330-OW,sx+11+OW,gy-8+OW],fill=OUT); wd.rectangle([sx-11,gy-330,sx+11,gy-8],fill=mix('#6b4a2e',cols[0],.25))
        orb=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(orb); oc=(sx,gy-372)
        od.polygon([(oc[0],oc[1]-62),(oc[0]+50,oc[1]),(oc[0],oc[1]+62),(oc[0]-50,oc[1])],fill=OUT)
        od.polygon([(oc[0],oc[1]-50),(oc[0]+40,oc[1]),(oc[0],oc[1]+50),(oc[0]-40,oc[1])],fill=hx(cols[0]))
        od.polygon([(oc[0],oc[1]-50),(oc[0],oc[1]+50),(oc[0]-40,oc[1])],fill=mix(cols[0],'#ffffff',.45)); od.polygon([(oc[0],oc[1]-50),(oc[0]+40,oc[1]),(oc[0],oc[1])],fill=mix(cols[0],'#ffffff',.15))
        g=Image.new('RGBA',(W,H),(0,0,0,0)); glow(g,orb,cols[0],34,1.6); g.alpha_composite(wl); g.alpha_composite(orb); wl=g
    im.alpha_composite(wl); d=ImageDraw.Draw(im)
    circ(d,hand,22,hx(SKIN))
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    return im
RUBY=GS.themed; ICE=EQ.guard
ENR={k:(('amethyst' if v[0] in('ruby',) else 'obsidian' if v[0]=='topaz' else v[0]),v[1]) for k,v in GS.themed.items()}
U={'warrior':lambda **k:unit('warrior','#ff3c5c','sword',cols=RUBY,**k),
   'archer':lambda **k:unit('archer','#2ede7e','bow',armor='#6c8a52',cols=['#c0ffdc','#2ede7e','#ffca28','#2ede7e','#0a964a'],**k),
   'mage':lambda **k:unit('mage','#6c9cff','staff',armor='#5c4c90',cols=['#9cc0ff'],**k)}
def row(cls):
    b=U[cls](); sizes=[420,128,96,64,44]; gap=40
    Wd=sum(sizes)+gap*(len(sizes)-1); out=Image.new('RGBA',(Wd,420),(0,0,0,0)); x=0
    for s in sizes:
        r=b.resize((s,s),Image.LANCZOS); out.alpha_composite(r,(x,420-s)); x+=s+gap
    return out
for c in U: row(c).save(f'mini_{c}.png')
# battle mock at in-game size
S=84; bw,bh=1280,420
bt=Image.new('RGBA',(bw,bh),(0,0,0,0)); d=ImageDraw.Draw(bt)
d.rectangle([0,150,bw,bh],fill=(35,27,29,255)); d.line([(0,150),(bw,150)],fill=(58,47,51,255),width=2)
ally=[('mage',170,190),('archer',150,270),('archer',190,350),('warrior',400,190),('warrior',380,270),('warrior',420,350)]
E={'warrior':lambda:unit('warrior','#ac5cff','sword',armor='#5a4a58',cols=ENR,flip=True,ring='#e04050'),
   'archer':lambda:unit('archer','#ff8c1e','bow',armor='#5a4a40',cols=['#ffdcae','#ff8c1e','#c85400','#ff8c1e','#ffdcae'],flip=True,ring='#e04050'),
   'mage':lambda:unit('mage','#2edcd4','staff',armor='#3a4a52',cols=['#2edcd4'],flip=True,ring='#e04050')}
A={c:U[c](ring='#4a90ff').resize((S,S),Image.LANCZOS) for c in U}; EN={c:E[c]().resize((S,S),Image.LANCZOS) for c in E}
items=[(A[c],x,y) for c,x,y in ally]+[(EN[c],bw-x-S,y) for c,x,y in ally]
for i,x,y in sorted(items,key=lambda t:t[2]): bt.alpha_composite(i,(x,y-S+10))
bt.save('mini_battle.png')
sh=Image.new('RGB',(1280,3*430+440),(22,17,19))
for k,c in enumerate(U):
    r=Image.open(f'mini_{c}.png'); sh.paste(r,(20,k*430+5),r)
sh.paste(bt,(0,3*430+10),bt); sh.save('mini_preview.jpg',quality=86)
