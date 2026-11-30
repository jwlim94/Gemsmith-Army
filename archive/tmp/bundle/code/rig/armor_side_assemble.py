# 병사용 옆모습 갑옷 조각을 몸통 조각 자리에 끼우고 네 동작(대기, 걷기, 공격, 쓰러짐)으로 돌린다.
# 팔 구멍(어두운 원)의 중심을 찾아 팔 회전축에 맞춘다. 사용: WID=n_crown python3 armor_side_assemble.py <옆모습 갑옷 그림> <out.gif> <out_stills.jpg>
import sys
src=open('rig13.py',encoding='utf8').read(); head,tail=src.split('\nN=32'); exec(head)
piece_path,OUTGIF,OUTJPG=sys.argv[1],sys.argv[2],sys.argv[3]
def cut(path):
    im=Image.open(path).convert('RGB'); a=np.asarray(im).astype(int); bgc=a[8:40,8:40].reshape(-1,3).mean(0)
    m=np.abs(a-bgc).sum(2)>int(__import__('os').environ.get('CUT_T','60')); m=ndi.binary_opening(m,iterations=2); lab,n=ndi.label(m)   # CUT_T: 배경과의 색 차이 기준(배경을 한 색으로 정리한 그림은 25)
    big=1+np.argmax(ndi.sum(m,lab,range(1,n+1))); m=ndi.binary_fill_holes(lab==big); m=ndi.binary_erosion(m,iterations=1)
    ys,xs=np.where(m); al=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))
    o=im.convert('RGBA'); o.putalpha(al); return o.crop((xs.min()-2,ys.min()-2,xs.max()+3,ys.max()+3))
P=cut(piece_path); a=np.asarray(P).astype(int)
# 팔 구멍 = 조각 안에서 가장 큰 어두운 덩어리(위쪽 목 구멍 제외: 중심이 조각 높이의 25%~70%)
# 열기의 세기는 조각의 크기에 맞춤(큰 그림은 외곽선도 굵어 구멍과 이어짐). 둥글게 꽉 찬 덩어리(상자를 62% 넘게 채움)만 팔 구멍으로 봄
import os as _osb
_HB=_osb.environ.get('HOLE_BLUE')=='1'   # 2026-11-29: 가죽처럼 그림자가 어두운 갑옷은 어두운 것만으론 구멍이 몸통 그림자와 붙음 → 푸른 기(파랑이 빨강보다 20 넘게 큼)가 있는 어두운 것만 구멍으로
_blue=lambda A_: (A_[...,2]>A_[...,0]+20) if _HB else True
dk=(a[...,:3].max(2)<(95 if _HB else 70))&(a[...,3]>200)&_blue(a)
if _HB: dk=ndi.binary_fill_holes(dk)
lab,n=ndi.label(ndi.binary_opening(dk,iterations=max(3,round(P.height/504*5)))); best=None
for i in range(1,n+1):
    ys,xs=np.where(lab==i); cy=ys.mean()/P.height; fillr=len(ys)/max(1,(xs.max()-xs.min()+1)*(ys.max()-ys.min()+1))
    if .25<cy<.70 and fillr>.62 and (best is None or len(ys)>best[0]): best=(len(ys),xs.mean(),ys.mean(),(xs.max()-xs.min())/2)
