"""전설 보석 v4: 기존 영웅 보석 위에, Leonardo 전설 타일의 '가운데 정교한 무늬'(작은 면들이 둥글게 겹친 장미 무늬 + 가는 빛줄기 + 중심 빛)를 그대로 옮겨 얹는다.
v3 은 가운데에 흰 빛만 얹어서 무늬가 없었음. v4 는 타일 원본(평균 내지 않은 것, tile_ruby_3_raw.png)을 써서 무늬가 선명함.
옮기는 법: 타일을 '어두운 정도(V)'와 '흰 정도(W)'로 나눠서, 각 보석의 자기 색(영웅 그림을 흐리게 한 색)에 V 를 곱하고 W 만큼 흰색으로 올린다 → 보석마다 자기 색으로 같은 무늬가 생김.
가운데(반지름 45%)는 타일 무늬, 바깥은 기존 영웅 그림, 그 사이는 부드럽게 섞음. 일반·희귀·영웅은 final 그대로 복사.
출력: /home/claude/gemtest/final4/"""
import os, shutil, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import sys
A=sys.argv[1:]   # 쓰는 법: python3 gems_legend_v4.py [기존 보석 폴더/] [출력 폴더/] [전설 타일 png]. 안 주면 아래 기본 경로
OLD=A[0] if len(A)>0 else '/home/claude/gemtest/final/'; OUT=A[1] if len(A)>1 else '/home/claude/gemtest/final4/'; TILE=A[2] if len(A)>2 else 'tile_ruby_3_raw.png'; os.makedirs(OUT,exist_ok=True)
BASIC=['루비','토파즈','자수정','다이아몬드','에메랄드','호박','사파이어','터키석']; SP=['흑요석','오팔','알렉산드라이트','문스톤','라브라도라이트']
name=lambda g,t:(f'병사가 끼우는 보석 (네모 등급 4단계)__{["1_일반","2_희귀","3_영웅","4_전설"][t]}_{g}.png' if g in BASIC else f'sp_{t+1}_{g}.png')
SS=3                                                                                                   # work at 3x, shrink at the end → crisp lines
raw=np.asarray(Image.open(TILE).convert('RGB'))[:,31:259]                              # drop the strip of the neighbouring tile
def build(g):
    ep=Image.open(OLD+name(g,2)).convert('RGBA'); C=ep.size[0]; N=C*SS
    ep=np.asarray(ep.resize((N,N),Image.LANCZOS)).astype(np.float32); a=ep[...,3]/255; solid=(a>.92).astype(np.float32)
    ys,xs=np.where(solid>0); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; w,h=x1-x0,y1-y0
    T=cv2.resize(raw,(w,h),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    T=np.clip(T+(T-cv2.GaussianBlur(T,(0,0),2.2*SS))*.7,0,255)                                           # sharpen the facet lines after enlarging
    V=T.max(2)/255; W=T.min(2)/255; W=np.clip((W-.36)/.64,0,1)**1.25                                           # V: how dark the facet is, W: how white
    yy,xx=np.mgrid[0:h,0:w]; r=np.hypot((xx-(w-1)/2)/(w/2),(yy-(h-1)/2)/(h/2)); ang=np.arctan2(yy-(h-1)/2,xx-(w-1)/2)
    m=np.clip((.80-r)/(.80-.46),0,1); m=m*m*(3-2*m)                                                      # 1 in the centre, 0 outside
    rgb=ep[...,:3].copy(); E=rgb[y0:y1,x0:x1]; col=cv2.GaussianBlur(E,(0,0),7*SS); base=E.reshape(-1,3).mean(0)
    col=col*(1.0+.22*(col.max(2,keepdims=True)<150))                                                     # dark gems keep a little more body
    shade=np.clip((V-W*.0)/np.median(V[m>.5]),.25,1.25)[...,None]
    pat=col*shade*1.0; pat=pat+(255-pat)*W[...,None]                                              # gem's own colour × tile's facets, lifted to white where the tile is white
    rays=np.clip(np.cos(ang*8)**60,0,1)*np.exp(-(r/.34)**2)*.55+np.clip(np.cos(ang*4)**90,0,1)*np.exp(-(r/.62)**1.7)*.9   # fine rays, four long ones
    core=np.exp(-(r/.075)**2)+.22*np.exp(-(r/.17)**2)                                                     # small hot core so the pattern round it stays visible
    lit=np.clip(rays+core,0,1)[...,None]
    hsv=cv2.cvtColor(E.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); hsv[...,1]=np.clip(hsv[...,1]*1.10,0,255); hsv[...,2]=np.clip((hsv[...,2]-128)*1.12+138,0,255)
    rich=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)
    mix=rich*(1-m[...,None])+pat*m[...,None]; mix=mix+(255-mix)*lit
    sm=cv2.GaussianBlur(solid,(0,0),2*SS)[y0:y1,x0:x1,None]; rgb[y0:y1,x0:x1]=E*(1-sm)+mix*sm
    glow=cv2.GaussianBlur(solid,(0,0),9*SS); YY,XX=np.mgrid[0:N,0:N]; win=np.clip(np.minimum.reduce([XX,YY,N-1-XX,N-1-YY])/(14*SS),0,1)
    out=np.zeros((N,N,4),np.float32); out[...,:3]=base+(255-base)*.5; out[...,3]=np.clip(glow*1.5,0,.96)*255*win
    aa=a[...,None]; out[...,:3]=out[...,:3]*(1-aa)+rgb*aa; out[...,3]=np.maximum(out[...,3],ep[...,3])
    return Image.fromarray(out.clip(0,255).astype(np.uint8),'RGBA').resize((C,C),Image.LANCZOS)
