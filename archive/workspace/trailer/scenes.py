import math, random, numpy as np
from PIL import Image, ImageDraw
from draw import *
FPS=30
SWORD=[(0,0,'steel'),(0,1,'steel'),(0,2,'ember'),(0,3,'ember'),(0,4,'steel'),(0,5,'steel'),
       (-1,6,'crystal'),(0,6,'gold'),(1,6,'crystal'),(0,7,'wood'),(0,8,'wood'),(0,9,'iron')]
# reorder: guard last for drama? place bottom-up
SWORD_ORDER=[SWORD[i] for i in [11,10,9,6,8,5,4,3,2,1,0,7]]
AXE=[(0,7,'wood'),(0,6,'wood'),(0,5,'wood'),(0,4,'wood'),(0,3,'wood'),(0,2,'iron'),(1,2,'iron'),(2,2,'steel'),(0,1,'iron'),(1,1,'iron'),(2,1,'steel'),(3,1,'steel'),(1,0,'iron'),(2,0,'steel'),(0,0,'iron')]
BOW=[(2,0,'wood'),(1,1,'wood'),(0,2,'frost'),(0,3,'gold'),(0,4,'frost'),(1,5,'wood'),(2,6,'wood')]
ARMOR=[(1,4,'leather'),(2,4,'gold'),(3,4,'leather'),(1,3,'iron'),(2,3,'iron'),(3,3,'iron'),(1,2,'steel'),(2,2,'steel'),(3,2,'steel'),(0,1,'steel'),(1,1,'iron'),(2,1,'crystal'),(3,1,'iron'),(4,1,'steel'),(0,0,'steel'),(1,0,'iron'),(3,0,'iron'),(4,0,'steel')]

def flames(im,x0,y0,x1,y1,f,n=10,seed=0,scale=1.0):
    d=ImageDraw.Draw(im); rnd=random.Random(seed)
    for i in range(n):
        ph=(f*0.07+rnd.random())%1
        x=rnd.uniform(x0,x1); y=y1-(y1-y0)*0 - ph*60*scale
        sz=int((8 if ph<0.5 else 6)*scale)
        col=(255,209,102) if rnd.random()<0.5 else (255,122,47)
        if ph<0.9: d.rectangle([x,y,x+sz,y+sz],fill=col)

