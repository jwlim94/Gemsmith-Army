"""갑옷 틀(art_*_crystal.json)에 네 등급 보석을 전부 채운 모습을 그려, 굴곡을 되살리는 세 가지 방식을 나란히 본다.
A 굴곡 없음 / B 영역 전체 기준(검에 쓰는 지금 방식) / C 주변 기준(그 둘레의 평소 밝기와 비교: 선·조각 무늬만 남기고 면의 큰 명암은 약하게만 남김)
쓰는 법: python3 render_armor.py art.json out.jpg [--gem 루비] [--mix]"""
import sys, json, io, base64, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HUE={'루비':None,'토파즈':(47,.95,1.12,.72),'자수정':(275,.85,1,.92),'다이아몬드':(205,.16,1.15,.7),'에메랄드':(146,.95,1,.9),'호박':(24,1,1.08,.82),'사파이어':(220,.95,1,.92),'터키석':(176,.9,1.05,.8)}
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1); dec=lambda u,m:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(m)); RELIEF=.75
def recol(t,q):
    if q is None: return t
    h,s_,v_,g_=q; mx=t.max(2); mn=t.min(2); s=np.where(mx>0,np.minimum(1,(mx-mn)/np.maximum(mx,1e-6)*s_),0); v=np.minimum(255,255*(mx/255)**g_*v_); c=v*s; hh=h/60; x=c*(1-abs(hh%2-1)); m=v-c
    z=np.zeros_like(c); r,g,b=[(c,x,z),(x,c,z),(z,c,x),(z,x,c),(x,z,c),(c,z,x)][int(hh)%6]; return np.dstack([r+m,g+m,b+m])
def relief(M,mode,vol=.45):
    K=dec(M['metal'],'RGB').astype(np.float32); ids=dec(M['ids'],'L'); lum=K.mean(2); rel=np.ones(ids.shape,np.float32)
    if mode=='A': return rel
    for i in range(1,len(M['regions'])+1):
        m=ids==i
        if not m.any(): continue
        g=max(40,np.percentile(lum[m],70))
        if mode=='B': rel[m]=np.clip(lum[m]/g,.45,1.25); continue
        b=M['regions'][i-1]['b']; sg=max(6,min(b[2]-b[0],b[3]-b[1])*.09)                 # 둘레의 범위: 자리의 짧은 변의 9%
        mf=m.astype(np.float32); loc=cv2.GaussianBlur(np.maximum(lum,0)*mf,(0,0),sg)/np.maximum(cv2.GaussianBlur(mf,(0,0),sg),1e-3)      # 그 둘레의 평균 밝기(자리 안에서만)
        hi=cv2.GaussianBlur(np.where(m,np.maximum(lum,loc),0)*1.0,(0,0),sg)/np.maximum(cv2.GaussianBlur(mf,(0,0),sg),1e-3)             # 선을 빼고 본 둘레의 밝기(조각의 면)
        detail=np.clip(lum/np.maximum(hi,1),.45,1.25); volume=1+vol*(np.clip(hi/g,.55,1.15)-1)                                        # 선·무늬는 그대로, 큰 명암은 vol 만큼만
        rel[m]=(detail*volume)[m]
    return rel
# D 방식: 틀의 무늬가 등급을 입는다. 등급이 오를수록 무늬의 어두운 선은 옅어지고, 선 바로 아래에 밝은 빛 테(조각마다 빛을 받는 모서리)가 강해진다.
#   일반 = 무광, 어두운 선만 / 희귀 = 조각마다 옅은 빛 테 / 영웅 = 또렷한 빛 테 / 전설 = 선이 빛으로 바뀌고 몸 전체가 밝아지며 전설의 빛이 얹힘
TIERFX=[dict(line=1.0,rim=0,lift=0),dict(line=.9,rim=.38,lift=0),dict(line=.75,rim=.62,lift=.04),dict(line=.42,rim=.95,lift=.16)]
def blob(shape,cx,cy,sxk,syk,r,stops,rot=0):
    yy,xx=np.mgrid[0:shape[0],0:shape[1]].astype(np.float32); x=xx-cx; y=yy-cy; c,s_=np.cos(rot),np.sin(rot); x,y=x*c+y*s_,-x*s_+y*c
    return np.interp(np.hypot(x/sxk,y/syk)/r,[o for o,_ in stops],[a_ for _,a_ in stops],right=0)
