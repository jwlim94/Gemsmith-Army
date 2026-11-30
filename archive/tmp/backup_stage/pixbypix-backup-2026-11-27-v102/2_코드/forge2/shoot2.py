import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1280,height=720)); errs=[]
        pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_timeout(900)
        shots=[('r0',0,0),('r1',1,0),('r2',2,0),('r3',3,0),('m1',1,None),('m3',3,None),('e2',2,4),('s3',3,6)]
        for n,t,g in shots:
            await pg.evaluate(f'window.__t.fill({t},{"null" if g is None else g})'); await pg.wait_for_timeout(1900)
            await pg.screenshot(path=f'/tmp/c_{n}.jpg',type='jpeg',quality=88,clip=dict(x=392,y=58,width=500,height=548))
        await pg.screenshot(path='/tmp/c_full.jpg',type='jpeg',quality=85)
        print('errors',[e for e in errs if 'TUNNEL' not in e]); await b.close()
asyncio.run(main())
