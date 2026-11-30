# 색 규칙 미리보기 2: 대장간에서 여러 색이 부드럽게 섞인 판 -> 병사 조각. 반으로 딱 자르는 게 아니라 "판의 위치"를 옮김.
# 병사의 앞쪽 반(팔 구멍의 오른쪽) = 정면 판의 왼쪽 가장자리 -> 가운데, 뒤쪽 반(팔 구멍의 왼쪽) = 정면 판의 가운데 -> 오른쪽 가장자리. 위아래는 그대로.
# 색(색상과 채도)은 정면 판에서, 밝기와 깎인 면은 옆모습 조각의 것을 씀. 사용: WID=n_crown python3 armor_blend_demo.py <정면 갑옷> <옆모습 조각> <out.jpg>
import sys, cv2
front,piece,out=sys.argv[1:4]; sys.argv=[sys.argv[0],piece,'/tmp/x.gif','/tmp/x.jpg']
exec(open('armor_side_assemble.py',encoding='utf8').read().split('tail=tail.replace')[0])
def redmask(im):
    a=np.asarray(im); hsv=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV); return ((hsv[...,0]<12)|(hsv[...,0]>168))&(hsv[...,1]>90)&(hsv[...,2]>70)&(a[...,3]>128)
def tint(im,mask,T):                      # mask 안의 픽셀에 T(색 그림)의 색상·채도를 입히고 밝기는 그대로
    a=np.asarray(im).copy(); hsv=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV); th=cv2.cvtColor(T,cv2.COLOR_RGB2HSV)
    hsv[...,0][mask]=th[...,0][mask]; hsv[...,1][mask]=np.clip(th[...,1][mask].astype(int)*.95,0,255); a[...,:3]=cv2.cvtColor(hsv,cv2.COLOR_HSV2RGB); return Image.fromarray(a,'RGBA')
F=cut(front); fm=redmask(F); fm[int(F.height*.855):]=False; ys,xs=np.where(fm); fx0,fx1,fy0,fy1=xs.min(),xs.max(),ys.min(),ys.max()
# 정면 판의 색: 세 가지 보석을 칸처럼 놓고 경계를 흐려 섞음(검의 섞임을 흉내)
ruby,sapp,emer=(215,35,60),(40,95,225),(30,170,95); H,W=F.height,F.width; yy,xx=np.mgrid[0:H,0:W]
u=(xx-fx0)/(fx1-fx0); v=(yy-fy0)/(fy1-fy0); T=np.zeros((H,W,3),np.float32)
T[:]=ruby; T[(u>.52)]=sapp; T[(v>.58)&(u>.25)&(u<.80)]=emer; T=cv2.GaussianBlur(T,(0,0),38); TF=np.clip(T,0,255).astype(np.uint8)
F2=tint(F,fm,TF)
# 옆모습 조각으로 옮김
pm=redmask(P); pm[int(P.height*.84):]=False; ys,xs=np.where(pm); py0,py1=ys.min(),ys.max(); PH,PW=P.height,P.width; yy,xx=np.mgrid[0:PH,0:PW]
rowl=np.array([np.where(pm[y])[0].min() if pm[y].any() else 0 for y in range(PH)])[:,None]; rowr=np.array([np.where(pm[y])[0].max() if pm[y].any() else PW-1 for y in range(PH)])[:,None]
fu=np.where(xx>=hx,(xx-hx)/np.maximum(1,rowr-hx)*.5,.5+(xx-rowl)/np.maximum(1,hx-rowl)*.5)       # 앞: 0 -> .5, 뒤: .5 -> 1
fv=(yy-py0)/(py1-py0); sx=np.clip(fx0+fu*(fx1-fx0),0,W-1).astype(np.float32); sy=np.clip(fy0+fv*(fy1-fy0),0,H-1).astype(np.float32)
TP=cv2.remap(TF,sx,sy,cv2.INTER_LINEAR); P2=tint(P,pm,TP)
IM['torso']=shoulder(P2).resize(IM['torso'].size,Image.LANCZOS)
f=frame(idle(0)); bg=(38,26,22); S=Image.new('RGB',(1920,700),bg); d=ImageDraw.Draw(S); font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30)
d.text((60,30),'대장간 (정면): 세 가지 보석이 섞인 판',font=font,fill=(240,225,190)); g=F2.resize((560,round(F2.height*560/F2.width)),Image.LANCZOS); S.paste(g,(90,130),g)
d.text((820,30),'병사 조각 (옆모습)',font=font,fill=(240,225,190)); g=shoulder(P2).resize((320,round(P.height*320/P.width)),Image.LANCZOS); S.paste(g,(820,150),g)
d.text((1300,30),'병사에 끼운 모습',font=font,fill=(240,225,190)); z=f.crop((GX-120,GY-300,GX+330,GY+25)); z=z.resize((round(z.width*1.3),round(z.height*1.3)),Image.LANCZOS); S.paste(z,(1290,110),z)
gs=f.crop((GX-150,GY-330,GX+400,GY+30)); gs=gs.resize((round(gs.width*.42),round(gs.height*.42)),Image.LANCZOS); S.paste(gs,(1640,520),gs)
S.save(out,quality=92)