_,hx,hy,hr=best; print('piece',P.size,'hole',round(hx),round(hy),'r',round(hr))
# 팔 구멍을 둥글게(2026-11-28 밤): Leonardo 가 구멍을 세로로 길게 그리면 살색 어깨가 세로 타원이 됨 → 구멍 둘레만 세로로 눌러 둥글게. 윤곽 맞춤(SILFIT)이 가로로 줄이면 다시 길어지므로 그 뒤에도 한 번 더(2026-11-29)
def _round_hole():
    global P,a
    # 구멍 높이가 폭보다 5% 넘게 크면, 구멍 중심 둘레(반지름의 1.9배 안)만 세로로 눌러 둥글게 하고 바깥으로 갈수록 부드럽게 원래대로(고리도 같이 둥글어짐). ROUND_HOLE=0 이면 끔
    import os as _os3, cv2 as _cv3
    if _os3.environ.get('ROUND_HOLE','1')=='1':
        _yy,_xx=np.where(lab==[i for i in range(1,n+1) if abs(np.where(lab==i)[1].mean()-hx)<1 and abs(np.where(lab==i)[0].mean()-hy)<1][0]) if False else (None,None)
        _dk=(a[...,:3].max(2)<(95 if _HB else 70))&(a[...,3]>200)&_blue(a); _dk=ndi.binary_fill_holes(_dk) if _HB else _dk; _lb,_=ndi.label(_dk); _id=_lb[int(round(hy)),int(round(hx))]
        if _id==0:                                                                          # 가운데 점이 어둡지 않으면(윤곽 맞춤 뒤 등) 가까운 큰 어두운 덩어리
            _r=int(hr*1.2); _sub=_lb[max(0,int(hy)-_r):int(hy)+_r, max(0,int(hx)-_r):int(hx)+_r]; _ids,_cn=np.unique(_sub[_sub>0],return_counts=True)
            _id=int(_ids[np.argmax(_cn)]) if len(_ids) else 0
        if _id>0:
            _bl=ndi.binary_opening(_lb==_id,iterations=max(3,round(P.height/504*5))); _ys,_xs=np.where(_bl); _w=np.ptp(_xs)+1; _h=np.ptp(_ys)+1; k_=_w/_h*float(_os3.environ.get('ROUND_K','0.94'))   # 고리 안쪽 어두운 테 때문에 실제보다 덜 눌려 보여 6% 더 누름
            if k_<.95:
                R_=max(_w,_h)/2*1.9; Hh,Ww=P.height,P.width; gy,gx=np.mgrid[0:Hh,0:Ww].astype(np.float32); dy=gy-hy; dx=gx-hx
                d_=np.sqrt(dx**2+(dy*k_)**2)/R_; t_=np.clip((d_-.55)/.45,0,1); f_=k_+(1-k_)*(t_**2*(3-2*t_))   # 반지름 R_ 의 55% 안(구멍과 고리)은 k_ 만큼 그대로 눌리고, 그 바깥에서 부드럽게 1로
                mapy=(hy+dy/f_).astype(np.float32); mapx=gx
                P=Image.fromarray(_cv3.remap(np.asarray(P),mapx,mapy,_cv3.INTER_LINEAR,borderMode=_cv3.BORDER_CONSTANT,borderValue=(0,0,0,0)),'RGBA'); a=np.asarray(P).astype(int)
                print('hole rounded: w/h %.2f -> 1.0'%k_)
_round_hole()

# 팔 구멍의 가로 위치 바로잡기: Leonardo 가 구멍을 옆으로 옮겨 그리는 일이 있다(천 갑옷: 참고 그림은 폭의 47%, 결과는 35%). 구멍을 팔 회전축에 맞추면 몸통 전체가 그만큼 밀려 병사가 배를 내민 것처럼 보인다.
# 그래서 구멍이 폭의 HOLE_X(기본 0.476 = 참고 그림의 자리)에서 4% 넘게 벗어나면 조각을 가로로 고쳐 그린다: 구멍과 그 둘레(반지름의 1.6배)는 모양 그대로 옮기고, 양옆의 판만 늘이거나 줄인다
import os as _os2, cv2 as _cv2
HOLE_X=float(_os2.environ.get('HOLE_X','0.476'))
if HOLE_X>0 and abs(hx/P.width-HOLE_X)>.04:
    W_=P.width; tgt=HOLE_X*W_; Rz=min(hr*1.6,hx-4,W_-hx-4); xs_d=np.arange(W_,dtype=np.float32)
    src=np.interp(xs_d,[0,tgt-Rz,tgt+Rz,W_-1],[0,hx-Rz,hx+Rz,W_-1]).astype(np.float32)
    mapx=np.repeat(src[None,:],P.height,0); mapy=np.repeat(np.arange(P.height,dtype=np.float32)[:,None],W_,1)
    P=Image.fromarray(_cv2.remap(np.asarray(P),mapx,mapy,_cv2.INTER_LINEAR,borderMode=_cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)),'RGBA'); print('hole moved',round(hx),'->',round(tgt)); hx=tgt; a=np.asarray(P).astype(int)

