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
rep('버전 1.30 · 최종 수정 2026-11-28','버전 1.31 · 최종 수정 2026-11-28')
anchor='<h5 id="scale-rare-front-final">'
blk='''<h5 id="scale-rare-side-final">희귀 비늘 갑옷 옆모습 빈판 확정 · 세공 화면 연결 <span class="tag ok">확정 2026-11-28</span></h5>
  <p><img src="'''+jpg(A+'scale_rare_side_belt_blank_2048.jpg',700,90,box=(480,420,1560,1520))+'''" alt="희귀 비늘 갑옷 옆모습 빈판" style="max-width:20%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(A+'pixbypix-scale-rare-forge.jpg',1800,84)+'''" alt="세공 화면과 병사: 빈 허리띠, 루비 일반, 루비 전설, 사파이어 영웅, 섞음(내려침)" style="max-width:76%;border-radius:8px;vertical-align:top"></p>
  <ul>
    <li><strong>원본:</strong> armor/scale_rare_side_belt_blank_2048.jpg (upload 2000b669, 업스케일). 옛 비늘 옆모습 + 희귀 정면 두 장 붙이기 → 허리띠가 일자로 그어져 정면처럼 보여서 "몸통을 감싸게, 장식은 앞 가장자리에 비스듬히"로 고침. 몸통 각도·팔 구멍은 옛 옆모습과 같음(구멍 폭:높이 0.88 → 코드가 둥글게)</li>
    <li><strong>세공 화면:</strong> 아래 띠 한 줄 <strong>5칸</strong>(일반 4 · 희귀 5 · 전설 7). 띠 회색이 강철과 비슷해 색으로 못 찾음 → <strong>아래 띠 위아래의 가는 금 줄 사이를 열마다 잡음</strong>: <code>cd armor; MODE=gold python3 make_blank_belt_regions.py scale_rare_belt_blank_2048.jpg scale_rare_prep.png</code> → <code>import_weapon.py … --grid '[["blade",5,1,0]]' --height 1031 --out art_scale_rare_hd.json</code> → <code>plate_material.py … art_scale_rare_plate.json --strip 4.5</code></li>
    <li><strong>병사:</strong> 옆모습도 같은 이유로 금 줄 사이: <code>cd rig; MODE=gold WID=n_short python3 export_armor_wear_belt.py ../armor/art_scale_rare_hd.json ../armor/scale_rare_side_belt_blank_2048.jpg ../armor/wear_scale.json</code></li>
    <li>옛 영웅 비늘(가슴판 11칸, art_scale_chibi_plate.json)은 레거시. 영웅 갑옷은 새로 디자인</li>
  </ul>
  '''+PR('옆모습 1차',ns['SCALE_SIDE_MATCH'])+PR('허리띠가 몸통을 감싸게 (채택)',ns['SCALE_SIDE_BELT_WRAP'])
rep(anchor,blk+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>희귀 비늘 갑옷 옆모습 확정</strong>, 세공 화면 5칸. 칸 수 사다리 일반 4 · 희귀 5 · 전설 7(영웅 6 예정)</td><td>허리띠 규칙</td></tr>''')
C='/tmp/bundle/code'
for f in ['scale_rare_side_belt_blank_2048.jpg','make_blank_belt_regions.py','art_scale_rare_hd.json','art_scale_rare_plate.json','wear_scale.json','scale_rare_prep_regions.png','pixbypix-scale-rare-forge.jpg']: shutil.copy(A+f,C+'/armor/')
shutil.copy('/home/claude/rig/export_armor_wear_belt.py',C+'/rig/'); shutil.copy('/home/claude/forge2/build.py',C+'/forge2/'); shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
