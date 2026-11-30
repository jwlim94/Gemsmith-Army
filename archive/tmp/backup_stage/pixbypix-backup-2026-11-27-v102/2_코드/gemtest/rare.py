from lib import *
import numpy as np, pickle, colorsys
T=pickle.load(open('templates_v7.pkl','rb'))
SRC={'common':'t_common','rare':'c_sq','epic':'t_epic','legend':'t_legend'}
def hsv(h,s,v):
    h=h%1.0; i=np.floor(h*6).astype(int); f=h*6-i; p=v*(1-s); q=v*(1-f*s); t=v*(1-(1-f)*s); i=i%6
    r=np.choose(i,[v,q,p,p,t,v]); g=np.choose(i,[t,v,v,q,p,p]); b=np.choose(i,[p,p,t,v,v,q]); return np.dstack([r,g,b])
def field(shape,box):
    x0,y0,x1,y1=[int(v) for v in box]; yy,xx=np.mgrid[:shape[0],:shape[1]]
    u=(xx-x0)/(x1-x0); v=(yy-y0)/(y1-y0); return u,v
def ramp(L,c,dkk=.2,hik=1.0):
    t=L[...,None]; dk=c*dkk; hi=np.clip((t-.55)/.45,0,1)**1.3*hik
    return np.where(t<.55, dk+(c-dk)*(t/.55), c+(1-c)*hi)
def paint(src,kind,ow=11):
    L,alpha,box,al=src; u,v=field(L.shape,box); one=np.ones_like(L)
    Lq=ndi.gaussian_filter(L,6)
    if kind=='obsidian':
        c=np.dstack([one*.20,one*.17,one*.26]); out=ramp(L**1.5,c,.25,.9)
        out+= (np.clip((L-.72)/.28,0,1)**2)[...,None]*np.array([.35,.25,.55])*.6; oc=np.array([.02,.02,.04])
    elif kind=='opal':
        h=.55+.45*np.sin(u*5.2+Lq*7)+.25*np.cos(v*4.3-u*2.1+Lq*5); c=hsv(h*.5+.45,one*.42,one*1.0)
        c=c*.55+np.array([.93,.95,.98])*.45; out=ramp(L,c,.45,.9); oc=np.array([.22,.2,.3])
    elif kind=='alexandrite':
        k=np.clip((u+v)/2*1.5-.25+ (Lq-.5)*.5,0,1)[...,None]; c=np.array([.10,.62,.55])*(1-k)+np.array([.72,.16,.50])*k
        out=ramp(L,c); oc=np.array([.06,.08,.12])
    elif kind=='moonstone':
        c=np.dstack([one*.80,one*.86,one*.97]); out=ramp(L,c,.5,.8)
        g=np.exp(-(((u-.42)/.30)**2+((v-.48)/.30)**2))[...,None]; out=out*(1-.45*g)+np.array([.45,.66,1.0])*.45*g+.12*g; oc=np.array([.16,.2,.32])
    elif kind=='labradorite':
        c=np.dstack([one*.20,one*.27,one*.36]); out=ramp(L**1.25,c,.3,.5)
        fl=np.clip(np.sin(u*9+v*6+Lq*10)*.5+.5,0,1)**3*np.clip((L-.35)/.5,0,1); hue=.48+.16*np.sin(v*7+u*3)
        out=out*(1-.75*fl[...,None])+hsv(hue,one*.85,one*1.0)*.75*fl[...,None]; oc=np.array([.03,.05,.08])
    out=np.clip(out,0,1)
    dout=ndi.distance_transform_edt(~al); din=ndi.distance_transform_edt(al)
    r=np.clip(np.clip(ow+.5-dout,0,1)*np.clip(2.5-din,0,1)*(din<3)+np.clip(ow+.5-dout,0,1)*(~al),0,1)
    out=out*(1-r[...,None])+oc[None,None,:]*r[...,None]; alpha=np.maximum(alpha,r)
    return Image.fromarray((np.dstack([out,alpha])*255).astype('uint8'),'RGBA').crop(tuple(int(v) for v in box))
