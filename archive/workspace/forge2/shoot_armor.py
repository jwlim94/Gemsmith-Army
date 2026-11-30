"""세공 화면에서 갑옷 하나를 여덟 장면으로 찍는다. 쓰는 법: python3 shoot_armor.py <id> <칸 수> <출력.jpg>"""
import asyncio, sys, random
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw, ImageFont
sid,n,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; random.seed(5)
F_=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',z,index=1)
S=[('빈 틀',None,None),('일반',[0]*n,0),('희귀',[1]*n,0),('영웅',[2]*n,0),('전설',[3]*n,0),('왼쪽만 전설, 나머지 희귀',[3 if i in ((0,1,4,5,8) if n==11 else range(0,n,2)) else 1 for i in range(n)],0),('등급 섞음',[random.choice([0,1,2,3]) for _ in range(n)],6),('보석 섞음, 영웅',[2]*n,None)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1920,height=1080)); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_function('window.__t',timeout=60000); await pg.evaluate(f"window.__t.frame('{sid}')"); await pg.wait_for_timeout(2500); shots=[]
        for i,(l,t,g) in enumerate(S):
            if t is not None: await pg.evaluate(f'window.__t.fill({t},{"null" if g is None else g})'); await pg.wait_for_timeout(5200)
            f=f'/tmp/ss_{sid}_{i}.jpg'; await pg.screenshot(path=f,type='jpeg',quality=92,clip=dict(x=660,y=230,width=720,height=600)); shots.append(f)
            if i in (0,7): await pg.screenshot(path=out.replace('.jpg','_fullscreen%d.jpg'%i),type='jpeg',quality=86)
        print(sid,'errors',errs); await b.close()
    w,h=480,400; s=Image.new('RGB',(w*4,(h+46)*2),(30,24,40)); d=ImageDraw.Draw(s)
    for i,(p_,(l,_,_)) in enumerate(zip(shots,S)):
        x,y=(i%4)*w,(i//4)*(h+46); s.paste(Image.open(p_).resize((w,h),Image.LANCZOS),(x,y+46)); d.text((x+w//2,y+8),l,font=F_(24),fill=(255,236,200),anchor='mt')
    s.save(out,quality=88)
asyncio.run(main())
