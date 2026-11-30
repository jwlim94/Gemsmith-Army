import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080)); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/pixbypix-sot.html'); await pg.wait_for_timeout(4000)
        await pg.evaluate("document.querySelectorAll('details').forEach(d=>{if(d.contains(document.getElementById('sword-final-lineup')))d.open=true});document.getElementById('sword-final-lineup').scrollIntoView({block:'start'})"); await pg.wait_for_timeout(800)
        await pg.screenshot(path='/tmp/sot_a.jpg',type='jpeg',quality=80)
        await pg.evaluate("window.scrollBy(0,1250)"); await pg.wait_for_timeout(500); await pg.screenshot(path='/tmp/sot_b.jpg',type='jpeg',quality=80)
        await pg.evaluate("[...document.querySelectorAll('h4')].find(h=>h.textContent.startsWith('톱니 대검')).scrollIntoView({block:'start'})"); await pg.wait_for_timeout(500); await pg.screenshot(path='/tmp/sot_c.jpg',type='jpeg',quality=80)
        print('errors',errs, await pg.evaluate("document.body.innerText.match(/버전 \\d+\\.\\d+ · 최종 수정 [\\d-]+/)[0]")); await b.close()
asyncio.run(main())
