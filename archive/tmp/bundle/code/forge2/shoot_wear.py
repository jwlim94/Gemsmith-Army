"""세공 화면의 '병사가 입은 모습'을 확인: 갑옷마다 전체 화면 몇 장을 찍어 한 장으로. 쓰는 법: python3 shoot_wear.py <출력.jpg>"""
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]; F_=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1)
S=[('cloth','천 갑옷: 보석 없음',None,None),('cloth','천 갑옷: 루비 희귀',[1]*4,0),('cloth','천 갑옷: 보석 섞음, 전설',[3]*4,None),('scale','비늘 갑옷: 보석 없음',None,None),('scale','비늘 갑옷: 사파이어 영웅',[2]*11,6),('scale','비늘 갑옷: 보석 섞음, 전설',[3]*11,None)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080)); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_function('window.__t',timeout=60000); shots=[]; cur=None
        for i,(sid,l,t,g) in enumerate(S):
            if t is None: await pg.evaluate(f"window.__t.frame('{sid}')"); await pg.wait_for_timeout(2500)
            else: await pg.evaluate(f'window.__t.fill({t},{"null" if g is None else g})'); await pg.wait_for_timeout(5200)
            f=f'/tmp/sw_{i}.jpg'; await pg.screenshot(path=f,type='jpeg',quality=90,clip=dict(x=40,y=130,width=1340,height=770)); shots.append(f)
            if i in (2,5): await pg.screenshot(path=out.replace('.jpg','_full%d.jpg'%i),type='jpeg',quality=86)
        print('errors',errs); await b.close()
    w,h=640,368; s=Image.new('RGB',(w*3,(h+40)*2),(30,24,40)); d=ImageDraw.Draw(s)
    for i,(p_,(_,l,_,_)) in enumerate(zip(shots,S)):
        x,y=(i%3)*w,(i//3)*(h+40); s.paste(Image.open(p_).resize((w,h),Image.LANCZOS),(x,y+40)); d.text((x+w//2,y+6),l,font=F_(22),fill=(255,236,200),anchor='mt')
    s.save(out,quality=90)
asyncio.run(main())
