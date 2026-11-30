"""All 24 weapon frames drawn with the final gem look (per-cell colour, facet lattice whose strength follows the gem tier,
glow for epic/legend) on the frame silhouettes, held by the confirmed flat base soldier."""
import math, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as ndi
import frames2, frames_bow, frames_staff, soldier3 as s3
S=s3.S
GEMC=dict(ruby=(226,50,74),topaz=(255,218,48),amethyst=(162,92,224),diamond=(214,236,255),emerald=(44,190,112),amber=(240,116,32),sapphire=(54,114,236),turquoise=(52,206,200))
TIER=['common','rare','epic','legend']; TK=dict(일반=0,희귀=1,영웅=2,전설=3); TN=['일반','희귀','영웅','전설']
KIND=dict(sword=(frames2,frames2.sword_layer,32,lambda i:(256,272) if i=='dagger' else (256,279)),
          bow=(frames_bow,frames_bow.bow_layer,24,lambda i:(296,256)),
          staff=(frames_staff,frames_staff.staff_layer,22,lambda i:(256,263)))
LA=np.array([.05,.16,.30,.40]); DA=np.array([.05,.14,.24,.30]); LN=np.array([0,.22,.42,.60])
def build(kind,f):
    m=KIND[kind][0]; a=m.fill(f,m.BUILD[f['id']][0],'x'); bt=TK[f['tier']]; alt=bt+1 if bt<3 else 2
    return {c:(g,(alt if n%3==1 else bt)) for n,(c,(g,_)) in enumerate(a.items())}
def render(kind,f,assign):
    m,layer,fw,_=KIND[kind]; fw*=S
    old=m.col
    try:
        m.col=lambda a:(tuple(int(v*(.8 if a[1]==0 else 1)) for v in GEMC[a[0]]) if a else s3.IRON if hasattr(s3,'IRON') else (120,124,134))
        C=np.asarray(layer(f,assign)).astype(float)
        lv=None
        for k in (1,2,3):
            m.col=lambda a,k=k:((0,255,0) if a and a[1]>=k else (0,0,255))
            R=np.asarray(layer(f,assign)).astype(float); r,g,b=R[...,0],R[...,1],R[...,2]
            gm=(np.maximum(g,b)-r>60)&(R[...,3]>200); v=np.clip((g-r)/np.maximum((g-r).clip(0)+(b-r).clip(0),1),0,1)
            lv=v if lv is None else lv+v
    finally: m.col=old
    H,W=gm.shape; gm=ndi.binary_erosion(gm,iterations=2); lv=ndi.gaussian_filter(np.where(gm,lv,0),3)/np.maximum(ndi.gaussian_filter(gm.astype(float),3),1e-3)
    idx=ndi.distance_transform_edt(~gm,return_distances=False,return_indices=True); lvf=lv[idx[0],idx[1]]
    yy,xx=np.mgrid[0:H,0:W].astype(float); fh=fw*1.36
    u=xx/fw+yy/fh; v=xx/fw-yy/fh; iu=np.floor(u); iv=np.floor(v); fu=u-iu; fv=v-iv
    cx=((iu+.5)+(iv+.5))/2*fw; cy=((iu+.5)-(iv+.5))/2*fh
    L=lvf[np.clip(cy,0,H-1).astype(int),np.clip(cx,0,W-1).astype(int)]          # tier of the gem under the facet centre
    it=lambda T:np.interp(L,[0,1,2,3],T)
    rgb=C[...,:3].copy(); left=xx<cx
    a_l=it(LA)*left; a_d=it(DA)*(~left)
    rgb=rgb+(255-rgb)*a_l[...,None]; rgb=rgb*(1-a_d[...,None])
    edge=np.minimum(np.minimum(fu,1-fu),np.minimum(fv,1-fv))*fw; line=np.clip(1-edge/(1.6*S),0,1)*it(LN)
    ridge=np.clip(1-np.abs(xx-cx)/(1.2*S),0,1)*np.clip(L-1,0,1)*.35            # centre ridge shows from epic up
    rgb=rgb+(255-rgb)*np.maximum(line,ridge)[...,None]*.9
    d=np.hypot(xx-cx,yy-cy); orb=np.clip(1-d/(fw*.17),0,1)**1.5*np.clip(L-2,0,1)   # legend: a glowing bead in each facet
    rgb=rgb+(255-rgb)*orb[...,None]*.95
    out=C.copy(); gmf=ndi.gaussian_filter(gm.astype(float),1)[...,None]; out[...,:3]=C[...,:3]*(1-gmf)+rgb*gmf
    res=Image.fromarray(out.clip(0,255).astype(np.uint8),'RGBA')
    hot=np.clip(lvf-1.2,0,1.6)/1.6*gm                                             # glow only where epic / legend gems sit
    if hot.max()>.05:
        gcol=np.dstack([ndi.gaussian_filter(C[...,k]*gm,18*S)/np.maximum(ndi.gaussian_filter(gm.astype(float),18*S),1e-3) for k in range(3)])
        ga=ndi.gaussian_filter(hot,9*S); ga=np.clip(ga*2.6,0,.9)
        glow=np.dstack([gcol+(255-gcol)*.25,ga*255]).clip(0,255).astype(np.uint8); gi=Image.fromarray(glow,'RGBA'); gi.alpha_composite(res); res=gi
    return res
