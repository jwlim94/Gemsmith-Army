"""세공 화면에서 갑옷의 전설 장면만 찍는다: 루비 전설, 보석 섞은 전설, 왼쪽만 전설, 보석 섞은 영웅(비교). 쓰는 법: python3 shoot_armor_legend.py <id> <칸 수> <출력.jpg>"""
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw, ImageFont
sid,n,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
F_=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1)
S=[('루비 전설',[3]*n,0),('보석 섞음, 전설',[3]*n,None),('왼쪽만 전설, 나머지 희귀',[3 if i in (0,1,4,5,8) else 1 for i in range(n)],None),('보석 섞음, 영웅 (비교)',[2]*n,None)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080)); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_function('window.__t',timeout=60000); await pg.evaluate(f"window.__t.frame('{sid}')"); await pg.wait_for_timeout(2500); shots=[]
        for i,(l,t,g) in enumerate(S):
            await pg.evaluate(f'window.__t.fill({t},{"null" if g is None else g})'); await pg.wait_for_timeout(5600)
            f=f'/tmp/sl_{sid}_{i}.jpg'; await pg.screenshot(path=f,type='jpeg',quality=92,clip=dict(x=660,y=230,width=720,height=600)); shots.append(f)
        print(sid,'errors',errs); await b.close()
    w,h=480,400; s=Image.new('RGB',(w*4,h+46),(30,24,40)); d=ImageDraw.Draw(s)
    for i,(p_,(l,_,_)) in enumerate(zip(shots,S)):
        s.paste(Image.open(p_).resize((w,h),Image.LANCZOS),(i*w,46)); d.text((i*w+w//2,8),l,font=F_(24),fill=(255,236,200),anchor='mt')
    s.save(out,quality=90)
asyncio.run(main())