def render(M,t,gem,mode,mix=None,light=None):
    metal=dec(M['metal'],'RGBA').astype(np.float32); ids=dec(M['ids'],'L'); soft=dec(M['soft'],'L').astype(np.float32)/255; K=metal[...,:3]
    tex=recol(dec(M['tex'][t],'RGB').astype(np.float32),HUE[gem]); k=(soft*(ids>0))[...,None]; tl=.3*tex[...,0]+.59*tex[...,1]+.11*tex[...,2]
    if mode!='D':
        rel=relief(M,mode); rl=np.where(rel<=1,1+RELIEF*(rel-1),1+RELIEF*(rel-1)*1.6*np.maximum(0,1-tl/235)); g=np.clip(tex*rl[...,None],0,255)
    else:
        fx=TIERFX[t]; rel=relief(M,'C'); dark=np.clip(1-rel,0,1); KS=M['h']/1000
        g=tex*(1-RELIEF*fx['line']*dark)[...,None]                                                      # 어두운 선: 등급이 오를수록 옅게
        line=np.clip(dark/.35,0,1); sh=int(round(3.2*KS)); below=np.roll(line,sh,0); below[:sh]=0       # 빛 테 = 선을 조금 아래로 옮긴 것에서 선 자신을 뺀 것(조각의 윗모서리가 빛을 받음)
        rim=cv2.GaussianBlur(np.clip(below-line,0,1),(0,0),.9*KS)*(ids>0); g=g+(255-g)*(fx['rim']*rim)[...,None]
        g=g+(255-g)*fx['lift']                                                                           # 전설은 몸 전체를 조금 밝게
        if t==3 and light is not False:
            B=[r for r in M['regions'] if r['k']=='blade'][0]['b']; cx=(B[0]+B[2])/2; cy=B[1]+(B[3]-B[1])*.46; s_=min(B[2]-B[0],B[3]-B[1])*.46; shp=ids.shape; L=np.zeros(shp,np.float32)
            for a_ in (blob(shp,cx,cy,1.25,1,s_*1.5,[(0,.5),(.35,.2),(1,0)]),blob(shp,cx,cy,.09,2.6,s_*.8,[(0,.9),(.5,.3),(1,0)]),blob(shp,cx,cy,2.6,.08,s_*.7,[(0,.9),(.5,.3),(1,0)]),blob(shp,cx,cy,1.5,.05,s_*.5,[(0,.7),(1,0)],.6),blob(shp,cx,cy,1.5,.05,s_*.5,[(0,.7),(1,0)],-.6),blob(shp,cx,cy,1,1,s_*.34,[(0,1),(.45,.8),(1,0)])): L=L+a_*(1-L)
            bid=[i+1 for i,r in enumerate(M['regions']) if r['k']=='blade']; g=g+(255-g)*(L*np.isin(ids,bid))[...,None]
    out=K*(1-k)+np.clip(g,0,255)*k
    im=Image.fromarray(np.dstack([out.clip(0,255),metal[...,3]]).astype(np.uint8),'RGBA'); ring=Image.open(io.BytesIO(base64.b64decode(M['ring'].split(',')[1]))).convert('RGBA'); c=Image.new('RGBA',ring.size,(0,0,0,0)); c.alpha_composite(ring); c.alpha_composite(im,(M['pad'],M['pad'])); return c
if __name__=='__main__':
    M=json.load(open(sys.argv[1])); gem=sys.argv[sys.argv.index('--gem')+1] if '--gem' in sys.argv else '루비'; H=560; rows=[('A 굴곡 없음','A'),('B 영역 전체 기준\n(검에 쓰는 방식)','B'),('C 주변 기준\n(새 방식)','C')]
    ims=[[render(M,t,gem,md) for t in range(4)] for _,md in rows]; cw=int(ims[0][0].size[0]*H/ims[0][0].size[1])+24; S=Image.new('RGB',(250+cw*4,56+(H+24)*len(rows)),(96,44,200)); d=ImageDraw.Draw(S)
    for t,l in enumerate(('일반','희귀','영웅','전설(빛 없이)')): d.text((250+t*cw+cw//2,10),l,font=F(28),fill=(255,255,255),anchor='mt',stroke_width=5,stroke_fill=(27,16,53))
    for r,((lab,_),row) in enumerate(zip(rows,ims)):
        d.multiline_text((16,56+r*(H+24)+H//2),lab,font=F(22),fill=(255,255,255),anchor='lm',stroke_width=5,stroke_fill=(27,16,53))
        for t,i in enumerate(row): i=i.resize((int(i.size[0]*H/i.size[1]),H),Image.LANCZOS); S.paste(i,(250+t*cw+(cw-i.size[0])//2,56+r*(H+24)),i)
    S.save(sys.argv[2],quality=90); print(S.size)