RARE=[('obsidian','흑요석',(150,110,220)),('opal','오팔',(255,230,250)),('alexandrite','알렉산드라이트',(150,200,220)),('moonstone','문스톤',(170,200,255)),('labradorite','라브라도라이트',(80,220,220))]
def fit(g,S):
    w,h=g.size; k=S/max(w,h); g=g.resize((int(w*k),int(h*k)),Image.LANCZOS); c=Image.new('RGBA',(S,S),(0,0,0,0)); c.alpha_composite(g,((S-g.size[0])//2,(S-g.size[1])//2)); return c
def glow(g,col,S,strength=1.0,stars=3):
    pad=30; cv=Image.new('RGBA',(S+pad*2,S+pad*2),(0,0,0,0)); a=g.split()[3]; c=col
    for r,op in ((20,.7*strength),(9,.85*strength)):
        q=Image.new('L',cv.size,0); q.paste(a,(pad,pad)); q=q.filter(ImageFilter.GaussianBlur(r)).point(lambda v:min(255,int(v*op*1.5)))
        cv=Image.alpha_composite(cv,Image.merge('RGBA',[Image.new('L',cv.size,x) for x in c]+[q]))
    cv.alpha_composite(g,(pad,pad)); d=ImageDraw.Draw(cv)
    for (x,y,s) in ((pad+S*.2,pad+S*.16,12),(pad+S*.86,pad+S*.3,8),(pad+S*.74,pad+S*.9,9))[:stars]:
        d.polygon([(x,y-s),(x+s*.22,y-s*.22),(x+s,y),(x+s*.22,y+s*.22),(x,y+s),(x-s*.22,y+s*.22),(x-s,y),(x-s*.22,y-s*.22)],fill=(255,255,255,245))
    return cv,pad
if __name__=='__main__':
    import zipfile
    S=150; GAP=60; X0=210; W=X0+5*(S+GAP)+10; rows=[('일반','common',0,0),('희귀','rare',0,0),('영웅','epic',.6,0),('전설','legend',1.0,0)]
    H=120+4*190+110; out=Image.new('RGBA',(W,H),(38,26,22,255)); d=ImageDraw.Draw(out)
    FT=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30)
    d.text((30,24),'특수 보석 5종 × 등급 4단계',font=FT,fill=(240,225,190))
    d.text((30,66),'기본 보석과 같은 틀. 색을 한 가지로 입히지 않고 보석마다 다른 방식으로 칠함.',font=F2,fill=(200,185,160))
    z=zipfile.ZipFile('pixbypix-gems-special.zip','w',zipfile.ZIP_DEFLATED)
    for r,(lab,k,gl,st) in enumerate(rows):
        y=130+r*190; d.text((30,y+S/2-12),lab,font=F,fill=(240,225,190))
        for i,(kind,nm,gc) in enumerate(RARE):
            x=X0+i*(S+GAP); raw=paint(T[SRC[k]],kind); im=fit(raw,S)
            p=f'final/sp_{r+1}_{nm}.png'; fit(raw,256).save(p); z.write(p,f'특수 보석 (네모 등급 4단계)/{r+1}_{lab}_{nm}.png')
            if gl:
                cv,pad=glow(im,gc,S,gl,st); out.alpha_composite(cv,(x-pad,y-pad))
            else: out.alpha_composite(im,(x,y))
            if r==0: d.text((x+S/2,112),nm,font=F2,fill=(220,205,175),anchor='mm')
    z.close()
    y=130+4*190+10; d.text((30,y+4),'작게 봤을 때',font=F,fill=(240,225,190)); d.text((30,y+34),'34픽셀',font=F2,fill=(200,185,160))
    for i,(kind,nm,gc) in enumerate(RARE):
        for j,(lab,k,gl,st) in enumerate(rows): out.alpha_composite(fit(paint(T[SRC[k]],kind),34),(X0+i*(S+GAP)+j*38,y+8))
    out.convert('RGB').save('gem_special.png'); print(out.size)
