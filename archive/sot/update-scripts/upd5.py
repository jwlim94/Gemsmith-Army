import re, base64, io, os, shutil, zipfile, html, sys
from PIL import Image
sys.path.insert(0,'/tmp/sotwork'); import prompts3 as P
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); E_=html.escape; W8='/home/claude/swords8/'; U='/mnt/user-data/uploads/'
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB')
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:60],s.count(old)); s=s.replace(old,new)
def row(start,new):
    global s
    i=s.index(start); j=s.index('</tr>',i)+5; s=s[:i]+new+s[j:]
rep('버전 0.92 · 최종 수정 2026-11-27','버전 0.93 · 최종 수정 2026-11-27')
rep('<span class="tag ok">6 / 8 확정</span> <span class="tag wip">나머지 진행 중</span>','<span class="tag ok">7 / 8 확정</span> <span class="tag wip">화살촉 검 진행 중</span>')
m=re.search(r'(<img id="sword-final-lineup" src=")data:image/jpeg;base64,[A-Za-z0-9+/=]+(" alt=")[^"]*(")',s); assert m
s=s[:m.start()]+m.group(1)+jpg(W8+'pixbypix-8-swords-final-lineup.jpg',2248,88)+m.group(2)+'검 8종 한 줄(7종 확정). 단검, 보병 검, 곡도, 불꽃 검, 톱니 대검, 왕관 검, 왕의 대검은 확정된 빈 틀. 화살촉 검은 어둡게 표시된 시안'+m.group(3)+s[m.end():]
row('<tr><td>7</td><td>화살촉 검 (임시 이름)</td>','<tr><td>7</td><td>화살촉 검 (임시 이름)</td><td>전설</td><td>22 (예정: 날 2줄 x 7 = 14, 가드 5, 손잡이 2, 구슬 1)</td><td>길고 날씬한 날. 높은 화살촉 머리 + 짧은 두 미늘, 밑동이 두 돌기로 벌어짐</td><td>전설 한 벌</td><td><span class="tag wip">검토중</span> 길게 바꾼 1024 까지 받음. 틈·홈을 메운 그림으로 한 번 더 받아 업스케일하면 확정(아래)</td><td></td></tr>')
row('<tr><td>8</td><td>왕의 대검</td>','<tr><td>8</td><td>왕의 대검</td><td>전설</td><td>20 (날 2줄 x 6 = 12, 가드 5, 손잡이 2, 구슬 1)</td><td>길고 곧은 정통 대검. 어깨가 있는 뾰족한 끝, 밑동이 두 돌기로 벌어짐. 날 안에 홈·금색 없음</td><td><strong>전설 한 벌(확정)</strong>: 금 날개 가드 + 가운데 왕관 + 육각 홈, 금 고리, 손잡이, 금 고리 안 구슬</td><td><span class="tag ok">확정</span> 세공 화면에 있음</td><td>art_king_hd.json / art_king_crystal.json (2048)</td></tr>')
i=s.index('<li>전설 한 벌 <span class="tag wip">검토중</span>: 금 날개 가드('); j=s.index('</li>',i)+5
s=s[:i]+'<li>전설 한 벌 <span class="tag ok">확정 2026-11-27</span>(왕의 대검으로 확정): 금 날개 가드(가운데 왕관 + 육각 홈), 금 고리, 손잡이, 금 고리 안 구슬. <strong>전설은 가드가 넓어 가드 칸이 5</strong>(영웅까지는 4 이하). 손잡이 쪽 크기는 가드 폭이 날 폭의 약 1.9배가 되게</li>'+s[j:]
blk='''<h4>전설 두 자루: 비율은 코드로 만든 그림으로 정하고, Leonardo 는 깨끗하게 다시 그리기만 (2026-11-27)</h4>
  <p><img src="'''+jpg('/tmp/king_shots.jpg',1700)+'''" alt="세공 화면의 왕의 대검 여덟 장면: 빈 틀, 일반, 희귀, 영웅, 전설, 날 끝만 전설, 등급 섞음, 보석 섞은 전설" style="max-width:100%;border-radius:8px"></p>
  <ul>
    <li><strong>가장 큰 배움: 비율을 바꾸고 싶으면 글로 부탁하지 말고, 코드로 비율을 바꾼 그림을 붙인다.</strong> Leonardo 는 "날을 넓혀라 / 손잡이를 키워라 / 날을 길게"를 글로 쓰면 거의 안 따르고 붙인 그림의 비율을 그대로 그림. 그래서 코드로 늘린(조금 뭉개진) 그림을 붙이고 "Edit it. Do not redraw it differently. KEEP every shape, size and proportion … CHANGE only the rendering quality"로 깨끗하게만 다시 그리게 함</li>
    <li>도구(swords8/): <strong>widen_blade.py</strong>(날만 가로로), <strong>enlarge_hilt.py</strong>(손잡이 쪽만 키움), <strong>stretch_blade.py</strong>(날만 길게 + 가늘게), <strong>fill_notches.py</strong>(날 안의 갇힌 홈·금색 선을 날 색으로 메움), open_notches.py(갇힌 홈을 바깥으로 터 줌. 시험만 하고 안 씀)</li>
    <li>흐름(두 자루 공통): 시안 → 날 넓히기 + 손잡이 키우기(영웅 두 자루가 넓어져 전설이 가늘고 손잡이가 작아 보였음) → 사용자: <strong>"전설은 칼날이 더 길어야 멋있다, 원래 계획했던 날씬한 비주얼로"</strong> → 날을 약 1.3배 길게, 폭 0.85배(시안만큼 가늘지는 않게. 그대로면 보석이 안 보임) → 밑동 디테일 살리기 → 날 안의 홈·틈 메우기 → 업스케일</li>
    <li><strong>두 장을 붙이면(비율 기준 + 디테일 기준) 비율이 둘째 그림으로 끌려갈 수 있음.</strong> 화살촉 검은 원래 시안의 가는 비율과 금색 선까지 그대로 돌아옴(실패) → 한 장만 붙임. 왕의 대검은 비율이 유지되고 밑동의 벌어지는 돌기가 살아남(성공). 두 장을 붙였다면 반드시 비율을 재 볼 것</li>
    <li><strong>붙인 그림이 맞는지 확인.</strong> 한 번은 결과의 손잡이 크기가 고치기 전과 숫자까지 같았음(가드 폭 260, 손잡이 쪽 높이 289) → 키운 그림 대신 이전 그림이 붙었던 것. 결과가 이상하면 먼저 크기를 재 봄</li>
    <li><strong>규칙: 날 안에는 "갇힌 어두운 홈·틈"을 그리지 않는다.</strong> 미늘과 몸통 사이의 틈, 밑동의 초승달 홈은 빈 틀에서는 멋있지만, 보석을 끼우면 홈은 덮이고 홈의 외곽선만 검은 자국으로 남음(사용자: "보석이 안 들어갔을 때는 멋졌는데 들어간 부분이 검은색으로 되는 게 이상하다"). 디테일은 <strong>윤곽(실루엣)의 일부</strong>로만 둠: 바깥으로 터진 홈, 돌기, 어깨. 그러면 보석이 차도 보임. 날 안쪽 면은 밝은 회색 ~ 중간 회색의 얕은 경사면으로만</li>
    <li>사용자: 코드가 틈을 메워 주더라도 <strong>원본 그림 자체가 홈 없는 모양이어야 한다</strong>(원본을 보관하고 다시 쓰려면). 그래서 fill_notches.py 로 메운 그림을 붙여 Leonardo 에 다시 받고, 그것을 업스케일해 원본으로 삼음</li>
    <li>들여오기(import_weapon.py)에 추가한 것: <strong>--blade-sat-max 80</strong>(금색으로는 어느 보석 자리도 번지지 않음. 전설은 날과 금 왕관·가드 사이에 어두운 외곽선이 없어 날이 가드 홈까지 번졌음), <strong>--blade-fill-inside</strong>(날 윤곽 안쪽의 짙은 그림자·틈까지 날에 붙임). 전설은 날이 아주 밝아 --grey-v 90(160 이면 능선과 경사면 사이에서 날이 조각남). 옵션을 안 쓰는 기존 검의 결과는 바이트까지 같음(톱니 대검, 왕관 검으로 확인)</li>
    <li>왕의 대검 명령: import_weapon.py --blank king_blank_2048.jpg --grid '[["blade",2,6,0],["strip",5,1,12],["grip",1,2,17],["cab",1,1,19]]' --height 1400 --grey-v 90 --blade-outline-v 50 --blade-sat-max 80 --blade-fill-inside --out art_king_hd.json → build_crystal.py (같은 재질, --common-v 148) → forge2/build.py 의 FR['king'](5열 10행) → shoot_sword.py king 20</li>
    <li>세공 화면: 검 고르는 줄을 왼쪽으로 넓혀(#frames left 250px, width 926px. 1280 기준) 여덟 자루가 한 줄에 들어가고 "소리 켜짐" 버튼과 안 겹치게 함</li>
    <li><span class="tag open">볼 것</span> 보석을 끼우면 화살촉 검과 왕의 대검이 꽤 비슷해 보임(같은 손잡이, 둘 다 길고 뾰족한 날). 차이는 화살촉의 미늘과 가는 몸통. 화살촉 검이 확정되면 나란히 다시 봄</li>
    <li><span class="tag idea">아이디어</span> 보석 위에 틀의 음영을 살짝 겹쳐 그리면(곱하기) 파인 자리가 검은색이 아니라 조금 어두운 보석색으로 보임. 모든 검에 적용되는 그리기 방식 변경이라 8종을 다 넣은 뒤 시험</li>
    <li><span class="tag open">미정</span> 마지막 검(20칸)이 7번(22칸)보다 칸이 적음. 둘을 바꾸거나 둘 다 22 로 맞출 수 있음</li>
  </ul>
  <p><img src="'''+jpg(W8+'pixbypix-legend-2-swords-pretest.jpg',900,82)+'''" alt="넓고 짧았던 전설 두 자루에 보석을 입힌 그림(레거시)과 비교용 왕관 검" style="max-width:32%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(W8+'pixbypix-legend-2-swords-filled-pretest.jpg',900,82)+'''" alt="길게 바꾼 전설 두 자루에 보석을 틈까지 채워 입힌 1024 사전 시험. 화살촉 검 밑동에 검은 자국이 남음" style="max-width:32%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(W8+'pixbypix-king-open-notches-before-after.jpg',900,82)+'''" alt="왕의 대검 밑동 홈을 바깥으로 터 준 것과 채운 것의 비교(시험)" style="max-width:32%;border-radius:8px;vertical-align:top"></p>
  <p style="font-size:13px;opacity:.8">왼쪽: 넓고 짧았던 때(레거시). 가운데: 길게 바꾼 뒤 1024 사전 시험. 오른쪽: 밑동 홈을 터 준 시험(쓰지 않음).</p>
  <details><summary>왕의 대검 프롬프트 1: 넓힌 날 + 키운 손잡이를 깨끗하게 (쓴 것)</summary><pre style="white-space:pre-wrap">'''+E_(P.KING1)+'''</pre></details>
  <details><summary>왕의 대검 프롬프트 2: 길게 바꾼 그림 + 디테일 기준 두 장 (쓴 것)</summary><pre style="white-space:pre-wrap">'''+E_(P.KING2)+'''</pre></details>
  <details><summary>왕의 대검 프롬프트 3: 홈·금색을 메운 그림을 깨끗하게 (쓴 것. 이 결과를 업스케일해 확정)</summary><pre style="white-space:pre-wrap">'''+E_(P.KING3)+'''</pre></details>
  <details><summary>화살촉 검 프롬프트 A: 넓힌 날의 표면 고치기 (쓴 것)</summary><pre style="white-space:pre-wrap">'''+E_(P.ARROW_A)+'''</pre></details>
  <details><summary>화살촉 검 프롬프트 B: 손잡이를 키운 그림을 깨끗하게 (쓴 것. 넓고 짧은 2048, 레거시)</summary><pre style="white-space:pre-wrap">'''+E_(P.ARROW_B)+'''</pre></details>
  <details><summary>화살촉 검 프롬프트 C: 길게 바꾼 그림 한 장 (쓴 것)</summary><pre style="white-space:pre-wrap">'''+E_(P.ARROW_C)+'''</pre></details>
  <details><summary>화살촉 검 프롬프트 D: 틈·홈을 메운 그림을 깨끗하게 (다음에 쓸 것. 이 결과를 업스케일하면 확정)</summary><pre style="white-space:pre-wrap">'''+E_(P.ARROW_D)+'''</pre></details>
  '''
