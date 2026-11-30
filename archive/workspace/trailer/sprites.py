from PIL import Image, ImageDraw
from functools import lru_cache
from draw import MAT, OUT, draw_block
HUMAN=[
".....oooooo.....",
"....oHHhhhhho...",
"...oHhhhhhhhko..",
"...ohhhhhhhhko..",
"...okkkkkkkkko..",
"...osssssssseo..",
"...osssssssseo..",
"...oSsssssssSo..",
"....oSSSSSSSo...",
"..oooaaaaaaaooo.",
".oAAaattttaaaaro",
".oAaaattttaaaaro",
".oAaaattttaaaaro",
".ossaattttaaarso",
".oo.oBbbbbbbBo.o",
"....olllo.olllo.",
"....olllo.ollLo.",
"....olllo.ollLo.",
"....offfo.offfo.",
"...offffo.offffo",
"...ooooooooooooo",
]
HOOD=[  # archer / mage head variant rows 0-4
".....oooooo.....",
"....oHHhhhhho...",
"...oHhhhhhhhko..",
"..oHhhhhhhhhhko.",
"..ohhhhhhhhhhko.",
]
SLIME=[
"......oooo......",
"....ooggggoo....",
"...oGGggggggo...",
"..oGgggggggggo..",
"..oGggggwegwego.",
".oggggggwegwego.",
".ogggggggggggggo",
".odgggggggggggdo",
"..oddddddddddoo.",
"...oooooooooo...",
]
def pal(**kw):
    base={'o':OUT}
    base.update(kw); return base
PALS={
 'knight':pal(h=(150,158,170),H=(214,220,228),k=(86,92,100),s=(222,180,140),S=(180,138,104),e=(30,24,20),a=(150,158,170),A=(214,220,228),r=(86,92,100),t=(52,96,170),b=(70,50,36),B=(245,197,66),l=(60,50,44),L=(40,32,28),f=(50,38,30)),
 'berserker':pal(h=(120,82,52),H=(170,126,86),k=(70,46,28),s=(222,180,140),S=(180,138,104),e=(30,24,20),a=(160,116,80),A=(200,156,110),r=(100,68,40),t=(170,52,40),b=(70,50,36),B=(200,200,210),l=(70,58,48),L=(46,38,32),f=(50,38,30)),
 'ember':pal(h=(123,129,137),H=(180,186,194),k=(76,81,87),s=(222,180,140),S=(180,138,104),e=(30,24,20),a=(123,129,137),A=(180,186,194),r=(76,81,87),t=(200,80,30),b=(70,50,36),B=(255,209,102),l=(60,50,44),L=(40,32,28),f=(50,38,30)),
 'archer':pal(h=(60,96,60),H=(96,140,90),k=(38,64,40),s=(222,180,140),S=(180,138,104),e=(30,24,20),a=(120,82,52),A=(160,116,80),r=(80,54,32),t=(60,96,60),b=(60,42,30),B=(200,200,210),l=(70,58,48),L=(46,38,32),f=(50,38,30)),
 'mage':pal(h=(90,70,150),H=(140,118,200),k=(60,46,104),s=(222,180,140),S=(180,138,104),e=(30,24,20),a=(90,70,150),A=(140,118,200),r=(60,46,104),t=(245,197,66),b=(60,42,30),B=(94,230,208),l=(70,56,120),L=(50,40,90),f=(40,30,60)),
 'hero':pal(h=(220,180,70),H=(255,236,160),k=(150,110,30),s=(222,180,140),S=(180,138,104),e=(30,24,20),a=(220,180,70),A=(255,236,160),r=(150,110,30),t=(180,40,40),b=(90,30,30),B=(255,255,255),l=(90,30,30),L=(60,20,20),f=(60,40,20)),
 'enemy_knight':pal(h=(80,60,80),H=(130,100,130),k=(50,36,50),s=(200,160,130),S=(160,120,95),e=(200,30,30),a=(80,60,80),A=(130,100,130),r=(50,36,50),t=(150,30,50),b=(40,30,30),B=(200,30,30),l=(40,32,40),L=(28,22,28),f=(30,24,30)),
 'enemy_archer':pal(h=(110,30,50),H=(150,50,70),k=(70,20,32),s=(200,160,130),S=(160,120,95),e=(200,30,30),a=(70,50,60),A=(110,80,95),r=(45,32,40),t=(110,30,50),b=(40,30,30),B=(200,30,30),l=(40,32,40),L=(28,22,28),f=(30,24,30)),
 'goblin':pal(h=(110,80,50),H=(150,110,70),k=(70,50,30),s=(110,170,70),S=(70,120,45),e=(255,220,40),a=(100,76,50),A=(140,106,70),r=(70,50,30),t=(100,76,50),b=(60,42,30),B=(150,150,150),l=(80,60,40),L=(56,40,26),f=(50,38,30)),
 'slime':pal(g=(90,190,90),G=(170,240,150),d=(50,120,60),w=(240,255,240),e=(20,40,20)),
 'slime_red':pal(g=(200,80,90),G=(250,160,160),d=(130,40,50),w=(255,240,240),e=(40,10,10)),
}
def _eyes():
    r=list(HUMAN[5]); r[12]='s'; r[7]='e'; r[11]='e'; HUMAN[5]=''.join(r)
    r=list(HUMAN[6]); r[12]='s'; HUMAN[6]=''.join(r)
