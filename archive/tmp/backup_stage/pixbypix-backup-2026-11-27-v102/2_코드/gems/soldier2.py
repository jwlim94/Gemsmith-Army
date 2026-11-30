import math
from PIL import Image, ImageDraw, ImageFilter
import blend as BL, gemsword as GS, equip as EQ
OUT=(23,17,15,255); OW=9; W=H=560; cx=230; gy=500; R=100; hc=(cx+4,gy-262)
SKIN='#e8bc94'
def hx(h,a=255):
    if isinstance(h,tuple): return tuple(h[:3])+(a,)
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))+(a,)
def mix(a,b,t): A=hx(a);B=hx(b); return tuple(int(A[i]*(1-t)+B[i]*t) for i in range(3))+(255,)
def circ(d,c,r,fill): d.ellipse([c[0]-r-OW,c[1]-r-OW,c[0]+r+OW,c[1]+r+OW],fill=OUT); d.ellipse([c[0]-r,c[1]-r,c[0]+r,c[1]+r],fill=fill)
def rrect(d,b,r,fill): d.rounded_rectangle([b[0]-OW,b[1]-OW,b[2]+OW,b[3]+OW],radius=r+OW,fill=OUT); d.rounded_rectangle(b,radius=r,fill=fill)
def pol(d,pts,fill): d.line(pts+[pts[0]],fill=OUT,width=OW*2,joint='curve'); d.polygon(pts,fill=OUT); d.polygon(pts,fill=fill)
def limb(d,a,b,w,fill):
    for col,ww in ((OUT,w+OW*2),(fill,w)):
        d.line([a,b],fill=col,width=ww)
        for p in (a,b): d.ellipse([p[0]-ww/2,p[1]-ww/2,p[0]+ww/2,p[1]+ww/2],fill=col)
def over(im,fn):
    l=Image.new('RGBA',im.size,(0,0,0,0)); fn(ImageDraw.Draw(l)); im.alpha_composite(l)
def cut_ellipse(im,c,r,cut_y,fill):
    for col,rr,cy in ((OUT,r+OW,cut_y+OW),(fill,r,cut_y)):
        l=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(l); d.ellipse([c[0]-rr,c[1]-rr,c[0]+rr,c[1]+rr],fill=col); d.rectangle([0,cy,W,H],fill=(0,0,0,0)); im.alpha_composite(l)
def glow(im,layer,col,blur=18,amt=1.0):
    a=layer.split()[3].filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(min(255,v*amt)))
    g=Image.new('RGBA',im.size,hx(col,0)); g.putalpha(a); im.alpha_composite(g)
