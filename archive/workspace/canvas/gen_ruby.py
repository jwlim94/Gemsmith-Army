def mix(c,t,k):
    c=c.lstrip('#'); t=t.lstrip('#')
    a=[int(c[i:i+2],16) for i in (0,2,4)]; b=[int(t[i:i+2],16) for i in (0,2,4)]
    return '#%02x%02x%02x'%tuple(round(x+(y-x)*k) for x,y in zip(a,b))
O=[(16,4),(84,4),(96,16),(96,84),(84,96),(16,96),(4,84),(4,16)]
T=[(36,30),(64,30),(70,36),(70,64),(64,70),(36,70),(30,64),(30,36)]
B=[(14,0),(86,0),(100,14),(100,86),(86,100),(14,100),(0,86),(0,14)]
def P(pts): return ' '.join(f'{x},{y}' for x,y in pts)
TIERS={
 'common':dict(f=['#9c4450','#8f3a46','#84333f','#762c38','#6c2733','#5e202b','#551c26','#47161f'],table='#7d2f3b',bz=('#1c1718','#3a3233'),edge=0,glint=0,hi=.06,fine=False,aura=0,name='일반 루비'),
 'rare':dict(f=['#ff7d8a','#f24a5e','#e02f49','#c81f3c','#b01834','#92102a','#7f0c24','#63081b'],table='#d92643',bz=('#4c535e','#cfd8e2'),edge=.2,glint=.55,hi=.22,fine=False,aura=.22,name='희귀 루비'),
 'hero':dict(f=['#ffa0a8','#ff5a6e','#f02645','#d61236','#b80c2e','#900624','#78041d','#560214'],table='#e8163c',bz=('#7a5510','#f2cb5e'),edge=.3,glint=.75,hi=.3,fine=True,aura=.5,name='영웅 루비'),
 'legend':dict(f=['#ffe0e2','#ff7a8a','#ff3050','#e8103a','#c40830','#980426','#7c021e','#540014'],table='#f51a42',bz=('#9a6c08','#ffe795'),edge=.42,glint=.95,hi=.42,fine=True,aura=.8,name='전설 루비'),
}
STAR='M50 0 L58 42 L100 50 L58 58 L50 100 L42 58 L0 50 L42 42Z'
def star(x,y,s,cls,col='#fff6d8'):
    return f'<svg class="tw {cls}" viewBox="0 0 100 100" aria-hidden="true" style="position:absolute;left:{x}%;top:{y}%;width:{s}%;height:{s}%"><path d="{STAR}" fill="{col}"></path></svg>'
