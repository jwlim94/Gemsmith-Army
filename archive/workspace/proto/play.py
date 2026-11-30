import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width':1180,'height':820})
        errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
        await pg.goto('file:///home/claude/proto/index.html')
        await pg.wait_for_timeout(400); await pg.screenshot(path='shot0.png')
        await pg.click('#startbtn')
        for i in range(3):
            for k in range(3):
                await pg.locator('.geode').nth(i).click(); await pg.wait_for_timeout(120)
        await pg.wait_for_timeout(900); await pg.screenshot(path='shot1.png')
        await pg.click('#gnext'); await pg.wait_for_timeout(200)
        async def fill():
            # place every gem into free cells
            for _ in range(12):
                st = pg.locator('.stack'); n = await st.count()
                if n == 0: break
                cells = pg.locator('.cell:has(.inner)')
                if await cells.count() == 0: break
                await st.first.click(); await cells.first.click()
        await fill(); await pg.wait_for_timeout(200); await pg.screenshot(path='shot2.png')
        await pg.click('#fback'); await pg.wait_for_timeout(200); await pg.screenshot(path='shot3.png')
        await pg.click('#tofight'); await pg.click('#spdbtn'); await pg.click('#spdbtn')
        await pg.wait_for_timeout(700); await pg.screenshot(path='shot4.png')
        await pg.wait_for_selector('#result.on', timeout=40000); await pg.wait_for_timeout(300); await pg.screenshot(path='shot5.png')
        print('result:', await pg.inner_text('#rtitle'), '|', await pg.inner_text('#rtext'))
        # continue: rewards -> map -> side1
        async def reward_and_back():
            btn = pg.locator('#rbtns button').first
            label = await btn.inner_text(); await btn.click()
            if '보상' in label:
                n = await pg.locator('.geode').count()
                for i in range(n):
                    for k in range(3):
                        await pg.locator('.geode').nth(i).click(); await pg.wait_for_timeout(60)
                await pg.wait_for_timeout(1100); await pg.click('#gnext')
            await pg.wait_for_timeout(200)
        async def fight(fid, refill=True):
            await pg.evaluate("(id)=>{G.sel=id;renderMap();}", fid)
            if refill:
                await pg.click('#toforge')
                for si in range(await pg.locator('#stabs button').count()):
                    await pg.locator('#stabs button').nth(si).click()
                    for ei in range(await pg.locator('#etabs button').count()):
                        await pg.locator('#etabs button').nth(ei).click(); await fill()
                await pg.click('#fback')
                await pg.evaluate("(id)=>{G.sel=id;renderMap();}", fid)
            await pg.click('#tofight')
            await pg.wait_for_selector('#result.on', timeout=60000); await pg.wait_for_timeout(200)
            r = await pg.inner_text('#rtitle'); print(fid, r, '|', await pg.inner_text('#rtext'))
            return r
        await reward_and_back()
        for fid in ['side1','r1','r2','rb','d1','db']:
            r = await fight(fid)
            if fid in ('r2','d1'): await pg.screenshot(path=f'shot_{fid}.png')
            if r == '승리': await reward_and_back()
            else:
                await pg.locator('#rbtns button').nth(2).click(); await pg.wait_for_timeout(200)
        await pg.screenshot(path='shot9.png')
        await pg.click('#toforge'); await pg.wait_for_timeout(200); await pg.screenshot(path='shot10.png')
        print('errors:', errs)
        await b.close()
asyncio.run(main())