ARM={'plate':('#b4bdc8','#7c8692'),'leather':('#9a6a3e','#6a4526'),'cloth':('#7a6cae','#52467e')}
def unit(helmet=None,armor=None,accent='#9aa0a8',weapon=None,cols=None,tint=.17,body=True,hair='#5a3a22'):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    shirt='#dcd2c2'; pants='#5a4c40'
    ab=mix(ARM[armor][0],accent,tint) if armor else None; ad=mix(ARM[armor][1],accent,tint) if armor else None
    hand=(cx+92,gy-112); sh=(cx+34,gy-148)
    if body:
        rrect(d,[cx-64,gy-160,cx-40,gy-96],10,mix(shirt,'#000000',.2) if not armor else mix(ad,'#000000',.15))
        if armor!='cloth':
            rrect(d,[cx-34,gy-64,cx-8,gy-12],8,pants); rrect(d,[cx+8,gy-64,cx+34,gy-12],8,mix(pants,'#ffffff',.08))
        rrect(d,[cx-40,gy-24,cx-4,gy-2],8,hx('#2c2422')); rrect(d,[cx+6,gy-24,cx+46,gy-2],8,hx('#3a302c'))
        rrect(d,[cx-46,gy-170,cx+46,gy-52],24,hx(shirt))
        d.polygon([(cx-10,gy-170),(cx+26,gy-170),(cx+8,gy-146)],fill=hx(SKIN))
        over(im,lambda o:o.rectangle([cx+16,gy-160,cx+44,gy-62],fill=(0,0,0,30)))
    if armor=='plate':
        rrect(d,[cx-56,gy-176,cx+56,gy-58],22,ab)
        rrect(d,[cx-54,gy-70,cx-6,gy-40],8,ad); rrect(d,[cx+6,gy-70,cx+54,gy-40],8,ad)
        d.rectangle([cx-56,gy-88,cx+56,gy-72],fill=ad)
        over(im,lambda o:(o.rectangle([cx+20,gy-170,cx+54,gy-90],fill=(0,0,0,34)),o.rectangle([cx-48,gy-168,cx-36,gy-96],fill=(255,255,255,60))))
    elif armor=='leather':
        rrect(d,[cx-50,gy-172,cx+50,gy-56],22,ab)
        d.line([(cx-44,gy-164),(cx+44,gy-74)],fill=ad,width=16); d.rectangle([cx-50,gy-86,cx+50,gy-72],fill=ad)
        d.rectangle([cx-8,gy-90,cx+12,gy-68],fill=OUT); d.rectangle([cx-4,gy-86,cx+8,gy-72],fill=hx(accent))
        over(im,lambda o:o.rectangle([cx+18,gy-166,cx+48,gy-90],fill=(0,0,0,30)))
    elif armor=='cloth':
        pol(d,[(cx-46,gy-172),(cx+46,gy-172),(cx+68,gy-18),(cx-68,gy-18)],ab)
        d.polygon([(cx-52,gy-98),(cx+52,gy-98),(cx+55,gy-80),(cx-55,gy-80)],fill=hx(accent))
        d.line([(cx-64,gy-34),(cx+64,gy-34)],fill=ad,width=8)
        over(im,lambda o:o.polygon([(cx+18,gy-168),(cx+44,gy-168),(cx+64,gy-22),(cx+26,gy-22)],fill=(0,0,0,30)))
    if armor:
        g=(cx+2,gy-128); d.polygon([(g[0],g[1]-24),(g[0]+20,g[1]),(g[0],g[1]+24),(g[0]-20,g[1])],fill=OUT)
        d.polygon([(g[0],g[1]-17),(g[0]+14,g[1]),(g[0],g[1]+17),(g[0]-14,g[1])],fill=hx(accent)); d.polygon([(g[0],g[1]-17),(g[0],g[1]+17),(g[0]-14,g[1])],fill=mix(accent,'#ffffff',.4))
    if body:
        circ(d,(hc[0]-74,hc[1]+22),18,mix(SKIN,'#000000',.12))
        circ(d,hc,R,hx(SKIN))
        over(im,lambda o:o.chord([hc[0]-R,hc[1]-R,hc[0]+R,hc[1]+R],start=20,end=125,fill=(0,0,0,26)))
        if helmet is None:
            cut_ellipse(im,hc,R+2,hc[1]-46,hx(hair)); d=ImageDraw.Draw(im)
            d.polygon([(hc[0]-R+6,hc[1]-48),(hc[0]-R+2,hc[1]+4),(hc[0]-70,hc[1]-48)],fill=hx(hair))
        d=ImageDraw.Draw(im)
        ex=hc[0]+24; ey=hc[1]+26
        for dx in (0,46): d.rounded_rectangle([ex+dx-9,ey-18,ex+dx+9,ey+18],radius=8,fill=OUT); d.ellipse([ex+dx-4,ey-14,ex+dx+3,ey-6],fill=(255,255,255,255))
        d.arc([hc[0]+30,hc[1]+50,hc[0]+62,hc[1]+72],start=20,end=160,fill=OUT,width=5)
    if helmet=='plate':
        hb=mix(ARM['plate'][0],accent,tint); hd=mix(ARM['plate'][1],accent,tint)
        pol(d,[(hc[0]-30,hc[1]-R-2),(hc[0]-66,hc[1]-R-58),(hc[0]+8,hc[1]-R-46),(hc[0]+20,hc[1]-R-2)],hx(accent))
        rrect(d,[hc[0]-R-6,hc[1]-20,hc[0]-54,hc[1]+58],14,hd)
        cut_ellipse(im,hc,R+6,hc[1]-8,hb); d=ImageDraw.Draw(im)
        d.rectangle([hc[0]-R-14,hc[1]-28,hc[0]+R+14,hc[1]+2],fill=OUT); d.rectangle([hc[0]-R-6,hc[1]-21,hc[0]+R+6,hc[1]-6],fill=hd)
        over(im,lambda o:o.pieslice([hc[0]-R+14,hc[1]-R+12,hc[0]+R-40,hc[1]+R-60],start=190,end=260,fill=(255,255,255,70)))
    elif helmet=='leather':
        hb=mix(ARM['leather'][0],accent,tint); hd=mix(ARM['leather'][1],accent,tint)
        rrect(d,[hc[0]-R-2,hc[1]-40,hc[0]-52,hc[1]+50],18,hb)
        cut_ellipse(im,hc,R+5,hc[1]-30,hb); d=ImageDraw.Draw(im)
        d.rectangle([hc[0]-R-12,hc[1]-46,hc[0]+R+10,hc[1]-24],fill=OUT); d.rectangle([hc[0]-R-4,hc[1]-40,hc[0]+R+2,hc[1]-30],fill=hx(accent))
        d.line([(hc[0]-76,hc[1]-8),(hc[0]-76,hc[1]+36)],fill=hd,width=5)
    elif helmet=='cloth':
        hb=mix(ARM['cloth'][0],accent,tint)
        d.ellipse([hc[0]-146-OW,hc[1]-76-OW,hc[0]+146+OW,hc[1]-18+OW],fill=OUT)
        pol(d,[(hc[0]-90,hc[1]-48),(hc[0]+90,hc[1]-48),(hc[0]+38,hc[1]-172),(hc[0]-76,hc[1]-232)],hb)
        d.ellipse([hc[0]-146,hc[1]-76,hc[0]+146,hc[1]-18],fill=hb)
        d.polygon([(hc[0]-83,hc[1]-78),(hc[0]+84,hc[1]-78),(hc[0]+76,hc[1]-102),(hc[0]-81,hc[1]-102)],fill=hx(accent))
    d=ImageDraw.Draw(im)
    wl=Image.new('RGBA',(W,H),(0,0,0,0)); wd=ImageDraw.Draw(wl)
    if weapon=='sword':
        sw=BL.seamless(cols); f=.56; sw=sw.resize((int(sw.width*f),int(sw.height*f)),Image.LANCZOS)
        big=Image.new('RGBA',(1200,1200),(0,0,0,0)); big.alpha_composite(sw,(int(600-225*f),int(600-(60+8*66)*f))); big=big.rotate(-24,resample=Image.BICUBIC)
        wl.alpha_composite(big,(hand[0]-600,hand[1]-600))
    elif weapon=='bow':
        n=120; pts=[(hand[0]+6+58*math.sin(math.pi*i/n),hand[1]-140+280*i/n) for i in range(n+1)]
        for p in pts: wd.ellipse([p[0]-20,p[1]-20,p[0]+20,p[1]+20],fill=OUT)
        for i in range(n):
            k=i/n*(len(cols)-1); a=int(k); c=mix(cols[a],cols[min(a+1,len(cols)-1)],k-a); wd.ellipse([pts[i][0]-12,pts[i][1]-12,pts[i][0]+12,pts[i][1]+12],fill=c)
        wd.line([(p[0]-5,p[1]) for p in pts[6:-6]],fill=(255,255,255,110),width=4)
        wd.line([pts[0],(hand[0]+6,hand[1]),pts[-1]],fill=(240,232,220,255),width=4)
        g=Image.new('RGBA',(W,H),(0,0,0,0)); glow(g,wl,cols[len(cols)//2],22,.9); g.alpha_composite(wl); wl=g
    elif weapon=='staff':
        sx=hand[0]+8
        wd.rectangle([sx-11-OW,gy-330-OW,sx+11+OW,gy-8+OW],fill=OUT); wd.rectangle([sx-11,gy-330,sx+11,gy-8],fill=mix('#6b4a2e',cols[0],.25))
        orb=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(orb); oc=(sx,gy-372)
        od.polygon([(oc[0],oc[1]-62),(oc[0]+50,oc[1]),(oc[0],oc[1]+62),(oc[0]-50,oc[1])],fill=OUT)
        od.polygon([(oc[0],oc[1]-50),(oc[0]+40,oc[1]),(oc[0],oc[1]+50),(oc[0]-40,oc[1])],fill=hx(cols[0]))
        od.polygon([(oc[0],oc[1]-50),(oc[0],oc[1]+50),(oc[0]-40,oc[1])],fill=mix(cols[0],'#ffffff',.45))
        g=Image.new('RGBA',(W,H),(0,0,0,0)); glow(g,orb,cols[0],34,1.6); g.alpha_composite(wl); g.alpha_composite(orb); wl=g
    im.alpha_composite(wl); d=ImageDraw.Draw(im)
    if body:
        sleeve=hx(shirt) if not armor else (ad if armor=='plate' else ab)
        limb(d,sh,(hand[0]-16,hand[1]-10),30,sleeve)
        circ(d,hand,22,hx(SKIN))
    if armor=='plate': circ(d,(sh[0]+2,sh[1]-6),30,ab); over(im,lambda o:o.pieslice([sh[0]-22,sh[1]-30,sh[0]+22,sh[1]+14],start=190,end=280,fill=(255,255,255,70)))
    elif armor=='leather': circ(d,(sh[0]+2,sh[1]-8),22,ad)
    return im
def ghost(part_img):
    b=unit(); b.putalpha(b.split()[3].point(lambda v:int(v*.22))); o=Image.new('RGBA',(W,H),(0,0,0,0)); o.alpha_composite(b); o.alpha_composite(part_img); return o
if __name__=='__main__':
    def rowimg(ims,size,gap=24,labels=None):
        o=Image.new('RGBA',(len(ims)*size+gap*(len(ims)-1),size),(0,0,0,0))
        for i,im in enumerate(ims): o.alpha_composite(im.resize((size,size),Image.LANCZOS),(i*(size+gap),0))
        return o
    base=unit()
    b=Image.new('RGBA',(420+40+128+40+96+40+64,420),(0,0,0,0)); x=0
    for s in (420,128,96,64):
        r=base.resize((s,s),Image.LANCZOS); b.alpha_composite(r,(x,420-s)); x+=s+40
    b.save('s2_base.png')
    parts=[ghost(unit(helmet=k,body=False)) for k in ('plate','leather','cloth')]+[ghost(unit(armor=k,body=False)) for k in ('plate','leather','cloth')]
    rowimg(parts,220).save('s2_parts.png')
    RUBY=GS.themed; kinds=['plate','leather','cloth']
    wsets=[('sword',RUBY,'#ff3c5c'),('bow',['#c0ffdc','#2ede7e','#ffca28','#2ede7e','#0a964a'],'#2ede7e'),('staff',['#9cc0ff'],'#6c9cff')]
    grid=Image.new('RGBA',(3*230+2*20,3*230+2*10),(0,0,0,0))
    for r,hk in enumerate(kinds):
        for c,ak in enumerate(kinds):
            wp,cl,ac=wsets[(r+c)%3]
            u=unit(helmet=hk,armor=ak,accent=ac,weapon=wp,cols=cl).resize((230,230),Image.LANCZOS); grid.alpha_composite(u,(c*250,r*240))
    grid.save('s2_grid.png')
    tints=[unit('plate','plate',ac,'sword',cl) for ac,cl in (('#ff3c5c',RUBY),('#6c9cff',EQ.guard),('#2edcd4',GS.mixed),('#8a8f98',GS.part))]
    rowimg(tints,230).save('s2_tint.png')
    sh=Image.new('RGB',(1500,1500),(22,17,19))
    for n,pos in (('s2_base',(10,10)),('s2_parts',(10,450)),('s2_grid',(10,700)),('s2_tint',(760,700))):
        i=Image.open(n+'.png'); sh.paste(i,pos,i)
    sh.save('s2_preview.jpg',quality=86)
