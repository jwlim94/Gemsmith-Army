"""검 등급 표현 실험 3: '바탕은 매끈하게, 별은 드물게'.
바탕 = 일반(무광, 능선만)과 희귀(길고 큰 면) 두 장만 등급 지도에 따라 섞는다 (Leonardo 1d56f530 의 1·2번 검: 뼈대가 같아서 섞어도 선이 이어짐).
영웅·전설 = 바탕은 희귀와 같고, 붙어 있는 같은 등급 칸끼리 한 덩어리로 묶어 덩어리 가운데 능선 위에 큰 별을 얹는다 (두 줄 반마다 하나).
별 그림 = 섞인 그림(efb5d935)에서 잘 나온 별 두 개를 오려 씀: 영웅 별 (396,310), 전설 별+빛 (638,520). 위아래로 흐려서 바탕 면에 녹인다.
쓰는 법: python3 star_mock.py → knight_star_mock.jpg"""
import json, io, base64, random, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont
BASE='/mnt/user-data/uploads/1d56f530-image.jpg'; MIX='/mnt/user-data/uploads/efb5d935-image.jpg'
STAR={2:(345,448,310,66),3:(585,690,520,78)}          # tier: (blade left, blade right, star centre y, half height) in MIX
M=json.load(open('art_knight.json')); w,h=M['w'],M['h']
dec=lambda u,mode:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(mode))
metal=dec(M['metal'],'RGBA').astype(np.float32); ids=dec(M['ids'],'L'); soft=dec(M['soft'],'L').astype(np.float32)/255; ring=Image.open(io.BytesIO(base64.b64decode(M['ring'].split(',')[1]))); pad=M['pad']
tex=[dec(u,'RGB').astype(np.float32).copy() for u in M['tex']]
BL=[rg for rg in M['regions'] if rg['k']=='blade'][0]; bx0,by0,bx1,by1=[int(round(v)) for v in BL['b']]; bm=ids==1+M['regions'].index(BL); BW=bx1-bx0
def spans(mask): return np.argmax(mask,1).astype(np.float32),(mask.shape[1]-1-np.argmax(mask[:,::-1],1)).astype(np.float32)
def blade_tex(T,t):
    """cut blade t (0..3, left to right) out of a four-sword picture and fit it onto the frame's blade row by row"""
    hsv=cv2.cvtColor(T,cv2.COLOR_RGB2HSV).astype(int); red=((hsv[...,0]<12)|(hsv[...,0]>160))&(hsv[...,1]>70)&(hsv[...,2]>70); Q=T.shape[1]//4
    r=red[:,t*Q:(t+1)*Q].copy(); ys=np.where(r.sum(1)>20)[0]; top=ys.min(); cs=r[top+60:top+400].mean(0); xs_=np.where(cs>.6)[0]; xa,xb=xs_.min()-3,xs_.max()+4
    out_=r[:,:max(xa-5,0)].sum(1)+r[:,xb+5:].sum(1); bot=top+100+np.argmax(out_[top+100:]>6)-3; r[:,:xa]=False; r[:,xb:]=False
    m=np.zeros_like(r); m[top:bot]=r[top:bot]; m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=3)); lab,n=ndi.label(m); m=lab==(1+np.argmax(ndi.sum(m,lab,range(1,n+1))))
    ys,xs=np.where(m); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; patch=T[y0:y1,t*Q+x0:t*Q+x1]; mm=m[y0:y1,x0:x1]
    tm=bm[by0:by1,bx0:bx1]; tL,tR=spans(tm); sL,sR=spans(mm); H_,W_=tm.shape; sy=np.linspace(0,mm.shape[0]-1,H_); syi=np.round(sy).astype(int)
    u=np.clip((np.arange(W_)[None,:]-tL[:,None])/np.maximum(tR-tL,1)[:,None],0,1); mx=(sL[syi][:,None]+2+u*(sR[syi]-sL[syi]-4)[:,None]).astype(np.float32); my=np.repeat(sy[:,None],W_,1).astype(np.float32)
    return cv2.remap(patch,mx,my,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
Tb=np.asarray(Image.open(BASE).convert('RGB')); B0,B1=blade_tex(Tb,0),blade_tex(Tb,1); sel=bm[by0:by1,bx0:bx1]
for t,b in ((0,B0),(1,B1),(2,B1),(3,B1)): tex[t][by0:by1,bx0:bx1][sel]=b[sel]
Tm=np.asarray(Image.open(MIX).convert('RGB')); SP={}
for t,(xa,xb,cy,hh) in STAR.items():
    p=Tm[cy-hh:cy+hh,xa+2:xb-2]; k=BW/p.shape[1]; SP[t]=cv2.resize(p,(BW,int(round(p.shape[0]*k))),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
def field(vals,cols,rows,W,H,sharp=1.6):
    g=np.array(vals,np.float32).reshape(rows,cols); gp=np.pad(g,1,mode='edge'); X=(np.arange(W)+.5)/W*cols+.5; Y=(np.arange(H)+.5)/H*rows+.5; xi=np.floor(X).astype(int); yi=np.floor(Y).astype(int)
    ss=lambda f:np.clip((f-.5)*sharp+.5,0,1); fx=ss(X-xi); fy=ss(Y-yi); fx=fx*fx*(3-2*fx); fy=fy*fy*(3-2*fy); FX=fx[None,:]; FY=fy[:,None]
    return (gp[yi][:,xi]*(1-FX)+gp[yi][:,xi+1]*FX)*(1-FY)+(gp[yi+1][:,xi]*(1-FX)+gp[yi+1][:,xi+1]*FX)*FY
def render(tiers):
    G=np.zeros((h,w),np.float32); stars=[]
    for rg in M['regions']:
        x0,y0,x1,y1=[int(round(v)) for v in rg['b']]; cols,rows=rg['cols'],rg['rows']; v=tiers[rg['base']:rg['base']+cols*rows]; G[y0:y1,x0:x1]=field(v,cols,rows,x1-x0,y1-y0)
        if rg['k']=='blade':
            g=np.array(v).reshape(rows,cols)
            for t in (2,3):
                lab,n=ndi.label(g==t)
                for i in range(1,n+1):
                    rs=np.where((lab==i).any(1))[0]; r0,r1=rs.min(),rs.max()+1; k=max(1,int((r1-r0)/2.5+.5))
                    for j in range(k): stars.append((t,y0+(r0+(j+.5)/k*(r1-r0))/rows*(y1-y0)))
    lo=np.clip(np.floor(G),0,2).astype(int); f=np.clip(G-lo,0,1)[...,None]; ST=np.stack(tex); yy,xx=np.mgrid[0:h,0:w]; lay=ST[lo,yy,xx]*(1-f)+ST[lo+1,yy,xx]*f
    rich=np.clip((G-1)/2,0,1)[...,None]*bm[...,None]; mean=cv2.GaussianBlur(lay,(0,0),18); lay=lay+(lay-mean)*.35*rich                 # higher grades: crisper facets on the same base
    for t,cy in stars:
        p=SP[t]; ph=p.shape[0]; ya=int(round(cy-ph/2)); A,Bq=max(ya,by0),min(ya+ph,by1); sl=slice(A-ya,Bq-ya); pp=p[sl]; dst=lay[A:Bq,bx0:bx1]
        v_=(np.arange(ph)[sl]+.5)/ph; fy=np.clip(np.minimum(v_,1-v_)/.30,0,1); fy=fy*fy*(3-2*fy)
        for e in (0,-1):          # match the star's colour to the blade under it at its top and bottom edge, so no band shows
            pass
        gain=(cv2.GaussianBlur(dst,(0,0),14).mean((0,1))+1)/(cv2.GaussianBlur(pp,(0,0),14).mean((0,1))+1); gain=1+(gain-1)*.6
        al=fy[:,None]*np.clip((G[A:Bq,bx0:bx1]-(t-1))/.8,0,1)*bm[A:Bq,bx0:bx1]
        hi=np.clip((pp.min(2)-150)/90,0,1)                                                                                       # keep the white of the light white
        src=pp*gain*(1-hi[...,None])+pp*hi[...,None]; lay[A:Bq,bx0:bx1]=dst*(1-al[...,None])+src*al[...,None]
    out=metal[...,:3].copy(); k=(soft*(ids>0))[...,None]; out=out*(1-k)+lay*k
    im=Image.fromarray(np.dstack([out.clip(0,255),metal[...,3]]).astype(np.uint8),'RGBA'); big=Image.new('RGBA',ring.size,(0,0,0,0))
    hot=cv2.GaussianBlur(np.clip(G-2.2,0,.8)/.8*(ids>0),(0,0),26)
    if hot.max()>.03:
        gl=np.zeros((ring.size[1],ring.size[0],4),np.float32); gl[...,:3]=(255,120,140); a_=np.zeros(gl.shape[:2],np.float32); a_[pad:pad+h,pad:pad+w]=hot; gl[...,3]=np.clip(cv2.GaussianBlur(a_,(0,0),24)*3.0,0,.85)*255
        big.alpha_composite(Image.fromarray(gl.clip(0,255).astype(np.uint8),'RGBA'))
    big.alpha_composite(ring); big.alpha_composite(im,(pad,pad)); return big
if __name__=='__main__':
    random.seed(3); rest=lambda t:[t]*7; B=lambda rows:[x for r in rows for x in r]
    sets=[('일반',[0]*17),('희귀',[1]*17),('영웅',[2]*17),('전설',[3]*17),
          ('위 전설, 아래 일반',B([[3,3],[3,3],[3,3],[0,0],[0,0]])+rest(1)),
          ('일반→전설 순서대로',B([[3,3],[3,3],[2,2],[1,1],[0,0]])+rest(1)),
          ('희귀 속에 전설 한 줄',B([[1,1],[1,1],[3,3],[1,1],[1,1]])+rest(1)),
          ('왼쪽 영웅, 오른쪽 일반',B([[2,0]]*5)+rest(1)),
          ('아무렇게나',[random.choice([0,1,2,3]) for _ in range(17)])]
    F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',32,index=1)
    cw=ring.size[0]+10; sheet=Image.new('RGB',(cw*len(sets)+20,ring.size[1]+110),(40,34,60)); d=ImageDraw.Draw(sheet)
    for i,(lab,a) in enumerate(sets):
        im=render(a); sheet.paste(im,(15+i*cw,20),im); d.text((15+i*cw+cw//2-5,ring.size[1]+30),lab,font=F,fill=(255,255,255),anchor='mt',stroke_width=6,stroke_fill=(27,16,53))
    sheet.save('knight_star_mock_full.jpg',quality=90); sheet.resize((sheet.size[0]//2,sheet.size[1]//2),Image.LANCZOS).save('knight_star_mock.jpg',quality=90); print(sheet.size)
