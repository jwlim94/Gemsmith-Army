import re, base64, io, os, shutil, zipfile
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); A='/home/claude/armor/'
def jpg(p,w,q=86,box=None):
    im=Image.open(p).convert('RGB')
    if box: im=im.crop(box)
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(o,n):
    global s; assert s.count(o)==1,o[:60]; s=s.replace(o,n)
rep('버전 1.27 · 최종 수정 2026-11-28','버전 1.28 · 최종 수정 2026-11-28')
anchor='<h5 id="cloth-front-blank-final">'
blk='''<h5 id="cloth-side-blank-final">일반 누비 천 갑옷 옆모습 빈판 확정 · 세공 화면 연결 <span class="tag ok">확정 2026-11-28</span></h5>
  <p><img src="'''+jpg(A+'cloth_side_belt_blank_2048.jpg',700,90,box=(480,330,1500,1600))+'''" alt="일반 천 갑옷 옆모습 빈판: 베이지 누빔, 둥근 팔 구멍, 위 가죽 띠, 아래 회색 띠" style="max-width:20%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(A+'pixbypix-cloth-belt-forge.jpg',1800,84)+'''" alt="세공 화면과 병사: 빈 허리띠, 루비 일반, 루비 전설, 사파이어 영웅, 섞음(내려침)" style="max-width:76%;border-radius:8px;vertical-align:top"></p>
  <ul>
    <li><strong>원본:</strong> armor/cloth_side_belt_blank_2048.jpg (upload b0fb858b, 업스케일). 옛 천 옆모습(cloth_side_blank_2048_v2.jpg) + 새 정면 두 장 붙이기로 받음. 팔 구멍 폭:높이 0.85 → 코드가 둥글게</li>
    <li><strong>세공 화면:</strong> 빈 틀 = 정면 빈판 그대로. 보석 자리 = 아래 회색 띠 한 줄 <strong>4칸</strong>: <code>cd armor; SMAX=80 VMIN=85 python3 make_blank_belt_regions.py cloth_belt_blank_2048.jpg cloth_belt_prep.png</code>(천의 회색 띠는 양 끝이 어둡고 푸른빛이라 기준을 넓힘. 베이지·갈색은 색상으로 뺌) → <code>import_weapon.py … --grid '[["blade",4,1,0]]' --height 1031 --out art_cloth_belt_hd.json</code> → <code>plate_material.py … art_cloth_belt_plate.json --strip 4.5</code>. 옛 가슴판 4칸(art_cloth_plate.json)은 레거시</li>
    <li><strong>병사:</strong> <code>cd rig; WID=n_short python3 export_armor_wear_belt.py ../armor/art_cloth_belt_hd.json ../armor/cloth_side_belt_blank_2048.jpg ../armor/wear_cloth.json</code></li>
    <li>한계: 병사 위에서는 아래 띠가 손·다리에 많이 가려 색이 가늘게 보임(전설과 같음)</li>
  </ul>
  '''
rep(anchor,blk+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>일반 천 갑옷 옆모습 빈판 확정</strong>, 세공 화면을 허리띠 4칸으로 바꿈</td><td>허리띠 규칙</td></tr>''')
C='/tmp/bundle/code'
for f in ['cloth_side_belt_blank_2048.jpg','make_blank_belt_regions.py','art_cloth_belt_hd.json','art_cloth_belt_plate.json','wear_cloth.json','cloth_belt_prep_regions.png','pixbypix-cloth-belt-forge.jpg']: shutil.copy(A+f,C+'/armor/')
shutil.copy('/home/claude/forge2/build.py',C+'/forge2/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
