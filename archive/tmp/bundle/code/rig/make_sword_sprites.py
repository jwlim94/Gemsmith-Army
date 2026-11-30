"""새 검 8종을 병사가 들 그림(w_sword_<id>.png)으로 만들고, w_swords.json 에 손 위치·날 길이·궤적 색을 적는다.
세공 화면(forge2/tpl.html 의 renderArt)과 같은 식을 파이썬으로 옮긴 것: 빈 틀 + 보석 재질(등급 그림, 색 돌리기) x 굴곡 + 전설의 빛. 흰 테두리(스티커 테)는 넣지 않는다.
검마다 자기 등급의 보석으로 전부 채운 모습. 크기는 한 줄 그림의 높이(swords8/final_lineup.py)를 따른다(기준: 높이 850 → 그림 820px).
쓰는 법: python3 make_sword_sprites.py   → w_sword_n_<id>.png 8장, w_swords.json 갱신, sword_sprites_8.jpg(확인용)"""
import json, io, base64, colorsys, numpy as np
from PIL import Image
F3='/home/claude/forge3/'; RELIEF=.75
#      id         틀            이름       등급 칸  줄높이 보석
SW=[('n_dagger','dagger','단검','일반',6,430,'루비'),('n_short','short','보병 검','일반',8,585,'에메랄드'),('n_sabre','sabre','곡도','희귀',11,660,'사파이어'),('n_flame','flame','불꽃 검','희귀',12,740,'호박'),
    ('n_barbed','barbed','톱니 대검','영웅',17,830,'자수정'),('n_crown','crown','왕관 검','영웅',17,850,'토파즈'),('n_arrow','arrow','화살촉 검','전설',22,935,'터키석'),('n_king','king','왕의 대검','전설',22,955,'루비')]
TIER={'일반':0,'희귀':1,'영웅':2,'전설':3}
HUE={'루비':None,'토파즈':(47,.95,1.12,.72),'자수정':(275,.85,1,.92),'다이아몬드':(205,.16,1.15,.7),'에메랄드':(146,.95,1,.9),'호박':(24,1,1.08,.82),'사파이어':(220,.95,1,.92),'터키석':(176,.9,1.05,.8)}
dec=lambda u,m:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(m))
def recol(t,q):                      # tpl.html 의 recol 과 같음: 채도·밝기는 루비 그림에서, 색상만 그 보석의 것으로
    if q is None: return t
    h,s_,v_,g_=q; mx=t.max(2); mn=t.min(2); s=np.where(mx>0,np.minimum(1,(mx-mn)/np.maximum(mx,1e-6)*s_),0); v=np.minimum(255,255*(mx/255)**g_*v_); c=v*s; hh=h/60; x=c*(1-abs(hh%2-1)); m=v-c
    z=np.zeros_like(c); r,g,b=[(c,x,z),(x,c,z),(z,c,x),(z,x,c),(x,z,c),(c,z,x)][int(hh)%6]; return np.dstack([r+m,g+m,b+m])
def blob(shape,cx,cy,sxk,syk,r,stops,rot=0):
    yy,xx=np.mgrid[0:shape[0],0:shape[1]].astype(np.float32); x=xx-cx; y=yy-cy; c,s=np.cos(rot),np.sin(rot); x,y=x*c+y*s,-x*s+y*c
    d=np.hypot(x/sxk,y/syk)/r; return np.interp(d,[o for o,_ in stops],[a for _,a in stops],right=0)
def render(M,t,gem,n_blade):
    metal=dec(M['metal'],'RGBA').astype(np.float32); ids=dec(M['ids'],'L'); soft=dec(M['soft'],'L').astype(np.float32)/255; K=metal[...,:3]; lum=K.mean(2)
    tex=recol(dec(M['tex'][t],'RGB').astype(np.float32),HUE[gem]); rel=np.ones(ids.shape,np.float32)
    for i in range(1,len(M['regions'])+1):
        m=ids==i
        if m.any(): rel[m]=np.clip(lum[m]/max(40,np.percentile(np.round(lum[m]),70)),.45,1.25)
    tl=(.3*tex[...,0]+.59*tex[...,1]+.11*tex[...,2]); rl=np.where(rel<=1,1+RELIEF*(rel-1),1+RELIEF*(rel-1)*1.6*np.maximum(0,1-tl/235))
    k=(soft*(ids>0))[...,None]; out=K*(1-k)+np.clip(tex*rl[...,None],0,255)*k
    if t==3:                          # 전설의 빛: 날의 전설 칸이 한 무리이므로 가운데에 하나
        B=[r for r in M['regions'] if r['k']=='blade'][0]['b']; bw=B[2]-B[0]; cx=(B[0]+B[2])/2; cy=(B[1]+B[3])/2; s=bw*(.42+.07*min(n_blade,8)); sh=ids.shape; L=np.zeros(sh,np.float32)
        def over(a): 
            nonlocal L; L=L+a*(1-L)
        over(blob(sh,cx,cy,1,1.25,s*1.5,[(0,.55),(.35,.22),(1,0)])); over(blob(sh,cx,cy,.10,3.4,s*.9,[(0,.95),(.5,.35),(1,0)])); over(blob(sh,cx,cy,2.2,.09,s*.55,[(0,.95),(.5,.3),(1,0)]))
        for a in (.6,-.6,2.54,-2.54): over(blob(sh,cx,cy,1.5,.05,s*.5,[(0,.7),(1,0)],rot=a))
        over(blob(sh,cx,cy,1,1,s*.42,[(0,1),(.45,.85),(1,0)])); out=out+(255-out)*L[...,None]
    gemcol=(tex*k).sum((0,1))/max(1,k.sum()); return Image.fromarray(np.dstack([out.clip(0,255),metal[...,3]]).astype(np.uint8),'RGBA'),gemcol
W=json.load(open('w_swords.json')); prev=[]
for wid,fid,name,tier,cells,H,gem in SW:
    M=json.load(open(F3+f'art_{fid}_crystal.json')); nb=[r for r in M['regions'] if r['k']=='blade'][0]; im,gc=render(M,TIER[tier],gem,nb['cols']*nb['rows'])
    h=round(820*H/850); sc=h/im.height; im=im.resize((round(im.width*sc),h),Image.LANCZOS); im.save(f'w_sword_{wid}.png')
    G=[r for r in M['regions'] if r['k']=='grip'][0]['b']; Bb=nb['b']; fx=(G[0]+G[2])/2/M['w']; fy=(G[1]+G[3])/2/M['h']
    hh,ss,vv=colorsys.rgb_to_hsv(*(gc/255)); col=[round(c*255) for c in colorsys.hsv_to_rgb(hh,min(1,ss*1.15),max(vv,.85))]      # 궤적 색 = 그 검에 낀 보석의 색(조금 더 선명하고 밝게)
    W[wid]=dict(fx=fx,fy=fy,blade=(Bb[3]-Bb[1])*sc*1.12*.5,col=col,name=name,tier=tier,cells=cells,gem=gem); prev.append(im); print(wid,im.size,round(fx,3),round(fy,3),round(W[wid]['blade']),col)
json.dump(W,open('w_swords.json','w'),ensure_ascii=False)
S=Image.new('RGB',(sum(i.width for i in prev)+40*9,1000),(46,40,56)); x=40
for i in prev: S.paste(i,(x,980-i.height),i); x+=i.width+40
S.save('sword_sprites_8.jpg',quality=90)
