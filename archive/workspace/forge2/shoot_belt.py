"""허리띠만 보석인 전설 갑옷 확인(1920): 여섯 장면(빈 틀, 일반 루비, 희귀 에메랄드, 영웅 사파이어, 전설 루비, 전설 섞음)과 병사 크게 보기 여섯 장면. 쓰는 법: python3 shoot_belt.py <여섯 장면.jpg> <병사.jpg>"""
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]; pg=await b.new_page(viewport=dict(width=1920,height=1080)); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_function('window.__t',timeout=90000); await pg.wait_for_timeout(2500)
        await pg.evaluate("window.__troopT=null;const _tp=troopPose;troopPose=s=>_tp(window.__troopT==null?s:window.__troopT);window.__troopT=.4")
        await pg.evaluate("window.__t.frame('short')"); await pg.wait_for_timeout(2500); ns=await pg.evaluate("F.n"); await pg.evaluate(f"window.__t.fill(Array({ns}).fill(2),4)"); await pg.wait_for_timeout(5200)   # 병사가 드는 검은 작은 것으로(갑옷이 가려지지 않게): 단검보다 긴 짧은 검, 영웅 에메랄드
        await pg.evaluate("window.__t.frame('legend')"); await pg.wait_for_timeout(2500); n=await pg.evaluate("F.n"); print('cells',n); fr=[]; so=[]
        async def sh(lst,clip,t=.4):
            await pg.evaluate(f"window.__troopT={t}"); await pg.wait_for_timeout(300); await pg.screenshot(path='/tmp/_q.png',clip=clip); lst.append(Image.open('/tmp/_q.png').convert('RGB'))
        A=dict(x=540,y=110,width=960,height=800); Z=dict(x=640,y=390,width=520,height=440)
        await sh(fr,A)
        for t,g in ((0,0),(1,4),(2,6),(3,0),(3,None)):
            await pg.evaluate("document.querySelector('#clear').click()"); await pg.wait_for_timeout(500); await pg.evaluate(f"window.__t.fill(Array({n}).fill({t}),{'null' if g is None else g})"); await pg.wait_for_timeout(5600); await sh(fr,A)
        await pg.screenshot(path='/tmp/v/belt_full.jpg',type='jpeg',quality=90)
        await pg.click('#tzb'); await pg.wait_for_timeout(700)
        await pg.evaluate("document.querySelector('#clear').click()"); await pg.wait_for_timeout(600); await sh(so,Z)
        for t,g in ((3,0),(2,6),(3,None)):
            await pg.evaluate("document.querySelector('#clear').click()"); await pg.wait_for_timeout(500); await pg.evaluate(f"window.__t.fill(Array({n}).fill({t}),{'null' if g is None else g})"); await pg.wait_for_timeout(5600); await sh(so,Z)
        await sh(so,Z,3.2); await sh(so,Z,6.4+.40*1.6)
        for lst,o,(w,h) in ((fr,sys.argv[1],(960,800)),(so,sys.argv[2],(520,440))):
            c=Image.new('RGB',(w*3,h*2)); [c.paste(im,((i%3)*w,(i//3)*h)) for i,im in enumerate(lst)]; c.save(o,quality=90)
        print('errors',errs); await b.close()
asyncio.run(main())
