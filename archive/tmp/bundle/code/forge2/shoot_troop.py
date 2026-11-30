"""세공 화면의 움직이는 병사 미리보기 확인. 검에 보석을 끼운 뒤 갑옷으로 넘어가 끼우고, 동작의 여러 순간을 찍는다. 쓰는 법: python3 shoot_troop.py <출력.jpg> [gif 출력]"""
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]; GIF=sys.argv[2] if len(sys.argv)>2 else None; F_=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080)); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_function('window.__t',timeout=60000); await pg.wait_for_timeout(2500)
        # 시각을 정해서 찍기 위해 병사의 시계를 바꿔 끼움
        await pg.evaluate("window.__troopT=null;const _tp=troopPose;troopPose=s=>_tp(window.__troopT==null?s:window.__troopT);")
        shots=[]
        async def snap(label,t,full=False):
            await pg.evaluate(f"window.__troopT={t}"); await pg.wait_for_timeout(220)
            f=f'/tmp/tr_{len(shots)}.jpg'; await pg.screenshot(path=f,type='jpeg',quality=92,clip=dict(x=40,y=130,width=1340,height=770) if not full else None); shots.append((label,f))
        await snap('처음: 빈 화살촉 검, 기본 옷',0)
        await pg.evaluate("window.__t.fill([3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],null)"); await pg.wait_for_timeout(5200)
        await snap('화살촉 검에 전설 보석: 대기',.4); await snap('걷기',3.2); await snap('공격: 들어 올림',6.4+.3*1.6); await snap('공격: 내려침',6.4+.40*1.6)
        await pg.evaluate("window.__t.frame('scale')"); await pg.wait_for_timeout(2500); await snap('비늘 갑옷으로 넘어감(빈 갑옷, 검은 그대로)',.4)
        await pg.evaluate("window.__t.fill([2,2,2,2,2,2,2,2,2,2,2],6)"); await pg.wait_for_timeout(5200); await snap('비늘 갑옷에 사파이어 영웅',.4); await snap('공격: 내려침',6.4+.40*1.6)
        await pg.evaluate("window.__t.frame('dagger')"); await pg.wait_for_timeout(2500); await pg.evaluate("window.__t.fill([1,1,1,1,1,1],0)"); await pg.wait_for_timeout(5200); await snap('단검으로 넘어감(갑옷은 그대로)',.4)
        await pg.screenshot(path=out.replace('.jpg','_full.jpg'),type='jpeg',quality=86)
        if GIF:
            fr=[]
            await pg.evaluate("window.__t.frame('crown')"); await pg.wait_for_timeout(2500); await pg.evaluate("window.__t.fill([2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],1)"); await pg.wait_for_timeout(5200)
            for i in range(104):
                await pg.evaluate(f"window.__troopT={i*.1}"); await pg.wait_for_timeout(60); f=f'/tmp/trg_{i}.png'; await pg.screenshot(path=f,clip=dict(x=520,y=590,width=560,height=400)); fr.append(Image.open(f).convert('RGB').resize((448,320),Image.LANCZOS))
            fr[0].save(GIF,save_all=True,append_images=fr[1:],duration=100,loop=0)
        print('errors',errs); await b.close()
    w,h=640,368; n=len(shots); s=Image.new('RGB',(w*3,(h+40)*((n+2)//3)),(30,24,40)); d=ImageDraw.Draw(s)
    for i,(l,p_) in enumerate(shots):
        x,y=(i%3)*w,(i//3)*(h+40); s.paste(Image.open(p_).resize((w,h),Image.LANCZOS),(x,y+40)); d.text((x+w//2,y+6),l,font=F_(22),fill=(255,236,200),anchor='mt')
    s.save(out,quality=90)
asyncio.run(main())
