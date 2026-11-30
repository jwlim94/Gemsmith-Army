# 색 규칙 미리보기(확정 2026-11-28): 대장간 정면 갑옷의 왼쪽 반 색 -> 병사의 앞쪽 반(보는 방향), 오른쪽 반 색 -> 병사의 뒤쪽 반(등 쪽)
# 사용: WID=n_crown python3 armor_halves_demo.py <정면 갑옷 그림> <옆모습 갑옷 그림> <out.jpg>
import sys, cv2
front,piece,out=sys.argv[1:4]; sys.argv=[sys.argv[0],piece,'/tmp/x.gif','/tmp/x.jpg']
exec(open('armor_side_assemble.py',encoding='utf8').read().split('tail=tail.replace')[0])
def hue(im,mask,h):                      # 붉은 보석 자리의 색상만 바꿈(밝기와 무늬는 그대로)
    a=np.asarray(im).copy(); hsv=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV); hsv[...,0][mask]=h; hsv[...,1][mask]=np.clip(hsv[...,1][mask]*.92,0,255)
    a[...,:3]=cv2.cvtColor(hsv,cv2.COLOR_HSV2RGB); return Image.fromarray(a,'RGBA')
def redmask(im):
    a=np.asarray(im); hsv=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV); return ((hsv[...,0]<12)|(hsv[...,0]>168))&(hsv[...,1]>90)&(hsv[...,2]>70)&(a[...,3]>128)
F=cut(front); fm=redmask(F); xs=np.arange(F.width)[None,:].repeat(F.height,0); fy=np.arange(F.height)[:,None].repeat(F.width,1)<F.height*.80; F2=hue(F,fm&(xs>F.width/2)&fy,108)
pm=redmask(P); xp=np.arange(P.width)[None,:].repeat(P.height,0); beltrow=np.arange(P.height)[:,None].repeat(P.width,1)>P.height*.84
P2=hue(P,pm&(xp<hx)&~beltrow,108)
IM['torso']=shoulder(P2).resize(IM['torso'].size,Image.LANCZOS)
f=frame(idle(0)); bg=(38,26,22); S=Image.new('RGB',(1920,700),bg); d=ImageDraw.Draw(S); font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30)
d.text((60,30),'대장간 (정면): 왼쪽 반 루비, 오른쪽 반 사파이어',font=font,fill=(240,225,190))
g=F2.resize((560,round(F2.height*560/F2.width)),Image.LANCZOS); S.paste(g,(90,130),g)
d.text((820,30),'병사 조각 (옆모습)',font=font,fill=(240,225,190)); g=shoulder(P2).resize((300,round(P.height*300/P.width)),Image.LANCZOS); S.paste(g,(830,170),g)
d.text((820,560),'뒤쪽 반 = 오른쪽 반 색',font=font,fill=(150,190,255)); d.text((820,605),'앞쪽 반 = 왼쪽 반 색',font=font,fill=(255,150,150))
d.text((1300,30),'병사에 끼운 모습',font=font,fill=(240,225,190)); z=f.crop((GX-120,GY-300,GX+330,GY+25)); z=z.resize((round(z.width*1.3),round(z.height*1.3)),Image.LANCZOS); S.paste(z,(1290,110),z)
gs=f.crop((GX-150,GY-330,GX+400,GY+30)); gs=gs.resize((round(gs.width*.42),round(gs.height*.42)),Image.LANCZOS); S.paste(gs,(1640,520),gs)
S.save(out,quality=92)
