import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080)); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/pixbypix-sot.html'); await pg.wait_for_timeout(5000)
        await pg.evaluate("document.querySelectorAll('details').forEach(d=>{if(d.contains(document.getElementById('armor-restart')))d.open=true});document.getElementById('armor-restart').scrollIntoView({block:'start'})"); await pg.wait_for_timeout(1000)
        for i in range(5):
            await pg.screenshot(path=f'/tmp/sot12_{i}.jpg',type='jpeg',quality=72); await pg.evaluate("window.scrollBy(0,1040)"); await pg.wait_for_timeout(500)
        await pg.evaluate("document.getElementById('now').scrollIntoView({block:'start'})"); await pg.wait_for_timeout(500); await pg.screenshot(path='/tmp/sot12_now.jpg',type='jpeg',quality=72)
        print('errors',errs, await pg.evaluate("document.body.innerText.match(/버전 \\d+\\.\\d+ · 최종 수정 [\\d-]+/)[0]")); await b.close()
asyncio.run(main())
