# 갑옷 몸통(돌려 끼움) + 어깨 덮개를 팔의 회전축에 얹는 조립 미리보기. 사용: WID=n_crown python3 armor_cap_mock.py <갑옷 그림> <out.jpg>
import sys
src=open('armor_on_soldier.py',encoding='utf8').read().split("def still()")[0].replace("arm_path,out=sys.argv[1],sys.argv[2]; DEG=float(sys.argv[3]) if len(sys.argv)>3 else 28","arm_path,out=sys.argv[1],sys.argv[2]; DEG=24")
exec(src)
print('arm',IM['arm'].size,'sleeve',IM['sleeve'].size,'torso',IM['torso'].size)
def cap(w,h,steel=(168,170,188),gold=(214,170,70)):
    s=4; im=Image.new('RGBA',(w*s,h*s),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.ellipse([0,0,w*s-1,h*s*1.25],fill=(22,16,26,255))                               # 외곽선
    d.ellipse([3*s,3*s,w*s-1-3*s,h*s*1.25-3*s],fill=steel+(255,))
    d.ellipse([7*s,5*s,w*s*.62,h*s*.55],fill=tuple(min(255,int(v*1.18)) for v in steel)+(255,))   # 밝은 면
    im=im.crop((0,0,w*s,h*s)); d=ImageDraw.Draw(im)
    d.rectangle([0,h*s-5*s,w*s,h*s],fill=(22,16,26,255)); d.rectangle([3*s,h*s-8*s,w*s-3*s,h*s-3*s],fill=gold+(255,))   # 아래 금테
    for fx in (.3,.7): d.ellipse([w*s*fx-3*s,h*s*.52-3*s,w*s*fx+3*s,h*s*.52+3*s],fill=(90,92,108,255),outline=(22,16,26,255),width=s)
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).ellipse([0,0,w*s-1,h*s*1.25],fill=255)
    im.putalpha(Image.composite(im.split()[3],Image.new('L',im.size,0),m)); return im.resize((w,h),Image.LANCZOS)
def recolor(im,col):
    a=np.asarray(im).astype(float); lum=a[...,:3].mean(2); k=lum/max(1,np.percentile(lum[a[...,3]>128],80))
    o=a.copy(); o[...,:3]=np.clip(k[...,None]*np.array(col),0,255); return Image.fromarray(o.astype(np.uint8),'RGBA')
def still(capon=False,far=True):
    p=idle(0); f=frame(p)
    if capon:
        c=cap(46,34); aa=p.get('aa',-38)*.45
        px,py=GX+A['arm'][1][0],GY+A['arm'][1][1]
        L=Image.new('RGBA',f.size,(0,0,0,0)); L.alpha_composite(c,(round(px-c.width*.5),round(py-c.height*.42)))
        f.alpha_composite(L.rotate(-aa,resample=Image.BICUBIC,center=(px,py)))
    return f
t0=IM['torso']; arm=cut(arm_path); W=round(t0.width*1.16)
fit=lambda im:im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
A['torso']=((.5,1.0),(0,-12)); steel=(150,152,168)
IM['sleeve']=recolor(IM['sleeve'],steel); IM['sleevefar']=recolor(IM['sleevefar'],tuple(int(v*.78) for v in steel))
shots=[]
IM['torso']=fit(arm); shots.append(('정면 그대로 끼움',still()))
tr=turn(arm,DEG); IM['torso']=fit(tr); shots.append(('돌려서 끼움',still()))
shots.append(('돌려서 끼움 + 어깨 덮개',still(True)))
crop=lambda f:f.crop((GX-150,GY-330,GX+400,GY+30))
bg=(38,26,22); S=Image.new('RGB',(1920,820),bg); d=ImageDraw.Draw(S)
font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30); k=1.1
for i,(t,f) in enumerate(shots):
    g=crop(f); g2=g.resize((round(g.width*k),round(g.height*k)),Image.LANCZOS); x=20+i*635; S.paste(g2,(x,110),g2); d.text((x+30,36),t,font=font,fill=(240,225,190))
    s=g.resize((round(g.width*.42),round(g.height*.42)),Image.LANCZOS); S.paste(s,(x+170,580),s)
d.text((20,765),'아래 작은 그림 = 게임 속 크기',font=font,fill=(170,160,140))
S.save(out,quality=92)
z=crop(shots[2][1]).crop((60,150,330,340)); z=z.resize((z.width*4,z.height*4),Image.LANCZOS); zz=Image.new('RGB',z.size,bg); zz.paste(z,(0,0),z); zz.save('/tmp/capzoom.jpg',quality=90)
