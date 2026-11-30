"""뼈대가 같은 네 등급 검(Leonardo, 834b9cb3)을 자리별 등급에 따라 섞어 보는 실험 (기사 검, 루비).
날 질감만 새 그림에서 가져오고(가드·손잡이는 art_knight.json 의 것), 칸마다 끼운 등급으로 부드러운 '등급 지도'를 만들어 네 질감을 섞는다.
전설의 흰 빛은 그림에 없고 코드가 얹는다: 붙어 있는 전설 칸끼리 한 덩어리로 묶어 덩어리마다 빛 하나.
쓰는 법: python3 blend_mock.py → knight_blend_mock.jpg"""
import json, io, base64, random, sys, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont
SRC=sys.argv[1] if len(sys.argv)>1 else '/mnt/user-data/uploads/834b9cb3-image.jpg'
M=json.load(open('art_knight.json')); w,h=M['w'],M['h']
dec=lambda u,mode:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(mode))
metal=dec(M['metal'],'RGBA').astype(np.float32); ids=dec(M['ids'],'L'); soft=dec(M['soft'],'L').astype(np.float32)/255; ring=Image.open(io.BytesIO(base64.b64decode(M['ring'].split(',')[1]))); pad=M['pad']
tex=[dec(u,'RGB').astype(np.float32).copy() for u in M['tex']]
# --- cut the four blades out of the new picture and fit each onto the blade area of the frame
T=np.asarray(Image.open(SRC).convert('RGB')); hsv=cv2.cvtColor(T,cv2.COLOR_RGB2HSV).astype(int)
red=((hsv[...,0]<12)|(hsv[...,0]>160))&(hsv[...,1]>70)&(hsv[...,2]>70); BL=[rg for rg in M['regions'] if rg['k']=='blade'][0]; bx0,by0,bx1,by1=[int(round(v)) for v in BL['b']]
bid=1+M['regions'].index(BL); bm=ids==bid; Q=T.shape[1]//4
for t in range(4):
    r=red[:, t*Q:(t+1)*Q].copy(); ys=np.where(r.sum(1)>20)[0]; top=ys.min(); cs=r[top+60:top+400].mean(0); xs_=np.where(cs>.6)[0]; xa,xb=xs_.min()-3,xs_.max()+4      # blade columns = red in most rows of the upper part
    out_=r[:, :max(xa-5,0)].sum(1)+r[:, xb+5:].sum(1); bot=top+100+np.argmax(out_[top+100:]>6)-3; r[:, :xa]=False; r[:, xb:]=False                                  # the blade ends where red appears outside those columns (the guard)
    m=np.zeros_like(r); m[top:bot]=r[top:bot]; m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=3)); lab,n=ndi.label(m); m=lab==(1+np.argmax(ndi.sum(m,lab,range(1,n+1))))
    ys,xs=np.where(m); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; patch=T[y0:y1, t*Q+x0:t*Q+x1].copy(); mm=m[y0:y1,x0:x1]
    # fit row by row: each row of the frame's blade takes the matching row of the drawn blade, stretched from edge to edge (2px inside the outline).
    # Stretching the whole box instead leaves smeared stripes wherever the two outlines differ (tip, shoulders).
    def spans(mask):
        L=np.argmax(mask,1).astype(np.float32); R_=(mask.shape[1]-1-np.argmax(mask[:,::-1],1)).astype(np.float32); return L,R_
    tm=bm[by0:by1,bx0:bx1]; tL,tR=spans(tm); sL,sR=spans(mm); H_,W_=tm.shape; sy=np.linspace(0,mm.shape[0]-1,H_); syi=np.round(sy).astype(int)
    u=(np.arange(W_)[None,:]-tL[:,None])/np.maximum(tR-tL,1)[:,None]; u=np.clip(u,0,1); mx=(sL[syi][:,None]+2+u*(sR[syi]-sL[syi]-4)[:,None]).astype(np.float32); my=np.repeat(sy[:,None],W_,1).astype(np.float32)
    pr=cv2.remap(patch,mx,my,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); sel=bm[by0:by1,bx0:bx1]; tex[t][by0:by1,bx0:bx1][sel]=pr[sel]; print('blade',t,(x0,y0,x1,y1))
