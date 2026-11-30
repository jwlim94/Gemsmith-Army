import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1280,720
BG=(29,22,19)
FONT_B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(sz): return ImageFont.truetype(FONT_B, sz)
MAT={
 'iron':((123,129,137),(170,176,184),(76,81,87)),
 'steel':((150,158,170),(214,220,228),(86,92,100)),
 'ember':((122,58,36),(178,96,58),(74,30,16)),
 'crystal':((58,111,138),(143,212,238),(29,68,88)),
 'gold':((160,150,120),(255,243,196),(138,106,26)),
 'wood':((107,74,46),(143,106,68),(63,42,24)),
 'frost':((95,127,146),(170,215,235),(53,80,95)),
 'leather':((120,82,52),(160,116,80),(70,46,28)),
 'blood':((106,32,40),(154,52,64),(62,16,22)),
}
OUT=(18,12,10)
def ease_out(t): t=max(0,min(1,t)); return 1-(1-t)**3
def ease_back(t):
    t=max(0,min(1,t)); c=1.70158; return 1+(c+1)*(t-1)**3+c*(t-1)**2
def lerp(a,b,t): return a+(b-a)*t
def mix(c1,c2,t): return tuple(int(lerp(a,b,t)) for a,b in zip(c1,c2))

def bg_frame(vignette=True):
    im=Image.new('RGB',(W,H),BG)
    return im

def draw_block(d,x,y,s,mat,outline=True,alpha_img=None):
    b,h,sh=MAT[mat]; e=max(2,s//10)
    if outline: d.rectangle([x-e,y-e,x+s+e-1,y+s+e-1],fill=OUT)
    d.rectangle([x,y,x+s-1,y+s-1],fill=b)
    d.rectangle([x,y,x+s-1,y+e-1],fill=h); d.rectangle([x,y,x+e-1,y+s-1],fill=h)
    d.rectangle([x,y+s-e,x+s-1,y+s-1],fill=sh); d.rectangle([x+s-e,y,x+s-1,y+s-1],fill=sh)

def glow(im,cx,cy,r,color,strength=1.0):
    g=Image.new('RGB',(W,H),(0,0,0)); gd=ImageDraw.Draw(g)
    gd.ellipse([cx-r,cy-r,cx+r,cy+r],fill=tuple(int(c*strength) for c in color))
    g=g.filter(ImageFilter.GaussianBlur(r*0.45))
    return Image.fromarray(__import__('numpy').clip(__import__('numpy').asarray(im,dtype='int16')+__import__('numpy').asarray(g,dtype='int16'),0,255).astype('uint8'))

def draw_weapon(im,cells,ox,oy,s,placed=None,frame_alpha=1.0):
    """cells: list of (gx,gy,mat). placed: number of placed cells (float allows drop anim)."""
    d=ImageDraw.Draw(im)
    e=max(2,s//10)
    n=len(cells) if placed is None else placed
    # empty frame slots
    if frame_alpha>0:
        for gx,gy,m in cells:
            x=ox+gx*s; y=oy+gy*s
            col=mix(BG,(107,85,70),frame_alpha)
            for k in range(0,s,8):
                d.line([x+k,y,x+min(k+4,s),y],fill=col,width=2); d.line([x+k,y+s,x+min(k+4,s),y+s],fill=col,width=2)
                d.line([x,y+k,x,y+min(k+4,s)],fill=col,width=2); d.line([x+s,y+k,x+s,y+min(k+4,s)],fill=col,width=2)
    full=int(n)
    # outlines first for merged look
    vis=[]
    for i,(gx,gy,m) in enumerate(cells):
        if i<full: vis.append((ox+gx*s,oy+gy*s,m))
        elif i==full and n-full>0:
            t=n-full; dy=-(1-ease_back(t))*s*2.2
            vis.append((ox+gx*s,int(oy+gy*s+dy),m))
    for x,y,m in vis: d.rectangle([x-e,y-e,x+s+e-1,y+s+e-1],fill=OUT)
    for x,y,m in vis: draw_block(d,x,y,s,m,outline=False)
    return im

def text_center(im,txt,y,sz,color=(243,233,221),alpha=1.0,shadow=True):
    d=ImageDraw.Draw(im); f=font(sz)
    w=d.textlength(txt,font=f); x=(W-w)/2
    col=mix(BG,color,alpha) if alpha<1 else color
    if shadow and alpha>0.2: d.text((x+3,y+4),txt,font=f,fill=(0,0,0))
    d.text((x,y),txt,font=f,fill=col)

def soldier(d,x,y,s,armor,weapon,face=1,alive=1.0,tint=None):
    """pixel soldier with feet at (x,y), unit s px."""
    skin=(222,180,140)
    if tint: armor=tint
    p=s
    # legs
    d.rectangle([x-2*p,y-3*p,x-1*p,y],fill=(50,40,36)); d.rectangle([x+0*p,y-3*p,x+1*p,y],fill=(50,40,36))
    # body
    d.rectangle([x-3*p,y-8*p,x+2*p,y-3*p],fill=OUT)
    d.rectangle([x-3*p+2,y-8*p+2,x+2*p-2,y-3*p-2],fill=armor)
    # head
    d.rectangle([x-2*p,y-11*p,x+1*p,y-8*p],fill=OUT); d.rectangle([x-2*p+2,y-11*p+2,x+1*p-2,y-8*p],fill=skin)
    d.rectangle([x-2*p,y-12*p,x+1*p,y-10*p],fill=mix(armor,(0,0,0),0.3))
    hx=x+3*p if face>0 else x-4*p
    if weapon=='sword' or weapon=='ember' or weapon=='gold':
        mat={'sword':'steel','ember':'ember','gold':'gold'}[weapon]
        for i in range(4): draw_block(d,hx,y-8*p-i*p*1.5-p,int(p*1.4),mat)
    elif weapon=='axe':
        for i in range(4): draw_block(d,hx,y-6*p-i*p*1.4,int(p*1.3),'wood')
        draw_block(d,hx+int(p*1.3*face),y-11*p,int(p*1.8),'iron')
    elif weapon=='bow':
        cx=hx; 
        for i,(ax,ay) in enumerate([(1,0),(0,1),(0,2),(0,3),(1,4)]):
            draw_block(d,cx+ax*p*face,y-11*p+ay*p*1.3,int(p*1.2),'wood')
        d.line([cx+p*1.6*face,y-11*p,cx+p*1.6*face,y-4*p],fill=(230,220,200),width=1)
    elif weapon=='staff':
        for i in range(5): draw_block(d,hx,y-5*p-i*p*1.4,int(p*1.2),'wood')
        draw_block(d,hx-2,y-13*p,int(p*1.8),'crystal')
    elif weapon=='shield':
        draw_block(d,hx,y-9*p,int(p*3),'iron')