def sparkles(im,cx,cy,r,f,n=8,seed=1,col=(255,243,196)):
    d=ImageDraw.Draw(im); rnd=random.Random(seed)
    for i in range(n):
        a=rnd.random()*6.28+f*0.03; rr=r*rnd.uniform(0.6,1.2)
        if (f//4+i)%3==0: continue
        x=cx+math.cos(a)*rr; y=cy+math.sin(a)*rr
        d.rectangle([x,y,x+6,y+6],fill=col)

# ---------- S1: 0-3s sword assembly ----------
def s1(f):
    T=3*FPS; t=f/FPS
    im=bg_frame(); s=44
    ox=W//2-s//2; oy=H//2-5*s
    n=len(SWORD_ORDER)
    placed=min(n, t/2.1*n) if t<2.1 else n
    complete = t>=2.1
    if complete:
        k=(t-2.1)/0.9
        im=glow(im,W//2,H//2,int(260+60*ease_out(k)),(245,197,66),strength=0.55*(1-0.5*k)+0.25)
    draw_weapon(im,SWORD_ORDER,ox,oy,s,placed=placed,frame_alpha=1.0 if not complete else max(0,1-(t-2.1)*4))
    if complete:
        flames(im,ox-14,oy+2*s,ox+s+6,oy+4*s,f,n=12,seed=3)
        sparkles(im,W//2,oy+6*s+s//2,70,f,n=10)
        k=(t-2.1)
        if k<0.25:
            a=1-k/0.25
            white=Image.new('RGB',(W,H),(255,248,225))
            im=Image.blend(im,white,0.6*a)
    return im

# ---------- S2: 3-6s pack opening ----------
def s2(f):
    t=f/FPS; im=bg_frame(); d=ImageDraw.Draw(im)
    cx,cy=W//2,H//2-30
    if t<0.9:
        sh=int(math.sin(t*60)*(4+10*t))
        pw,ph=200,270
        d.rectangle([cx-pw//2+sh-6,cy-ph//2-6,cx+pw//2+sh+6,cy+ph//2+6],fill=OUT)
        d.rectangle([cx-pw//2+sh,cy-ph//2,cx+pw//2+sh,cy+ph//2],fill=(120,40,30))
        d.rectangle([cx-pw//2+sh+16,cy-ph//2+16,cx+pw//2+sh-16,cy+ph//2-16],outline=(245,197,66),width=6)
        for i in range(3):
            draw_block(d,cx-60+i*44+sh,cy-20,36,['iron','crystal','gold'][i])
        im=glow(im,cx,cy,int(120+t*120),(245,197,66),strength=0.3+t*0.4)
    else:
        k=t-0.9
        # rays
        rays=Image.new('RGB',(W,H),(0,0,0)); rd=ImageDraw.Draw(rays)
        for i in range(16):
            a=i*math.pi/8+k*0.6
            rd.polygon([(cx,cy),(cx+math.cos(a-0.08)*900,cy+math.sin(a-0.08)*900),(cx+math.cos(a+0.08)*900,cy+math.sin(a+0.08)*900)],fill=(70,52,20))
        im=Image.fromarray(np.clip(np.asarray(im,'int16')+np.asarray(rays,'int16'),0,255).astype('uint8'))
        if k<0.15: im=Image.blend(im,Image.new('RGB',(W,H),(255,248,225)),0.8*(1-k/0.15))
        items=[('iron',-300,'COMMON',(201,184,166),0.0),('crystal',0,'RARE',(124,195,240),0.25),('gold',300,'LEGENDARY',(245,197,66),0.5)]
        for mat,dx,lab,col,delay in items:
            kk=max(0,k-delay)
            if kk<=0: continue
            p=ease_back(min(1,kk/0.45))
            x=cx+dx*p; y=cy-40*p; s=int(40+50*p)
            if mat=='gold':
                im=glow(im,int(x),int(y),int(110+20*math.sin(f*0.3)),(245,197,66),0.7)
            elif mat=='crystal':
                im=glow(im,int(x),int(y),80,(74,163,223),0.45)
            d=ImageDraw.Draw(im)
            draw_block(d,int(x-s/2),int(y-s/2),s,mat)
            if mat=='gold': sparkles(im,int(x),int(y),95,f,n=12)
            if kk>0.3:
                fd=font(24); w=d.textlength(lab,font=fd)
                d.text((x-w/2,y+s/2+22),lab,font=fd,fill=col)
    if t>1.2: text_center(im,"Pull the blocks.",H-130,56,alpha=min(1,(t-1.2)/0.3))
    return im

# ---------- S3: 6-9s quick forges ----------
def s3(f):
    t=f/FPS; seg=int(t//1); k=t-seg
    im=bg_frame(); s=40
    if seg==0: cells,ox,oy=AXE,W//2-60,H//2-4*s-30
    elif seg==1: cells,ox,oy=BOW,W//2-60,H//2-3.5*s-40
    else: cells,ox,oy=ARMOR,W//2-int(2.5*s),H//2-int(2.5*s)-40
    ox,oy=int(ox),int(oy)
    n=len(cells); placed=min(n,k/0.6*n)
    if k>0.6:
        cx=ox+s*2; cy=oy+s*3
        im=glow(im,cx,cy,200,(240,162,74),0.35)
    draw_weapon(im,cells,ox,oy,s,placed=placed,frame_alpha=1.0 if k<0.6 else max(0,1-(k-0.6)*5))
    d=ImageDraw.Draw(im)
    if seg==1 and k>0.6:
        d.line([ox+2*s+s,oy+0*s+s//2,ox+2*s+s,oy+6*s+s//2],fill=(230,220,200),width=3)
    if seg==2 and k>0.6: sparkles(im,ox+2*s+s//2,oy+4*s+s//2,50,f,n=8)
    lab=['AXE','BOW','PLATE ARMOR'][seg]
    fd=font(22); w=d.textlength(lab,font=fd); d.text(((W-w)/2,90),lab,font=fd,fill=(240,162,74))
    text_center(im,"Forge your weapons.",H-130,56,alpha=min(1,t/0.25))
    return im

# ---------- army layout ----------
OURS=[('front','shield',(150,158,170)),('front','ember',(123,129,137)),('front','axe',(160,116,80)),
      ('back','bow',(120,82,52)),('back','staff',(90,70,140)),('back','gold',(160,150,120))]
ROWY=[300,430,560]
P=9
def s4(f):
    t=f/FPS; im=bg_frame(); d=ImageDraw.Draw(im)
    d.rectangle([0,600,W,H],fill=(38,29,24))
    for i,(row,w,a) in enumerate(OURS):
        x=760 if row=='front' else 500; y=ROWY[i%3]
        delay=i*0.12; k=ease_back(min(1,max(0,(t-delay)/0.4)))
        if k<=0: continue
        yy=int(y-(1-k)*80)
        soldier(d,x,yy,P,a,w,face=1)
        if w=='ember': flames(im,x+26,yy-150,x+44,yy-80,f,n=6,seed=i,scale=0.8)
        if w=='gold': sparkles(im,x+34,yy-110,40,f,n=6)
        d=ImageDraw.Draw(im)
    fd=font(22)
    if t>0.6:
        for lab,x in [("BACK LINE",500),("FRONT LINE",760)]:
            w=d.textlength(lab,font=fd); d.text((x-w/2,170),lab,font=fd,fill=(201,184,166))
    text_center(im,"Arm your army.",H-110,56,alpha=min(1,t/0.25))
    return im

ENEMY_W=['sword','axe','shield','bow','staff','bow']
def s5(f):
    t=f/FPS; im=bg_frame()
    shake=0
    if 2.5<t<2.9: shake=int(math.sin(t*90)*12*(2.9-t)/0.4)
    d=ImageDraw.Draw(im)
    d.rectangle([0,600,W,H],fill=(38,29,24))
    c=ease_out(min(1,t/1.0))
    dead=max(0,(t-2.9)/0.8)
    for i,(row,_,_) in enumerate(OURS):
        x0,x1=(1100,720) if row=='front' else (1230,1060)
        x=int(lerp(x0,x1,c))+shake; y=ROWY[i%3]
        col=(110,44,66)
        if dead>0: col=mix(col,BG,min(1,dead)); y=int(y+dead*30)
        if dead<1: soldier(d,x,y,P,col,ENEMY_W[i],face=-1)
    for i,(row,w,a) in enumerate(OURS):
        x0,x1=(180,560) if row=='front' else (50,220)
        x=int(lerp(x0,x1,c))+shake; y=ROWY[i%3]
        soldier(d,x,y,P,a,w,face=1)
        if w=='ember': flames(im,x+26,y-150,x+44,y-80,f,n=8,seed=i,scale=0.9)
        if w=='gold': sparkles(im,x+34,y-110,40,f,n=6)
        d=ImageDraw.Draw(im)
    if 1.0<t<2.9:
        rnd=random.Random(f)
        for _ in range(14):
            x=640+rnd.randint(-50,50); y=rnd.randint(220,560)
            d.rectangle([x,y,x+7,y+7],fill=rnd.choice([(255,236,120),(255,255,255),(255,122,47)]))
        fd=font(34)
        for j,(dx,val,col) in enumerate([(-60,'128',(255,255,255)),(30,'342!',(255,209,102)),(-10,'76',(124,195,240))]):
            ph=((t-1.0)*1.3+j*0.33)%1
            d.text((640+dx,ROWY[j]-150-ph*70),val,font=fd,fill=col)
        for j in range(5):
            ph=((t-1.0)*1.6+j*0.2)%1
            x=lerp(260,1000,ph); y=ROWY[j%3]-80-math.sin(ph*math.pi)*170
            ang=math.cos(ph*math.pi)
            d.line([x-18,y+8*ang,x+12,y-6*ang],fill=(230,220,200),width=4)
    if 2.4<t<3.4:
        k=(t-2.4)
        im=glow(im,700,430,int(150+400*ease_out(k)),(245,197,66),strength=max(0,0.9-k*0.8))
        d=ImageDraw.Draw(im)
        r=int(40+700*ease_out(k/1.0))
        d.ellipse([700-r,470-r*0.3,700+r,470+r*0.3],outline=(255,243,196),width=max(1,int(12*(1-k))))
        if k<0.12: im=Image.blend(im,Image.new('RGB',(W,H),(255,250,235)),0.85*(1-k/0.12))
    if t>3.6:
        text_center(im,"VICTORY",110,72,color=(245,197,66),alpha=min(1,(t-3.6)/0.3))
    return im

LOGO_CELLS=[(i,0,m) for i,m in enumerate(['iron','steel','ember','crystal','gold','crystal','ember','steel','iron'])]
def s6(f):
    t=f/FPS; im=bg_frame(); s=36
    ox=W//2-len(LOGO_CELLS)*s//2; oy=H//2+40
    placed=min(len(LOGO_CELLS),t/0.8*len(LOGO_CELLS))
    if t>0.8: im=glow(im,W//2,H//2-20,260,(240,162,74),0.3)
    draw_weapon(im,LOGO_CELLS,ox,oy,s,placed=placed,frame_alpha=0)
    if t>0.5:
        a=min(1,(t-0.5)/0.4)
        text_center(im,"pixbypix",H//2-120,110,color=(243,233,221),alpha=a)
    if t>1.0:
        text_center(im,"Wishlist on Steam",H//2+120,36,color=(240,162,74),alpha=min(1,(t-1.0)/0.3))
    return im

SCENES=[('s1',s1,3.0),('s2',s2,3.0),('s3',s3,3.0),('s4',s4,2.0),('s5',s5,5.0),('s6',s6,2.0)]
