# 세공 화면에서 끼운 보석을 병사의 옆모습 갑옷 조각에 그대로 옮긴다(미리보기). 빈 칸은 빈 판으로, 등급과 섞인 색과 전설의 빛도 따라온다.
# 1) 세공 화면(pixbypix-forge.html)을 열어 갑옷의 그림(F.cv)을 '빈 것'과 '끼운 것'으로 받아 온다(무늬 굴곡은 끄고: 무늬는 옆모습 조각의 것을 쓴다)
# 2) 옆모습 빈 조각에서 판(밝은 회색)을 찾고, 팔 구멍 중심의 오른쪽 = 앞, 왼쪽 = 등으로 나눈다
# 3) 판 위의 위치를 옮긴다: 앞쪽 반 = 정면 판의 왼쪽 가장자리 → 가운데, 뒤쪽 반 = 가운데 → 오른쪽 가장자리, 위아래는 그대로(줄마다 정면 판의 좌우 끝에 맞춤)
# 4) 보석이 있는 곳(빈 것과 끼운 것의 차이)만 덮고, 옆모습 조각의 무늬를 그 위에 옅게 얹는다
# 사용: WID=n_crown python3 armor_dress_from_forge.py <틀.json> <옆모습 빈 조각> <out.jpg> [갑옷 id=scale]
import sys, json, io, base64, asyncio, cv2
frame_json,piece,out=sys.argv[1:4]; SID=sys.argv[4] if len(sys.argv)>4 else 'scale'; sys.argv=[sys.argv[0],piece,'/tmp/x.gif','/tmp/x.jpg']
exec(open('armor_side_assemble.py',encoding='utf8').read().split('tail=tail.replace')[0])        # P = 옆모습 조각(오린 것), hx,hy,hr = 팔 구멍, shoulder(), frame(), idle() ...
from playwright.async_api import async_playwright
M=json.load(open(frame_json)); n=sum(r.get('cols',1)*r.get('rows',1) for r in M['regions']); n=11 if SID=='scale' else n
dec=lambda u,m:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(m))
FM=dec(M['ids'],'L')==1; fys,fxs=np.where(FM); FY0,FY1=fys.min(),fys.max(); FL=np.array([np.where(FM[y])[0].min() if FM[y].any() else 0 for y in range(FM.shape[0])],np.float32); FR_=np.array([np.where(FM[y])[0].max() if FM[y].any() else 0 for y in range(FM.shape[0])],np.float32)
SC=[('보석 없음',None,None),('루비 영웅',[2]*n,0),('보석 섞음, 영웅',[2]*n,None),('왼쪽 반 사파이어 전설, 오른쪽 반 루비 희귀','LR',None),('보석 섞음, 전설',[3]*n,None)]
async def grab():
    res=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_function('window.__t',timeout=60000); await pg.evaluate(f"window.__t.frame('{SID}')"); await pg.wait_for_timeout(2500)
        get=lambda:pg.evaluate("F.cv.toDataURL('image/png')")
        for lab,t,g in SC:
            shots=[]
            for rl in (0,.75):                                                    # 굴곡을 끈 것(병사용)과 켠 것(정면 보기용)
                await pg.evaluate(f"window.__t.relief({rl})")
                if t is None: await pg.evaluate("document.querySelector('#clear')?document.querySelector('#clear').click():0"); await pg.evaluate(f"window.__t.frame('{SID}')"); await pg.wait_for_timeout(1500)
                elif t=='LR':
                    await pg.evaluate(f"window.__t.frame('{SID}')"); await pg.wait_for_timeout(800)
                    await pg.evaluate("(()=>{const L=[0,1,4,5,8],sap=GEMS[6],rub=GEMS[0];for(let i=0;i<F.n;i++){const lg=L.includes(i);assign[i]={g:lg?sap:rub,t:lg?3:1};}renderArt(F,assign);})()")
                    await pg.wait_for_timeout(800)
                else: await pg.evaluate(f'window.__t.fill({t},{"null" if g is None else g})'); await pg.wait_for_timeout(5200)
                shots.append(np.asarray(Image.open(io.BytesIO(base64.b64decode((await get()).split(',')[1]))).convert('RGBA')).astype(np.float32))
            # 덮임(어느 자리에 보석이 있는가)을 재기 위한 그림: 같은 칸에 전부 루비를 넣어 그린 것. 다이아몬드처럼 빈 판과 색이 비슷한 보석도 놓치지 않음
            await pg.evaluate("window.__t.relief(0)"); await pg.evaluate("(()=>{const sv=assign.slice();for(let i=0;i<F.n;i++)if(assign[i])assign[i]={g:GEMS[0],t:2};renderArt(F,assign);window.__sv=sv;})()")
            cv_=np.asarray(Image.open(io.BytesIO(base64.b64decode((await get()).split(',')[1]))).convert('RGBA')).astype(np.float32)
            await pg.evaluate("(()=>{for(let i=0;i<F.n;i++)assign[i]=window.__sv[i];renderArt(F,assign);})()"); await pg.evaluate("window.__t.relief(.75)")
            res.append((lab,shots[0],shots[1],cv_))
        await b.close()
    return res
