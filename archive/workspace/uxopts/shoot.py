import asyncio, sys, os
FT=int(os.environ.get('FT','3'))
from playwright.async_api import async_playwright

async def main(keys):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for k in keys:
            pg = await b.new_page(viewport=dict(width=1280, height=720))
            errs = []
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(f'file:///home/claude/uxopts/pixbypix-ui-{k}.html')
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'/tmp/s_{k}_0.jpg', type='jpeg', quality=80)
            await pg.evaluate(f'window.__t.force({FT})'); await pg.wait_for_timeout(700)
            await pg.evaluate('window.__t.hit()'); await pg.wait_for_timeout(150)
            await pg.evaluate('window.__t.hit()'); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'/tmp/s_{k}_1.jpg', type='jpeg', quality=80)
            await pg.evaluate('window.__t.hit()'); await pg.wait_for_timeout(1500); await pg.screenshot(path=f'/tmp/s_{k}_m1.jpg', type='jpeg', quality=80); await pg.wait_for_timeout(1500); await pg.screenshot(path=f'/tmp/s_{k}_m2.jpg', type='jpeg', quality=80); await pg.wait_for_timeout(1800)
            await pg.screenshot(path=f'/tmp/s_{k}_2.jpg', type='jpeg', quality=80)
            await pg.wait_for_timeout(2600)
            await pg.screenshot(path=f'/tmp/s_{k}_3.jpg', type='jpeg', quality=80)
            await pg.evaluate('window.__t.next()'); await pg.wait_for_timeout(400)
            await pg.evaluate('window.__t.merge()'); await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'/tmp/s_{k}_4.jpg', type='jpeg', quality=80)
            await pg.wait_for_timeout(2600)
            await pg.screenshot(path=f'/tmp/s_{k}_5.jpg', type='jpeg', quality=80)
            print(k, 'state', await pg.evaluate('window.__t.st()'), 'errors', errs)
            await pg.close()
        await b.close()

asyncio.run(main(sys.argv[1:] or ['a', 'b', 'c']))