def field(vals,cols,rows,W,H,sharp=1.0):
    """cell values -> smooth map. Each cell keeps a pure core; the change happens in a band round the cell border."""
    g=np.array(vals,np.float32).reshape(rows,cols); gp=np.pad(g,1,mode='edge')
    X=(np.arange(W)+.5)/W*cols+.5; Y=(np.arange(H)+.5)/H*rows+.5; xi=np.floor(X).astype(int); yi=np.floor(Y).astype(int); fx=X-xi; fy=Y-yi
    ss=lambda f:np.clip((f-.5)*sharp+.5,0,1); fx=ss(fx); fy=ss(fy); fx=fx*fx*(3-2*fx); fy=fy*fy*(3-2*fy)
    a=gp[yi][:,xi]; b=gp[yi][:,xi+1]; c=gp[yi+1][:,xi]; d=gp[yi+1][:,xi+1]; FX=fx[None,:]; FY=fy[:,None]
    return (a*(1-FX)+b*FX)*(1-FY)+(c*(1-FX)+d*FX)*FY
def render(tiers):
    G=np.zeros((h,w),np.float32); lights=[]
    for rg in M['regions']:
        x0,y0,x1,y1=[int(round(v)) for v in rg['b']]; cols,rows=rg['cols'],rg['rows']; v=tiers[rg['base']:rg['base']+cols*rows]
        G[y0:y1,x0:x1]=field(v,cols,rows,x1-x0,y1-y0,sharp=1.6)
        if rg['k']=='blade':      # one light per group of touching legendary cells, on the ridge
            g=(np.array(v).reshape(rows,cols)==3); lab,n=ndi.label(g)
            for i in range(1,n+1):
                ys,xs=np.where(lab==i); cy=y0+(ys.mean()+.5)/rows*(y1-y0); cx=(x0+x1)/2 if len(set(xs))>1 else x0+(xs.mean()+.5)/cols*(x1-x0); lights.append((cx,cy,len(ys)))
    lo=np.clip(np.floor(G),0,2).astype(int); f=np.clip(G-lo,0,1)[...,None]; ST=np.stack(tex); yy,xx=np.mgrid[0:h,0:w]
    lay=ST[lo,yy,xx]*(1-f)+ST[lo+1,yy,xx]*f
    for cx,cy,n in lights:
        s=(x1b:=bx1-bx0)*(.30+.05*min(n,6)); r=np.hypot(xx-cx,(yy-cy)); ang=np.arctan2(yy-cy,xx-cx)
        L=np.exp(-(r/(s*.33))**2)+.4*np.exp(-(r/(s*.9))**2)+np.clip(np.cos(ang*2)**80,0,1)*np.exp(-(r/(s*1.5))**1.5)*.9+np.clip(np.cos(ang*4+np.pi/4*0)**200,0,1)*0
        lay=lay+(255-lay)*(np.clip(L,0,1)*bm)[...,None]
    out=metal[...,:3].copy(); k=(soft*(ids>0))[...,None]; out=out*(1-k)+lay*k
    im=Image.fromarray(np.dstack([out.clip(0,255),metal[...,3]]).astype(np.uint8),'RGBA'); big=Image.new('RGBA',ring.size,(0,0,0,0))
    hot=cv2.GaussianBlur(np.clip(G-1.5,0,1.5)/1.5*(ids>0),(0,0),26)
    if hot.max()>.03:
        gl=np.zeros((ring.size[1],ring.size[0],4),np.float32); gl[...,:3]=(255,120,140); a_=np.zeros(gl.shape[:2],np.float32); a_[pad:pad+h,pad:pad+w]=hot; gl[...,3]=np.clip(cv2.GaussianBlur(a_,(0,0),24)*3.0,0,.9)*255
        big.alpha_composite(Image.fromarray(gl.clip(0,255).astype(np.uint8),'RGBA'))
    big.alpha_composite(ring); big.alpha_composite(im,(pad,pad)); return big
if __name__=='__main__':
    random.seed(3); rest=lambda t:[t]*7; B=lambda rows:[x for r in rows for x in r]     # blade rows listed tip -> guard, each [left,right]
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
    sheet.save('knight_blend_mock_full.jpg',quality=90); sheet.resize((sheet.size[0]//2,sheet.size[1]//2),Image.LANCZOS).save('knight_blend_mock.jpg',quality=90); print(sheet.size)
