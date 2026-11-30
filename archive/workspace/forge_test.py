import asyncio,base64,io
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1300,'height':800}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge/index.html'); await pg.wait_for_timeout(600)
        ims=[]
        async def grab():
            await pg.wait_for_timeout(250); d=await pg.evaluate("document.getElementById('sword').toDataURL()"); ims.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA'))
        await grab()  # default mixed long sword
        await pg.click('#frames button:nth-child(2)')
        for t in range(1,5):
            await pg.click(f'#tiers button:nth-child({t})'); await pg.click('#gems .gem:nth-of-type(1)'); await pg.click('#fill'); await pg.keyboard.press('Escape'); await grab()
        await pg.click('#frames button:nth-child(3)')
        for t in (2,3,4):
            await pg.click(f'#tiers button:nth-child({t})'); await pg.click('#gems .gem:nth-of-type(7)'); await pg.click('#fill'); await pg.keyboard.press('Escape'); await grab()
        # mixed knight: top half emerald legend
        await pg.click('#tiers button:nth-child(4)'); await pg.click('#gems .gem:nth-of-type(5)')
        cells=await pg.query_selector_all('.cell')
        for i in (0,1,5,6): 
            cells=await pg.query_selector_all('.cell'); await cells[i].click()
        await pg.click('#tiers button:nth-child(1)'); await pg.click('#gems .gem:nth-of-type(6)')
        for i in (4,9,3,8):
            cells=await pg.query_selector_all('.cell'); await cells[i].click()
        await grab(); await pg.click('#rand'); await grab()
        out=Image.new('RGB',(460*5,560*2),(31,21,18))
        for i,im in enumerate(ims[:10]): out.paste(im,((i%5)*460,(i//5)*560),im)
        out.resize((1380,672)).save('/home/claude/sword_tiers.png'); print(errs); await b.close()
asyncio.run(main())