if __name__=='__main__':
    rig=open('/home/claude/rig/rig11.py').read(); ns={}; import os; cwd=os.getcwd(); os.chdir('/home/claude/rig'); sys.argv=sys.argv[:1]
    exec(compile(rig[:rig.index('N=32; S=440')],'rig11','exec'),ns); os.chdir(cwd)
    K=ns['K']; GX,GY=ns['GX'],ns['GY']; A=ns['A']; IM=ns['IM']; ARML=ns['ARML']; SHX,SHY=GX+A['arm'][1][0],GY+A['arm'][1][1]
    F=1.12                                                      # weapon-layer unit -> soldier px
    # ---- pole-gripping arm part: build once, save, then always load from the saved part
    GRIP_SCALE=1.044; GRIP_ANCHOR=(10/176,10/118); GRIP_AT=(46,-132); GRIP_HAND=(120,40)      # sheet-px scale, shoulder point in the part, where the shoulder sits, shoulder->hand centre
    sc_part=lambda im,s_:im.resize((max(1,round(im.width*s_*K)),max(1,round(im.height*s_*K))),Image.LANCZOS)
    def make_grip():
        ref=Image.open('/mnt/user-data/uploads/66fd6137-image.jpg').convert('RGB'); ra=np.asarray(ref).astype(float)
        pm=Image.new('L',ref.size,0); ImageDraw.Draw(pm).polygon([(556,596),(600,598),(640,615),(655,603),(690,596),(714,610),(720,640),(710,674),(692,684),(672,691),(656,695),(620,703),(596,701),(586,660),(574,618)],fill=255)
        bgc=ra[8:40,8:40].reshape(-1,3).mean(0); notbg=np.abs(ra-bgc).sum(2)>30; lum=ra.mean(2); sat=ra.max(2)-ra.min(2)
        brown=(ra[...,0]>ra[...,2]+18)&(lum<150)&(lum>55)&(ra[...,0]-ra[...,1]>8)
        m=(np.asarray(pm)>0)&notbg&~brown; m=ndi.binary_opening(m,iterations=1); lab,nl=ndi.label(m); m=lab==(1+int(np.argmax(ndi.sum(m,lab,range(1,nl+1))))); m=ndi.binary_fill_holes(m)
        own=np.asarray(Image.open('/home/claude/soldier_base/arm.png').convert('RGBA')).astype(float); os_=own[(own[...,3]>200)&(own[...,:3].max(2)-own[...,:3].min(2)>38)&(own[...,:3].mean(2)>120)][:,:3]
        tor=np.asarray(Image.open('/home/claude/soldier_base/armor_basic_torso.png').convert('RGBA')).astype(float); og=tor[(tor[...,3]>200)&(tor[...,:3].mean(2)>70)][:,:3]
        skin=m&(sat>38)&(lum>120); gray=m&(sat<=38)&(lum>70)
        out=ra.copy()
        out[skin]=out[skin]*(np.median(os_,0)/np.median(ra[skin],0)); out[gray]=out[gray]*(np.median(og,0)/np.median(ra[gray],0))
        g_=Image.fromarray(out.clip(0,255).astype(np.uint8)).convert('RGBA'); g_.putalpha(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)))
        g_.crop((550,590,726,708)).save('/home/claude/soldier_base/arm_grip_pole.png')
    make_grip()
    fb=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',26); fr_=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',19); ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',34)
    TC=[(190,190,190),(110,170,255),(196,130,255),(255,190,70)]
    TITLE=dict(sword='검 틀 8종',bow='활 틀 8종',staff='지팡이 틀 8종')
    import os as _os
    for kind in _os.environ.get('KINDS','sword,bow,staff').split(','):
        m,_,_,grip=KIND[kind]; CWc,CHc=560,500; sheet=Image.new('RGB',(CWc*4,CHc*2+70),(38,26,22)); d=ImageDraw.Draw(sheet)
        d.text((24,14),TITLE[kind]+'  ·  새 병사가 든 모습 (보석 등급에 따라 무늬와 빛이 달라짐)',font=ft,fill=(240,225,190))
        for n,f in enumerate(m.FR[:8] if kind!='sword' else [frames2.BYID[i] for i in ('dagger','short','saber','long','falchion','knight','king','fork')]):
            a=build(kind,f); w=render(kind,f,a); bb=w.getbbox(); gx,gy=grip(f['id']); pad=30
            bb=(max(0,bb[0]-pad),max(0,bb[1]-pad),min(w.width,bb[2]+pad),min(w.height,bb[3]+pad)); wc=w.crop(bb)
            sc=F*K*2/S; wi=wc.resize((max(1,round(wc.width*sc/2*1)),max(1,round(wc.height*sc/2*1))),Image.LANCZOS) if False else wc.resize((round(wc.width*F/S),round(wc.height*F/S)),Image.LANCZOS)
            fx=(gx*S-bb[0])/wc.width; fy=(gy*S-bb[1])/wc.height; IM['sword']=wi; A['sword']=((fx,fy),(0,0))
            below=(bb[3]-pad-gy*S)/S*F
            if kind=='sword': pose=dict(aa=-38,sa=50,fa=-18)
            else:
                tilt=0 if kind=='bow' else 9
                c=(GY+2-below*math.cos(math.radians(tilt))-SHY)/ARML; aa=-math.degrees(math.acos(max(-.5,min(.78,c))))
                pose=dict(aa=aa,sa=tilt,fa=-18 if kind=='staff' else -62)
            if kind=='bow':
                # archer stance: the far arm holds the bow out in front, the near hand is on the string
                put=ns['put']; FX,FY=GX+A['far'][1][0],GY+A['far'][1][1]
                c=(GY+2-below-FY)/ARML; fa=-math.degrees(math.acos(max(-.45,min(.2,c)))); r=math.radians(fa); fist=(FX-ARML*math.sin(r),FY+ARML*math.cos(r))
                A['armF']=A['far']; A['sleeveF']=A['sleevefar']; IM['armF']=IM['arm']; IM['sleeveF']=IM['sleeve']
                cv=Image.new('RGBA',(ns['CW'],ns['CH']),(0,0,0,0)); hp=(GX+A['head'][1][0],GY+A['head'][1][1])
                for lay in (put('footr'),put('footl'),put('torso'),put('head'),put('helmet',piv=hp),put('sword',4,at=fist),put('armF',fa),put('sleeveF',fa),put('arm',-66),put('sleeve',-66)): cv.alpha_composite(lay)
            elif kind=='staff':
                # "pole-gripping arm" part (sleeve + forearm + fist wrapped round the shaft). Cut once from the staff reference picture,
                # recoloured to the soldier's own skin and tunic colours, kept as a part in soldier_base/arm_grip_pole.png
                put=ns['put']; tilt=8.6
                if 'grip' not in IM:
                    IM['grip']=sc_part(Image.open('/home/claude/soldier_base/arm_grip_pole.png'),GRIP_SCALE)
                A['grip']=(GRIP_ANCHOR,GRIP_AT)
                hand=(GX+GRIP_AT[0]+GRIP_HAND[0]*GRIP_SCALE*K,GY+GRIP_AT[1]+GRIP_HAND[1]*GRIP_SCALE*K)
                foot=(hand[0]-(GY-hand[1])*math.tan(math.radians(tilt)),GY+1)
                A['sword']=(((256*S-bb[0])/wc.width,(bb[3]-pad-bb[1])/wc.height),(0,0))
                cv=Image.new('RGBA',(ns['CW'],ns['CH']),(0,0,0,0)); hp=(GX+A['head'][1][0],GY+A['head'][1][1])
                for lay in (put('footr'),put('footl'),put('torso'),put('sword',tilt,at=foot),put('grip'),put('head'),put('helmet',piv=hp),put('arm',-6),put('sleeve',-6)): cv.alpha_composite(lay)
            else: cv=ns['frame'](pose)
            x0=GX-150 if kind=='sword' else GX-190; cell=cv.crop((x0,GY-430,x0+CWc,GY+40))
            ox,oy=(n%4)*CWc,70+(n//4)*CHc
            sh=Image.new('RGBA',(CWc,470),(0,0,0,0)); ImageDraw.Draw(sh).ellipse([GX-x0-62,430-8,GX-x0+62,430+8],fill=(0,0,0,95))
            sheet.paste(sh,(ox,oy),sh); sheet.paste(cell,(ox,oy),cell)
            t=TK[f['tier']]; d.text((ox+22,oy+8),f['name'],font=fb,fill=(245,235,210)); d.text((ox+22,oy+44),f"{f['tier']} 틀 · {len(f['cells'])}칸",font=fr_,fill=TC[t])
            ts=sorted({v[1] for v in a.values()}); gs=[]
            for v in a.values():
                if v[0] not in gs: gs.append(v[0])
            d.text((ox+22,oy+70),'끼운 보석: '+' + '.join(TN[x] for x in ts),font=fr_,fill=(170,160,150))
            for j,gname in enumerate(gs[:4]): d.ellipse([ox+22+j*26,oy+100,ox+42+j*26,oy+120],fill=GEMC[gname],outline=(20,18,24),width=2)
        sheet.save(f'/home/claude/rig/weapons_{kind}.png'); print(kind,'ok')
