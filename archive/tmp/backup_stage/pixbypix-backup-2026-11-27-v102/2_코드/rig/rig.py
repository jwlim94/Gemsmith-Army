from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import math
L={k:Image.open(f'p_{k}.png') for k in ('head','near','far','footl','footr','torso')}
CW,CH,OX,OY=1700,1200,340,160
def place(im):
    c=Image.new('RGBA',(CW,CH),(0,0,0,0)); c.alpha_composite(im,(OX,OY)); return c
L={k:place(v) for k,v in L.items()}
P=lambda x,y:(x+OX,y+OY)
PIV=dict(near=P(420,612),far=P(664,612),head=P(520,586),ground=P(515,868),hand=P(683,730))
sw=Image.open('sword.png'); k=440/sw.height; sw=sw.resize((int(sw.width*k),440),Image.LANCZOS)
GRIP=(sw.width/2,440*.845)
def rot(im,deg,c,dx=0,dy=0):
    return im.rotate(-deg,resample=Image.BICUBIC,center=c,translate=(dx,dy))
def frame(p,sword=True):
    g=lambda k,d=0:p.get(k,d)
    cv=Image.new('RGBA',(CW,CH),(0,0,0,0)); by=g('by')
    if sword:
        s=Image.new('RGBA',(CW,CH),(0,0,0,0)); hx,hy=PIV['hand']; s.alpha_composite(sw,(int(hx-GRIP[0]),int(hy-GRIP[1])))
        s=rot(s,30+g('wrist'),PIV['hand']); s=rot(s,g('far'),PIV['far'],0,by); cv.alpha_composite(s)
    cv.alpha_composite(rot(L['far'],g('far'),PIV['far'],0,by))
    cv.alpha_composite(rot(L['footr'],0,(0,0),g('frx'),g('fry'))); cv.alpha_composite(rot(L['footl'],0,(0,0),g('flx'),g('fly')))
    cv.alpha_composite(rot(L['torso'],0,(0,0),0,by))
    cv.alpha_composite(rot(L['head'],g('head'),PIV['head'],0,by+g('hy')))
    cv.alpha_composite(rot(L['near'],g('near'),PIV['near'],0,by))
    if g('brot') or g('bx') or g('bdy'): cv=rot(cv,g('brot'),PIV['ground'],g('bx'),g('bdy'))
    if g('flash'):
        w=Image.new('RGBA',cv.size,(255,255,255,0)); w.putalpha(cv.split()[3].point(lambda v:int(v*g('flash')))); cv=Image.alpha_composite(cv,w)
    if g('fade',1)<1: cv.putalpha(cv.split()[3].point(lambda v:int(v*g('fade',1))))
    return cv
def lerp(a,b,t): return a+(b-a)*t
def ease(t): return t*t*(3-2*t)
def keys(K,t):
    for (t0,p0),(t1,p1) in zip(K,K[1:]):
        if t0<=t<=t1:
            u=ease((t-t0)/(t1-t0)) if t1>t0 else 0; ks=set(p0)|set(p1); return {k:lerp(p0.get(k,0 if k!='fade' else 1),p1.get(k,0 if k!='fade' else 1),u) for k in ks}
    return dict(K[-1][1])
def idle(t):
    b=math.sin(t*math.tau); return dict(by=-3*b,hy=-4*b,near=2*b,far=-2*b,wrist=2*b,head=.8*b)
def walk(t):
    s=math.sin(t*math.tau); c=math.cos(t*math.tau)
    return dict(flx=16*s,fly=-max(0,c)*13,frx=-16*s,fry=-max(0,-c)*13,by=-abs(s)*6,hy=-abs(c)*2,near=9*s,far=-8*s,head=2*s,wrist=3*s,brot=1.5*s)
ATT=[(0,{}),(.28,dict(far=-95,wrist=-30,near=14,brot=-8,bx=-16,head=-5,by=-4)),(.40,dict(far=66,wrist=30,near=-18,brot=12,bx=60,head=7,frx=28,by=4)),(.62,dict(far=60,wrist=26,near=-16,brot=10,bx=54,head=6,frx=28,by=4)),(1,{})]
DIE=[(0,{}),(.07,dict(brot=-13,bx=-30,flash=.85,head=-8)),(.22,dict(brot=-4,bx=-12,head=-3)),(.34,{}),(.42,{}),(.5,dict(brot=-16,bx=-24,flash=.85,head=-10,near=-30,far=25)),(.74,dict(brot=-92,bx=170,bdy=-40,head=-14,near=-50,far=50)),(.86,dict(brot=-90,bx=165,bdy=-34,head=-12,near=-50,far=50)),(1,dict(brot=-90,bx=165,bdy=-34,head=-12,near=-50,far=50,fade=0))]
N=28; S=440
font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24); f2=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',15)
CROP=(OX+60,OY+40,OX+60+1000,OY+40+1000)
def shadow(dr,x,y,w): dr.ellipse([x-w,y-10,x+w,y+10],fill=(0,0,0,90))
frames=[]
for i in range(N):
    t=i/N; row=Image.new('RGBA',(S*4,S+56),(38,26,22,255)); d=ImageDraw.Draw(row)
    for j,(nm,fn) in enumerate((('대기',idle),('걷기',walk),('공격',lambda t:keys(ATT,t)),('피격, 쓰러짐',lambda t:keys(DIE,t)))):
        p=fn(t); f=frame(p).crop(CROP).resize((S,S),Image.LANCZOS)
        sh=Image.new('RGBA',(S,S),(0,0,0,0)); sx=(515-60+p.get('bx',0)+ (p.get('brot',0)<-40)*-330)*S/1000; shadow(ImageDraw.Draw(sh),sx,(868-40)*S/1000,95*S/440*(1.5 if p.get('brot',0)<-40 else 1)); 
        if p.get('fade',1)<1: sh.putalpha(sh.split()[3].point(lambda v:int(v*p.get('fade',1))))
        row.alpha_composite(sh,(j*S,50)); row.alpha_composite(f,(j*S,50)); d.text((j*S+16,12),nm,font=font,fill=(240,225,190))
    frames.append(row.convert('RGB'))
frames=[f.resize((1320,int(f.height*1320/f.width)),Image.LANCZOS) for f in frames]
frames[0].save('soldier_motion.gif',save_all=True,append_images=frames[1:],duration=55,loop=0,optimize=False)
frames[0].save('f0.png'); frames[8].save('f8.png'); frames[11].save('f11.png'); frames[21].save('f21.png')
print('ok')
