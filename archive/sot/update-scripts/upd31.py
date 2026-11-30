import re, base64, io, os, shutil, zipfile, html
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); A='/home/claude/armor/'
def jpg(p,w,q=86,box=None):
    im=Image.open(p).convert('RGB')
    if box: im=im.crop(box)
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(o,n):
    global s; assert s.count(o)==1,o[:60]; s=s.replace(o,n)
IMG=lambda src,alt,w:'<img src="'+src+'" alt="'+alt+'" style="max-width:'+w+';border-radius:8px;vertical-align:top">'
rep('버전 1.21 · 최종 수정 2026-11-28','버전 1.22 · 최종 수정 2026-11-28')
anchor='<h5 id="legend-blank-final">'
blk='''<h5 id="legend-side-blank-final">전설 갑옷 옆모습 빈판 확정 · 세공 화면에 연결 <span class="tag ok">확정 2026-11-28</span></h5>
  <p>'''+IMG(jpg(A+'legend_side_blank_2048.jpg',700,90,box=(380,330,1720,1720)),'전설 갑옷 옆모습 빈판(업스케일): 허리띠 아래에 회색 띠 한 줄','24%')+' '+IMG(jpg(A+'pixbypix-legend-blank2-forge-6-scenes.jpg',1600,84),'세공 화면(빈판 기준): 빈 틀, 루비 일반, 에메랄드 희귀, 사파이어 영웅, 루비 전설, 섞은 전설','50%')+' '+IMG(jpg(A+'pixbypix-legend-blank2-on-soldier.jpg',1300,84),'병사: 빈 허리띠, 루비 전설, 사파이어 영웅, 섞음, 걷기, 내려침','24%')+'''</p>
  <ul>
    <li><strong>옆모습 원본:</strong> armor/legend_side_blank_2048.jpg (upload 6a02c4a3, 업스케일). 두 장 붙이기(Leonardo 옆모습 1판 + 빈 정면)로 받음. 팔 구멍 가로 36.3%(기준 47.6, 11 어긋남) → 코드가 구멍 자리를 옮겨 맞춤(HOLE_X). 다시 받지는 않음(사용자: 모양 확정)</li>
    <li><strong>세공 화면 빈 틀 = 빈판 정면 그대로</strong>(legend_belt_blank_2048.jpg). 보석 자리는 그 회색 판에서 찾음: <code>cd armor; python3 make_blank_belt_regions.py legend_belt_blank_2048.jpg legend_blank2_prep.png</code> (허리띠 높이의 회색, 토막마다 볼록 껍질로 음영 가장자리까지, 금 테 제외. 갑옷의 6.0%) → <code>import_weapon.py --blank legend_blank2_prep.png --regions legend_blank2_prep_regions.png --grid '[["blade",7,1,0]]' --height 1031 --out art_legend_blank2_hd.json</code> → <code>plate_material.py … art_legend_blank2_plate.json --strip 4.5</code></li>
    <li><strong>병사:</strong> <code>cd rig; WID=n_short python3 export_armor_wear_belt.py ../armor/art_legend_blank2_hd.json ../armor/legend_side_blank_2048.jpg ../armor/wear_legend.json</code> (옆모습의 회색 띠: 연보라빛 회색까지 잡도록 채도 기준을 75 로 넓힘). 옆모습 조각은 이제 임시가 아니라 받은 그림</li>
    <li>루비판에서 만든 앞의 틀은 <code>LEGEND_ART=/home/claude/armor/art_legend_belt_plate.json</code> 으로 볼 수 있음(레거시)</li>
    <li><strong>알려진 한계:</strong> 옆모습의 팔 구멍이 기준보다 커서 살색 어깨 둘레에 어두운 테가 조금 보임</li>
  </ul>
  <p><strong>세공 화면 회전 끔:</strong> 세로 화면에서 무대를 90도 돌리던 것(16절)을 없앰 — 데스크톱의 좁은 창에서도 돌아가 불편했음(사용자). 이제 늘 똑바로, 세로 화면은 폭에 맞춰 줄임(tpl.html fit 의 ROT=false). 터치 처리는 그대로</p>
  '''
rep(anchor,blk+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>전설 갑옷 옆모습 빈판 확정</strong>, 세공 화면 빈 틀과 병사를 빈판 기준으로 바꿈. 세공 화면을 돌리지 않음</td><td>보석판·빈판 두 장 규칙. 회전은 데스크톱에서 불편</td></tr>''')
C='/tmp/bundle/code'
for f in ['legend_side_blank_2048.jpg','make_blank_belt_regions.py','legend_blank2_prep_regions.png','art_legend_blank2_hd.json','art_legend_blank2_plate.json','wear_legend.json','pixbypix-legend-blank2-forge-6-scenes.jpg','pixbypix-legend-blank2-on-soldier.jpg']: shutil.copy(A+f,C+'/armor/')
shutil.copy('/home/claude/rig/export_armor_wear_belt.py',C+'/rig/')
for f in ['tpl.html','build.py']: shutil.copy('/home/claude/forge2/'+f,C+'/forge2/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok',len(files))
