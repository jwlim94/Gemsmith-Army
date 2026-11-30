# story cut: quiet, dark, one idea per shot. Letterbox, soft vignette, small serif captions, slow fades.
import math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageEnhance
W,H,FPS=1280,720,30; BAR=64; BG=(14,10,9); INK=(232,220,198)
SER=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Light.ttc',s,index=1)
THIN=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-ExtraLight.otf',s)
E=lambda t:(lambda x:x*x*(3-2*x))(max(0.,min(1.,t)))
def fio(t,t0,t1,fi=.9,fo=.7): return E((t-t0)/fi)*(1-E((t-(t1-fo))/fo))
def tracked(d,xy,s,font,fill,track):
    w=sum(d.textlength(c,font=font) for c in s)+track*(len(s)-1); x=xy[0]-w/2
    for c in s: d.text((x,xy[1]),c,font=font,fill=fill,anchor='lm'); x+=d.textlength(c,font=font)+track
def caption(im,s,a,y=H-BAR-58,size=38,track=5):
    if a<=0.01: return
    t=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(t); tracked(d,(W/2+2,y+2),s,SER(size),(0,0,0,170),track); t=t.filter(ImageFilter.GaussianBlur(3)); d=ImageDraw.Draw(t)
    tracked(d,(W/2,y),s,SER(size),INK+(255,),track); t.putalpha(t.split()[3].point(lambda v:int(v*a))); im.alpha_composite(t)
