from lib import *
import numpy as np, pickle, zipfile, shutil, os
T=pickle.load(open('templates_v7.pkl','rb'))
GEM2=dict(GEM); GEM2['topaz']=(255,218,48); GEM2['amber']=(240,116,32)
def dull(c,k=.18):
    g=sum(c[:3])/3; return tuple(int(v*(1-k)+g*k) for v in c[:3])
def fit(g,S):
    w,h=g.size; k=S/max(w,h); g=g.resize((int(w*k),int(h*k)),Image.LANCZOS); c=Image.new('RGBA',(S,S),(0,0,0,0)); c.alpha_composite(g,((S-g.size[0])//2,(S-g.size[1])//2)); return c
def tpl(s):
    L,alpha,box,m=s; g=np.clip(L*255,0,255).astype('uint8'); return fit(Image.fromarray(np.dstack([g,g,g,(alpha*255).astype('uint8')]),'RGBA').crop(tuple(int(v) for v in box)),512)
def glow(g,col,S,strength=1.0,stars=3):
    pad=30; cv=Image.new('RGBA',(S+pad*2,S+pad*2),(0,0,0,0)); a=g.split()[3]; c=tuple(int(v+(255-v)*.35) for v in col[:3])
    for r,op in ((20,.7*strength),(9,.85*strength)):
        q=Image.new('L',cv.size,0); q.paste(a,(pad,pad)); q=q.filter(ImageFilter.GaussianBlur(r)).point(lambda v:min(255,int(v*op*1.5)))
        cv=Image.alpha_composite(cv,Image.merge('RGBA',[Image.new('L',cv.size,x) for x in c]+[q]))
    cv.alpha_composite(g,(pad,pad)); d=ImageDraw.Draw(cv)
    for (x,y,s) in ((pad+S*.2,pad+S*.16,12),(pad+S*.86,pad+S*.3,8),(pad+S*.74,pad+S*.9,9))[:stars]:
        d.polygon([(x,y-s),(x+s*.22,y-s*.22),(x+s,y),(x+s*.22,y+s*.22),(x,y+s),(x-s*.22,y+s*.22),(x-s,y),(x-s*.22,y-s*.22)],fill=(255,255,255,245))
    return cv,pad
SRC={'common':'t_common','rare':'c_sq','epic':'t_epic','legend':'t_legend'}
def gem(tier,g,S):
    return fit(tint(T[SRC[tier]],dull(GEM2[g]) if tier=='common' else GEM2[g],True),S)
S=128; GAP=28; X0=210; W=X0+8*(S+GAP)+30; rows=[('일반','common',0,0),('희귀','rare',0,0),('영웅','epic',.6,0),('전설','legend',1.0,0)]
H=120+4*166+130
out=Image.new('RGBA',(W,H),(38,26,22,255)); d=ImageDraw.Draw(out)
FT=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30)
d.text((30,24),'병사가 끼우는 네모 보석: 등급 4단계 × 8종',font=FT,fill=(240,225,190))
d.text((30,66),'일반 = 면 없는 매끈한 돌, 희귀 = 깎은 면, 영웅 = 별 무늬 + 약한 빛, 전설 = 구슬이 박힘 + 강한 빛.',font=F2,fill=(200,185,160))
for r,(lab,k,gl,st) in enumerate(rows):
    y=130+r*166; d.text((30,y+S/2-12),lab,font=F,fill=(240,225,190))
    for i,(g,nm) in enumerate(NAMES):
        x=X0+i*(S+GAP); im=gem(k,g,S)
        if gl:
            cv,pad=glow(im,GEM2[g],S,gl,st); out.alpha_composite(cv,(x-pad,y-pad))
        else: out.alpha_composite(im,(x,y))
        if r==0: d.text((x+S/2,112),nm,font=F2,fill=(220,205,175),anchor='mm')
y=130+4*166+16; d.text((30,y+4),'작게 봤을 때',font=F,fill=(240,225,190)); d.text((30,y+34),'34픽셀',font=F2,fill=(200,185,160))
for i,(g,nm) in enumerate(NAMES):
    for j,(lab,k,gl,st) in enumerate(rows): out.alpha_composite(gem(k,g,34),(X0+i*(S+GAP)-6+j*36,y+8))
out.convert('RGB').save('gem_tiers_final.png')
UN=dict(ruby='불꽃',topaz='번개',amethyst='초승달',diamond='방패',emerald='잎사귀',amber='물방울',sapphire='눈꽃',turquoise='조개')
shutil.rmtree('final',ignore_errors=True); os.mkdir('final')
z=zipfile.ZipFile('pixbypix-gems-final.zip','w',zipfile.ZIP_DEFLATED)
def put(im,arc):
    p='final/'+arc.replace('/','__'); im.save(p); z.write(p,arc)
for k,ko in (('c_rough','1_원석'),('c_sq','2_네모'),('c_rh','3_마름모'),('c_orb','4_구슬'),('c_star','5_별')):
    put(tpl(T[k]),f'틀 (무색)/모양_{ko}.png')
    for g,nm in NAMES: put(fit(tint(T[k],GEM2[g],True),256),f'적이 다는 보석 (모양 6단계)/{ko}_{nm}.png')
for g,nm in NAMES:
    put(tpl(T['u_'+g]),f'틀 (무색)/모양_6_고유_{nm}_{UN[g]}.png'); put(fit(tint(T['u_'+g],GEM2[g],True),256),f'적이 다는 보석 (모양 6단계)/6_고유_{nm}_{UN[g]}.png')
for tk,ko in (('common','1_일반'),('rare','2_희귀'),('epic','3_영웅'),('legend','4_전설')):
    put(tpl(T[SRC[tk]]),f'틀 (무색)/네모등급_{ko}.png')
    for g,nm in NAMES: put(gem(tk,g,256),f'병사가 끼우는 보석 (네모 등급 4단계)/{ko}_{nm}.png')
open('final/colors.txt','w').write('\n'.join(f'{nm}: rgb{GEM2[g][:3]}' for g,nm in NAMES)+'\n일반 등급은 위 색을 회색 쪽으로 18% 섞어 살짝 탁하게 씀.\n')
z.write('final/colors.txt','색상값.txt'); z.close()
