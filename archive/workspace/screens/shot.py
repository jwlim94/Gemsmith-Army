import asyncio, sys
from playwright.async_api import async_playwright
async def main(name, w=1600, h=1000, clip=None, out=None):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width':w,'height':h})
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(f'file:///home/claude/screens/{name}.html'); await pg.wait_for_timeout(1200)
        await pg.screenshot(path=out or f'{name}.png', clip=clip)
        print('errs', errs); await b.close()
if __name__=='__main__':
    a=sys.argv
    clip=None
    if len(a)>2: x,y,w,h=map(int,a[2].split(',')); clip={'x':x,'y':y,'width':w,'height':h}
    asyncio.run(main(a[1], clip=clip, out=a[3] if len(a)>3 else None))
