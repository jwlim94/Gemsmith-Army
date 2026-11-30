import asyncio
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080)); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_timeout(900)
        S=[('t0',0,0),('t1',1,0),('t2',2,0),('t3',3,0),('s3',3,6),('m3',3,None)]
        for n,t,g in S:
            await pg.evaluate(f'window.__t.fill({t},{"null" if g is None else g})'); await pg.wait_for_timeout(2300)
            await pg.screenshot(path=f'/tmp/k_{n}.jpg',type='jpeg',quality=90,clip=dict(x=600,y=90,width=720,height=780))
        print('errors',errs); await b.close()
        s=Image.new('RGB',(720*3,780*2))
        for i,(n,_,_) in enumerate(S): s.paste(Image.open(f'/tmp/k_{n}.jpg'),((i%3)*720,(i//3)*780))
        s.save('/tmp/k_all.jpg',quality=88)
asyncio.run(main())