R_=asyncio.run(grab()); EMPTY=R_[0][1]
# 옆모습 조각의 판: 채도 낮고 밝은 곳(고리, 이음 띠, 목깃, 허리띠는 푸른 강철이라 빠짐)
from armor_side_map import side_map
pm,sx,sy,rel,_M=side_map(P,hx,hy,hr,frame_json,check='/tmp/side_plate_check.png'); pa=np.asarray(P).astype(np.float32); KP=P.height/504
def dress(filled,covsrc):
    f=cv2.remap(filled[...,:3],sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_LINEAR); e=cv2.remap(EMPTY[...,:3],sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_LINEAR)
    c=cv2.remap(covsrc[...,:3],sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_LINEAR); cov=np.clip(np.abs(c-e).max(2)/40,0,1)*pm; cov=cv2.GaussianBlur(cov.astype(np.float32),(0,0),1.2*KP)*pm
    g=f*(1+.45*(rel-1))[...,None]; o=pa.copy(); o[...,:3]=pa[...,:3]*(1-cov[...,None])+g*cov[...,None]; return Image.fromarray(o.clip(0,255).astype(np.uint8),'RGBA')
bg=(38,26,22); W=1920; rowh=330; S=Image.new('RGB',(W,70+rowh*len(R_)),bg); d=ImageDraw.Draw(S); font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',28); TS=IM['torso'].size; base_torso=None
for ci,t in enumerate(('세공 화면 (정면)','병사 조각 (옆모습)','병사: 대기','병사: 공격','게임 속 크기')): d.text(([330,720,1020,1330,1690][ci],16),t,font=font,fill=(240,225,190))
for ri,(lab_,noR,withR,cvs) in enumerate(R_):
    y=70+ri*rowh; d.text((16,y+130),lab_.replace(', ',',\n'),font=font,fill=(240,225,190),spacing=6)
    fr=Image.fromarray(withR.clip(0,255).astype(np.uint8),'RGBA'); fr=fr.resize((round(fr.width*300/fr.height),300),Image.LANCZOS); S.paste(fr,(300,y+10),fr)
    pc=P if ri==0 else dress(noR,cvs); pcs=shoulder(pc); g=pcs.resize((round(pcs.width*290/pcs.height),290),Image.LANCZOS); S.paste(g,(715,y+15),g)
    if ri==1: pc.save('/tmp/dress_ruby_epic.png')
    IM['torso']=pcs.resize(TS,Image.LANCZOS)
    for j,p_ in enumerate((idle(0),keys(ATT,.56))):
        f=frame(p_); z=f.crop((GX-120,GY-300,GX+(170 if j==0 else 330),GY+25)); S.paste(z,(1000+j*300,y+2),z)
    gs=frame(idle(0)).crop((GX-150,GY-330,GX+400,GY+30)); gs=gs.resize((round(gs.width*.42),round(gs.height*.42)),Image.LANCZOS); S.paste(gs,(1660,y+90),gs)
S.save(out,quality=92); print('ok','plate px',int(pm.sum()),'hole',round(hx),round(hy),round(hr))
