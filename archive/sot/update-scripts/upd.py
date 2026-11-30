import re, base64, io, os, shutil, zipfile, html, sys
from PIL import Image
sys.path.insert(0,'/tmp/sotwork'); import prompts as P
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s)
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB')
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:60],s.count(old)); s=s.replace(old,new)
E_=html.escape
# 1. 버전
rep('버전 0.88 · 최종 수정 2026-11-27','버전 0.89 · 최종 수정 2026-11-27')
# 2. 줄 세우기 그림
m=re.search(r'(<img id="sword-final-lineup" src=")data:image/jpeg;base64,[A-Za-z0-9+/=]+(" alt=")[^"]*(")',s); assert m
s=s[:m.start()]+m.group(1)+jpg('/home/claude/swords8/pixbypix-8-swords-final-lineup.jpg',1900,88)+m.group(2)+'검 8종 한 줄(5종 확정). 단검, 보병 검, 곡도, 불꽃 검, 톱니 대검은 확정된 빈 틀. 쌍날검, 화살촉 검, 왕의 대검은 어둡게 표시된 시안'+m.group(3)+s[m.end():]
rep('어둡게 보이는 세 자루는 디자인 시안이고 아직 확정이 아님.</p>','어둡게 보이는 세 자루는 디자인 시안이고 아직 확정이 아님. <strong>2026-11-27 구성 변경:</strong> 영웅·전설 네 자루를 다시 골라(톱니 대검, 쌍날검, 화살촉 검, 왕의 대검) 예전 기사 검은 이 줄에서 빠짐. 그래서 톱니 대검이 들어와도 확정 수는 5 / 8 그대로.</p>')
rep('2026-11-27 기준. 밝은 것 = 확정된 빈 틀, 어두운 것 = 예정(시안).','2026-11-27 기준(구성 변경 뒤). 밝은 것 = 확정된 빈 틀, 어두운 것 = 예정(시안).')
# 3. 표의 5~8번
i=s.index('<tr><td>5</td><td>큰 칼 (임시 이름)</td><td>영웅</td><td>13</td>'); j=s.index('</table>',i)
old_rows=s[i:j]
assert '쌍날검</td><td>전설</td><td>20</td>' in old_rows and old_rows.count('<tr>')==4
new_rows='''<tr><td>5</td><td>톱니 대검 (임시 이름)</td><td>영웅</td><td>13 (날 6, 가드 4, 손잡이 2, 구슬 1)</td><td>넓고 뾰족한 머리, 어깨의 두 미늘, 양쪽 가장자리의 둥근 톱니</td><td>영웅 한 벌 (기사 검의 것): 강철 + 금 마개, 금 고리, 금 고리 안 구슬</td><td><span class="tag ok">확정</span> 세공 화면에 있음</td><td>art_barbed_hd.json / art_barbed_crystal.json (2048)</td></tr>
    <tr><td>6</td><td>쌍날검 (임시 이름)</td><td>영웅</td><td>17</td><td>넓고 곧은 양날. 끝만 V 로 갈라진 두 갈래</td><td>영웅 한 벌</td><td><span class="tag wip">검토중</span> 프롬프트 준비됨(아래)</td><td></td></tr>
    <tr><td>7</td><td>화살촉 검 (임시 이름)</td><td>전설</td><td>22</td><td>큰 화살촉 머리 + 뒤로 뻗은 두 미늘, 아래는 곧은 몸통</td><td>전설 한 벌(검토중): 금 날개 가드 + 가운데 왕관, 금 고리, 금 고리 안 구슬</td><td><span class="tag wip">검토중</span> 1024 받음. 날 표면 수정이 필요(아래)</td><td></td></tr>
    <tr><td>8</td><td>왕의 대검</td><td>전설</td><td>20</td><td>넓고 곧은 정통 대검. 군더더기 없음</td><td>전설 한 벌</td><td><span class="tag wip">검토중</span> 예정</td><td></td></tr>
    <tr><td>(빠짐)</td><td>기사 검</td><td>영웅</td><td>17 (날 10, 가드 4, 손잡이 2, 구슬 1)</td><td>넓고 곧은 정석</td><td>영웅 한 벌의 원본</td><td><span class="tag wip">검토중</span> 8종에서 빠짐. 보석 재질의 원본이자 레거시로 남김. 세공 화면에는 아직 있음</td><td>art_knight_hd.json / art_knight_crystal.json (2048)</td></tr>
  '''
