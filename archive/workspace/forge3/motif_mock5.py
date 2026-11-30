"""Mock 3: fewer, bigger motifs (one per blade row, full width) + a strong grade ladder: dull stone -> polished -> star cut with glow -> lit from within."""
import json, io, base64, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
M=json.load(open('art_knight.json')); w,h=M['w'],M['h']
dec=lambda u,mode:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(mode))
metal=dec(M['metal'],'RGBA').astype(np.float32); ids=dec(M['ids'],'L'); soft=dec(M['soft'],'L').astype(np.float32)/255; ring=Image.open(io.BytesIO(base64.b64decode(M['ring'].split(',')[1]))); pad=M['pad']
GD='/home/claude/gemtest/final/병사가 끼우는 보석 (네모 등급 4단계)__%s_%s.png'; TK=['1_일반','2_희귀','3_영웅','4_전설']
HUE={'루비':None,'토파즈':(24,.95,1.10,.72),'자수정':(138,.85,1,.92),'다이아몬드':(103,.16,1.15,.7),'에메랄드':(73,.95,1,.9),'호박':(12,1,1.08,.82),'사파이어':(110,.95,1,.92),'터키석':(88,.9,1.05,.8)}
TL=[np.asarray(Image.open(f'tile_ruby_{t}.png')).astype(np.float32) for t in range(4)]
def tile(g,t,size):
    T=TL[t]; T=T[:T.shape[0]//2,:T.shape[1]//2]      # one quarter of the cut: four neighbouring cells mirror it into one large motif
    a=np.asarray(Image.fromarray(T.astype(np.uint8)).resize(size,Image.LANCZOS)).astype(np.float32); q=HUE[g]
    if q:
        hsv=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); hsv[...,0]=q[0]; hsv[...,1]=np.clip(hsv[...,1]*q[1],0,255); hsv[...,2]=np.clip(255*np.power(hsv[...,2]/255,q[3])*q[2],0,255)
        a=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)
    return a
def grade(a,t):
    if t==0:
        hsv=cv2.cvtColor(a.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); hsv[...,1]*=.72; hsv[...,2]=hsv[...,2]*.80+6; a=cv2.cvtColor(hsv.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)
    return a
def render(assign):
    out=metal[...,:3].copy(); lay=np.zeros((h,w,3),np.float32); tf=np.zeros((h,w),np.float32)
    for rg in M['regions']:
        x0,y0,x1,y1=[int(round(v)) for v in rg['b']]; big=rg['k']=='blade'; cols=rg['cols']; rows=rg['rows']; cw=(x1-x0)/cols; ch=(y1-y0)/rows
        for j in range(cols*rows):
            ci,ri=j%cols,j//cols; g,t=assign[rg['base']+j]
            a,b,c,d=int(round(x0+ci*cw)),int(round(y0+ri*ch)),int(round(x0+(ci+1)*cw)),int(round(y0+(ri+1)*ch))
            tl=grade(tile(g,t,(c-a,d-b)),t)
            if ri%2: tl=tl[::-1]
            if ci%2: tl=tl[:,::-1]
            lay[b:d,a:c]=tl; tf[b:d,a:c]=t
        if big:   # light running down the middle of the blade where legendary gems sit; a softer one for epic
            xx=np.arange(w)[None,:]; core=np.exp(-((xx-(x0+x1)/2)/((x1-x0)*.13))**2); m3=cv2.GaussianBlur((tf==3).astype(np.float32),(0,0),14); m2=cv2.GaussianBlur((tf==2).astype(np.float32),(0,0),14)
            k=(core*(m3*.55+m2*.12))[...,None]*(ids==1)[...,None]; lay=lay+(255-lay)*k
    k=(soft*(ids>0))[...,None]; out=out*(1-k)+lay*k
    im=Image.fromarray(np.dstack([out.clip(0,255),metal[...,3]]).astype(np.uint8),'RGBA'); big_=Image.new('RGBA',ring.size,(0,0,0,0))
    hot=cv2.GaussianBlur(np.clip(tf-1.3,0,1.7)/1.7*(ids>0),(0,0),30)
    if hot.max()>.03:
        gl=np.zeros((ring.size[1],ring.size[0],4),np.float32); c=cv2.GaussianBlur(out*(ids>0)[...,None],(0,0),34)/np.maximum(cv2.GaussianBlur((ids>0).astype(np.float32),(0,0),34),1e-3)[...,None]
        gl[pad:pad+h,pad:pad+w,:3]=c+(255-c)*.3; a_=np.zeros(gl.shape[:2],np.float32); a_[pad:pad+h,pad:pad+w]=hot; gl[...,:3]=cv2.GaussianBlur(gl[...,:3],(0,0),20); gl[...,3]=np.clip(cv2.GaussianBlur(a_,(0,0),26)*3.2,0,.95)*255
        big_.alpha_composite(Image.fromarray(gl.clip(0,255).astype(np.uint8),'RGBA'))
    big_.alpha_composite(ring); big_.alpha_composite(im,(pad,pad)); return big_
R='루비'; sets=[('일반',[(R,0)]*17),('희귀',[(R,1)]*17),('영웅',[(R,2)]*17),('전설',[(R,3)]*17),
      ('아래는 일반, 위로 갈수록 전설',[(R,3)]*4+[(R,2)]*2+[(R,1)]*2+[(R,0)]*2+[(R,1)]*4+[(R,0)]*3),
      ('사파이어 전설',[('사파이어',3)]*17),('에메랄드 영웅',[('에메랄드',2)]*17)]
F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',34,index=1)
cw=ring.size[0]+30; sheet=Image.new('RGB',(cw*len(sets)+30,ring.size[1]+110),(96,44,200)); d=ImageDraw.Draw(sheet)
for i,(lab,a) in enumerate(sets):
    im=render(a); sheet.paste(im,(30+i*cw,20),im); d.text((30+i*cw+cw//2-15,ring.size[1]+30),lab,font=F,fill=(255,255,255),anchor='mt',stroke_width=6,stroke_fill=(27,16,53))
sheet=sheet.resize((sheet.size[0]//2,sheet.size[1]//2),Image.LANCZOS); sheet.save('knight_motif_mock5.jpg',quality=90); print(sheet.size)
