import math, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H,FPS=1280,720,30; BG=(38,26,22)
DK=lambda s:ImageFont.truetype('/home/claude/fonts_dokdo/EastSeaDokdo-Regular.ttf',s)
NB=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',s)
ease=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
clamp=lambda v:max(0,min(1,v))
def text(im,xy,s,font,fill=(245,232,200),a=1,anchor='mm',stroke=5):
    if a<=0: return
    t=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(t)
    d.text(xy,s,font=font,fill=fill+(255,),anchor=anchor,stroke_width=stroke,stroke_fill=(18,12,10,255))
    if a<1: t.putalpha(t.split()[3].point(lambda v:int(v*a)))
    im.alpha_composite(t)
def view(src,box):                                # crop a 16:9 box (cx,cy,w) from src and fit to the frame
    cx,cy,w=box; h=w*H/W; cx=min(max(cx,w/2),src.width-w/2); cy=min(max(cy,h/2),src.height-h/2); return src.resize((W,H),Image.BILINEAR,box=(cx-w/2,cy-h/2,cx+w/2,cy+h/2))
def band(im,a,y0=585,y1=700):
    if a>0: im.alpha_composite(Image.new('RGBA',(W,y1-y0),(20,13,11,int(190*a))),(0,y0))
def lerp(a,b,u): return tuple(x+(y-x)*u for x,y in zip(a,b))
def dim(im,a): return Image.blend(Image.new('RGB',im.size,BG),im.convert('RGB'),a).convert('RGBA')
MAP=Image.open('/home/claude/screens/map_2x.png').convert('RGB').crop((90,55,2180,1950))        # tower cross-section parchment
RUBY=Image.open('/home/claude/screens/ruby2_2x.png').convert('RGB').crop((90,55,2180,1950))
GEMS=['ruby','topaz','amethyst','diamond','emerald','amber','sapphire','turquoise']; TIERS=['common','rare','epic','legend']
GCOL=dict(ruby=(226,50,74),topaz=(255,218,48),amethyst=(162,92,224),diamond=(214,236,255),emerald=(44,190,112),amber=(240,116,32),sapphire=(54,114,236),turquoise=(52,206,200))
GI={(g,t):Image.open(f'/home/claude/forge/g/{g}_{t}.png').convert('RGBA').resize((120,120),Image.LANCZOS) for g in GEMS for t in TIERS}
def glowdisc(col,r,a):
    t=Image.new('RGBA',(r*4,r*4),(0,0,0,0)); ImageDraw.Draw(t).ellipse([r,r,r*3,r*3],fill=col+(int(255*a),)); return t.filter(ImageFilter.GaussianBlur(r*.45))
GLOW={g:{1:glowdisc(GCOL[g],46,.45),2:glowdisc(GCOL[g],52,.8)} for g in GEMS}
# ---- S1 story (4.0s)
def s1(f):
    t=f/FPS; z=ease(t/4)
    im=dim(view(MAP,lerp((1045,1000,2090),(1000,900,1700),z)),.30*ease(t/1.2))
    text(im,(W/2,290),'나는 세공사다.',DK(110),a=ease((t-.3)/.6))
    text(im,(W/2,430),'보석탑에 갇혔다.',DK(110),a=ease((t-1.7)/.6))
    if t>3.6: im=dim(im,1-ease((t-3.6)/.4))
    return im.convert('RGB')
# ---- S2 the tower (4.0s): climb from the entrance to the summit
def s2(f):
    t=f/FPS; u=ease(t/3.6)
    im=view(MAP,lerp((760,1560,1250),(1010,330,1250),u)).convert('RGBA')
    im=dim(im,ease(t/.4)*(1-.0))
    band(im,ease((t-.4)/.5)*(1-ease((t-3.5)/.4)))
    text(im,(W/2,640),'탑을 오르며 보석을 캐고',DK(84),a=ease((t-.4)/.5)*(1-ease((t-3.5)/.4)))
    if t>3.7: im=dim(im,1-ease((t-3.7)/.3))
    return im.convert('RGB')
# ---- S3 gems (4.5s)
def s3(f):
    t=f/FPS; im=Image.new('RGBA',(W,H),BG+(255,))
    x0,dx,y0,dy=150,140,150,118
    for r,tier in enumerate(TIERS):
        for c,g in enumerate(GEMS):
            ts=.25+r*.75+c*.05; u=(t-ts)/.22
            if u<=0: continue
            s=1+.35*math.sin(min(1,u)*math.pi)*(1-min(1,u)*.2) if u<1 else 1; cx,cy=x0+c*dx,y0+r*dy
            if r>=2:
                gl=GLOW[g][r-1]; pul=.75+.25*math.sin(t*5+c); gg=gl.copy(); gg.putalpha(gg.split()[3].point(lambda v:int(v*pul*min(1,u)))); im.alpha_composite(gg,(int(cx-gl.width/2),int(cy-gl.height/2)))
            gi=GI[(g,tier)]; n=int(104*s); gi=gi.resize((n,n),Image.BILINEAR) if n!=120 else gi; im.alpha_composite(gi,(int(cx-n/2),int(cy-n/2)))
    for r,nm in enumerate(('일반','희귀','영웅','전설')): text(im,(62,y0+r*dy),nm,NB(26),fill=((190,190,190),(110,170,255),(196,130,255),(255,190,70))[r],a=ease((t-.25-r*.75)/.3),stroke=3)
    text(im,(W/2,650),'보석 8종, 등급 4단계',DK(80),a=ease((t-.3)/.5))
    if t>4.2: im=dim(im,1-ease((t-4.2)/.3))
    return im.convert('RGB')
