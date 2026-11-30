"""보석 위에 빈 틀의 굴곡을 되살리는 정도(RELIEF)를 0 과 지금 값으로 나란히 찍는다. 쓰는 법: python3 shoot_relief.py out.jpg id:칸수 [id:칸수 ...] [--tier 2]"""
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw, ImageFont
args=sys.argv[2:]; tier=int(args[args.index('--tier')+1]) if '--tier' in args else 2; sw=[a.split(':') for a in args if ':' in a]; out=sys.argv[1]
F_=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080)); await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_function('window.__t',timeout=60000); S=[]
        for sid,n in sw:
            await pg.evaluate(f"window.__t.frame('{sid}')"); await pg.wait_for_timeout(1500)
            for v in ('0','null'):
                await pg.evaluate(f"window.__t.relief({v}==null?.75:{v})"); await pg.evaluate(f"window.__t.fill({[tier]*int(n)},0)"); await pg.wait_for_timeout(5200)
                f=f'/tmp/rl_{sid}_{v}.jpg'; await pg.screenshot(path=f,type='jpeg',quality=92,clip=dict(x=740,y=195,width=440,height=630)); S.append(f)
        await b.close()
    w,h=330,472; o=Image.new('RGB',(w*len(sw),(h+40)*2),(30,24,40)); d=ImageDraw.Draw(o)
    for i,f in enumerate(S):
        x,y=(i//2)*w,(i%2)*(h+40); o.paste(Image.open(f).resize((w,h),Image.LANCZOS),(x,y+40))
        if i//2==0: d.text((8,y+6),'굴곡 없음 (지금까지)' if i%2==0 else '굴곡 살림',font=F_(22),fill=(255,236,200))
    o.save(out,quality=90)
asyncio.run(main())
