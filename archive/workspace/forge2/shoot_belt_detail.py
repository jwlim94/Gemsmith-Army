"""허리띠 보석을 가까이에서 확인(1920, 2배 선명도): 등급 네 가지(루비), 두 색 반반, 일곱 색, 등급 섞기. 각 경우의 세공 화면 허리띠와 병사 크게 보기를 한 줄씩. 쓰는 법: python3 shoot_belt_detail.py <out.jpg>"""
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image
CASES=[('일반 루비',[(0,0)]*7),('희귀 루비',[(0,1)]*7),('영웅 루비',[(0,2)]*7),('전설 루비',[(0,3)]*7),
       ('루비 3 + 사파이어 4 (영웅)',[(0,2)]*3+[(6,2)]*4),('일곱 색 (영웅)',[(i,2) for i in (0,5,1,4,7,6,2)]),('루비: 일반→전설',[(0,0),(0,0),(0,1),(0,1),(0,2),(0,3),(0,3)])]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]; cx=await b.new_context(viewport=dict(width=1920,height=1080),device_scale_factor=2); pg=await cx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_function('window.__t',timeout=90000); await pg.wait_for_timeout(2500)
        await pg.evaluate("window.__troopT=null;const _tp=troopPose;troopPose=s=>_tp(window.__troopT==null?s:window.__troopT);window.__troopT=.4")
        await pg.evaluate("window.__t.frame('short')"); await pg.wait_for_timeout(2500); ns=await pg.evaluate("F.n"); await pg.evaluate(f"window.__t.fill(Array({ns}).fill(2),4)"); await pg.wait_for_timeout(5200)
        await pg.evaluate("window.__t.frame('legend')"); await pg.wait_for_timeout(2500); rows=[]; await pg.add_style_tag(content='#fx{visibility:hidden}#banner{visibility:hidden}')   # 완성 축하 반짝이와 글자는 가림(재질만 보려고)
        for name,cells in CASES:
            await pg.evaluate("document.querySelector('#stage').classList.remove('tz');TZOOM=false;document.querySelector('#clear').click()"); await pg.wait_for_timeout(500)
            await pg.evaluate("(cs)=>{const tt=cs.map(c=>c[1]);fillTier(tt);cs.forEach((c,i)=>{assign[i]={g:GEMS[c[0]],t:c[1]};});renderArt(F,assign);}",cells)
            await pg.wait_for_timeout(5600); await pg.evaluate("(cs)=>{cs.forEach((c,i)=>{assign[i]={g:GEMS[c[0]],t:c[1]};});renderArt(F,assign);}",cells); await pg.wait_for_timeout(700)
            await pg.screenshot(path='/tmp/_a.png',clip=dict(x=770,y=560,width=620,height=250)); a=Image.open('/tmp/_a.png').convert('RGB')
            await pg.evaluate("TZOOM=true;document.querySelector('#stage').classList.add('tz')"); await pg.wait_for_timeout(900)
            await pg.screenshot(path='/tmp/_b.png',clip=dict(x=690,y=560,width=330,height=250)); s1=Image.open('/tmp/_b.png').convert('RGB')
            await pg.evaluate("window.__troopT=6.4+.40*1.6"); await pg.wait_for_timeout(400); await pg.screenshot(path='/tmp/_c.png',clip=dict(x=690,y=560,width=330,height=250)); s2=Image.open('/tmp/_c.png').convert('RGB'); await pg.evaluate("window.__troopT=.4")
            rows.append((a,s1,s2)); print(name)
        w=sum(i.width for i in rows[0])+20; h=rows[0][0].height; c=Image.new('RGB',(w,(h+10)*len(rows)),(24,18,40))
        for r,row in enumerate(rows):
            x=0
            for im in row: c.paste(im,(x,r*(h+10))); x+=im.width+10
        c.save(sys.argv[1],quality=90); print(c.size,'errors',errs); await b.close()
asyncio.run(main())