# ---- S4 weapons (4.5s)
SW=[Image.open(f'/home/claude/rig/w_sword_{i}.png').convert('RGBA') for i in ('dagger','short','saber','long','falchion','knight','king','fork')]
SW=[s.resize((int(s.width*.52),int(s.height*.52)),Image.LANCZOS) for s in SW]
def s4(f):
    t=f/FPS; im=Image.new('RGBA',(W,H),BG+(255,))
    for n,s in enumerate(SW):
        ts=.3+n*.36; u=(t-ts)/.3
        if u<=0: continue
        e=ease(u); cx=115+n*150; base=520; y=base-s.height+int((1-e)*60); a=min(1,u*2)
        sp=s.copy()
        if a<1: sp.putalpha(sp.split()[3].point(lambda v:int(v*a)))
        im.alpha_composite(sp,(int(cx-s.width/2),y))
        fl=max(0,1-abs(u-1)*2.5) if u<1.4 else 0
        if fl>0:
            w=Image.new('RGBA',s.size,(255,255,255,0)); w.putalpha(s.split()[3].point(lambda v:int(v*fl*.85))); im.alpha_composite(w,(int(cx-s.width/2),y))
    for n,nm in enumerate(('일반','희귀','영웅','전설')): text(im,(190+n*300,560),nm+' 틀',NB(24),fill=((190,190,190),(110,170,255),(196,130,255),(255,190,70))[n],a=ease((t-.3-n*.72)/.3),stroke=3)
    text(im,(W/2,650),'틀에 끼워 나만의 무기를 만든다',DK(80),a=ease((t-.3)/.5))
    if t>4.2: im=dim(im,1-ease((t-4.2)/.3))
    return im.convert('RGB')
# ---- S5 soldiers (6.0s): three weapons, three loops
def cells(path,col=2):
    g=Image.open(path); out=[]
    for i in range(g.n_frames):
        g.seek(i); out.append(g.convert('RGB').crop((col*400+36,84,col*400+384,376)).resize((425,357),Image.LANCZOS))
    return out
SETS=[[cells(f'/home/claude/rig/{p}') for p in s] for s in (('sword_anim_short.gif','staff_anim_novice.gif','bow_anim_hunt.gif'),('sword_anim_knight.gif','staff_anim_crescent.gif','bow_anim_triple.gif'),('sword_anim_king.gif','staff_anim_arch.gif','bow_anim_light.gif'))]
def s5(f):
    t=f/FPS; im=Image.new('RGBA',(W,H),BG+(255,)); k=min(2,int(t/1.9)); lt=t-k*1.9; fi=min(31,int(lt/1.6*32)) if lt<1.6 else 31
    for n in range(3): im.paste(SETS[k][n][fi],(2+n*425,170))
    for n,nm in enumerate(('검','지팡이','활')): text(im,(214+n*425,120),nm,DK(64),a=ease(t/.4),stroke=4)
    text(im,(W/2,650),'병사들을 깨워 군대를 꾸린다',DK(80),a=ease((t-.2)/.5))
    if lt>1.75 and k<2: im=dim(im,1-.5*ease((lt-1.75)/.15))
    if t>5.7: im=dim(im,1-ease((t-5.7)/.3))
    return im.convert('RGB')
# ---- S6 the guardian (4.0s)
def s6(f):
    t=f/FPS; u=ease(t/3.2)
    im=dim(view(RUBY,lerp((1045,948,2090),(1160,470,820),u)),ease(t/.4))
    band(im,ease((t-.4)/.5))
    text(im,(W/2,640),'층마다 다른 수호자. 보고, 조합을 바꾼다',DK(76),a=ease((t-.4)/.5))
    if t>3.7: im=dim(im,1-ease((t-3.7)/.3))
    return im.convert('RGB')
# ---- S7 logo (3.0s)
def s7(f):
    t=f/FPS; im=Image.new('RGBA',(W,H),(24,16,14,255))
    for c,g in enumerate(GEMS):
        u=(t-.15-c*.06)/.25
        if u<=0: continue
        s=1+.4*math.sin(min(1,u)*math.pi) if u<1 else 1; n=int(70*s); cx,cy=W/2-7*46+c*92,210
        gl=GLOW[g][2]; im.alpha_composite(gl.resize((150,150)),(int(cx-75),int(cy-75))); im.alpha_composite(GI[(g,'legend')].resize((n,n),Image.BILINEAR),(int(cx-n/2),int(cy-n/2)))
    text(im,(W/2,370),'pixbypix',NB(130),a=ease((t-.7)/.35),stroke=6)
    text(im,(W/2,500),'보석을 캐고, 무기를 벼리고, 탑을 오른다',DK(72),fill=(230,200,150),a=ease((t-1.2)/.4),stroke=4)
    if t>2.7: im=dim(im,1-ease((t-2.7)/.3))
    return im.convert('RGB')
SCENES=[('s1',s1,4.0),('s2',s2,4.0),('s3',s3,4.5),('s4',s4,4.5),('s5',s5,6.0),('s6',s6,4.0),('s7',s7,3.0)]
