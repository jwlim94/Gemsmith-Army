import math, random, numpy as np
from PIL import Image, ImageDraw
from draw import *
from sprites import *
import scenes as S1
FPS=30
SC=6
ARMY=[('front','knight','shield'),('front','ember','ember'),('front','berserker','axe'),
      ('back','archer','bow'),('back','mage','staff'),('back','hero','gold')]
ROWY=[320,440,560]
def ground(im,top,col,col2):
    d=ImageDraw.Draw(im); d.rectangle([0,top,W,H],fill=col)
    rnd=random.Random(5)
    for i in range(60):
        x=rnd.randint(0,W); y=rnd.randint(top+10,H)
        d.rectangle([x,y,x+8,y+4],fill=col2)
def unit_fx(im,pal,x,y,f):
    if pal=='ember': S1.flames(im,x+60,y-190,x+80,y-110,f,n=8,seed=int(x),scale=0.9)
    if pal=='hero':
        im2=glow(im,x+70,y-130,60,(245,197,66),0.35); im.paste(im2)
        S1.sparkles(im,x+70,y-140,50,f,n=7)

# ---- S4 arm army (3s)
def s4(f):
    t=f/FPS; im=bg_frame(); ground(im,620,(38,29,24),(46,36,30))
    for i,(row,pal,w) in enumerate(ARMY):
        x=760 if row=='front' else 500; y=ROWY[i%3]-20
        k=ease_back(min(1,max(0,(t-i*0.15)/0.4)))
        if k<=0: continue
        yy=int(y-(1-k)*90); bob=SC if (f//10+i)%2 else 0
        unit_fx(im,pal,x-40,yy,f)
        paste_unit(im,pal,w,x,yy,SC,1,bob)
    d=ImageDraw.Draw(im); fd=font(22)
    if t>0.8:
        for lab,x in [("BACK LINE",500),("FRONT LINE",760)]:
            w=d.textlength(lab,font=fd); d.text((x-w/2,150),lab,font=fd,fill=(201,184,166))
    text_center(im,"Arm your army.",H-100,56,alpha=min(1,t/0.25))
    return im

def pill(im,txt,x,y,bg,fg=(255,255,255)):
    d=ImageDraw.Draw(im); fd=font(24); w=d.textlength(txt,font=fd)
    d.rounded_rectangle([x,y,x+w+32,y+44],radius=22,fill=bg); d.text((x+16,y+8),txt,font=fd,fill=fg)

def golem(im,cx,base,s,rise,f,crumble=0.0,hitflash=0.0):
    d=ImageDraw.Draw(im)
    parts=[]
    for gx in range(-1,2): parts.append((gx,-7,'iron'))      # head
    for gx in range(-1,2): parts.append((gx,-8,'iron'))
    for gx in range(-2,3):
        for gy in range(-6,-2): parts.append((gx,gy,'ember' if (gx,gy)==(0,-5) else 'iron'))
    for gy in range(-6,-1): parts.append((-3,gy,'wood')); parts.append((3,gy,'wood'))   # arms
    parts+= [(-4,-1,'iron'),(-3,-1,'iron'),(3,-1,'iron'),(4,-1,'iron')]
    for gy in range(-2,0): parts.append((-1,gy,'iron')); parts.append((1,gy,'iron'))
    rnd=random.Random(9)
    pts=[]
    for gx,gy,m in parts:
        x=cx+gx*s; y=base+gy*s+int((1-rise)*s*9)
        if crumble>0:
            vx=rnd.uniform(-1,1)*s*3; vy=rnd.uniform(-1.5,-0.2)*s*2
            tt=crumble; x+=vx*tt; y+=vy*tt+ 900*tt*tt*0.5
        pts.append((int(x),int(y),m))
    e=max(2,s//10)
    if crumble==0:
        for x,y,m in pts: d.rectangle([x-e,y-e,x+s+e-1,y+s+e-1],fill=OUT)
    for x,y,m in pts:
        if y<base+10 or crumble>0: draw_block(d,x,y,s,m,outline=crumble>0)
    if crumble==0 and rise>0.6:
        ey=base-7*s+int((1-rise)*s*9)+s//3
        d.rectangle([cx-s+8,ey,cx-s+20,ey+10],fill=(255,60,40)); d.rectangle([cx+s+12,ey,cx+s+24,ey+10],fill=(255,60,40))
    if hitflash>0:
        pass
    # cover below ground
    return im

# ---- PvE (6s)
SLIMES=[(860,380,'slime',0.9),(980,470,'slime',1.2),(900,560,'slime_red',1.5),(1080,380,'slime',1.8)]
GOBS=[(1140,500,1.3),(1180,600,2.1)]
def s_pve(f):
    t=f/FPS
    im=Image.new('RGB',(W,H),(20,30,28))
    d=ImageDraw.Draw(im)
    # trees silhouettes
    rnd=random.Random(2)
    for i in range(14):
        x=i*100+rnd.randint(-20,20); h=rnd.randint(120,220)
        d.polygon([(x,250),(x+50,250-h),(x+100,250)],fill=(28,44,38))
    ground(im,250,(34,52,40),(44,66,50))
    shake=0
    if 2.4<t<3.1: shake=int(math.sin(t*80)*8)
    if 3.6<t<4.0: shake=int(math.sin(t*90)*14*(4.0-t)/0.4)
    walk=ease_out(min(1,t/0.8))
    # our army
    for i,(row,pal,w) in enumerate(ARMY):
        x=int((lerp(-200,330,walk) if row=='front' else lerp(-350,150,walk)))+shake
        y=ROWY[i%3]+20
        bob=SC if (f//6+i)%2 and t<0.8 else 0
        lunge=0
        if 0.8<t<2.4 and row=='front': lunge=int(abs(math.sin((t*4+i)*math.pi))*24)
        unit_fx(im,pal,x-40+lunge,y,f)
        paste_unit(im,pal,w,x+lunge,y,SC,1,bob)
    d=ImageDraw.Draw(im)
    # slimes & goblins die during 0.8-2.4
    for j,(x,y,pal,dt) in enumerate(SLIMES):
        fade=max(0,min(1,(t-dt)/0.3)) if t>dt else 0
        sq=abs(math.sin(f*0.25+j))
        if fade<1: paste_slime(im,pal,x+shake,y+20,SC,squash=sq,fade=fade)
        if 0<fade<1:
            rr=random.Random(j*7+f)
            for _ in range(8):
                px=x+rr.randint(-50,50); py=y-rr.randint(0,80)
                d.rectangle([px,py,px+8,py+8],fill=(170,240,150) if pal=='slime' else (250,160,160))
    for j,(x,y,dt) in enumerate(GOBS):
        fade=max(0,min(1,(t-dt)/0.3)) if t>dt else 0
        if fade<1: paste_unit(im,'goblin','dagger',x+shake,y+20,SC-1,-1,0,fade=fade)
    # arrows + numbers
    if 0.8<t<2.4:
        fd=font(32)
        for j in range(4):
            ph=((t-0.8)*1.8+j*0.25)%1
            x=lerp(220,1000,ph); y=ROWY[j%3]-120-math.sin(ph*math.pi)*160
            ang=math.cos(ph*math.pi)
            d.line([x-20,y+9*ang,x+14,y-7*ang],fill=(230,220,200),width=4)
        for j,(dx,val,col) in enumerate([(0,'54',(255,255,255)),(120,'88',(255,209,102)),(260,'31',(255,255,255))]):
            ph=((t-0.8)*1.5+j*0.33)%1
            d.text((760+dx,ROWY[j]-140-ph*60),val,font=fd,fill=col)
    # boss golem
    if t>2.3:
        rise=ease_out(min(1,(t-2.3)/0.8))
        crumble=max(0,(t-3.75)) if t>3.75 else 0
        if crumble<1.4: golem(im,960+shake,600,44,rise,f,crumble=crumble)
        d=ImageDraw.Draw(im)
        if t<3.75 and t>2.6:
            fd=font(30); d.text((860,120),"BOSS",font=fd,fill=(255,90,60))
            d.rectangle([840,165,1100,180],fill=(60,20,20)); d.rectangle([840,165,1100,180],outline=(255,90,60),width=2)
            d.rectangle([842,167,842+int(256*(1 if t<3.5 else max(0,1-(t-3.5)/0.25))),178],fill=(220,60,50))
    # legendary slash
    if 3.4<t<4.2:
        k=(t-3.4)/0.8
        im=glow(im,960,380,int(120+380*ease_out(k)),(245,197,66),strength=max(0,0.9-k))
        d=ImageDraw.Draw(im)
        a0=-2.4+3.0*ease_out(min(1,k*2))
        for wdt,rad in [(18,260),(8,230)]:
            d.arc([960-rad,380-rad,960+rad,380+rad],start=math.degrees(-2.4),end=math.degrees(a0),fill=(255,243,196),width=wdt)
        if k<0.12: im=Image.blend(im,Image.new('RGB',(W,H),(255,250,235)),0.8*(1-k/0.12))
    # loot
    if t>4.3:
        d=ImageDraw.Draw(im)
        for j,(mat,dx) in enumerate([('crystal',-90),('gold',0),('ember',90)]):
            k=ease_back(min(1,max(0,(t-4.3-j*0.12)/0.4)))
            x=960+dx; y=int(560-200*k)
            if mat=='gold': im=glow(im,x+24,y+24,70,(245,197,66),0.6); d=ImageDraw.Draw(im)
            draw_block(d,x,y,48,mat)
        if t>4.8: S1.sparkles(im,984,384,80,f,n=10)
        d=ImageDraw.Draw(im); fd=font(28)
        if t>4.7: d.text((900,240),"+ LOOT",font=fd,fill=(245,197,66))
    pill(im,"PvE",40,36,(46,110,70))
    if t>0.3: text_center(im,"Conquer monsters. Loot blocks.",H-100,50,alpha=min(1,(t-0.3)/0.3))
    return im

# ---- PvP (8s)
EN=[('front','enemy_knight','enemy_sword'),('front','enemy_knight','shield'),('front','enemy_knight','enemy_sword'),
    ('back','enemy_archer','bow'),('back','enemy_archer','staff'),('back','enemy_archer','bow')]
def banner(im,x,y,name,rank,col,align='l',k=1.0):
    d=ImageDraw.Draw(im); fd=font(30); fs=font(20)
    w=360; off=int((1-ease_out(k))*(-500 if align=='l' else 500))
    x+=off
    d.rectangle([x,y,x+w,y+86],fill=col); d.rectangle([x,y,x+w,y+86],outline=OUT,width=4)
    d.text((x+20,y+10),name,font=fd,fill=(255,255,255)); d.text((x+20,y+52),rank,font=fs,fill=(255,236,190))
def s_pvp(f):
    t=f/FPS
    im=Image.new('RGB',(W,H),(26,18,22))
    d=ImageDraw.Draw(im)
    # arena banners on back wall
    for i in range(8):
        x=40+i*160; c=(110,30,40) if i%2 else (40,60,110)
        d.polygon([(x,0),(x+90,0),(x+90,170),(x+45,140),(x,170)],fill=c)
    ground(im,260,(46,34,30),(56,42,36))
    shake=0
    if 4.4<t<4.8: shake=int(math.sin(t*90)*14*(4.8-t)/0.4)
    c=ease_out(min(1,max(0,(t-1.2)/0.9)))
    dead=max(0,(t-4.8)/0.7)
    for i,(row,pal,w) in enumerate(EN):
        x0,x1=(1060,760) if row=='front' else (1210,1010)
        x=int(lerp(x0,x1,c))+shake; y=ROWY[i%3]+20
        if dead<1: paste_unit(im,pal,w,x,int(y+dead*30),SC,-1,0,fade=min(1,dead))
    for i,(row,pal,w) in enumerate(ARMY):
        x0,x1=(220,520) if row=='front' else (70,270)
        x=int(lerp(x0,x1,c))+shake; y=ROWY[i%3]+20
        lunge=int(abs(math.sin((t*4+i)*math.pi))*20) if (2.1<t<4.4 and row=='front') else 0
        unit_fx(im,pal,x-40+lunge,y,f)
        paste_unit(im,pal,w,x+lunge,y,SC,1,0)
    d=ImageDraw.Draw(im)
    if 2.1<t<4.6:
        rnd=random.Random(f)
        for _ in range(16):
            x=640+rnd.randint(-40,40); y=rnd.randint(260,600)
            d.rectangle([x,y,x+8,y+8],fill=rnd.choice([(255,236,120),(255,255,255),(255,122,47)]))
        fd=font(34)
        for j,(dx,val,col) in enumerate([(-80,'128',(255,255,255)),(20,'342!',(255,209,102)),(-20,'76',(124,195,240))]):
            ph=((t-2.1)*1.3+j*0.33)%1
            d.text((640+dx,ROWY[j]-150-ph*70),val,font=fd,fill=col)
        for j in range(6):
            side=1 if j%2==0 else -1
            ph=((t-2.1)*1.6+j*0.17)%1
            x=lerp(300,1000,ph) if side>0 else lerp(1000,300,ph); y=ROWY[j%3]-120-math.sin(ph*math.pi)*160
            ang=math.cos(ph*math.pi)
            d.line([x-18*side,y+8*ang,x+12*side,y-6*ang],fill=(230,220,200) if side>0 else (220,120,140),width=4)
    if 4.3<t<5.3:
        k=(t-4.3)
        im=glow(im,720,460,int(150+420*ease_out(k)),(245,197,66),strength=max(0,0.9-k*0.8))
        d=ImageDraw.Draw(im)
        r=int(40+700*ease_out(k))
        d.ellipse([720-r,520-r*0.3,720+r,520+r*0.3],outline=(255,243,196),width=max(1,int(12*(1-k))))
        if k<0.12: im=Image.blend(im,Image.new('RGB',(W,H),(255,250,235)),0.85*(1-k/0.12))
    # VS intro
    if t<1.4:
        k=min(1,t/0.4)
        banner(im,60,200,"YOU","Silver I · 6 units",(40,70,130),'l',k)
        banner(im,W-420,200,"DarkForge_92","Gold III · 6 units",(130,30,50),'r',k)
        d=ImageDraw.Draw(im)
        if t>0.3: text_center(im,"VS",250,90,color=(255,236,190),alpha=min(1,(t-0.3)/0.2))
    if t>5.4:
        text_center(im,"VICTORY",50,72,color=(245,197,66),alpha=min(1,(t-5.4)/0.3))
    if t>6.0:
        d=ImageDraw.Draw(im); k=ease_out(min(1,(t-6.0)/0.8))
        bx,by,bw=W//2-260,138,520
        d.rectangle([bx,by,bx+bw,by+26],fill=(50,40,40)); d.rectangle([bx,by,bx+int(bw*(0.55+0.45*k)),by+26],fill=(245,197,66))
        d.rectangle([bx,by,bx+bw,by+26],outline=OUT,width=3)
        fd=font(26); lab="+25 RP   Silver I → Gold III" if k>0.95 else "+25 RP"
        w=d.textlength(lab,font=fd); d.text((W//2-w/2,by+36),lab,font=fd,fill=(255,236,190))
    pill(im,"PvP",40,36,(150,40,60))
    if t>1.2: text_center(im,"Battle real players' armies.",H-100,50,alpha=min(1,(t-1.2)/0.3))
    return im

def s_logo(f):
    t=f/FPS; im=S1.s6(min(f,59))
    if t>2.0:
        d=ImageDraw.Draw(im)
        S1.sparkles(im,W//2,H//2-60,300,f,n=14)
    return im

SCENES=[('s1',S1.s1,3.0),('s2',S1.s2,3.0),('s3',S1.s3,3.0),('s4',s4,3.0),('s5',s_pve,6.0),('s6',s_pvp,8.0),('s7',s_logo,4.0)]
