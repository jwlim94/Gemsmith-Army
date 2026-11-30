"""전설 갑옷을 대장간에서 확인(1920)하고, 휴대폰 화면(가로 844x390, 세로 390x844: 무대가 90도 돌아감)에서 터치로 보석이 끼워지는지 본다. 쓰는 법: python3 shoot_legend.py <출력 머리말>"""
import asyncio, sys
from playwright.async_api import async_playwright
out=sys.argv[1]; URL=sys.argv[2] if len(sys.argv)>2 else 'file:///home/claude/forge2/pixbypix-forge.html'   # 둘째 인자: 올리는 판(forge_pub/index.html)을 확인할 때
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        pg=await b.new_page(viewport=dict(width=1920,height=1080)); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(''+URL+''); await pg.wait_for_function('window.__t',timeout=90000); await pg.wait_for_timeout(2500)
        await pg.evaluate("window.__troopT=null;const _tp=troopPose;troopPose=s=>_tp(window.__troopT==null?s:window.__troopT);window.__troopT=.4")
        await pg.evaluate("window.__t.fill(Array(22).fill(3),0)"); await pg.wait_for_timeout(5200)
        await pg.evaluate("window.__t.frame('legend')"); await pg.wait_for_timeout(2500); await pg.screenshot(path=out+'_1_empty.jpg',type='jpeg',quality=90)
        for i,(name,t,g) in enumerate([('common_ruby',0,0),('rare_emerald',1,4),('epic_sapphire',2,6),('legend_ruby',3,0),('legend_mix',3,None)]):
            await pg.evaluate("document.querySelector('#clear').click()"); await pg.wait_for_timeout(600)
            await pg.evaluate(f"window.__t.fill(Array(14).fill({t}),{'null' if g is None else g})"); await pg.wait_for_timeout(5400)
            await pg.screenshot(path=f'{out}_2_{i}_{name}.jpg',type='jpeg',quality=90)
        await pg.evaluate("window.__troopT=6.4+.40*1.6"); await pg.wait_for_timeout(300); await pg.screenshot(path=out+'_3_attack.jpg',type='jpeg',quality=90,clip=dict(x=520,y=560,width=640,height=440))
        await pg.close()
        for name,vw,vh in (('land',844,390),('port',390,844)):
            cx=await b.new_context(viewport=dict(width=vw,height=vh),device_scale_factor=3,has_touch=True,is_mobile=True); pg=await cx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(''+URL+''); await pg.wait_for_function('window.__t',timeout=90000); await pg.wait_for_timeout(2500)
            await pg.evaluate("window.__t.frame('legend')"); await pg.wait_for_timeout(2500)
            n0=await pg.evaluate("window.__t.n()")
            for k in range(5):                                       # 보관함의 보석을 손가락으로 톡 → 첫 빈 칸으로
                r=await pg.evaluate(f"(()=>{{const im=document.querySelectorAll('#inv img')[{k}*3];const r=im.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}})()")
                await pg.touchscreen.tap(r[0],r[1]); await pg.wait_for_timeout(500)
            n1=await pg.evaluate("window.__t.n()"); print(name,'placed by tap',n0,'->',n1)
            # 끌어서 놓기: 보관함 보석을 빈 칸으로
            src=await pg.evaluate("(()=>{const im=[...document.querySelectorAll('#inv img')].find(i=>i.style.visibility!='hidden'&&i.offsetParent);const r=im.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
            dst=await pg.evaluate("(()=>{const c=[...document.querySelectorAll('.cell.empty')].pop();const r=c.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,+c.dataset.i]})()")
            cdp=await cx.new_cdp_session(pg)
            async def touch(t,x,y): await cdp.send('Input.dispatchTouchEvent',dict(type=t,touchPoints=[] if t=='touchEnd' else [dict(x=x,y=y)]))
            await touch('touchStart',src[0],src[1])
            for s in range(1,9): await touch('touchMove',src[0]+(dst[0]-src[0])*s/8,src[1]+(dst[1]-src[1])*s/8); await pg.wait_for_timeout(30)
            await touch('touchEnd',0,0); await pg.wait_for_timeout(700)
            n2=await pg.evaluate("window.__t.n()"); print(name,'placed by drag',n1,'->',n2,'target cell',dst[2])
            await pg.evaluate("window.__t.fill(Array(14).fill(3),null)"); await pg.wait_for_timeout(5400)
            await pg.screenshot(path=f'{out}_4_{name}.jpg',type='jpeg',quality=88); await cx.close()
        print('errors',errs); await b.close()
asyncio.run(main())
