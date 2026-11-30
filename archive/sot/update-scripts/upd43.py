import re, base64, io, os, shutil, zipfile, html
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); A='/home/claude/armor/'; E_=html.escape
def jpg(p,w,q=86,box=None):
    im=Image.open(p).convert('RGB')
    if box: im=im.crop(box)
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(o,n):
    global s; assert s.count(o)==1,o[:60]; s=s.replace(o,n)
PR=lambda t,x:'<details><summary>프롬프트: '+t+'</summary><pre style="white-space:pre-wrap">'+E_(x)+'</pre></details>\n  '
ns={}; exec(open('/tmp/sotwork/prompts8.py',encoding='utf-8').read(),ns)
rep('버전 1.36 · 최종 수정 2026-11-29','버전 1.37 · 최종 수정 2026-11-29')
anchor='<h5 id="rare-leather-plan">'
blk='''<h5 id="rare-leather-side-final">희귀 가죽 갑옷 옆모습 빈판 확정 · 세공 화면 연결 (희귀 = 가죽) <span class="tag ok">확정 2026-11-29</span></h5>
  <p><img src="'''+jpg(A+'leather_rare_side_belt_blank_2048.jpg',700,90,box=(480,380,1600,1500))+'''" alt="희귀 가죽 옆모습 빈판" style="max-width:20%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(A+'pixbypix-leather-forge.jpg',1800,84)+'''" alt="세공 화면과 병사: 빈 띠, 루비 일반, 루비 희귀(빛), 사파이어 전설, 섞어서" style="max-width:78%;border-radius:8px;vertical-align:top"></p>
  <ul>
    <li><strong>원본:</strong> armor/leather_rare_side_belt_blank_2048.jpg (upload fb19cb46, 업스케일). 모양 = 희귀 비늘 옆모습, 디자인 = 가죽 정면 → 위 띠 가운데 작은 장식 지움, 목깃을 옆에서 본 모양으로, 목깃 뒤쪽 기울기 고침</li>
    <li><strong>세공 화면:</strong> 이름 "가죽 갑옷 · 희귀", 아래 띠 <strong>5칸</strong>. <strong>"비늘 갑옷(보관)"은 세공 화면 목록에서 뺌</strong>(비늘 그림과 자료는 레거시로 남김). 목록: 누비 천 4 · 가죽 5 · 은빛 판금 6 · 금장 판금 7</li>
    <li><code>cd armor; MODE=gold python3 make_blank_belt_regions.py leather_rare_belt_blank_2048.jpg leather_prep.png</code> → <code>import_weapon.py --grid '[["blade",5,1,0]]' --height 1031 --out art_leather_hd.json</code> → <code>plate_material.py art_leather_hd.json armor_chibi_4tiers_clean_2048.jpg art_leather_plate.json --strip 4.5</code></li>
    <li><strong>병사:</strong> 가죽 그림자가 팔 구멍만큼 어두워 구멍을 못 찾음 → ① 배경을 한 색으로 정리한 그림(leather_rare_side_belt_blank_clean_2048.png: 테두리에 닿은, 배경과 비슷하고 빨강이 적은 부분만 배경색으로) ② <code>HOLE_BLUE=1</code>: 파란 기가 있는 어두운 곳만 구멍으로, 구멍 안 밝은 점은 메움 ③ <code>CUT_T=25</code>: 오리는 기준을 낮춰 목깃까지 오림(기본 60). <code>cd rig; CUT_T=25 HOLE_BLUE=1 MODE=gold WID=n_short python3 export_armor_wear_belt.py ../armor/art_leather_hd.json ../armor/leather_rare_side_belt_blank_clean_2048.png ../armor/wear_leather.json</code></li>
  </ul>
  '''+PR('옆모습 고치기: 위 띠 가운데 장식 지우기 + 목깃 옆모습·기울기 (요약)',ns['RARE_LEATHER_SIDE_FIX'])
rep(anchor,blk+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-29</td><td><strong>희귀 = 가죽 갑옷</strong>(옆모습 확정, 세공 화면 5칸). 비늘 갑옷은 세공 화면에서 뺌(레거시로 보관)</td><td>재질 사다리 천 → 가죽 → 쇠 → 금</td></tr>''')
C='/tmp/bundle/code'
for f in ['leather_rare_side_belt_blank_2048.jpg','leather_rare_side_belt_blank_clean_2048.png','leather_rare_belt_blank_2048.jpg','art_leather_hd.json','art_leather_plate.json','wear_leather.json','leather_prep_regions.png','pixbypix-leather-forge.jpg']:
    if os.path.exists(A+f): shutil.copy(A+f,C+'/armor/')
shutil.copy('/home/claude/rig/armor_side_assemble.py',C+'/rig/')
for f in ['build.py','tpl.html']: shutil.copy('/home/claude/forge2/'+f,C+'/forge2/')
shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
