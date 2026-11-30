"""Mock: each cell shows its own gem's cut pattern (by grade), mirrored between neighbours so the facets join into one symmetric surface."""
import json, io, base64, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
M=json.load(open('art_knight.json')); w,h=M['w'],M['h']
dec=lambda u,mode:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(mode))
metal=dec(M['metal'],'RGBA').astype(np.float32); ids=dec(M['ids'],'L'); soft=dec(M['soft'],'L').astype(np.float32)/255; ring=Image.open(io.BytesIO(base64.b64decode(M['ring'].split(',')[1]))); pad=M['pad']
GD='/home/claude/gemtest/final/병사가 끼우는 보석 (네모 등급 4단계)__%s_%s.png'; TK=['1_일반','2_희귀','3_영웅','4_전설']
def tile(g,t,size,crop=.78):
    """whole gem face (outline trimmed) kept square in the middle of the cell; the rest of the cell is its mirror image, so nothing is stretched"""
    sp=Image.open(GD%(TK[t],g)).convert('RGB'); W=sp.size[0]; m=int(W*(1-crop)/2); sp=sp.crop((m,m,W-m,W-m))
    cw,ch=size; q=min(cw,ch); a=np.asarray(sp.resize((q,q),Image.LANCZOS)); py,px=ch-q,cw-q
    a=np.pad(a,((py//2,py-py//2),(px//2,px-px//2),(0,0)),mode='symmetric'); return Image.fromarray(a)
def render(assign):
    out=metal[...,:3].copy(); lay=np.zeros((h,w,3),np.float32); tierf=np.zeros((h,w),np.float32)
    for rg in M['regions']:
        x0,y0,x1,y1=rg['b']; cw=(x1-x0)/rg['cols']; ch=(y1-y0)/rg['rows']
        for j in range(rg['cols']*rg['rows']):
            ci,ri=j%rg['cols'],j//rg['cols']; g,t=assign[rg['base']+j]
            a,b,c,d=int(round(x0+ci*cw)),int(round(y0+ri*ch)),int(round(x0+(ci+1)*cw)),int(round(y0+(ri+1)*ch))
            tl=tile(g,t,(c-a,d-b))
            if ci%2: tl=tl.transpose(Image.FLIP_LEFT_RIGHT)          # mirror neighbours: the cut lines meet at every border
            if ri%2: tl=tl.transpose(Image.FLIP_TOP_BOTTOM)
            lay[b:d,a:c]=np.asarray(tl); tierf[b:d,a:c]=t
    k=(soft*(ids>0))[...,None]; out=out*(1-k)+lay*k
    im=Image.fromarray(np.dstack([out.clip(0,255),metal[...,3]]).astype(np.uint8),'RGBA')
    big=Image.new('RGBA',ring.size,(0,0,0,0)); tavg=np.mean([t for _,t in assign])
    if tavg>.8:
        gl=Image.new('RGBA',ring.size,(0,0,0,0)); gl.paste(im,(pad,pad),im); from PIL import ImageFilter
        gl=gl.filter(ImageFilter.GaussianBlur(26)); ga=np.asarray(gl).copy(); ga[...,3]=(ga[...,3]*min(1,.25+tavg*.25)).astype(np.uint8); big.alpha_composite(Image.fromarray(ga))
    big.alpha_composite(ring); big.alpha_composite(im,(pad,pad)); return big
R='루비'; sets=[('일반',[(R,0)]*17),('희귀',[(R,1)]*17),('영웅',[(R,2)]*17),('전설',[(R,3)]*17),
      ('아래는 일반, 위로 갈수록 전설',[(R,3)]*2+[(R,3)]*2+[(R,2)]*2+[(R,1)]*2+[(R,0)]*2+[(R,1)]*4+[(R,0)]*3),
      ('보석을 섞음 (전부 영웅)',[('사파이어',2)]*4+[('에메랄드',2)]*4+[('토파즈',2)]*2+[('자수정',2)]*4+[('루비',2)]*3)]
F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',34,index=1)
cw=ring.size[0]+30; sheet=Image.new('RGB',(cw*len(sets)+30,ring.size[1]+110),(110,50,220)); d=ImageDraw.Draw(sheet)
for i,(lab,a) in enumerate(sets):
    im=render(a); sheet.paste(im,(30+i*cw,20),im); d.text((30+i*cw+cw//2-15,ring.size[1]+30),lab,font=F,fill=(255,255,255),anchor='mt',stroke_width=6,stroke_fill=(27,16,53))
sheet=sheet.resize((sheet.size[0]//2,sheet.size[1]//2),Image.LANCZOS); sheet.save('knight_motif_mock2.jpg',quality=90); print(sheet.size)