_eyes()
def build(rows):
    w=max(len(r) for r in rows); return [r.ljust(w,'.') for r in rows]
@lru_cache(maxsize=None)
def sprite(kind,palname,scale,flip=False):
    if kind=='human': rows=build(HUMAN)
    elif kind=='hood': rows=build(HOOD+HUMAN[5:])
    elif kind=='slime': rows=build(SLIME)
    p=PALS[palname]
    w,h=len(rows[0]),len(rows)
    im=Image.new('RGBA',(w,h),(0,0,0,0)); px=im.load()
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c!='.' and c in p: px[x,y]=p[c]+(255,)
    im=im.resize((w*scale,h*scale),Image.NEAREST)
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    return im
KIND={'knight':'human','berserker':'human','ember':'human','archer':'hood','mage':'hood','hero':'human',
      'enemy_knight':'human','enemy_archer':'hood','goblin':'hood'}
def paste_unit(im,palname,weapon,x,y,scale=5,face=1,bob=0,swing=0.0,fade=0.0):
    """(x,y)=feet center."""
    kind=KIND[palname]
    spr=sprite(kind,palname,scale,face<0)
    w,h=spr.size
    left=int(x-w/2); top=int(y-h+bob)
    if fade>0:
        a=spr.split()[3].point(lambda v:int(v*(1-fade))); spr=spr.copy(); spr.putalpha(a)
    # weapon behind/after
    d=ImageDraw.Draw(im)
    hx = left+ (14*scale if face>0 else 2*scale)
    hy = top+13*scale
    im.paste(spr,(left,top),spr)
    d=ImageDraw.Draw(im)
    if fade<0.6: draw_weapon_held(d,weapon,hx,hy,scale,face,swing)
    if weapon=='shield' and fade<0.6:
        sx= left+(11*scale if face>0 else -2*scale)
        bs=int(scale*1.6)
        for gx in range(3):
            for gy in range(3):
                draw_block(d,sx+gx*bs if face>0 else sx+gx*bs,top+9*scale+gy*bs,bs,'steel' if (gx,gy)!=(1,1) else 'crystal',outline=False)
        d.rectangle([sx-2,top+9*scale-2,sx+3*bs+1,top+9*scale+3*bs+1],outline=OUT,width=2)
    return (left,top,w,h)
def chain(d,cells,hx,hy,bs,face):
    e=max(2,bs//8)
    pts=[(hx+gx*bs*face-(bs if face<0 else 0),hy-gy*bs,m) for gx,gy,m in cells]
    for x,y,m in pts: d.rectangle([x-e,y-e,x+bs+e-1,y+bs+e-1],fill=OUT)
    for x,y,m in pts: draw_block(d,x,y,bs,m,outline=False)
def draw_weapon_held(d,weapon,hx,hy,scale,face,swing):
    bs=int(scale*2)
    sw=int(swing*bs*1.5)
    if weapon in ('sword','ember','gold','enemy_sword'):
        m={'sword':'steel','ember':'ember','gold':'gold','enemy_sword':'iron'}[weapon]
        cells=[(0,0,'wood'),(-1,1,'crystal' if weapon=='gold' else 'iron'),(0,1,'gold' if weapon=='gold' else 'iron'),(1,1,'crystal' if weapon=='gold' else 'iron')]+[(0,k,m) for k in range(2,7)]
        cells=[(gx+(sw//bs if gy>2 else 0),gy,mm) for gx,gy,mm in cells]
        chain(d,cells,hx,hy+bs,bs,face)
    elif weapon=='axe':
        cells=[(0,k,'wood') for k in range(0,6)]+[(1,5,'iron'),(1,4,'steel'),(2,5,'steel'),(2,4,'steel'),(1,6,'iron')]
        chain(d,cells,hx,hy+bs,bs,face)
    elif weapon=='bow':
        cells=[(1,-2,'wood'),(0,-1,'wood'),(0,0,'frost'),(0,1,'wood'),(1,2,'wood')]
        chain(d,cells,hx-bs//2*face,hy,bs,face)
        sx=hx+(int(bs*1.5) if face>0 else -int(bs*0.5))
        d.line([sx,hy-int(bs*1.5),sx,hy+int(bs*2.8)],fill=(230,220,200),width=2)
    elif weapon=='staff':
        cells=[(0,k,'wood') for k in range(-1,6)]+[(0,6,'crystal')]
        chain(d,cells,hx,hy+bs,bs,face)
    elif weapon=='dagger':
        chain(d,[(0,0,'wood'),(0,1,'iron'),(0,2,'iron')],hx,hy+bs,int(bs*0.8),face)
    elif weapon=='shield':
        chain(d,[(0,0,'wood'),(0,1,'steel'),(0,2,'steel'),(0,3,'steel')],hx,hy+bs,bs,face)
def paste_slime(im,palname,x,y,scale=5,squash=0.0,fade=0.0):
    spr=sprite('slime',palname,scale)
    w,h=spr.size
    nh=max(1,int(h*(1-squash*0.25))); nw=int(w*(1+squash*0.2))
    spr=spr.resize((nw,nh),Image.NEAREST)
    if fade>0:
        a=spr.split()[3].point(lambda v:int(v*(1-fade))); spr=spr.copy(); spr.putalpha(a)
    im.paste(spr,(int(x-nw/2),int(y-nh)),spr)
