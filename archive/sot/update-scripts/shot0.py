import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080)); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/pixbypix-sot-light.html'); await pg.wait_for_timeout(2500)
        el=await pg.query_selector('#now'); await el.screenshot(path='/tmp/now.jpg',type='jpeg',quality=80); print('errors',errs); await b.close()
asyncio.run(main())