def gem(tier,size,label=True):
    t=TIERS[tier]; f=t['f']; tl,tp,lf,tr,bl,rt,bt,br=f
    st=f' stroke="rgba(255,255,255,{t["edge"]})" stroke-width="0.7" stroke-linejoin="round"' if t['edge'] else ''
    pol=[]
    pol.append(f'<polygon points="{P(B)}" fill="{t["bz"][0]}"></polygon>')
    pol.append(f'<polygon points="{P([(0,86),(0,14),(14,0),(86,0),(84,4),(16,4),(4,16),(4,84)])}" fill="{t["bz"][1]}"></polygon>')
    pol.append(f'<polygon points="{P(O)}" fill="{t["table"]}"></polygon>')
    corners=[((O[7],O[0],T[0],T[7]),tl),((O[1],O[2],T[2],T[1]),tr),((O[5],O[6],T[6],T[5]),bl),((O[3],O[4],T[4],T[3]),br)]
    mains=[((O[0],O[1],T[1],T[0]),tp,(50,4),.2),((O[6],O[7],T[7],T[6]),lf,(4,50),.14),((O[2],O[3],T[3],T[2]),rt,(96,50),.1),((O[4],O[5],T[5],T[4]),bt,(50,96),.08)]
    for pts,c in corners: pol.append(f'<polygon points="{P(pts)}" fill="{c}"{st}></polygon>')
    for (a,b,c2,d),c,m,k in mains:
        if t['fine']:
            pol.append(f'<polygon points="{P([a,m,d])}" fill="{c}"{st}></polygon>')
            pol.append(f'<polygon points="{P([m,b,c2])}" fill="{mix(c,"#000000",.12)}"{st}></polygon>')
            pol.append(f'<polygon points="{P([m,c2,d])}" fill="{mix(c,"#ffffff",k)}"{st}></polygon>')
        else:
            pol.append(f'<polygon points="{P([a,b,c2,d])}" fill="{c}"{st}></polygon>')
    pol.append(f'<polygon points="{P(T)}" fill="{t["table"]}"{st}></polygon>')
    if tier!='common':
        op={'rare':.10,'hero':.16,'legend':.26}[tier]
        pol.append(f'<polygon points="50,34 66,50 50,66 34,50" fill="#ffffff" opacity="{op}"></polygon>')
        pol.append(f'<polygon points="35,33 51,33 40,45 33,45" fill="#ffffff" opacity="{t["glint"]}"></polygon>')
    if tier=='legend':
        pol.append('<polygon points="58,62 66,62 66,54" fill="#ffffff" opacity="0.6"></polygon>')
        for x,y in [(15,2),(85,2),(98,15),(98,85),(85,98),(15,98),(2,85),(2,15)]:
            pol.append(f'<rect x="{x-2}" y="{y-2}" width="4" height="4" fill="#fffbe6" transform="rotate(45 {x} {y})"></rect>')
    if tier=='common':
        for pts in ['40,52 46,50 48,56 42,58','58,40 63,42 60,47','22,70 27,72 24,77','72,22 77,20 78,26']:
            pol.append(f'<polygon points="{pts}" fill="#3d121a" opacity="0.55"></polygon>')
    aria=f'role="img" aria-label="{t["name"]} 블록"' if label else 'aria-hidden="true"'
    out=[f'<div class="g" style="width:{size}px;height:{size}px">']
    if tier=='legend': out.append('<div class="rays"></div>')
    if t['aura']:
        cls='aura pulse' if tier=='legend' else 'aura'
        out.append(f'<div class="{cls}" style="background:radial-gradient(closest-side,rgba(255,50,80,{t["aura"]}),rgba(255,50,80,0))"></div>')
    out.append(f'<svg class="ly" viewBox="0 0 100 100" {aria}>{"".join(pol)}</svg>')
    glow=',radial-gradient(circle at 50% 50%,rgba(255,150,150,.32),rgba(255,150,150,0) 60%)' if t['fine'] else ''
    out.append(f'<div class="ly clip" style="background:radial-gradient(circle at 26% 20%,rgba(255,255,255,{t["hi"]}),rgba(255,255,255,0) 55%),radial-gradient(circle at 82% 86%,rgba(0,0,0,.28),rgba(0,0,0,0) 50%){glow}"></div>')
    if t['fine']: out.append('<div class="ly clip sheen"></div>')
    if tier=='hero': out.append(star(22,18,18,'slow','#ffffff'))
    if tier=='legend':
        out+= [star(20,16,22,'','#ffffff'),star(-10,4,22,'d1'),star(86,-10,16,'d2'),star(96,68,20,'d3'),star(2,90,14,'d2')]
    out.append('</div>')
    return ''.join(out)
desc={'common':('일반','COMMON','#b9aaa0','탁한 원석. 광택 없이 무쇠 테'),
      'rare':('희귀','RARE','#cfd8e2','맑게 깎인 면과 반사광, 은 테'),
      'hero':('영웅','EPIC','#f2cb5e','정밀 커팅, 흐르는 광택, 금 테'),
      'legend':('전설','LEGENDARY','#ffe795','타오르는 광채와 빛줄기, 장식 금 테')}
