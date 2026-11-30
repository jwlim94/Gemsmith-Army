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
rep('버전 1.32 · 최종 수정 2026-11-29','버전 1.33 · 최종 수정 2026-11-29')
anchor='<h5 id="epic-plate-front-final">'
blk='''<h5 id="epic-side-final">영웅 갑옷 옆모습 빈판 확정 · 세공 화면 연결 <span class="tag ok">확정 2026-11-29</span></h5>
  <p><img src="'''+jpg(A+'epic_side_belt_blank_2048.jpg',700,90,box=(480,420,1560,1520))+'''" alt="영웅 갑옷 옆모습 빈판" style="max-width:20%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(A+'pixbypix-epic-forge.jpg',1800,84)+'''" alt="세공 화면과 병사: 빈 허리띠, 루비 일반, 루비 전설, 사파이어 영웅, 섞음(내려침)" style="max-width:76%;border-radius:8px;vertical-align:top"></p>
  <ul>
    <li><strong>원본:</strong> armor/epic_side_belt_blank_2048.jpg (upload 8a46895b). 모양 = 비늘 옆모습, 디자인 = 영웅 정면 두 장 붙이기 → 앞쪽 가슴판(능선·겹친 판)과 금 목깃 넣기 → 앞뒤로 통통(폭 107%)해서 슬림하게 다시 받음(사용자: 코드로 줄이면 무늬도 눌리니 그림으로). 그래도 폭 109% → 코드 윤곽 맞춤</li>
    <li><strong>세공 화면:</strong> 이름 "은빛 판금 갑옷 · 영웅", 아래 띠 <strong>6칸</strong>(칸 수: 일반 4 · 희귀 5 · 영웅 6 · 전설 7). <code>cd armor; MODE=gold python3 make_blank_belt_regions.py epic_plate_belt_blank_2048.jpg epic_prep.png</code> → <code>import_weapon.py … --grid '[["blade",6,1,0]]' --height 1031 --out art_epic_hd.json</code> → <code>plate_material.py … art_epic_plate.json --strip 4.5</code></li>
    <li><strong>병사:</strong> <code>cd rig; MODE=gold WID=n_short python3 export_armor_wear_belt.py ../armor/art_epic_hd.json ../armor/epic_side_belt_blank_2048.jpg ../armor/wear_epic.json</code></li>
    <li><strong>팔 구멍 둥글게 고침:</strong> 윤곽 맞춤(SILFIT)이 가로로 줄이면서 둥글게 맞춘 구멍이 다시 세로 타원이 됨 → rig/armor_side_assemble.py 가 <strong>윤곽 맞춤 뒤에도 한 번 더 둥글게</strong>(_round_hole), 가운데 점이 어둡지 않으면 가까운 큰 어두운 덩어리를 구멍으로 씀. 천·전설·비늘도 다시 내보냄</li>
    <li>세공 화면의 "비늘 갑옷(보관)"은 대체된 희귀 비늘(두 번째 갑옷 후보)</li>
  </ul>
  '''+PR('옆모습: 앞쪽 가슴판 + 금 목깃 (요약)',ns['EPIC_SIDE_FRONT'])+PR('옆모습: 슬림하게 (채택, 요약)',ns['EPIC_SIDE_SLIM'])
rep(anchor,blk+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-29</td><td><strong>영웅 갑옷 옆모습 확정</strong>, 세공 화면 6칸. 팔 구멍은 윤곽 맞춤 뒤에도 둥글게</td><td>허리띠 규칙, 어깨 모양 통일</td></tr>''')
C='/tmp/bundle/code'
for f in ['epic_side_belt_blank_2048.jpg','art_epic_hd.json','art_epic_plate.json','wear_epic.json','wear_legend.json','wear_cloth.json','wear_scale.json','epic_prep_regions.png','pixbypix-epic-forge.jpg']: shutil.copy(A+f,C+'/armor/')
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
