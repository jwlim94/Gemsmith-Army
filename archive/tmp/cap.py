import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
tag=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080)); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_timeout(900)
        S=[(0,0),(0,6),(0,1),(0,4),(0,3),(1,0)]
        for i,(t,g) in enumerate(S):
            await pg.evaluate(f'window.__t.fill({t},{g})'); await pg.wait_for_timeout(5200)
            await pg.screenshot(path=f'/tmp/c_{tag}_{i}.jpg',type='jpeg',quality=90,clip=dict(x=700,y=200,width=520,height=640))
        print('errors',errs); await b.close()
asyncio.run(main())