# 윤곽 맞추기(2026-11-28): 갑옷 조각의 윤곽을 기본 몸통의 윤곽과 같게 만든다. Leonardo 가 그린 조각은 갑옷마다 등이나 배가 다르게 부풀어(천 갑옷: 등 가운데가 튀어나옴) 병사의 몸매가 갑옷마다 달라진다.
# 줄마다 조각의 왼쪽 끝과 오른쪽 끝을 기본 몸통의 그 줄의 왼쪽 끝과 오른쪽 끝에 맞춰 가로로만 옮긴다(끝의 위치는 위아래로 고르게 편 값). 그러면 어떤 갑옷을 입어도 몸통의 모양이 기본 병사와 같다.
SILFIT=_os2.environ.get('SILFIT','1')=='1'
if SILFIT:
    from scipy.ndimage import gaussian_filter1d as _g1
    _T=IM['torso']; PHh=P.height; TW=round(_T.width*PHh/_T.height); ta=np.asarray(_T.split()[3].resize((TW,PHh),Image.LANCZOS))>128; pa_=np.asarray(P.split()[3])>128
    def _ext(m):
        L=np.zeros(m.shape[0]); R_=np.zeros(m.shape[0]); ok=m.any(1)
        for y in np.where(ok)[0]: xs=np.where(m[y])[0]; L[y]=xs[0]; R_[y]=xs[-1]
        yy=np.where(ok)[0]; L=np.interp(np.arange(m.shape[0]),yy,L[yy]); R_=np.interp(np.arange(m.shape[0]),yy,R_[yy]); sg=PHh*.035
        return _g1(L,sg,mode='nearest'),_g1(R_,sg,mode='nearest')
    Lp,Rp=_ext(pa_); Lt,Rt=_ext(ta); xs_d=np.arange(TW,dtype=np.float32)[None,:]
    mapx=(Lp[:,None]+(xs_d-Lt[:,None])/np.maximum(1,(Rt-Lt)[:,None])*(Rp-Lp)[:,None]).astype(np.float32); mapy=np.repeat(np.arange(PHh,dtype=np.float32)[:,None],TW,1)
    P=Image.fromarray(_cv2.remap(np.asarray(P),mapx,mapy,_cv2.INTER_LINEAR,borderMode=_cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)),'RGBA')
    _y=int(round(hy)); _k=(Rt[_y]-Lt[_y])/max(1,Rp[_y]-Lp[_y]); hx=Lt[_y]+(hx-Lp[_y])*_k; hr=hr*(_k+1)/2; a=np.asarray(P).astype(int); print('silhouette fitted: piece',P.size,'hole',round(hx),round(hy),'r',round(hr))
    _round_hole()
# 팔 구멍 높이·크기 맞추기(2026-11-29, 사용자: 영웅 갑옷은 팔 구멍이 아래에 있고 작아 팔 윗부분이 가려 보임). 천·전설의 구멍 중심 = 조각 높이의 0.39, 구멍 폭 = 조각 폭의 0.29.
# 구멍이 HOLE_Y 보다 2% 넘게 아래(또는 위)면 구멍 둘레(반지름 1.7배)를 통째로 옮기고 바깥은 부드럽게 이어 붙임. 구멍이 HOLE_W 보다 작으면 같은 영역을 키움
import os as _os4, cv2 as _cv4
_HY=float(_os4.environ.get('HOLE_Y','0.39')); _HW=float(_os4.environ.get('HOLE_W','0.29'))
if _HY>0:
    _A=np.asarray(P).astype(int); _d=(_A[...,:3].max(2)<(95 if _HB else 70))&(_A[...,3]>200)&_blue(_A); _d=ndi.binary_fill_holes(_d) if _HB else _d; _l,_=ndi.label(_d); _i=_l[int(round(hy)),int(round(hx))]
    if _i==0:
        _r=int(hr*1.2); _sb=_l[max(0,int(hy)-_r):int(hy)+_r,max(0,int(hx)-_r):int(hx)+_r]; _u,_c=np.unique(_sb[_sb>0],return_counts=True); _i=int(_u[np.argmax(_c)]) if len(_u) else 0
    if _i>0:
        _yy,_xx=np.where(ndi.binary_opening(_l==_i,iterations=3)); _cy=_yy.mean(); _cx=_xx.mean(); _w=np.ptp(_xx)+1
        _ty=_HY*P.height; _sc=max(1.0,_HW*P.width/_w); _dy=_ty-_cy
        if abs(_dy)>.02*P.height or _sc>1.03:
            R_=_w/2*1.9*_sc; gy,gx=np.mgrid[0:P.height,0:P.width].astype(np.float32); d_=np.hypot(gx-_cx,gy-_ty)/R_; t_=np.clip((d_-.6)/.4,0,1); wgt=1-t_**2*(3-2*t_)
            mapx=(gx-(gx-_cx)*(1-1/_sc)*wgt).astype(np.float32); mapy=(gy-((gy-_ty)*(1-1/_sc)+_dy)*wgt).astype(np.float32)
            P=Image.fromarray(_cv4.remap(np.asarray(P),mapx,mapy,_cv4.INTER_LINEAR,borderMode=_cv4.BORDER_CONSTANT,borderValue=(0,0,0,0)),'RGBA'); a=np.asarray(P).astype(int)
            hx=_cx; hy=_ty; hr=hr*_sc; print('hole moved up %.0f px (%.2f -> %.2f), scaled x%.2f'%(-_dy,_cy/P.height,_HY,_sc))