s=s[:i]+new_rows+s[j:]
after='</table>'
k=s.index(after,i)+len(after)
s=s[:k]+'''
  <details><summary>이 표의 2026-11-27 오전까지의 5~8번 (레거시)</summary><table><tr><th>순서</th><th>검</th><th>등급</th><th>칸</th><th>날</th><th>손잡이 쪽</th><th>상태</th><th>파일</th></tr>
    '''+old_rows+'''</table></details>
  <p style="font-size:13px;opacity:.8">칸 수는 순서에 붙어 있음(5번 13, 6번 17, 7번 22, 8번 20). <span class="tag open">미정</span> 마지막 검이 7번보다 칸이 적은 것, 6~8번의 칸 배치(날 몇 줄 몇 칸)는 각 검의 빈 틀이 확정될 때 정함.</p>'''+s[k:]
# 4. 규칙 목록에 덧붙임
rep('필요하면 기사 검 빈 틀을 다시 받음(재질은 그대로라 한 장)</li>','''필요하면 기사 검 빈 틀을 다시 받음(재질은 그대로라 한 장)</li>
    <li><strong>2026-11-27 뒤이은 결정:</strong> 여덟 자루를 나란히 놓고 재 보니 기사 검의 날이 다른 검의 두 배 폭(줄에서 날 가운데 폭: 단검 66, 보병 검 65, 불꽃 검 68, 곡도 80, 기사 검 146)이고 모양도 곧은 막대라 희귀인 불꽃 검보다 단순했음 → 기사 검을 다시 뽑는 대신 <strong>영웅·전설 네 자루를 새로 고르고 기사 검은 8종에서 뺌</strong>. 영웅 손잡이 한 벌은 톱니 대검과 쌍날검이 이어받음</li>
    <li>전설 한 벌 <span class="tag wip">검토중</span>: 금 날개 가드(가운데 왕관 + 육각 홈), 금 고리, 손잡이, 금 고리 안 구슬. 세 자루 시안의 것이고 사용자가 "전설 등급의 손잡이는 괜찮아 보인다"고 함. 화살촉 검 빈 틀이 확정될 때 함께 확정</li>''')
