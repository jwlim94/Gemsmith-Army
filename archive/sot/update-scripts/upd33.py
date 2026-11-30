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
rep('버전 1.23 · 최종 수정 2026-11-28','버전 1.24 · 최종 수정 2026-11-28')
anchor='<h5 id="legend-side-blank-final">'
blk='''<h5 id="legend-side-blank-final2">전설 갑옷 옆모습 빈판 확정 (2판: 둥근 팔 구멍) <span class="tag ok">확정 2026-11-28</span></h5>
  <p><img src="'''+jpg(A+'legend_side_blank_2048.jpg',700,90,box=(420,330,1720,1720))+'''" alt="전설 옆모습 빈판 2판: 둥근 팔 구멍, 사선 없음" style="max-width:24%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(A+'pixbypix-legend-side-final-on-soldier.jpg',1300)+'''" alt="병사: 빈 허리띠, 루비 전설, 내려침" style="max-width:56%;border-radius:8px;vertical-align:top"></p>
  <ul>
    <li><strong>원본:</strong> armor/legend_side_blank_2048.jpg (upload 689ebd02). 아래의 1판(legend_side_blank_2048_v1.jpg)을 대체 — 1판은 팔 구멍이 세로로 긴 타원(폭 36%, 높이 39%, 넓이 12.9%)이라 다른 갑옷과 어깨 모양이 달랐음</li>
    <li><strong>새 규칙: 모든 옆모습의 팔 구멍은 영웅 비늘 갑옷과 같은 둥근 모양·크기</strong>(비늘 폭 32% 높이 30%, 천 36% 31%). 갈아입어도 어깨가 같게 보이도록. 크기 확인: 받은 그림의 어두운 구멍 덩어리의 폭·높이를 조각 대비로 잼(SOT 14절의 armor_piece_measure.py 와 같은 방법)</li>
    <li>받는 법: 1판 + 영웅 비늘 옆모습(구멍 기준) 두 장 붙이기 → 둥근 구멍(폭 35%, 높이 34%, 넓이 12.1%) → 구멍 아래 사선 금선 지우기 → 업스케일. 가로 자리 37.8%(기준 47.6)는 코드가 옮김</li>
    <li>병사: <code>cd rig; WID=n_short python3 export_armor_wear_belt.py ../armor/art_legend_blank2_hd.json ../armor/legend_side_blank_2048.jpg ../armor/wear_legend.json</code></li>
  </ul>
  '''+PR('옆모습 팔 구멍을 둥글게',ns['SIDE_HOLE_ROUND'])+PR('구멍 아래 사선 지우기',ns['SIDE_REMOVE_DIAGONAL'])+'''<p><strong>세공 화면 회전 코드 제거:</strong> fit() 에서 90도 회전 분기를 아예 지움. 데스크톱·휴대폰 모두 늘 똑바로 열림</p>
  '''
rep(anchor,blk+'<p style="opacity:.75">아래는 1판 기록(대체됨)</p>\n  '+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>전설 옆모습 2판 확정</strong>(둥근 팔 구멍). 모든 옆모습의 팔 구멍은 영웅 비늘과 같은 둥근 모양·크기로 통일. 세공 화면 회전 코드 제거</td><td>갑옷을 갈아입어도 어깨가 같게 보여야 함</td></tr>''')
C='/tmp/bundle/code'
for f in ['legend_side_blank_2048.jpg','legend_side_blank_2048_v1.jpg','wear_legend.json','pixbypix-legend-side-final-on-soldier.jpg']: shutil.copy(A+f,C+'/armor/')
shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
for f in ['tpl.html','build.py']: shutil.copy('/home/claude/forge2/'+f,C+'/forge2/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