anchor='<h4>왕관 검: 후보 → 변형 → 한 곳만 고치기 (2026-11-27)</h4>'; rep(anchor,blk+anchor)
i=s.index('<li>2026-11-27 구성 변경 뒤(같은 자리, 같은 값):'); j=s.index('</li>',i)+5
s=s[:j]+'\n    <li>전설을 길게 바꾼 뒤(2026-11-27): 화살촉 검 935, 왕의 대검 955 (단검 = 100 기준 217, 222). 두 전설이 줄에서 가장 김</li>'+s[j:]
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-27</td><td><strong>왕의 대검</strong>(전설, 20칸) 빈 틀 확정, 세공 화면에 추가. <strong>전설의 손잡이 한 벌 확정</strong>(금 날개 가드 + 왕관, 가드 5칸). 전설은 날을 길고 날씬하게. 규칙: 날 안에 갇힌 홈·틈을 그리지 않음(디테일은 윤곽으로). 검 8종 중 7종 확정</td><td>전설은 날이 길어야 멋있음(사용자). 날 안의 홈은 보석을 끼우면 검은 자국으로 남음. 비율은 글로 부탁하면 안 따르고, 코드로 바꾼 그림을 붙여야 따름</td></tr>''')
# 본문에 실린 import_weapon.py 원문 교체
m=re.search(r'<details><summary>([^<]*import_weapon\.py[^<]*)</summary><pre style="white-space:pre-wrap">',s); e=s.index('</pre></details>',m.end()); s=s[:m.end()]+E_(open('/home/claude/forge3/import_weapon.py',encoding='utf-8').read())+s[e:]
# 코드 묶음
C='/tmp/bundle/code'
for f in ['widen_blade.py','enlarge_hilt.py','stretch_blade.py','fill_notches.py','open_notches.py','final_lineup.py']: shutil.copy(W8+f,C+'/swords8/')
for f in ['pixbypix-blade-reference-7-arrowhead-wide.png','pixbypix-blank-7-arrowhead-bighilt-1024.png','pixbypix-reference-7-arrowhead-long.png','pixbypix-reference-7-arrowhead-filled.png','pixbypix-reference-8-king-wide-bighilt.png','pixbypix-reference-8-king-long.png','pixbypix-reference-8-king-filled.png','pixbypix-detail-reference-8-king.png','pixbypix-detail-reference-7-arrowhead.jpg','v6/pixbypix-candidate-7-legend-arrowhead-long-1024.jpg','v6/pixbypix-candidate-8-legend-king-1024.png']: shutil.copy(W8+f,C+'/swords8/v6/')
for a,b in [('733bb1f4','forge3/src/king_blank_2048.jpg'),('270b0617','swords8/v6/pixbypix-arrowhead-wide-short-2048-legacy.jpg'),('e9e2ac73','swords8/v6/pixbypix-king-wide-short-result-1024.jpg'),('691badf5','swords8/v6/pixbypix-king-long-detail-result-1024.jpg'),('e2ff216d','swords8/v6/pixbypix-arrowhead-wide-result-1024.jpg'),('dcb374ab','swords8/v6/pixbypix-arrowhead-two-refs-failed-1024.jpg')]: shutil.copy(U+a+'-image.jpg',C+'/'+b)
for a in ['art_king_hd.json','art_king_crystal.json','import_weapon.py']: shutil.copy('/home/claude/forge3/'+a,C+'/forge3/')
for a in ['build.py','tpl.html']: shutil.copy('/home/claude/forge2/'+a,C+'/forge2/')
add='''forge3/art_king_*.json    왕의 대검(전설, 20칸). 빈 틀 원본은 forge3/src/king_blank_2048.jpg
swords8/widen_blade.py    빈 틀에서 날만 가로로 넓힘 (Leonardo 에 붙일 비율 기준 그림용)
swords8/enlarge_hilt.py   빈 틀에서 손잡이 쪽만 키움
swords8/stretch_blade.py  빈 틀에서 날만 길게 + 가늘게/넓게
swords8/fill_notches.py   날 안의 갇힌 어두운 홈·틈과 금색 선을 날 색으로 메움
swords8/open_notches.py   (시험) 갇힌 홈을 바깥으로 터 줌. 쓰지 않음
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'art_king_' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
anc=E_('forge3/art_crown_*.json   왕관 검(영웅, 17칸).'); i=s.index(anc); j=s.index('\n',i)+1; s=s[:j]+E_(add)+s[j:]
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
