import asyncio,sys
from playwright.async_api import async_playwright
tag=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080),device_scale_factor=2); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_timeout(1200)
        for i,(t,g) in enumerate([(1,0),(2,0),(3,0),(2,6)]):
            await pg.evaluate(f'window.__t.fill({t},{g})'); await pg.wait_for_timeout(5600)
            await pg.screenshot(path=f'/tmp/h_{tag}_{i}.png',clip=dict(x=760,y=230,width=400,height=560))
        print(tag,'errors',errs); await b.close()
asyncio.run(main())