for g in BASIC+SP:
    for t in range(3):
        if os.path.abspath(OLD)!=os.path.abspath(OUT): shutil.copy(OLD+name(g,t),OUT+name(g,t))
    build(g).save(OUT+name(g,3))
if len(A)>0: sys.exit()   # 아래는 비교용 시트 (작업 폴더에서만)
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1); names=BASIC+SP; cw=150
rows=[('영웅',OLD,2),('전설 (새로)',OUT,3),('전설 (예전)',OLD,3)]
sh=Image.new('RGB',(170+cw*len(names)+20,70+cw*len(rows)+70),(30,24,26)); d=ImageDraw.Draw(sh); d.text((20,14),'전설 = 영웅 + 가져오신 타일의 가운데 무늬와 빛',font=F(26),fill=(255,236,200))
for i,n in enumerate(names):
    d.text((170+i*cw+cw//2,56),n,font=F(15),fill=(230,220,210),anchor='mt')
    for r,(lab,src,t) in enumerate(rows):
        g=Image.open(src+name(n,t)).resize((cw,cw),Image.LANCZOS); sh.paste(g,(170+i*cw,78+r*cw),g)
    for t,src in enumerate((OLD,OLD,OLD,OUT)):
        s_=Image.open(src+name(n,t)).resize((34,34),Image.LANCZOS); sh.paste(s_,(170+i*cw+8+t*34,78+len(rows)*cw+14),s_)
for r,(lab,_,_) in enumerate(rows): d.text((20,78+r*cw+cw//2),lab,font=F(19),fill=(255,255,255) if r!=2 else (150,140,140),anchor='lm')
d.text((20,78+len(rows)*cw+31),'작게',font=F(18),fill=(255,255,255),anchor='lm'); sh.save('gems_legend_v4_sheet.jpg',quality=92)
# big close-up: epic / new legend / user's tile
big=Image.new('RGB',(4*520+10,2*520+10),(30,24,26))
for j,gs in enumerate((['루비','다이아몬드','흑요석','오팔'],['사파이어','토파즈','에메랄드','라브라도라이트'])):
    for i,n in enumerate(gs):
        g=Image.open(OUT+name(n,3)).resize((512,512),Image.LANCZOS); big.paste(g,(5+i*520,5+j*520),g)
big.save('gems_legend_v4_big.jpg',quality=90)
