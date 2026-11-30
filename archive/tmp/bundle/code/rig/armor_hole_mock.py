# 맨살 팔일 때 팔 구멍이 너무 크게 보이는 문제: (1) 지금 (2) 구멍을 살색 어깨로 채움 (3) 구멍 자체를 줄임 을 비교
# 사용: WID=n_crown python3 armor_hole_mock.py <옆모습 갑옷 그림> <out.jpg>
import sys, cv2
piece,out=sys.argv[1],sys.argv[2]; sys.argv=[sys.argv[0],piece,'/tmp/x.gif','/tmp/x.jpg']
exec(open('armor_side_assemble.py',encoding='utf8').read().split('# 확정(2026-11-28)')[0])
TS=IM['torso'].size
q=np.asarray(PARTS['arm'][0]).astype(int); sk=q[(q[...,3]>200)&(q[...,:3].sum(2)>450)][:,:3]; skin=tuple(int(v) for v in np.median(sk,0)); print('skin',skin)
def shoulder(P,k=.90):
    o=P.copy(); d=ImageDraw.Draw(o); r=hr*k
    d.ellipse([hx-r,hy-r,hx+r,hy+r],fill=tuple(int(v*.80) for v in skin)+(255,))            # 그늘진 가장자리
    d.ellipse([hx-r+7,hy-r+3,hx+r-3,hy+r-9],fill=skin+(255,)); return o
def shrink(P,k=.66):
    a=np.asarray(P).copy(); H,W=a.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; dist=np.hypot(xx-hx,yy-hy)
    core=np.asarray(P).astype(int); ring=((core[...,:3].max(2)-core[...,:3].min(2))<40)&(dist<hr*1.6)&(dist>hr*.9)   # 회색(강철) 고리
    Ro=float(dist[ring].max())+7 if ring.any() else hr*1.45; print('ring outer',round(Ro))
    m=((dist<Ro+3)|((np.abs(xx-hx)<18)&(yy>hy)&(yy<hy+Ro+8))).astype(np.uint8)*255
    bgr=cv2.inpaint(cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2BGR),m,9,cv2.INPAINT_TELEA); base=cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB)
    r=int(Ro); patch=Image.fromarray(a).crop((int(hx)-r,int(hy)-r,int(hx)+r,int(hy)+r)); n=round(2*r*k); patch=patch.resize((n,n),Image.LANCZOS)
    pm=Image.new('L',(n,n),0); ImageDraw.Draw(pm).ellipse([0,0,n-1,n-1],fill=255)
    o=Image.fromarray(np.dstack([base,a[...,3]]),'RGBA'); o.paste(patch,(int(hx)-n//2,int(hy)-n//2),pm)
    d=ImageDraw.Draw(o); y0=hy+r*k-2; y1=hy+Ro+10; d.rectangle([hx-11,y0,hx+11,y1],fill=(22,16,26,255)); d.rectangle([hx-6,y0,hx+6,y1],fill=(150,152,168,255)); return o
bare=Image.new('RGBA',IM['sleeve'].size,(0,0,0,0)); IM['sleeve']=bare; IM['sleevefar']=bare
V=[('지금 (구멍이 큼)',P),('구멍을 살색 어깨로 채움',shoulder(P)),('구멍을 줄임',shrink(P)),('구멍을 줄이고 어깨로 채움',None)]
bg=(38,26,22); S=Image.new('RGB',(1920,960),bg); d=ImageDraw.Draw(S); font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',28)
for i,(t,pc) in enumerate(V):
    if pc is None:
        hr0=hr; pc=shrink(P); hr=hr*.66; pc=shoulder(pc); hr=hr0
    IM['torso']=pc.resize(TS,Image.LANCZOS); x=20+i*475; d.text((x+10,24),t,font=font,fill=(240,225,190))
    for j,p in enumerate((idle(0),keys(ATT,.56))):
        f=frame(p); z=f.crop((GX-110,GY-290,GX+180,GY+25)); z=z.resize((round(z.width*1.38),round(z.height*1.38)),Image.LANCZOS); S.paste(z,(x,75+j*440),z)
S.save(out,quality=93)
hr0=hr; pc=shrink(P); pc.save('/home/claude/armor/armor_chibi_side_small_hole_code.png'); hr=hr*.66; pc2=shoulder(pc); hr=hr0
Z=Image.new('RGB',(pc.width*2+30,pc.height),(35,33,47)); Z.paste(pc,(0,0),pc); Z.paste(pc2,(pc.width+30,0),pc2); Z.save('/tmp/shrunk.jpg',quality=90)