# 5. 새 블록 두 개 (불꽃 검 블록 앞)
blk='''<h4>영웅·전설 네 자루를 다시 고름 <span class="tag wip">검토중 2026-11-27</span></h4>
  <p><img src="'''+jpg('/home/claude/swords8/pixbypix-order-proposal-epic-legend.jpg',1500)+'''" alt="순서 제안: 단검, 보병 검, 곡도, 불꽃 검(확정) 뒤에 톱니 대검, 쌍날검(영웅), 화살촉 검, 왕의 대검(전설)을 시안 그림 그대로 놓은 줄" style="max-width:100%;border-radius:8px"></p>
  <ul>
    <li>배경: "큰 칼"은 그냥 긴 칼이라 매력이 없다고 봄 → Leonardo에 <strong>세 자루 시안</strong>(톱니 대검 / 왕의 대검 / 한쪽 갈고리 초승달)과 <strong>날 후보 여덟 자루 한 장</strong>을 받아 그중에서 고름. 여러 후보를 한 장에 받아 고르는 방식이 한 자루씩 뽑는 것보다 빨랐음. (이 두 장의 프롬프트 원문은 남기지 못함. 요지: "새 판타지 검 N자루를 한 줄로, 날 모양이 전부 다르게, 단검·기사 검과 같은 그림체, 밝은 회색 빈 날")</li>
    <li>사용자가 고른 네 자루: 세 자루 시안의 왼쪽(톱니 대검)과 가운데(왕의 대검), 후보 여덟 자루의 다섯째(화살촉), 예전 시안의 끝만 갈라진 검(쌍날검)</li>
    <li><strong>제안한 순서</strong>: 5 영웅 톱니 대검 → 6 영웅 쌍날검 → 7 전설 화살촉 검 → 8 전설 왕의 대검. 사용자가 "화살촉이 영웅, 쌍날검이 전설이어야 하나" 물었고 바꾸지 않는 쪽을 권함. 순서는 아직 최종 확정 전</li>
    <li>이유 1: 등급은 손잡이가 이미 말함(영웅 = 강철 + 금 장식, 전설 = 금 날개 + 왕관). 날로 등급을 또 설명할 필요가 없음</li>
    <li>이유 2: 같은 등급 안에서 대비. 영웅 = 넓고 거친 검 + 곧고 날카로운 검, 전설 = 낯선 모양 + 정통. 바꾸면 톱니 대검과 화살촉(둘 다 뾰족한 머리 + 미늘)이 같은 등급에, 넓힌 쌍날검과 왕의 대검(둘 다 곧고 넓은 날)이 같은 등급에 놓여 비슷한 검끼리 붙음</li>
    <li>이유 3: 마지막이 클래식. 특이한 모양을 다 지난 뒤 가장 크고 깨끗한 왕의 검이 나오면 격이 높아 보이고, 넓고 끊김 없는 날이라 전설 보석의 빛이 가장 크게 들어감</li>
    <li>단점: 왕의 대검은 작게 보면 보병 검과 실루엣이 비슷함. 병사가 들었을 때는 크기, 금 손잡이, 전설 빛으로 구분해야 함. 실루엣만으로 최고 등급이 읽혀야 하면 7번과 8번을 바꿈</li>
    <li>쌍날검: 시안은 너무 가늘고(폭이 키의 6%) 날에 금판이 덮여 있음 → 날을 넓히고 금판을 빼서 다시 받음. 시안이 98px 폭의 스크린샷뿐이라 오려 쓸 수 없어 날 모양 기준 그림을 코드로 그림(swords8/draw_splittip_ref.py)</li>
  </ul>
  <p><img src="'''+jpg('/home/claude/swords8/pixbypix-arrowhead-pretest-1024.jpg',1100)+'''" alt="화살촉 검 1024 사전 시험. 몸통에 보석이 반만 들어가고 가드 홈과 구슬이 비어 있음. 아래는 비교용 기사 검" style="max-width:70%;border-radius:8px"></p>
  <ul>
    <li><strong>화살촉 검 사전 시험에서 배운 것</strong>: 날 안에 <strong>끝에서 끝까지 이어지는 어두운 선이나 금색 선</strong>이 있으면 들여오기(import_weapon.py)가 날을 여러 조각으로 봄. 화살촉 검은 몸통 가운데 어두운 선 + 안쪽 금선 두 줄 때문에 날이 셋으로 갈려 몸통에 보석이 반만 들어가고, 가드 홈과 구슬 자리까지 잘못 잡힘</li>
    <li>→ 프롬프트 규칙 추가: 날의 가운데 능선은 <strong>어두운 선이 아니라 조금 더 밝은 선</strong>으로("one soft, slightly lighter ridge line"), 날 안쪽에는 금색 없음("Nothing inside the blade is darker than mid grey. No gold on the blade"). 전설의 "날 가장자리 금테"는 Leonardo가 날 안쪽에 그려 버려서 빼고, 금은 손잡이 쪽과 날 밑동의 짧은 고리에만 둠</li>
    <li>화살촉 검은 모양(화살촉, 미늘, 날개 손잡이)은 통과. 날 표면만 고치는 수정 한 번이 남음</li>
  </ul>
  <details><summary>프롬프트: 화살촉 검 한 자루 (쓴 것)</summary><pre style="white-space:pre-wrap">'''+E_(P.ARROW)+'''</pre></details>
  <details><summary>프롬프트: 화살촉 검 날 표면 수정 (다음에 쓸 것)</summary><pre style="white-space:pre-wrap">'''+E_(P.ARROWFIX)+'''</pre></details>
  <details><summary>프롬프트: 쌍날검 한 자루 (다음에 쓸 것)</summary><pre style="white-space:pre-wrap">'''+E_(P.SPLIT)+'''</pre></details>
  <h4>톱니 대검: 시안의 한 자루를 오려 그대로 키움 (2026-11-27)</h4>
  <p><img src="'''+jpg('/tmp/barbed_shots.jpg',1700)+'''" alt="세공 화면의 톱니 대검 여덟 장면: 빈 틀, 일반, 희귀, 영웅, 전설, 날 끝만 전설, 등급 섞음, 보석 섞은 전설" style="max-width:100%;border-radius:8px"></p>
  <ul>
    <li>세 자루 시안 속 검은 키가 약 900px 로 한 자루만 뽑았을 때와 크기가 같음 → <strong>여러 자루 시안에서 마음에 드는 검은 오려서 바로 쓸 수 있음</strong>. 오린 그림에 보석을 입혀 보니 네 자리(날, 가드 홈, 손잡이, 구슬)가 전부 잡힘</li>
    <li>사용자가 한 자루짜리로 다시 받기를 원해, 오린 그림 한 장만 붙이고 "Edit it. Do not redraw it" + 바꿀 것 하나(가운데 어두운 선 → 밝은 능선)로 받은 뒤 업스케일(Pro, Precise, 2x, Fix AI Image Artifacts 켬)</li>
    <li>결과: 머리와 미늘은 그대로, 톱니는 한쪽 4개에서 3개로 줄고 날이 조금 더 통통해짐. 손잡이는 영웅 한 벌 그대로</li>
    <li>톱니 아래의 어두운 삼각형(이빨 밑 그림자)은 금속으로 남음. 희귀·영웅에서는 보석 결이 톱니 윤곽을 따라 조금 물결침(날 가장자리를 줄마다 맞추기 때문)</li>
    <li><span class="tag open">볼 것</span> 한 줄에서 날 폭이 약 210 으로 여덟 자루 중 가장 넓음(예전 기사 검 146). 모양에 개성이 있어 그대로 두었지만, 뚱뚱해 보이면 날만 가로로 줄이는 처리를 코드로 할 수 있음</li>
    <li>명령: import_weapon.py --blank barbed_blank_2048.jpg --grid '[["blade",1,6,0],["strip",4,1,6],["grip",1,2,10],["cab",1,1,12]]' --height 1300 --grey-v 160 --out art_barbed_hd.json → build_crystal.py --frame art_barbed_hd.json --src knight_crystal_4tiers_2048.jpg --out art_barbed_crystal.json --common-v 148 → forge2/build.py 에 FR['barbed'](4열 10행: 날 6칸 한 줄, 가드 4, 손잡이 2, 구슬 1) → shoot_sword.py barbed 13</li>
  </ul>
  <details><summary>프롬프트: 톱니 대검 한 자루 (쓴 것)</summary><pre style="white-space:pre-wrap">'''+E_(P.BARBED)+'''</pre></details>
  '''
