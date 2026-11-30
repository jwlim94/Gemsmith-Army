"""세공 화면(pixbypix-forge.html)에서 SOT 에 넣을 그림을 찍는다: 등급 네 가지, 섞은 것 여섯 가지, 색 여섯 가지, 전체 화면, 논리 설명 그림.
쓰는 법: python3 shoot_final.py → /home/claude/forge2/sot_*.jpg"""
import asyncio, base64, io, json, numpy as np
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw, ImageFont
F_=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1)
B=lambda rows:[x for r in rows for x in r]; R7=[1]*7
TIER=[('일반',[0]*17,0),('희귀',[1]*17,0),('영웅',[2]*17,0),('전설',[3]*17,0)]
MIX=[('전부 전설',[3]*17,0),('위 전설, 아래 일반',B([[3,3],[3,3],[3,3],[0,0],[0,0]])+R7,0),('끝으로 갈수록 높은 등급',B([[3,3],[3,3],[2,2],[1,1],[0,0]])+R7,0),('희귀 속에 전설 한 줄',B([[1,1],[1,1],[3,3],[1,1],[1,1]])+R7,0),('왼쪽 영웅, 오른쪽 일반',B([[2,0]]*5)+R7,6),('보석도 등급도 섞음',[1,3,0,2,3,3,0,1,2,0,1,2,3,0,2,1,3],None)]
COL=[('토파즈 전설',[3]*17,1),('자수정 전설',[3]*17,2),('에메랄드 전설',[3]*17,4),('사파이어 전설',[3]*17,6),('터키석 영웅',[2]*17,7),('보석 섞음, 전부 전설',[3]*17,None)]
def sheet(shots,labs,cols,name,w=480,h=590):
    rows=(len(shots)+cols-1)//cols; s=Image.new('RGB',(w*cols,(h+46)*rows),(30,24,40)); d=ImageDraw.Draw(s)
    for i,(p,l) in enumerate(zip(shots,labs)):
        x,y=(i%cols)*w,(i//cols)*(h+46); s.paste(Image.open(p).resize((w,h),Image.LANCZOS),(x,y+46)); d.text((x+w//2,y+8),l,font=F_(24),fill=(255,236,200),anchor='mt')
    s.save(name,quality=88)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080)); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_timeout(900)
        async def run(S,tag,grab=False):
            out=[]
            for i,(n,t,g) in enumerate(S):
                await pg.evaluate(f'window.__t.fill({t},{"null" if g is None else g})'); await pg.wait_for_timeout(5200)
                f=f'/tmp/sf_{tag}_{i}.jpg'; await pg.screenshot(path=f,type='jpeg',quality=92,clip=dict(x=690,y=190,width=540,height=664)); out.append(f)
                if grab: open(f'/tmp/sf_{tag}_{i}.png','wb').write(base64.b64decode((await pg.evaluate('F.cv.toDataURL()')).split(',')[1]))
            return out
        a=await run(TIER,'t'); sheet(a,[x[0] for x in TIER],4,'sot_tiers.jpg')
        a=await run(MIX,'m',grab=True); sheet(a,[x[0] for x in MIX],3,'sot_mixes.jpg')
        await pg.screenshot(path='sot_fullscreen.jpg',type='jpeg',quality=86)
        a=await run(COL,'c'); sheet(a,[x[0] for x in COL],3,'sot_colours.jpg')
        print('errors',errs); await b.close()
    # logic picture: cells -> smooth grade map -> result, for three of the mixes
    M=json.load(open('/home/claude/forge3/art_knight_crystal.json')); w,h=M['w'],M['h']; ids=np.asarray(Image.open(io.BytesIO(base64.b64decode(M['ids'].split(',')[1]))).convert('L'))
    BL=[r for r in M['regions'] if r['k']=='blade'][0]; x0,y0,x1,y1=BL['b']; bm=ids==1+M['regions'].index(BL); TC=[(233,228,245),(76,201,255),(213,155,255),(255,210,63)]
    sm=lambda t:t*t*(3-2*t); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); u=(xx-x0)/(x1-x0)*2-.5; v=(yy-y0)/(y1-y0)*5-.5; c0=np.floor(u); r0=np.floor(v); fx=sm(np.clip(u-c0,0,1)); fy=sm(np.clip(v-r0,0,1))
    cl=lambda c:np.clip(c,0,1).astype(int); rl=lambda r:np.clip(r,0,4).astype(int)
    pick=[1,2,3,5]; sc=.62; W=int(w*sc); H=int(h*sc); S=Image.new('RGB',(len(pick)*(W*3+70)+20,H+120),(30,24,40)); d=ImageDraw.Draw(S)
    for n,i in enumerate(pick):
        lab,t,_=MIX[i]; g=np.array(t[:10],np.float32).reshape(5,2); G=(g[rl(r0),cl(c0)]*(1-fx)+g[rl(r0),cl(c0+1)]*fx)*(1-fy)+(g[rl(r0+1),cl(c0)]*(1-fx)+g[rl(r0+1),cl(c0+1)]*fx)*fy
        ox=20+n*(W*3+70); d.text((ox+W*1.5,10),lab,font=F_(26),fill=(255,236,200),anchor='mt')
        # 1 cells
        a=np.full((h,w,3),(30,24,40),np.uint8)
        for j in range(10):
            ci,ri=j%2,j//2; A=(int(x0+ci*(x1-x0)/2),int(y0+ri*(y1-y0)/5),int(x0+(ci+1)*(x1-x0)/2),int(y0+(ri+1)*(y1-y0)/5)); a[A[1]:A[3],A[0]:A[2]]=TC[t[j]]; a[A[1]:A[1]+3,A[0]:A[2]]=(30,24,40); a[A[1]:A[3],A[0]:A[0]+3]=(30,24,40)
        a[~bm]=(30,24,40); S.paste(Image.fromarray(a).resize((W,H),Image.LANCZOS),(ox,60))
        # 2 smooth grade map
        k=np.clip(G,0,3); lo=np.clip(np.floor(k),0,2).astype(int); f=(k-lo)[...,None]; tc=np.array(TC,np.float32); m=(tc[lo]*(1-f)+tc[lo+1]*f); m[~bm]=(30,24,40); S.paste(Image.fromarray(m.astype(np.uint8)).resize((W,H),Image.LANCZOS),(ox+W,60))
        # 3 result
        r=Image.open(f'/tmp/sf_m_{i}.png').convert('RGBA').resize((W,H),Image.LANCZOS); S.paste(r,(ox+W*2,60),r)
        for q,l in enumerate(('① 끼운 등급','② 등급 지도','③ 결과')): d.text((ox+W*q+W//2,H+70),l,font=F_(22),fill=(255,255,255),anchor='mt')
    lx=20; d.text((lx,H+102),'색: ',font=F_(18),fill=(200,200,200))
    S2=Image.new('RGB',(S.size[0],S.size[1]+30),(30,24,40)); S2.paste(S,(0,0)); d=ImageDraw.Draw(S2); x=20
    for c,l in zip(TC,('일반','희귀','영웅','전설')): d.rectangle((x,S.size[1]-6,x+26,S.size[1]+20),fill=c); d.text((x+34,S.size[1]-6),l,font=F_(20),fill=(255,255,255)); x+=120
    S2.save('sot_logic.jpg',quality=88); print(S2.size)
asyncio.run(main())