t0=IM['torso']; s=t0.height/P.height
# 가로 폭: ARMOR_WFIT=k 이면 갑옷의 윤곽 폭(줄 폭의 90번째 백분위)을 기본 몸통의 윤곽 폭 x k 에 맞춰 가로로만 줄인다(0 = 줄이지 않음). 갑옷을 입어도 몸이 앞뒤로 두꺼워지지 않게
import os as _os
WF=float(_os.environ.get('ARMOR_WFIT','1.0')); sxk=s
if WF>0:
    _w=lambda im:np.percentile((np.asarray(im.split()[3])>128).sum(1)[(np.asarray(im.split()[3])>128).sum(1)>0],90)
    sxk=min(s,_w(t0)*WF/_w(P))
IM['torso']=P.resize((round(P.width*sxk),t0.height),Image.LANCZOS); tw,th=IM['torso'].size
# 팔 회전축(몸통 기준점에서의 위치)에 팔 구멍 중심이 오도록 몸통 기준점을 옮김. 구멍 중심은 회전축보다 조금 아래(팔이 구멍에서 내려오므로)
ax,ay=A['arm'][1]; DROP=9
_baseA=A['torso']
A['torso']=_baseA if SILFIT else ((hx*sxk/tw,hy*s/th),(ax,ay+DROP))
if SILFIT: print('hole vs arm pivot (rig px): dx',round(_baseA[1][0]-tw*_baseA[0][0]+hx*sxk-ax,1),'dy',round(_baseA[1][1]-th*_baseA[0][1]+hy*s-(ay+DROP),1)); print('torso anchor',A['torso'],'scaled',IM['torso'].size,'was',t0.size)
# 확정(2026-11-28): 팔 구멍은 원래 크기 그대로, 그 안을 병사 살색의 둥근 어깨로 채운다(병사 몸의 일부. 갑옷이 바뀌어도 같음). 소매는 갑옷 그림에 없으면 맨살
q=np.asarray(PARTS['arm'][0]).astype(int); SKIN=tuple(int(v) for v in np.median(q[(q[...,3]>200)&(q[...,:3].sum(2)>450)][:,:3],0))
def shoulder(Pc,k=.90):
    # 2026-11-28 밤: 동그라미 대신 실제 구멍 모양(어두운 덩어리) 그대로 살색으로 채움 — 구멍이 타원이면 동그라미가 위아래를 못 덮어 어두운 틈이 보였음(전설 갑옷)
    A=np.asarray(Pc).astype(int); dk_=(A[...,:3].max(2)<(100 if _HB else 90))&(A[...,3]>200)&_blue(A); dk_=ndi.binary_fill_holes(dk_) if _HB else dk_; lb,_n=ndi.label(dk_); iy,ix=int(round(hy)),int(round(hx))
    if 0<=iy<A.shape[0] and 0<=ix<A.shape[1] and lb[iy,ix]>0:
        hole=ndi.binary_fill_holes(lb==lb[iy,ix]); hole=ndi.binary_dilation(hole,iterations=max(2,round(Pc.width/500*2)))&(A[...,3]>200)
        dd=ndi.distance_transform_edt(hole); t=np.clip(dd/max(1,hr*.22),0,1)
        sk=np.array(SKIN,float); col=sk*(.80+.20*t[...,None]); o=A.copy(); o[hole,:3]=col[hole]; o[hole,3]=255
        return Image.fromarray(o.astype(np.uint8),'RGBA')
    o=Pc.copy(); d=ImageDraw.Draw(o); r=hr*k
    d.ellipse([hx-r,hy-r,hx+r,hy+r],fill=tuple(int(v*.80) for v in SKIN)+(255,)); d.ellipse([hx-r+7,hy-r+3,hx+r-3,hy+r-9],fill=SKIN+(255,)); return o
import os
if os.environ.get('SHOULDER','1')=='1': IM['torso']=shoulder(P).resize(IM['torso'].size,Image.LANCZOS)
if os.environ.get('SLEEVE','0')=='0':
    IM['sleeve']=Image.new('RGBA',IM['sleeve'].size,(0,0,0,0)); IM['sleevefar']=IM['sleeve']
tail=tail.replace("f'sword_anim_{WID}.gif'","OUTGIF").replace("o.save(f'chk_sw_{WID}.png')","o.convert('RGB').save(OUTJPG,quality=90)").replace("WM['name']+' ('+WM['tier']+') · 대기'","'갑옷 · 대기'")
exec('N=32'+tail)