cols=''
for k in ['common','rare','hero','legend']:
    ko,en,col,d=desc[k]
    cols+=f'''<div style="display:flex;flex-direction:column;align-items:center;gap:10px;width:212px">
<div style="padding:30px">{gem(k,152)}</div>
<div style="font-family:'Cinzel',serif;font-size:14px;letter-spacing:3px;color:{col}">{en}</div>
<div style="font-size:20px;font-weight:700">{ko}</div>
<div style="font-size:13px;color:#b9aaa0;text-align:center;line-height:1.5">{d}</div>
<div style="display:flex;gap:18px;align-items:flex-end;margin-top:18px">{gem(k,64,False)}{gem(k,44,False)}{gem(k,30,False)}</div>
</div>'''
C=50
blade=''.join(f'<div style="width:{C}px;height:{C}px">{gem(k,C,False)}</div>' for k in ['hero','rare','common','rare','common'])
guard=''.join(f'<div style="width:{C}px;height:{C}px">{gem(k,C,False)}</div>' for k in ['rare','legend','rare'])
steel='linear-gradient(90deg,#6c7480,#dfe5ea 42%,#b4bcc6 58%,#59606a)'
gold='linear-gradient(180deg,#ffe795,#c8962a 55%,#7a5510)'
sword=f'''<div style="display:flex;flex-direction:column;align-items:center">
<div style="width:{C+28}px;height:46px;background:{steel};clip-path:polygon(50% 0,100% 100%,0 100%)"></div>
<div style="display:flex;flex-direction:column;gap:5px;padding:12px 14px;background:{steel};box-shadow:inset 0 0 0 3px #1a1416">{blade}</div>
<div style="display:flex;gap:8px;padding:10px 16px;background:{gold};border-radius:8px;box-shadow:inset 0 0 0 3px #1a1416;position:relative;z-index:2">{guard}</div>
<div style="width:34px;height:104px;background:repeating-linear-gradient(160deg,#5a3a22 0 10px,#3b2414 10px 14px);box-shadow:inset 0 0 0 3px #1a1416"></div>
<div style="width:48px;height:48px;border-radius:50%;background:{gold};box-shadow:inset 0 0 0 3px #1a1416"></div>
</div>'''
html=f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>루비 블록 티어 시안</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&amp;family=Noto+Sans+KR:wght@400;700&amp;display=swap">
<style>
body{{margin:0}}
a{{color:#f2cb5e}}a:hover{{color:#fff}}
.g{{position:relative;flex:none}}
.ly{{position:absolute;inset:0;width:100%;height:100%}}
.clip{{clip-path:polygon(16% 4%,84% 4%,96% 16%,96% 84%,84% 96%,16% 96%,4% 84%,4% 16%)}}
.aura{{position:absolute;inset:-32%;filter:blur(6px)}}
.pulse{{animation:pulse 2.2s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{transform:scale(.92);opacity:.75}}50%{{transform:scale(1.12);opacity:1}}}}
.rays{{position:absolute;inset:-55%;background:repeating-conic-gradient(rgba(255,220,150,.55) 0deg 7deg,rgba(255,220,150,0) 7deg 22deg);-webkit-mask-image:radial-gradient(closest-side,#000 30%,transparent 100%);mask-image:radial-gradient(closest-side,#000 30%,transparent 100%);animation:spin 18s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.sheen{{overflow:hidden}}
.sheen::before{{content:"";position:absolute;top:-30%;left:-80%;width:42%;height:160%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.8),rgba(255,255,255,0));transform:rotate(24deg);animation:sweep 3.2s ease-in-out infinite}}
@keyframes sweep{{0%{{left:-80%}}55%,100%{{left:150%}}}}
.tw{{animation:tw 1.8s ease-in-out infinite;transform-origin:center}}
.tw.slow{{animation-duration:3.2s}}
.d1{{animation-delay:.4s}}.d2{{animation-delay:.9s}}.d3{{animation-delay:1.3s}}
@keyframes tw{{0%,100%{{transform:scale(.2) rotate(0deg);opacity:0}}50%{{transform:scale(1) rotate(45deg);opacity:1}}}}
@media (prefers-reduced-motion: reduce){{.pulse,.rays,.sheen::before,.tw{{animation:none}}.tw{{opacity:1}}}}
</style>
</helmet>
<div style="width: 1400px; height: 900px; box-sizing: border-box; padding: 48px 56px; background: radial-gradient(circle at 35% 40%, #2a1c1e, #120d0e 70%); color: #f3e9dd; font-family: 'Noto Sans KR', sans-serif; display: flex; gap: 40px">
<div style="display: flex; flex-direction: column; gap: 30px; flex: 1">
<div style="display: flex; flex-direction: column; gap: 8px">
<div style="font-family: 'Cinzel', serif; font-size: 15px; letter-spacing: 4px; color: #f2cb5e">RUBY · BLOCK TIERS</div>
<h1 style="margin: 0; font-size: 34px; line-height: 1.2">루비 블록, 같은 형태로 네 단계</h1>
<p style="margin: 0; font-size: 15px; color: #b9aaa0; max-width: 760px; line-height: 1.6">외곽 모양은 네 티어가 똑같아요. 세공의 정밀함, 테의 재질, 주변 빛만 달라져요. 아래 작은 블록은 실제 게임 안 크기(64 · 44 · 30px)예요.</p>
</div>
<div style="display: flex; gap: 20px; align-items: flex-start">{cols}</div>
</div>
<div style="display: flex; flex-direction: column; align-items: center; gap: 22px; width: 300px; padding-top: 8px">
<div style="font-family: 'Cinzel', serif; font-size: 15px; letter-spacing: 4px; color: #f2cb5e">IN A WEAPON</div>
{sword}
<div style="font-size: 13px; color: #b9aaa0; text-align: center; line-height: 1.6">틀이 검의 몸체를 만들고<br>보석 블록이 칸을 채워요</div>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1400,"height":900}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
open('project/Ruby.dc.html','w',encoding='utf-8').write(html)
print(len(html))
