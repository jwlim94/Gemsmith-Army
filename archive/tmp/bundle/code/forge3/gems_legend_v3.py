"""전설 보석만 새로: 기존 영웅 보석(별 무늬)을 그대로 두고 그 위에 '가운데서 타오르는 빛'을 얹는다. 일반·희귀·영웅은 기존 그림 유지.
빛의 모양은 Leonardo 타일에서 가져옴: (전설 타일 밝기 - 영웅 타일 밝기) = 전설에만 있는 빛.
출력: /home/claude/gemtest/final3/ (전설 13장. 나머지 등급은 final 의 것을 그대로 복사)"""
import os, shutil, glob, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
OLD='/home/claude/gemtest/final/'; OUT='/home/claude/gemtest/final3/'; os.makedirs(OUT,exist_ok=True)
BASIC=['루비','토파즈','자수정','다이아몬드','에메랄드','호박','사파이어','터키석']; SP=['흑요석','오팔','알렉산드라이트','문스톤','라브라도라이트']
name=lambda g,t:(f'병사가 끼우는 보석 (네모 등급 4단계)__{["1_일반","2_희귀","3_영웅","4_전설"][t]}_{g}.png' if g in BASIC else f'sp_{t+1}_{g}.png')
t2=np.asarray(Image.open('tile_ruby_2.png').resize((256,256),Image.LANCZOS)).astype(np.float32); t3=np.asarray(Image.open('tile_ruby_3.png').resize((256,256),Image.LANCZOS)).astype(np.float32)
light=np.clip((t3.min(2)-t2.min(2))/150,0,1); light=np.maximum(light,light.T); light=cv2.GaussianBlur(light,(0,0),1.2)      # legend-only light, forced symmetric
yy,xx=np.mgrid[0:256,0:256]; rr=np.hypot(xx-127.5,yy-127.5); core=np.exp(-(rr/15)**2)+.45*np.exp(-(rr/40)**2)                   # a clean hot centre under it
ang=np.arctan2(yy-127.5,xx-127.5); rays=np.clip(np.cos(ang*4)**24,0,1)*np.exp(-(rr/62)**1.6)*.75                                  # four fine glints
for g in BASIC+SP:
    for t in range(3): shutil.copy(OLD+name(g,t),OUT+name(g,t))
    ep=np.asarray(Image.open(OLD+name(g,2)).convert('RGBA')).astype(np.float32); a=ep[...,3]/255; solid=(a>.92).astype(np.float32); C=ep.shape[0]
    ys,xs=np.where(solid>0); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; s=x1-x0
    L=np.zeros((C,C),np.float32); f=lambda m:cv2.resize(m,(s,y1-y0),interpolation=cv2.INTER_AREA)
    L[y0:y1,x0:x1]=np.clip(f(light)*.55+f(core)+f(rays),0,1); L*=cv2.GaussianBlur(solid,(0,0),4)
    rgb=ep[...,:3]; base=rgb[solid>0].mean(0)
    hsv=cv2.cvtColor(rgb.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); hsv[...,1]=np.clip(hsv[...,1]*1.10,0,255); hsv[...,2]=np.clip((hsv[...,2]-128)*1.12+138,0,255)
    rich=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32); rgb=rgb*(1-solid[...,None])+rich*solid[...,None]   # a touch richer than epic
    tint=base+(255-base)*.55; rgb=rgb+(tint-rgb)*np.clip(L*1.3,0,1)[...,None]*.55; rgb=rgb+(255-rgb)*(L**1.4)[...,None]            # coloured bloom, then white-hot centre
    glow=cv2.GaussianBlur(solid,(0,0),9); win=np.clip(np.minimum.reduce([xx,yy,C-1-xx,C-1-yy])/14,0,1) if C==256 else 1; ga=np.clip(glow*1.5,0,.96)*255*win;   # fade to nothing before the canvas edge so no box shows
    gc=base+(255-base)*.5
    out=np.zeros((C,C,4),np.float32); out[...,:3]=gc; out[...,3]=ga; aa=a[...,None]; out[...,:3]=out[...,:3]*(1-aa)+rgb*aa; out[...,3]=np.maximum(out[...,3],ep[...,3])
    Image.fromarray(out.clip(0,255).astype(np.uint8),'RGBA').save(OUT+name(g,3))
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1); names=BASIC+SP; cw=150
rows=[('일반',OLD,0),('희귀',OLD,1),('영웅',OLD,2),('전설 (새로)',OUT,3),('전설 (예전)',OLD,3)]
sh=Image.new('RGB',(170+cw*len(names)+20,70+cw*len(rows)+70),(30,24,26)); d=ImageDraw.Draw(sh); d.text((20,14),'네모 보석: 일반·희귀·영웅은 그대로, 전설만 "영웅 위에 빛을 얹은 것"으로',font=F(26),fill=(255,236,200))
for i,n in enumerate(names):
    d.text((170+i*cw+cw//2,56),n,font=F(15),fill=(230,220,210),anchor='mt')
    for r,(lab,src,t) in enumerate(rows):
        g=Image.open(src+name(n,t)).resize((cw,cw),Image.LANCZOS); sh.paste(g,(170+i*cw,78+r*cw),g)
    for t,src in enumerate((OLD,OLD,OLD,OUT)):
        sm=Image.open(src+name(n,t)).resize((34,34),Image.LANCZOS); sh.paste(sm,(170+i*cw+8+t*34,78+len(rows)*cw+14),sm)
for r,(lab,_,_) in enumerate(rows): d.text((20,78+r*cw+cw//2),lab,font=F(19),fill=(255,255,255) if r!=4 else (150,140,140),anchor='lm')
d.text((20,78+len(rows)*cw+31),'작게',font=F(18),fill=(255,255,255),anchor='lm')
sh.save('gems_legend_v3_sheet.jpg',quality=90); print(sh.size)