anchor='<h4>불꽃 검: 같은 등급의 두 번째 검을 한 번에 받는 틀 (2026-11-27)</h4>'; rep(anchor,blk+anchor)
# 6. 높이 줄
rep('큰 칼 193, 기사 검 198, 왕의 대검 214, 쌍날검 216. 칸이 많고 등급이 높을수록 큼</li>','큰 칼 193, 기사 검 198, 왕의 대검 214, 쌍날검 216. 칸이 많고 등급이 높을수록 큼</li>\n    <li>2026-11-27 구성 변경 뒤(같은 자리, 같은 값): 톱니 대검 193(830), 쌍날검 198(850), 화살촉 검 214(920), 왕의 대검 216(930)</li>')
# 7. 결정 로그
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-27</td><td>톱니 대검(영웅, 13칸) 빈 틀 확정, 세공 화면에 추가. <strong>영웅·전설 네 자루를 다시 고름</strong>(톱니 대검, 쌍날검, 화살촉 검, 왕의 대검. 순서는 검토중). 기사 검은 8종에서 빠지고 재질 원본으로 남음. 프롬프트 규칙 추가: 날 안에 어두운 선·금색 선 금지(능선은 밝은 선)</td><td>기사 검이 다른 검의 두 배 폭에 모양이 단순했음. "큰 칼"은 매력이 없었음. 화살촉 검 사전 시험에서 날 안의 선이 보석 자리를 갈라놓는 것을 확인</td></tr>''')
# 8. 코드 묶음
C='/tmp/bundle/code'
os.makedirs(C+'/swords8/v6',exist_ok=True)
cp=[('/home/claude/forge3/art_barbed_hd.json','forge3/'),('/home/claude/forge3/art_barbed_crystal.json','forge3/'),('/home/claude/forge2/build.py','forge2/'),('/home/claude/forge2/tpl.html','forge2/'),
    ('/home/claude/swords8/final_lineup.py','swords8/'),('/home/claude/swords8/draw_splittip_ref.py','swords8/'),
    ('/home/claude/swords8/pixbypix-blade-reference-6-splittip.png','swords8/v6/'),('/home/claude/swords8/pixbypix-blade-reference-8-arrowhead.png','swords8/v6/'),('/home/claude/swords8/pixbypix-grade-reference-legend-hilt.jpg','swords8/v6/'),
    ('/home/claude/swords8/pixbypix-blank-5-barbed-greatsword-1024.png','swords8/v6/'),('/home/claude/swords8/v6/pixbypix-candidate-6-epic-splittip.png','swords8/v6/'),('/home/claude/swords8/v6/pixbypix-candidate-7-legend-arrowhead-1024.jpg','swords8/v6/'),('/home/claude/swords8/v6/pixbypix-candidate-8-legend-king.png','swords8/v6/')]
for a,b in cp: shutil.copy(a,C+'/'+b)
shutil.copy('/mnt/user-data/uploads/558904e3-image.jpg',C+'/forge3/src/barbed_blank_2048.jpg')
shutil.copy('/mnt/user-data/uploads/566d8133-image.jpg',C+'/swords8/v6/pixbypix-sheet-three-swords-1024.jpg')
if os.path.exists('/mnt/user-data/uploads/aff60aea-image.jpg'): shutil.copy('/mnt/user-data/uploads/aff60aea-image.jpg',C+'/swords8/v6/pixbypix-sheet-eight-blade-candidates.jpg')
add='''forge3/art_barbed_*.json  톱니 대검(영웅, 13칸). 빈 틀 원본은 forge3/src/barbed_blank_2048.jpg
swords8/v6/               2026-11-27 영웅·전설 네 자루를 다시 고를 때의 그림: 세 자루 시안, 날 후보 여덟 자루, 오린 후보(candidate-*), Leonardo 에 붙인 기준 그림(blade-reference-*, grade-reference-legend-hilt, blank-5-barbed-1024)
swords8/draw_splittip_ref.py  쌍날검(끝만 갈라진 검) 날 모양 기준 그림을 코드로 그림
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'art_barbed' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]
z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1,k2
anc='forge3/art_flame_*.json   불꽃 검(희귀, 12칸). 빈 틀 원본은 forge3/src/flame_blank_2048.jpg\n'
rep(anc,anc+E_(add))
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB, files',len(files),'zip',os.path.getsize(z)//1024,'KB')
