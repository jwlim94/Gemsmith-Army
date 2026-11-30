import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1280,height=720)); errs=[]
        pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_timeout(900)
        await pg.screenshot(path='/tmp/f0.jpg',type='jpeg',quality=85)
        for k,i in ((0,0),(1,1),(9,4),(20,10),(30,12)): await pg.evaluate(f'window.__t.place({k},{i})'); await pg.wait_for_timeout(80)
        await pg.wait_for_timeout(250); await pg.screenshot(path='/tmp/f1.jpg',type='jpeg',quality=85)
        await pg.evaluate('window.__t.auto()'); await pg.wait_for_timeout(2600); await pg.screenshot(path='/tmp/f2.jpg',type='jpeg',quality=85)
        await pg.wait_for_timeout(1500); await pg.screenshot(path='/tmp/f3.jpg',type='jpeg',quality=85)
        print('n',await pg.evaluate('window.__t.n()'),'done',await pg.evaluate('window.__t.done()'),'errors',[e for e in errs if 'TUNNEL' not in e]); await b.close()
asyncio.run(main())