yy,xx=np.mgrid[0:H,0:W]; _r=np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2)); VIG=Image.fromarray((np.clip(1.08-_r**2.2*.78,0,1)*255).astype(np.uint8))
_rng=np.random.default_rng(3); GRAIN=[Image.fromarray((128+_rng.standard_normal((H//2,W//2))*9).clip(0,255).astype(np.uint8)).resize((W,H),Image.BILINEAR) for _ in range(6)]
DUST=[(_rng.uniform(0,W),_rng.uniform(BAR,H-BAR),_rng.uniform(.6,2.2),_rng.uniform(0,6.28),_rng.uniform(.15,.5)) for _ in range(46)]
def finish(im,f,fade=1.0):
    im=im.convert('RGB'); im=ImageChops.multiply(im,Image.merge('RGB',(VIG,VIG,VIG)))
    im=ImageChops.overlay(im,Image.merge('RGB',(GRAIN[f%6],)*3)) if False else Image.blend(im,ImageChops.overlay(im,Image.merge('RGB',(GRAIN[f%6],)*3)),.5)
    if fade<1: im=Image.blend(Image.new('RGB',(W,H),(0,0,0)),im,max(0,fade))
    d=ImageDraw.Draw(im); d.rectangle([0,0,W,BAR],fill=(0,0,0)); d.rectangle([0,H-BAR,W,H],fill=(0,0,0)); return im
def dust(im,t,col=(255,236,200),a=1):
    l=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(l)
    for x,y,r,ph,sp in DUST:
        X=(x+math.sin(t*sp+ph)*26)%W; Y=(y-t*sp*22)%H; al=int(70*a*(.5+.5*math.sin(t*1.3+ph)))
        d.ellipse([X-r,Y-r,X+r,Y+r],fill=col+(max(0,al),))
    im.alpha_composite(l.filter(ImageFilter.GaussianBlur(1.2)))
def view(src,box):
    cx,cy,w=box; h=w*H/W; cx=min(max(cx,w/2),src.width-w/2); cy=min(max(cy,h/2),src.height-h/2); return src.resize((W,H),Image.BICUBIC,box=(cx-w/2,cy-h/2,cx+w/2,cy+h/2))
lerp=lambda a,b,u:tuple(x+(y-x)*u for x,y in zip(a,b))
def grade(im,dark,tint=(1.0,.93,.84)):                      # darken + warm tint so the old map reads as a dim memory
    a=np.asarray(im.convert('RGB')).astype(np.float32); g=a.mean(2,keepdims=True); a=(g+(a-g)*.55)*np.array(tint)*dark; return Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA')
def glow(col,r,a):
    t=Image.new('RGBA',(r*4,r*4),(0,0,0,0)); ImageDraw.Draw(t).ellipse([r,r,r*3,r*3],fill=tuple(col)+(int(255*a),)); return t.filter(ImageFilter.GaussianBlur(r*.5))
def put(im,sp,cx,cy,a=1):
    if a<=0: return
    if a<1: sp=sp.copy(); sp.putalpha(sp.split()[3].point(lambda v:int(v*a)))
    im.alpha_composite(sp,(int(cx-sp.width/2),int(cy-sp.height/2)))
_m=Image.open('/home/claude/screens/map_2x.png').convert('RGB').crop((90,55,2180,1950)); PADT=320
MAP=Image.new('RGB',(_m.width,_m.height+PADT)); MAP.paste(_m.crop((0,30,_m.width,60)).resize((_m.width,PADT)),(0,0)); MAP.paste(_m,(0,PADT))
MAP=MAP.filter(ImageFilter.GaussianBlur(5))        # the old map is only a dim, soft memory behind the words
_gy=np.clip((np.arange(H)-(H-BAR-190))/150,0,1)**1.4; SHADE=Image.fromarray(np.repeat((_gy*215).astype(np.uint8)[:,None],W,1))
def shade(im): im.paste((0,0,0),(0,0),SHADE)
GEM=Image.open('/home/claude/forge/g/ruby_legend.png').convert('RGBA'); ROUGH=None
SWORD=Image.open('/home/claude/rig/w_sword_king.png').convert('RGBA'); SWORD=SWORD.resize((int(SWORD.width*.70),int(SWORD.height*.70)),Image.LANCZOS)
RUBY=(226,50,74)
# 1 — 0:00  "I am a gem-smith."  (3.5 s)
def s1(f):
    t=f/FPS; im=Image.new('RGBA',(W,H),BG+(255,)); dust(im,t,a=E(t/2))
    caption(im,'나는 세공사다.',fio(t,.5,3.3),y=H/2,size=46,track=10)
    return finish(im,f,E(t/.6)*(1-E((t-3.1)/.4)))
# 2 — 0:03.5  the tower  (5 s)
def s2(f):
    t=f/FPS; u=E(t/5)*.9
    im=grade(view(MAP,lerp((1000,1820,1500),(1000,940,1500),u)),.50); shade(im); dust(im,t,a=.8)
    caption(im,'눈을 떴을 때, 나는 보석으로 된 탑 안에 있었다.',fio(t,.6,4.7))
    return finish(im,f,E(t/.8)*(1-E((t-4.5)/.5)))
# soldiers: idle loops from the animations made today
def cells(path,col):
    g=Image.open(path); out=[]
    for i in range(g.n_frames):
        g.seek(i); c=g.convert('RGB').crop((col*400+20,56,col*400+400,416)); out.append(c.resize((int(380*1.3),int(360*1.3)),Image.LANCZOS))
    return out
SOL=[(cells(f'/home/claude/rig/{p}',0),cells(f'/home/claude/rig/{p}',2)) for p in ('sword_anim_knight.gif','staff_anim_arch.gif','bow_anim_light.gif')]
GB=(38,26,22)
def soldier_layer(cell,light):                               # light 0 = sleeping silhouette in cold crystal light, 1 = awake
    a=np.asarray(cell).astype(np.float32); m=np.clip(np.abs(a-np.array(GB)).sum(2)/40,0,1)[...,None]
    lum=a.mean(2,keepdims=True); cold=lum*np.array([.20,.34,.46])+np.array([6,14,22]); rgb=cold*(1-light)+a*light
    out=np.dstack([rgb,m*255]).clip(0,255).astype(np.uint8); return Image.fromarray(out,'RGBA')
CRY=glow((120,200,235),150,.20)
# 3 — 0:08.5  the soldiers sleep in crystal  (4 s)
def s3(f):
    t=f/FPS; im=Image.new('RGBA',(W,H),BG+(255,)); z=1+.03*E(t/4)
    for n in range(3):
        cx=W/2+(n-1)*350*z+70; put(im,CRY,cx-70,390,.8+.2*math.sin(t*1.1+n)); put(im,soldier_layer(SOL[n][0][0],0),cx,380)
    dust(im,t,col=(170,220,245),a=.9)
    caption(im,'병사들은 수정 속에 잠들어 흩어졌다.',fio(t,.5,3.7))
    return finish(im,f,E(t/.8)*(1-E((t-3.5)/.5)))
# 4 — 0:12.5  I do not fight. I forge.  (5.5 s)
GEMB=GEM.resize((150,150),Image.LANCZOS); GLR=glow(RUBY,170,.55); GLS=glow(RUBY,300,.30)
def s4(f):
    t=f/FPS; im=Image.new('RGBA',(W,H),BG+(255,)); cy=H/2-10
    g=1-E((t-2.2)/.9)                                       # the gem dissolves into the blade
    if g>0: put(im,GLR,W/2,cy,g*(.7+.3*math.sin(t*2.2))*E(t/1.0)); put(im,GEMB,W/2,cy,g*E(t/1.0))
    r=E((t-2.3)/1.6)                                        # blade revealed from the hilt upward
    if r>0:
        put(im,GLS,W/2,cy,r*.9); sw=SWORD.copy(); h=sw.height; cut=int(h*(1-r)); al=np.asarray(sw.split()[3]).copy(); al[:cut]=0; sw.putalpha(Image.fromarray(al)); put(im,sw,W/2,cy)
        if r<1:
            yl=int(cy-h/2+cut); l=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(l).ellipse([W/2-170,yl-5,W/2+170,yl+5],fill=(255,235,225,230)); im.alpha_composite(l.filter(ImageFilter.GaussianBlur(5)))
    dust(im,t,col=(255,190,180),a=.7)
    caption(im,'나는 싸우지 않는다.',fio(t,.4,2.5)); caption(im,'캐낸 보석을 벼려, 무기를 만든다.',fio(t,2.8,5.3))
    return finish(im,f,E(t/.7)*(1-E((t-5.0)/.5)))
# 5 — 0:18  wake them one by one  (5.5 s)
WARM=glow((255,205,150),170,.16)
def s5(f):
    t=f/FPS; im=Image.new('RGBA',(W,H),BG+(255,)); fi=int((t%1.6)/1.6*32)%32; strike=t>=3.6; fa=min(31,int((t-3.6)/1.6*32)) if strike else 0
    for n in range(3):
        L=E((t-.5-n*.85)/.7); cx=W/2+(n-1)*350+70
        put(im,CRY,cx-70,390,(1-L)*.9); put(im,WARM,cx-70,400,L)
        cell=SOL[n][1][fa] if strike else SOL[n][0][fi]; put(im,soldier_layer(cell,L),cx,380)
        fl=max(0,1-abs((t-.5-n*.85)/.7-.55)*3.2)                # a brief bloom as each one wakes
        if fl>0: put(im,glow((255,240,220),150,.5),cx-70,390,fl)
    dust(im,t,a=.8)
    caption(im,'하나씩 깨워, 내가 만든 것을 쥐여 준다.',fio(t,.5,5.2))
    return finish(im,f,E(t/.7)*(1-E((t-5.0)/.5)))
# 6 — 0:23.5  the summit  (4 s)
TOPG=glow((200,225,255),120,.55)
def s6(f):
    t=f/FPS; u=E(t/4)
    box=lerp((960,900,1300),(945,560,900),u); im=grade(view(MAP,box),.46,(.86,.92,1.0)); shade(im)
    cx_,cy_,w_=box; h_=w_*H/W; put(im,TOPG,(940-cx_)/w_*W+W/2,(108+PADT-cy_)/h_*H+H/2,.55+.35*math.sin(t*2.4))
    dust(im,t,col=(200,225,255),a=.8)
    caption(im,'꼭대기에, 우리를 가둔 것이 있다.',fio(t,.5,3.7))
    return finish(im,f,E(t/.8)*(1-E((t-3.5)/.5)))
# 7 — 0:27.5  title  (2.5 s)
def s7(f):
    t=f/FPS; im=Image.new('RGBA',(W,H),(8,6,6,255)); a=E((t-.2)/.8)
    put(im,GLR.resize((260,260)),W/2,250,a*.55); put(im,GEM.resize((64,64),Image.LANCZOS),W/2,250,a)
    l=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(l); tracked(d,(W/2,372),'pixbypix',THIN(92),INK+(255,),22)
    d.line([(W/2-70,442),(W/2+70,442)],fill=INK+(120,),width=1); tracked(d,(W/2,484),'캐고, 벼리고, 오른다',SER(26),(200,186,160,255),9)
    l.putalpha(l.split()[3].point(lambda v:int(v*E((t-.5)/.8)))); im.alpha_composite(l)
    return finish(im,f,E(t/.5)*(1-E((t-2.1)/.4)))
SCENES=[('s1',s1,3.5),('s2',s2,5.0),('s3',s3,4.0),('s4',s4,5.5),('s5',s5,5.5),('s6',s6,4.0),('s7',s7,2.5)]
