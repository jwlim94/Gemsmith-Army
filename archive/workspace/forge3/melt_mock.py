"""검에 등급 무늬 녹이기 실험 (기사 검). 칸마다 그 칸에 끼운 보석 그림(gemtest/final4, 등급 4단계)의 안쪽 무늬를 찍되,
칸보다 OV 만큼 크게 찍고 이웃 칸과 겹치는 곳은 부드럽게 섞는다 → 칸 사이에 선이 없음. 색을 돌리지 않고 보석 자기 그림을 써서 토파즈·다이아 색도 그대로.
쓰는 법: python3 melt_mock.py  → knight_melt_mock.jpg"""
import json, io, base64, random, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
M=json.load(open('art_knight.json')); w,h=M['w'],M['h']
dec=lambda u,mode:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(mode))
metal=dec(M['metal'],'RGBA').astype(np.float32); ids=dec(M['ids'],'L'); soft=dec(M['soft'],'L').astype(np.float32)/255; ring=Image.open(io.BytesIO(base64.b64decode(M['ring'].split(',')[1]))); pad=M['pad']
GD='/home/claude/gemtest/final4/병사가 끼우는 보석 (네모 등급 4단계)__%s_%s.png'; TK=['1_일반','2_희귀','3_영웅','4_전설']
OV=.34; INSET=.13                                   # how far a stamp spills into its neighbours / how much of the gem's rim to drop
_c={}
def stamp(g,t,size):
    if (g,t) not in _c:
        a=np.asarray(Image.open(GD%(TK[t],g)).convert('RGB')); n=a.shape[0]; i=int(n*INSET); _c[(g,t)]=a[i:n-i,i:n-i]
    return cv2.resize(_c[(g,t)],size,interpolation=cv2.INTER_AREA if size[0]<200 else cv2.INTER_LANCZOS4).astype(np.float32)
def render(assign):
    lay=np.zeros((h,w,3),np.float32); wsum=np.zeros((h,w),np.float32); tf=np.zeros((h,w),np.float32)
    for rg in M['regions']:
        x0,y0,x1,y1=rg['b']; cols,rows=rg['cols'],rg['rows']; cw=(x1-x0)/cols; ch=(y1-y0)/rows
        for j in range(cols*rows):
            ci,ri=j%cols,j//cols; g,t=assign[rg['base']+j]; ox=cw*OV if cols>1 else 0; oy=ch*OV if rows>1 else 0
            a,b,c,d=int(round(x0+ci*cw-ox)),int(round(y0+ri*ch-oy)),int(round(x0+(ci+1)*cw+ox)),int(round(y0+(ri+1)*ch+oy))
            st=stamp(g,t,(c-a,d-b)); yy,xx=np.mgrid[b:d,a:c].astype(np.float32)
            fx=np.clip(np.minimum(xx-a,c-xx)/max(2*ox,1e-3),0,1) if ox else 1; fy=np.clip(np.minimum(yy-b,d-yy)/max(2*oy,1e-3),0,1) if oy else 1
            k=(fx*fx*(3-2*fx))*(fy*fy*(3-2*fy))*np.ones_like(xx)+1e-4                                       # 1 inside the cell, fading to 0 across the overlap
            A,B,C,D=max(a,0),max(b,0),min(c,w),min(d,h); sl=(slice(B-b,D-b),slice(A-a,C-a))
            lay[B:D,A:C]+=st[sl]*k[sl][...,None]; wsum[B:D,A:C]+=k[sl]; tf[B:D,A:C]+=t*k[sl]
    lay/=np.maximum(wsum,1e-4)[...,None]; tf/=np.maximum(wsum,1e-4)
    out=metal[...,:3].copy(); k=(soft*(ids>0))[...,None]; out=out*(1-k)+lay*k
    im=Image.fromarray(np.dstack([out.clip(0,255),metal[...,3]]).astype(np.uint8),'RGBA'); big=Image.new('RGBA',ring.size,(0,0,0,0))
    hot=cv2.GaussianBlur(np.clip(tf-1.4,0,1.6)/1.6*(ids>0),(0,0),26)                                        # glow round the sword only where epic/legend gems sit
    if hot.max()>.03:
        gl=np.zeros((ring.size[1],ring.size[0],4),np.float32); c_=cv2.GaussianBlur(out*(ids>0)[...,None],(0,0),34)/np.maximum(cv2.GaussianBlur((ids>0).astype(np.float32),(0,0),34),1e-3)[...,None]
        gl[pad:pad+h,pad:pad+w,:3]=c_+(255-c_)*.3; a_=np.zeros(gl.shape[:2],np.float32); a_[pad:pad+h,pad:pad+w]=hot; gl[...,:3]=cv2.GaussianBlur(gl[...,:3],(0,0),20); gl[...,3]=np.clip(cv2.GaussianBlur(a_,(0,0),24)*3.0,0,.9)*255
        big.alpha_composite(Image.fromarray(gl.clip(0,255).astype(np.uint8),'RGBA'))
    big.alpha_composite(ring); big.alpha_composite(im,(pad,pad)); return big
if __name__=='__main__':
    R='루비'; random.seed(7); G8=['루비','토파즈','자수정','다이아몬드','에메랄드','호박','사파이어','터키석']
    sets=[('일반',[(R,0)]*17),('희귀',[(R,1)]*17),('영웅',[(R,2)]*17),('전설',[(R,3)]*17),
          ('루비: 등급 섞음',[(R,t) for t in [3,3,2,3,1,2,0,1,0,0, 1,2,2,1, 1,0, 3]]),
          ('보석도 등급도 섞음',[(random.choice(G8),random.choice([0,1,2,3])) for _ in range(17)]),
          ('전부 전설, 보석 섞음',[(random.choice(G8),3) for _ in range(17)])]
    F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',34,index=1)
    cw=ring.size[0]+30; sheet=Image.new('RGB',(cw*len(sets)+30,ring.size[1]+110),(96,44,200)); d=ImageDraw.Draw(sheet)
    for i,(lab,a) in enumerate(sets):
        im=render(a); sheet.paste(im,(30+i*cw,20),im); d.text((30+i*cw+cw//2-15,ring.size[1]+30),lab,font=F,fill=(255,255,255),anchor='mt',stroke_width=6,stroke_fill=(27,16,53))
        if i in (3,4,5): im.save(f'/tmp/melt_{i}.png')
    sheet.save('knight_melt_mock_full.jpg',quality=90); sheet.resize((sheet.size[0]//2,sheet.size[1]//2),Image.LANCZOS).save('knight_melt_mock.jpg',quality=90); print(sheet.size)
