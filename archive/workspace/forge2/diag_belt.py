"""허리띠 보석 갑옷 점검: 정면 허리띠와 병사 갑옷 조각을 장면별로 떼어 크게 본다(등급 구분, 색 섞임, 옆모습으로 옮겨진 모습). 쓰는 법: python3 diag_belt.py <out.jpg> [frame=legend]"""
import asyncio, sys, base64, io
from playwright.async_api import async_playwright
from PIL import Image
FRAME=sys.argv[2] if len(sys.argv)>2 else 'legend'
SC=[('일반 루비','[0,0,0,0,0,0,0]','[0,0,0,0,0,0,0]'),('희귀 루비','[1,1,1,1,1,1,1]','[0,0,0,0,0,0,0]'),('영웅 루비','[2,2,2,2,2,2,2]','[0,0,0,0,0,0,0]'),('전설 루비','[3,3,3,3,3,3,3]','[0,0,0,0,0,0,0]'),
    ('영웅: 루비 3 + 사파이어 4','[2,2,2,2,2,2,2]','[0,0,0,6,6,6,6]'),('영웅: 일곱 색','[2,2,2,2,2,2,2]','[0,5,1,4,7,6,2]'),('루비: 일반→전설','[0,0,1,1,2,3,3]','[0,0,0,0,0,0,0]'),('빈 칸 섞임','[2,-1,2,-1,3,-1,3]','[0,0,6,0,4,0,1]')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]; pg=await b.new_page(viewport=dict(width=1920,height=1080)); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/forge2/pixbypix-forge.html'); await pg.wait_for_function('window.__t',timeout=90000); await pg.wait_for_timeout(2500)
        await pg.evaluate(f"window.__t.frame('{FRAME}')"); await pg.wait_for_timeout(2500); rows=[]
        bb=await pg.evaluate("(()=>{const r=F.art.regions[0].b,k=F.w/F.art.w;return [r[0]*k,r[1]*k,r[2]*k,r[3]*k,F.w,F.h]})()")
        for name,ts,gs in SC:
            await pg.evaluate(f"(()=>{{const ts={ts},gs={gs};for(let i=0;i<F.n;i++)assign[i]=ts[i]<0?null:{{g:GEMS[gs[i]],t:ts[i]}};renderArt(F,assign);}})()"); await pg.wait_for_timeout(200)
            f=await pg.evaluate("F.cv.toDataURL('image/png')"); w=await pg.evaluate("F.wear.tmp.toDataURL('image/png')")
            fi=Image.open(io.BytesIO(base64.b64decode(f.split(',')[1]))).convert('RGBA'); wi=Image.open(io.BytesIO(base64.b64decode(w.split(',')[1]))).convert('RGBA')
            x0,y0,x1,y1=bb[:4]; pad=(y1-y0)*.5; fc=fi.crop((int(x0-pad),int(y0-pad),int(x1+pad),int(y1+pad)))
            rows.append((fc,wi))
        H=260; W1=1400; W2=round(H*rows[0][1].width/rows[0][1].height); c=Image.new('RGB',(W1+W2+60,(H+16)*len(rows)),(46,40,70))
        for i,(fc,wi) in enumerate(rows):
            fc=fc.resize((W1,round(W1*fc.height/fc.width)),Image.LANCZOS); wi2=wi.resize((W2,H),Image.LANCZOS)
            c.paste(fc,(10,i*(H+16)+(H-fc.height)//2),fc); c.paste(wi2,(W1+40,i*(H+16)),wi2)
        c.save(sys.argv[1],quality=92); print('bbox',bb,'errors',errs); await b.close()
asyncio.run(main())
