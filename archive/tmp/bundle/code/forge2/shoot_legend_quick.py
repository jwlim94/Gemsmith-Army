"""전설 갑옷 여섯 장면만 1920 에서 찍어 한 장으로 묶는다. 쓰는 법: python3 shoot_legend_quick.py <out.jpg>"""
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]; pg=await b.new_page(viewport=dict(width=1920,height=1080)); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_function('window.__t',timeout=90000); await pg.wait_for_timeout(2500)
        await pg.evaluate("window.__t.frame('legend')"); await pg.wait_for_timeout(2500); fr=[]
        async def sh(): await pg.screenshot(path='/tmp/_q.png',clip=dict(x=700,y=150,width=760,height=740)); fr.append(Image.open('/tmp/_q.png').convert('RGB'))
        await sh()
        for t,g in ((0,0),(1,4),(2,6),(3,0),(3,None)):
            await pg.evaluate("document.querySelector('#clear').click()"); await pg.wait_for_timeout(500); await pg.evaluate(f"window.__t.fill(Array(14).fill({t}),{'null' if g is None else g})"); await pg.wait_for_timeout(5600); await sh()
        c=Image.new('RGB',(760*3,740*2)); [c.paste(im,((i%3)*760,(i//3)*740)) for i,im in enumerate(fr)]; c.save(sys.argv[1],quality=90); print('errors',errs); await b.close()
asyncio.run(main())
