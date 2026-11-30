# 소매를 갑옷의 일부로: 팔 윤곽에서 만든 소매에 갑옷의 색과 소맷부리를 입혀 비교한다.
# 사용: WID=n_crown python3 armor_sleeve_mock.py <옆모습 갑옷 그림> <out.jpg>
import sys
piece,out=sys.argv[1],sys.argv[2]; sys.argv=[sys.argv[0],piece,'/tmp/x.gif','/tmp/x.jpg']
exec(open('armor_side_assemble.py',encoding='utf8').read().split('# 확정(2026-11-28)')[0])
DK=(20,18,24)
def make_sleeve(main,cuff=None,trim=None,hl=.16):
    o=np.zeros((_H,_W,4),np.uint8); o[_sm]=DK+(255,)
    m=np.array(main,float); lit=np.clip(m*(1+hl)+255*hl*.5,0,255); dark=m*.70
    o[_in&(_xx>=_cx-4)]=tuple(m.astype(int))+(255,); o[_in&(_xx<_cx-4)]=tuple(dark.astype(int))+(255,)
    o[_in&(_xx>=_cx+5)&(_xx<_cx+11)]=tuple(lit.astype(int))+(255,)                 # 밝은 줄(둥근 팔의 빛)
    if cuff is not None:                                                            # 소맷부리 띠
        c0,c1=_cut-22,_cut-4; band=np.zeros_like(_sm); band[c0:c1]=_in[c0:c1]
        o[band]=tuple(cuff)+(255,); o[c0-3:c0][_sm[c0-3:c0]]=DK+(255,)
        if trim is not None: t=np.zeros_like(_sm); t[c1-7:c1]=_in[c1-7:c1]; o[t]=tuple(trim)+(255,)
    o[_cut-4:_cut][_sm[_cut-4:_cut]]=DK+(255,)
    return Image.fromarray(o,'RGBA').filter(ImageFilter.GaussianBlur(.5))
def setsl(im):
    s=sc(im,PARTS['arm'][1]); IM['sleeve']=s; IM['sleevefar']=ImageEnhance.Brightness(s).enhance(.78)
a=np.asarray(IM['torso']).astype(int); red=(a[...,0]>150)&(a[...,1]<90)&(a[...,3]>200); ruby=tuple(int(v) for v in a[red][:,:3].mean(0)); print('ruby',ruby)
steel=(150,152,168); gold=(214,170,70)
bare=Image.new('RGBA',(_W,_H),(0,0,0,0))
V=[('맨살 (소매 없음)',bare),('보석 색 소매 + 강철·금 소맷부리',make_sleeve(ruby,(168,170,188),gold))]
bg=(38,26,22); S=Image.new('RGB',(1920,760),bg); d=ImageDraw.Draw(S); font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30)
for i,(t,sl) in enumerate(V):
    setsl(sl); x=30+i*960; d.text((x+20,30),t,font=font,fill=(240,225,190))
    xx=x
    for j,p in enumerate((idle(0),keys(ATT,.56))):
        f=frame(p); z=f.crop((GX-120,GY-300,GX+(170 if j==0 else 400),GY+25)); z=z.resize((round(z.width*1.1),round(z.height*1.1)),Image.LANCZOS); S.paste(z,(xx,130),z); xx+=z.width+10
    g=frame(idle(0)).crop((GX-150,GY-330,GX+400,GY+30)); g=g.resize((round(g.width*.42),round(g.height*.42)),Image.LANCZOS); S.paste(g,(x+120,580),g)
S.save(out,quality=92)
