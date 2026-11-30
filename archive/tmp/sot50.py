import re,base64,zipfile,os
s=open('pixbypix-sot.html').read()
def rep(o,n,cnt=1):
    global s
    assert s.count(o)==cnt,(o[:60],s.count(o)); s=s.replace(o,n)
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
IMG='style="max-width:100%;border-radius:8px"'
PRE='style="white-space:pre-wrap;font-size:12.5px;line-height:1.5;background:rgba(128,128,128,.09);border:1px solid var(--line);border-radius:8px;padding:10px 12px;margin:6px 0"'
# ---- pull the images already in the soldier section
i=s.index('  <h3>병사 그림과 조립 방식'); j=s.index('  <h3>유닛 / 군대</h3>')
old=s[i:j]; imgs=re.findall(r'<img src="data:image/jpeg;base64,([A-Za-z0-9+/=]+)"',old); assert len(imgs)==4
clay_sheet,clay_still,clay_vs_flat,flat_still=imgs
P_FLAT='''A character parts sheet for a 2D cutout animation game, flat 2D vector illustration style. A tiny soldier taken apart into separate pieces, laid out side by side with wide gaps, no piece touching or overlapping another. Pieces: one big round bare head with no helmet and no hair, with two black oval dot eyes, both eyes fully visible and placed on the right half of the face so the character looks toward the right, no mouth, no nose. One plain gray round helmet with a brim, alone. One bean-shaped torso alone in a plain gray tunic with a simple belt, with no head, no arms and no legs. One short gray sleeve alone, a small open tube. One short bare arm in skin colour ending in a round closed fist. Two small bare feet. Flat solid colours with only one simple darker shade per piece, no gradients, no 3D rendering, no highlights, thick clean black outline of the same weight on every piece. Plain solid dark gray background, no shadow, no glow, no text, no labels, no signature.'''
P_CLAY_SHEET='''A character parts sheet for a 2D cutout animation game. The same tiny toy-like soldier taken apart into separate pieces, laid out side by side with wide gaps, no piece touching or overlapping another. Pieces: one big round head with two black dot eyes only, no mouth, no nose, wearing a plain gray round helmet with a brim, three-quarter view facing right. One bean-shaped torso alone in a plain gray tunic with a simple belt, with no head, no arms and no legs. One short arm with a gray short sleeve and a closed fist. One short arm with a gray short sleeve and an open mitten hand. Two small bare feet. Every piece has the same size scale, the same light from the upper left, the same soft clay figure look, smooth matte surface and clean black outline. Plain solid dark gray background, no shadow, no reflection on the floor, no glow, no text, no labels, no signature.'''
P_CLAY_ARMS='''The same tiny toy-like soldier character for a 2D strategy game, empty hands, standing still in a three-quarter view facing right. Both short arms are held straight out to the sides, clearly away from the body, so the whole torso is visible and nothing overlaps it. Bean-shaped body, big round head, two black dot eyes only, no mouth, no nose. Plain gray round helmet with a brim, plain gray short-sleeved tunic with a simple belt, bare feet. Soft clay figure look, smooth matte surface, clean black outline. Plain solid dark gray background, no shadow, no reflection on the floor, no glow, no text, no signature.'''
new=f'''  <h3>기본 병사 (납작한 2D) <span class="tag ok">확정</span> 2026-11-25</h3>
  <p>지금 기준의 병사. 부품을 따로 뽑아 코드로 조립하고, 무기는 대장간에서 만든 것을 그대로 쥠. 점토 인형 느낌(3D 느낌)으로 가려던 이전 시도는 17장 레거시에 보관.</p>
  <p><img src="data:image/jpeg;base64,{b64('/tmp/base_board.jpg')}" alt="기본 병사 원본 한 장과, 따로 뽑은 부품들: 머리, 투구, 갑옷 몸통, 소매, 맨팔과 주먹, 발 두 개" {IMG}></p>
  <p>왼쪽: 그림체 기준이 된 병사 한 장. 오른쪽: 실제로 쓰는 부품 (초록 = 병사 본체, 주황 = 장비)</p>
  <p><img src="data:image/jpeg;base64,{flat_still}" alt="납작한 2D 병사가 루비 검을 들고 대기, 걷기, 공격 준비, 베기 동작을 하는 장면" {IMG}></p>
  <p>조립한 모습: 대기, 걷기, 공격 준비, 베기 (검은 대장간 프로토타입에서 나온 루비 검)</p>
  <ul>
    <li><span class="tag ok">확정</span>그림체: <strong>납작한 2D</strong>. 단색 면에 한 단계 음영만, 굵은 검은 외곽선. 콩 모양 몸통, 큰 둥근 머리, 점 눈 두 개(입·코 없음)</li>
    <li><span class="tag ok">확정</span>보는 방향: 오른쪽을 보는 옆모습에 가깝게, 두 눈이 얼굴 오른쪽에 모인 형태 (부품 시트에서 나온 그대로). 눈을 안쪽으로 옮긴 안도 만들어 비교한 뒤 고름. 적군은 좌우 반전</li>
    <li><span class="tag ok">확정</span>기본 병사는 일부러 수수하게 둠. 개성은 플레이어가 만들어 입히는 투구와 갑옷에서 나옴. 기본 병사는 기본 투구와 기본 옷을 입은 상태로 시작 (외관일 뿐, 장비 칸과 무관)</li>
    <li><span class="tag ok">확정</span>만드는 법: <strong>부품을 따로 뽑아 코드로 조립</strong>. 한 장의 "부품 시트"에 부품을 서로 닿지 않게 흩어서 뽑음(Leonardo의 seedream). 완성 그림 한 장에서 오려내는 방식은 버림 (17장)</li>
    <li><span class="tag ok">확정</span><strong>무기는 AI로 뽑지 않음</strong>. 틀과 보석 조합대로 코드가 그 자리에서 그린 무기(5장 "전투용 무기에 보석이 새겨지는 방식")를 그대로 쥠. 대장간에서 만든 무기와 전투에서 든 무기가 같아 보이고, 납작한 병사와 그림체가 맞음</li>
  </ul>
  <table>
    <tr><th style="width:110px">구분</th><th>부품</th><th>규칙</th></tr>
    <tr><td>병사 본체</td><td>머리, 맨팔(주먹 포함) 1장, 발 2장</td><td>장비와 무관하게 항상 같음. 팔 그림 1장을 앞팔·뒷팔에 같이 씀 (뒷팔은 밝기 78%로 어둡게, 몸통 뒤에 그림)</td></tr>
    <tr><td>투구</td><td>투구 1장</td><td>머리 위에 덮음. 머리와 같은 축으로 같이 돎</td></tr>
    <tr><td>갑옷</td><td>몸통 1장 + 소매</td><td>소매는 갑옷의 일부. 팔에 붙어 같이 돌고 양팔에 같은 그림. 갑옷을 바꾸면 몸통과 소매가 함께 바뀜</td></tr>
    <tr><td>무기</td><td>코드가 그린 무기</td><td>주먹 위치에 손잡이를 맞추고, 주먹을 그 위에 덮어 그려 쥔 것처럼 보이게 함</td></tr>
  </table>
  <ul>
    <li><span class="tag wip">검토중</span>소매 만드는 법: AI로 따로 뽑은 소매는 팔과 굵기·기울기가 달라 어긋남. 대신 <strong>팔 윤곽(손목 위까지)에서 본을 떠서 코드로 만들고 색은 갑옷 몸통에서 가져옴</strong>. 항상 맞고, 갑옷 1종에 몸통 1장만 뽑으면 됨. 길이로 반팔·긴팔·민소매를 구분. 팔 윤곽을 벗어나는 어깨 장식은 따로 한 장 뽑아 덧붙임 (확정 여부 확인 필요)</li>
    <li>부품 시트 뽑을 때: 팔은 아래로 늘어뜨린 모습, <strong>엄지는 병사가 보는 쪽(오른쪽)</strong>. 반대로 나오면 좌우로 뒤집어 씀 (팔을 앞으로 들었을 때 엄지가 위로 와야 자연스러움)</li>
    <li>갑옷 디자인 규칙: 가슴 한가운데는 팔과 무기에 가려지므로 <strong>갑옷의 특징은 목깃, 허리띠, 옷자락, 소매 길이와 색에 둠</strong>. 장비 구분은 투구에서 가장 크게 남. 기본 병사가 수수한 만큼, 게임이 흔해 보이지 않게 하는 것은 투구·갑옷 디자인의 몫</li>
    <li>눈은 코드로 다시 찍을 수 있음(살색으로 덮고 점 두 개). 깜빡임, 맞았을 때 표정을 그림 없이 넣을 수 있음</li>
  </ul>
  <p><strong>조립 값</strong> (병사 키를 약 300으로 봤을 때. 원점은 발밑 가운데, 오른쪽이 +x, 위쪽이 −y. 시험 코드 rig10.py 기준)</p>
  <table>
    <tr><th style="width:110px">부품</th><th>붙이는 기준점</th><th>놓는 위치 (x, y)</th><th>시트 대비 배율</th></tr>
    <tr><td>발</td><td>아래 가운데</td><td>(−24, 0), (22, −2)</td><td>1.5</td></tr>
    <tr><td>몸통</td><td>아래 가운데</td><td>(0, −14)</td><td>1.43</td></tr>
    <tr><td>머리</td><td>아래에서 3% 위, 가운데</td><td>(6, −122)</td><td>1.35</td></tr>
    <tr><td>투구</td><td>아래 가운데 (챙)</td><td>(9, −203). 회전 축은 머리 기준점</td><td>1.24</td></tr>
    <tr><td>앞팔 (어깨)</td><td>위에서 7%, 가로 45%</td><td>(−2, −108)</td><td>1.35</td></tr>
    <tr><td>뒷팔 (어깨)</td><td>같음</td><td>(44, −108)</td><td>1.35</td></tr>
    <tr><td>주먹 중심</td><td colspan="3">어깨에서 팔 길이의 78% 지점. 무기는 여기서 따로 돎</td></tr>
    <tr><td>검</td><td>검 길이의 위에서 70% 지점 (가드 바로 아래 손잡이)</td><td>주먹 중심</td><td>검 길이 ≈ 병사 키의 1.1배</td></tr>
  </table>
  <ul>
    <li>그리는 순서 (뒤 → 앞): 뒷팔과 뒷소매 → 발 → 몸통 → 머리 → 투구 → 휘두른 잔상 → 무기 → 앞팔 → 앞소매</li>
    <li>기본 자세: 앞팔 −38°, 검 +50°, 뒷팔 −18°. 팔 각도는 아래로 늘어뜨린 상태가 0°, 앞으로 들면 음수. 검 각도는 똑바로 선 상태가 0°, 앞으로 기울면 양수</li>
    <li>대기: 숨 쉬기. 몸 위아래 1.6, 머리는 반 박자 늦게, 앞팔 ±2.5°, 검 ±3°, 몸 전체가 1% 남짓 늘었다 줄었다</li>
    <li>걷기: 두 발이 좌우 ±9로 번갈아 움직이고 드는 발은 7만큼 들림. 몸은 걸음마다 3.5씩 들썩이고 2°씩 기움. 앞팔 −34° ± 12°, 뒷팔은 반대로 흔듦</li>
    <li>공격 (한 번 = 100%): 0~10% 웅크림 → 10~32% 뒤로 빼기(앞팔 +50°, 검 −72°, 몸 뒤로 11° 기울고 10 물러남) → 32~38% 베기(앞팔 −74°, 검 +96°, 몸 앞으로 12° 기울며 28 전진, 뒷발 14 내딛음, 보석 색 잔상) → 38~54% 멈춤 → 54~100% 복귀</li>
    <li>머리 위에서 내려치는 동작은 쓰지 않음. 팔이 짧아서 머리 위로 들면 손과 손잡이가 얼굴을 가림 (이전의 "젖힘 → 내려치기" 시안에서 변경)</li>
    <li>피격·쓰러짐: 흰 번쩍임과 함께 뒤로 밀림(두 번) → 뒤로 90° 넘어져 살짝 튕긴 뒤 사라짐</li>
    <li>발밑 그림자는 타원 하나. 쓰러지면 넓어짐</li>
  </ul>
  <p><strong>부품 시트 프롬프트</strong> (지금 부품을 뽑은 원문. 모델: Leonardo.Ai의 seedream-5.0-flash)</p>
  <pre {PRE}>{P_FLAT}</pre>
  <ul>
    <li>이 프롬프트로 나온 결과에서 손본 것: 소매는 끝이 뚫린 통으로 나와 쓰지 않고 팔에서 본뜸 / 팔은 엄지가 반대쪽이라 좌우로 뒤집음 / 몸통이 머리보다 작게 나와 배율로 맞춤 / 손이 주먹이 아니라 엄지가 보이는 손으로 나옴 (주먹만 다시 뽑으면 더 좋음)</li>
    <li>그림체 기준이 된 병사 한 장은 "tiny toy-like soldier, very simple…"로 시작하는 프롬프트로 뽑음 (원문은 Leonardo 생성 기록에 있음). "chibi"라는 단어는 애니풍으로 끌려가서 쓰지 않음</li>
    <li>파일: pixbypix-soldier-base.zip (부품 PNG 7장, 부품 시트 원본, 병사 원본, 조립·동작 시험 코드, 프롬프트)</li>
    <li>출시 전 할 일: 유료 플랜에서 같은 조건으로 다시 뽑기. Steam에는 AI 생성 콘텐츠로 공개</li>
  </ul>
  <ul>
    <li><span class="tag wip">검토중</span>남은 일: 투구와 갑옷을 다른 모양으로 뽑아 갈아 끼우는 시험 / 주먹 손 다시 뽑기 / 활·지팡이를 쥐는 자세와 공격 동작 / 눈 깜빡임과 표정 / 6명이 섰을 때 박자를 어긋나게 하기 / 적과 보스를 병사와 같은 납작한 그림체로 갈지 (14장 미결)</li>
  </ul>
'''
s=s[:i]+new+s[j:]
# ---- art direction: mark superseded lines
k=s.index('깔끔한 도형 스타일'); a=s.rfind('<li>',0,k); b_=s.find('</li>',k)+5; line=s[a:b_]; assert line.count('확정')==1
s=s[:a]+line.replace('<span class="tag ok">확정</span>','<span class="tag wip">대체됨</span>(이전) ').replace('</li>',' → 병사는 AI로 뽑은 납작한 2D 부품을 코드로 조립 (6장 "기본 병사"). 코드로 그린 도형 병사는 17장 레거시</li>')+s[b_:]
rep('<li><span class="tag ok">확정</span>병사는 <strong>기본 몸 한 벌 + 갈아입는 장비</strong>: 속옷 차림 몸에 투구·갑옷 조각을 덧입히고, 조각을 뼈대에 붙여 움직임</li>',
    '<li><span class="tag ok">확정</span>병사는 <strong>기본 몸 한 벌 + 갈아입는 장비</strong>: 투구·갑옷 조각을 덧입히고, 조각을 뼈대에 붙여 움직임 (유지. 부품 구성과 조립 값은 6장 "기본 병사")</li>')
rep('<li><span class="tag ok">확정</span>병사는 정면이 아니라 <strong>적 쪽으로 비스듬히</strong> 섬. 눈·가슴 장식·발끝이 적 방향. 적군은 좌우 반전</li>',
    '<li><span class="tag ok">확정</span>병사는 정면이 아니라 <strong>적 쪽을 보고</strong> 섬. 적군은 좌우 반전 (2026-11-25: 납작한 2D에서는 두 눈이 얼굴 오른쪽에 모인 옆모습에 가깝게. 6장)</li>')
rep('<li><span class="tag ok">확정</span>무기 든 손은 <strong>손잡이를 감싸 쥔 둥근 벙어리 주먹</strong> (엄지만 살짝, 손가락 선 없음). 검 손잡이를 길게 해서 주먹 위아래로 손잡이가 보이게 함. 주먹은 무기에 붙어서 같이 돌고, 몸 쪽으로 붙임</li>',
    '<li><span class="tag ok">확정</span>무기 든 손은 <strong>손잡이를 감싸 쥔 둥근 벙어리 주먹</strong> (엄지만 살짝, 손가락 선 없음). 검 손잡이를 길게 해서 주먹 위아래로 손잡이가 보이게 함</li>\n    <li><span class="tag wip">대체됨</span>(이전) 주먹은 무기에 붙어서 같이 돎 → 주먹은 팔의 일부이고, 무기는 주먹 위치에서 따로 돎. 주먹을 손잡이 위에 덮어 그림 (6장)</li>')
rep('<li><span class="tag wip">검토중</span>동작 세트 (검 기준 시안): 대기 · 이동 · 공격(젖힘 0.3초 → 내려치기 0.1초 → 복귀 0.5초, 보석 색 잔상)',
    '<li><span class="tag wip">검토중</span>동작 세트 (검 기준 시안. 공격은 2026-11-25에 "뒤로 뺐다가 앞으로 베기"로 변경, 값은 6장): 대기 · 이동 · 공격(젖힘 0.3초 → 내려치기 0.1초 → 복귀 0.5초, 보석 색 잔상)')
rep('<li>현재 완성도: 방향은 출시 가능, 그림은 프로토타입 수준.','<li><span class="tag wip">대체됨</span>(이전, 코드 그림 시절의 평가) 현재 완성도: 방향은 출시 가능, 그림은 프로토타입 수준.')
rep('<li>제작 계획: 지금 시안으로 프로토타입 → 데모 반응을 본 뒤 병사 조각과 캡슐 아트는 아티스트에게 의뢰 (조각 20~30개). 보석과 무기는 유지</li>',
    '<li><span class="tag wip">대체됨</span>(이전) 제작 계획: 병사 조각을 아티스트에게 의뢰 → 2026-11-25부터 보석·병사·적 그림은 이미지 생성 AI(Leonardo의 seedream)로 뽑고 코드로 색·조립·움직임을 넣는 방식. 캡슐 아트 외주는 여전히 고려</li>')
rep('">S. 기본 병사 v4 (현재 기준)</a>','">S. 기본 병사 v4 (코드 그림, 레거시)</a>')
rep('<li>에셋: PNG 320×320 투명 배경, 낱장 52개 + 보석별 시트 13개 (pixbypix-gem-blocks-v4.zip)</li>',
    '<li><span class="tag wip">대체됨</span>(이전) 에셋: PNG 320×320 투명 배경, 낱장 52개 + 보석별 시트 13개 (pixbypix-gem-blocks-v4.zip, 코드로 그린 크리스털 블록) → pixbypix-gems-final.zip으로 대체</li>')
rep('<p>아래 그림이 지금 기준의 최종 보석 세트. 적·보스·병사·무기 그림은 이 그림체(단순한 면 + 부드러운 입체 광택 + 굵은 외곽선)를 기준으로 맞춤.</p>',
    '<p>아래 그림이 지금 기준의 최종 보석 세트. 굵은 외곽선은 모든 그림의 공통 기준. 병사는 2026-11-25에 납작한 2D로 정해서 입체 광택은 따르지 않음 (보석만 입체 광택, 전투의 병사와 무기는 평평함). 적·보스를 어느 쪽에 맞출지는 미결.</p>')
rep('<li>보석 그림은 이것을 기준으로 삼음. 적, 보스, 병사 그림은 이 그림체(단순한 면 + 부드러운 입체 광택 + 굵은 외곽선)에 맞춤</li>',
    '<li>보석 그림은 이것을 기준으로 삼음. 병사는 납작한 2D로 확정(입체 광택 없음, 굵은 외곽선만 공통). 적·보스 그림체는 미결</li>\n    <li>쓰는 도구: Leonardo.Ai의 seedream-5.0-flash (무료 크레딧으로 시작). Midjourney도 검토했으나 무료로 시험할 수 있는 쪽을 먼저 씀. 첫 시험으로 불 골렘을 뽑아 봤고, 보석 그림체를 정한 뒤 다시 뽑기로 함</li>')
rep('<p>시안: 캔버스 Y(탑 단면도), Z(대장간), AA(루비 상세), AB(다이아 상세)</p>',
    '<p>시안: 캔버스 Y(탑 단면도), Z(대장간), AA(루비 상세), AB(다이아 상세), AC(루비 광맥 단면 2안)</p>\n  <ul>\n    <li>지도 글씨체: 동해 독도체 (손글씨 느낌, OFL 라이선스라 상업적 사용 가능)</li>\n    <li>참고작: 80 Days, Sorcery! (손으로 그린 지도 위를 이동하는 화면)</li>\n    <li><span class="tag wip">검토중</span>광맥 하나의 단계 수: 지금 시안보다 늘려 10~12단계 안팎 (제안 상태, 미확정)</li>\n    <li>지금 시안은 코드로 그린 그림이라 도형 조합 티가 남. 구조와 배치는 유지하고 그림은 AI 이미지로 다시 만들 예정 (17장)</li>\n  </ul>')
# ---- open questions
rep('<li><span class="tag ok">해결</span>병사 그림체: 짤막한 몸 + 굵은 외곽선 + 점 눈, 적 쪽으로 비스듬히 섬, 기본 몸 + 갈아입는 장비</li>',
    '<li><span class="tag ok">해결</span>병사 그림체: 납작한 2D, 짤막한 몸 + 굵은 외곽선 + 점 눈, 적 쪽을 봄, 부품 조립 + 갈아입는 장비 (6장 "기본 병사")</li>\n    <li><span class="tag open">미결</span>적과 보스의 그림체: 병사처럼 납작한 2D로 갈지, 보석처럼 입체 광택을 줄지. 대장간(입체 광택 보석)과 전투(평평한 병사·무기)의 느낌 차이를 그대로 둘지</li>\n    <li><span class="tag open">미결</span>소매를 팔에서 본뜨는 방식을 확정할지 / 투구·갑옷 디자인에 보석탑다운 생김새를 어떻게 넣을지</li>\n    <li><span class="tag open">미결</span>특수 보석: 5종 목록 확정, 문스톤이 다이아몬드와 비슷해 보이는 문제, 일반 등급을 둘지 / 희귀 보석 천장(오래 안 나오면 확률 올리기)</li>\n    <li><span class="tag open">미결</span>광맥 하나의 단계 수(10~12 제안), 지도 2단 구조 확정, 엔딩 방향(탈출 / 지배)</li>')
# ---- legacy section
leg=f'''
<!-- 17 -->
<section id="legacy">
  <h2>17. 레거시 (지나간 시안과 버린 방식)</h2>
  <p>지금은 쓰지 않지만 다시 볼 수 있게 남겨 두는 기록. 캔버스의 옛 아트보드도 지우지 않고 모두 보관함.</p>
  <h3>L1. 점토 인형 느낌(3D 느낌) 병사 <span class="tag wip">레거시</span> 2026-11-25</h3>
  <p>2D 그림이지만 점토 인형처럼 부드러운 입체감이 있는 병사. 납작한 2D로 바꾸기 전까지의 기준이었음.</p>
  <p><img src="data:image/jpeg;base64,{b64('/tmp/legacy_clay.jpg')}" alt="점토 느낌 병사를 뽑은 과정 일곱 장: 애니풍으로 나온 것, 첫 병사, 빈손, 검이 얼굴을 가린 것, 자세 A, 자세 B, 팔 벌린 빈손" {IMG}></p>
  <p>뽑은 순서대로. ③이 그림체 기준, ⑥과 ⑦이 조립 시험에 쓴 그림</p>
  <p><img src="data:image/jpeg;base64,{clay_sheet}" alt="점토 느낌 병사의 부품 시트: 투구 쓴 머리, 몸통, 주먹 쥔 팔, 편 손 팔, 발 두 개" {IMG}></p>
  <p><img src="data:image/jpeg;base64,{clay_still}" alt="부품으로 조립한 점토 느낌 병사가 루비 검을 들고 대기, 공격 준비, 베기, 베기 끝 동작을 하는 장면" {IMG}></p>
  <p>위: 점토 느낌 부품 시트. 아래: 그 부품으로 조립한 병사 (검은 대장간 검 그대로)</p>
  <table>
    <tr><th style="width:36px">순서</th><th>해 본 방식</th><th>결과</th></tr>
    <tr><td>1</td><td>빈손 병사(③)를 오려서 대장간 검을 뒷손에 붙임. 주먹은 코드로 그려 덧붙임</td><td>검이 작고 쥔 것처럼 안 보임. 주먹을 덧붙이니 더 어색함. 쥔 손의 원본 그림이 없는 것이 원인</td></tr>
    <tr><td>2</td><td>검을 든 병사를 그림으로 뽑음: 앞으로 든 것(④), 뒷손에 든 자세 A(⑤), 앞손에 비스듬히 든 자세 B(⑥)</td><td>④는 검이 얼굴을 가림. A는 무기가 덜 보임. <strong>B가 가장 자연스러움</strong> (무기가 잘 보이는 앞손)</td></tr>
    <tr><td>3</td><td>자세 B 한 장에서 머리·몸통·팔·검·발을 오려내 움직임</td><td>팔과 검에 가려진 몸통을 추측해서 메워야 해서 얼룩과 울퉁불퉁한 등이 생김. 주먹과 손잡이가 한 덩어리, 뒷손은 팔 없이 손만 있음</td></tr>
    <tr><td>4</td><td>몸은 팔 벌린 빈손 그림(⑦)에서, 검 든 팔은 자세 B에서 가져와 크기를 95%로 맞춰 합침</td><td>몸통은 깨끗해졌지만 손과 검이 여전히 한 덩어리라 동작이 검에 붙어 다님</td></tr>
    <tr><td>5</td><td>부품 시트로 따로 뽑아 조립 (위 그림)</td><td>손과 검이 따로 움직여 자연스러워짐. <strong>이 조립 방식은 채택</strong>되어 납작한 2D에 그대로 씀</td></tr>
  </table>
  <p><img src="data:image/jpeg;base64,{b64('/tmp/legacy_cut.jpg')}" alt="한 장에서 오려낸 병사의 대기와 공격 장면. 손과 검이 한 덩어리로 움직임" {IMG}></p>
  <p>4번 방식(오려내기)의 결과. 버린 이유가 보이는 장면</p>
  <p><img src="data:image/jpeg;base64,{b64('/tmp/sword_ba.jpg')}" alt="점토 느낌 병사가 든 검의 손질 전과 후 비교" {IMG}></p>
  <p>코드로 그린 검을 점토 병사에 맞추려던 손질: 외곽선을 병사 굵기로, 왼쪽 위에서 드는 빛과 둥근 음영 추가. 나아지긴 했지만 차이가 크지 않았음</p>
  <p><img src="data:image/jpeg;base64,{clay_vs_flat}" alt="점토 인형 느낌 병사와 납작한 2D 병사가 같은 루비 검을 들고 대기와 베기 동작을 하는 비교" {IMG}></p>
  <p>왼쪽 점토 느낌, 오른쪽 납작한 2D (첫 번째 납작한 부품 시트). 이 비교를 보고 납작한 쪽으로 정함</p>
  <ul>
    <li><strong>바꾼 이유</strong>: 무기는 코드가 그리는 평평한 그림이라 점토 병사 손에서 겉돎 / 부품마다 빛과 그림자가 달라 이음새가 어긋남 / 소매를 떼려면 따로 뽑아야 함 / 장비 수십 종을 뽑을 때 음영을 맞추는 부담이 큼 / 납작한 쪽이 더 정감이 감</li>
    <li><strong>다시 쓰게 된다면 필요한 것</strong>: ③(그림체 기준), ⑦(가려진 곳 없는 몸), 부품 시트 원본, 아래 프롬프트 두 개, 검에 입체 음영을 입히는 코드(sword_clay.py), 조립 코드(rig7.py, rig8.py). 편 손이 회색으로 나와 다시 뽑아야 함. 조립 값: 머리 1.0배, 몸통 1.10배, 팔 1.12배, 발 1.30배 / 어깨 (−4, −128), 뒷어깨 (48, −128), 머리 (4, −150), 몸통 (0, −20)</li>
    <li>이때 정했다가 납작한 2D에도 그대로 가져간 것: 기본 투구와 기본 옷을 입은 기본 병사 / 부품 조립 / 무기는 코드로 그린 것을 쥠 / 뒤로 뺐다가 앞으로 베는 공격 / 갑옷의 특징은 가슴이 아닌 곳에 둠</li>
  </ul>
  <p>팔 벌린 빈손 병사(⑦) 프롬프트</p>
  <pre {PRE}>{P_CLAY_ARMS}</pre>
  <p>점토 느낌 부품 시트 프롬프트</p>
  <pre {PRE}>{P_CLAY_SHEET}</pre>
  <ul><li>파일: pixbypix-soldier-clay-legacy.zip (원본 그림 7장, 부품 시트, 시험 코드와 동작 GIF)</li></ul>

  <h3>L2. 완성 그림 한 장에서 오려내는 방식 <span class="tag wip">레거시</span></h3>
  <ul>
    <li>완성된 병사 그림에서 부위를 오려 뼈대에 붙이는 방식. 겹친 부분(주먹과 손잡이, 팔에 가린 몸통)이 원래 한 덩어리라 움직임이 붙어 보이고, 가려진 곳을 메우면 얼룩이 생김</li>
    <li>배운 것: 움직일 부품은 처음부터 서로 닿지 않게 따로 뽑아야 함. 장비도 마찬가지 (입은 모습에서 오려내지 않고 부품으로 뽑음)</li>
  </ul>

  <h3>L3. 납작한 2D 부품 시트 1차와 눈 위치 안 <span class="tag wip">레거시</span></h3>
  <ul>
    <li>1차 시트: 투구와 머리, 소매와 팔이 붙어서 나옴. 소매는 색으로 잘라 떼고 맨팔은 살색 막대로 그려 넣어 시험함 → 투구·소매·맨팔을 따로 뽑는 2차 시트(지금 기준)로 대체</li>
    <li>눈을 얼굴 안쪽으로 20만큼 옮긴 안: 두 눈이 여유 있게 들어와 표정이 사는 장점. 비교 뒤 받은 그대로(눈이 오른쪽 끝에 모인 형태)를 고름</li>
    <li>병사 가슴이나 투구에 보석 한 알 표식을 다는 안: 개성은 장비에서 나오므로 넣지 않음</li>
  </ul>

  <h3>L4. 코드로 그린 병사 v4 <span class="tag wip">레거시</span> 2026-11-24</h3>
  <ul>
    <li>도형으로 그린 병사. Tiny Kingdom의 비율과 선 굵기를 기준으로 삼음. 캔버스 <a href="https://claude.ai/artifact/MJnbae8TRgoNMrxrtt7c5j#artboard-BaseSoldierV4">S</a>(기본 병사 v4), <a href="https://claude.ai/artifact/MJnbae8TRgoNMrxrtt7c5j#artboard-SwordMotions">T</a>(검 병사 동작 세트), <a href="https://claude.ai/artifact/MJnbae8TRgoNMrxrtt7c5j#artboard-BaseSoldier">P</a>(그 이전 시안), <a href="https://claude.ai/artifact/BmATiHHMpgBDpLzrdQdp1j">병사 장비 데모</a></li>
    <li>바꾼 이유: 도형 조합 티가 나서 출시 품질이 안 됨. AI 그림 + 코드 조립으로 전환</li>
    <li>지금도 유효한 것: 짤막한 몸 + 굵은 외곽선 + 점 눈 / 기본 몸에 장비를 덧입히는 구조 / 어깨 조각 없이 몸통 한 조각 + 소매 색 / 벙어리 주먹 / 대기 중 숨 쉬기와 깜빡임 / 편 구분은 발밑 고리 색</li>
    <li>무기 틀 그림(검·활·지팡이 8종 카드) 속 병사와 무기는 이 시절의 코드 그림. 칸 배치만 확정이고 그림은 새 그림체로 다시 그릴 예정</li>
  </ul>

  <h3>L5. 코드로 그린 보석 블록 (크리스털 스타일 v3, v4) <span class="tag wip">레거시</span> 2026-11-23</h3>
  <ul>
    <li>계단식 커팅의 크리스털 블록, 테두리 없음. 티어는 탁한 원석 / 맑은 보석 / 속에서 빛이 도는 보석 / 진한 색 + 대각선 반사. 캔버스 <a href="https://claude.ai/artifact/MJnbae8TRgoNMrxrtt7c5j#artboard-GemSetV3">I</a>, 파일 pixbypix-gem-blocks-v4.zip</li>
    <li>바꾼 이유: 도형 조합 티가 남 → AI로 무색 틀을 뽑고 코드로 색을 입히는 "보석 그림 파이널"로 대체 (4장)</li>
    <li>보석 그림을 정하는 과정에서 버린 것: 면이 잘게 쪼개진 사실적인 보석(복잡하고 위쪽이 납작해짐) / 흰 배경(흰 광택이 배경과 붙어 모서리가 잘림 → 진한 회색 배경으로) / 영웅·전설의 별표 모양 반짝이 장식 / 마름모는 다섯 번 뽑아도 안 맞아 네모 틀을 45° 돌려 쓰다가 나중에 깨끗하게 다시 뽑음 / 일반 등급이 희귀와 구분이 안 돼 면 없는 매끈한 돌로 바꿈 / 중간 버전 파일 pixbypix-gem-shapes(v1~v7).zip</li>
    <li>전투용 검에서 버린 것: 등급에 따라 검의 윤곽을 바꾸는 안 / 보석 그림을 칸마다 타일처럼 찍는 안 → 무늬가 칸을 넘어 이어지는 격자로 확정 (5장)</li>
  </ul>

  <h3>L6. 코드로 그린 화면 시안과 첫 AI 시험 <span class="tag wip">레거시</span></h3>
  <ul>
    <li>탑 단면도, 대장간, 광맥 상세 지도(캔버스 Y, Z, AA, AB, AC): 구조와 배치는 유효(8장). 그림은 도형 조합 티가 나서 AI 이미지로 다시 만들 예정. 글씨체는 동해 독도체로 정함</li>
    <li>불 골렘: Leonardo로 뽑은 첫 시험. 그림체 기준(보석)을 정하기 전이라 쓰지 않음. 보석이 몸에 박힌 모습으로 다시 뽑을 예정</li>
  </ul>
</section>
'''
i=s.index('</main>'); s=s[:i]+leg.lstrip('\n')+'\n'+s[i:]
rep('  <a href="#decisions">16. 결정 로그</a>\n','  <a href="#decisions">16. 결정 로그</a>\n  <a href="#legacy">17. 레거시</a>\n')
rep('버전 0.49 · 최종 수정 2026-11-25','버전 0.50 · 최종 수정 2026-11-25')
i=s.index('id="decisions"'); j=s.index('<tr><td>',i)
s=s[:j]+'''<tr><td>2026-11-25</td><td>기획서에 17장 레거시를 만들어 지나간 시안(점토 느낌 병사, 오려내기 방식, 코드 그림 병사·보석·화면)을 그림과 함께 보관. 6장에 기본 병사의 부품·조립 값·동작·프롬프트를 기록</td><td>다시 쓰게 될 때 필요한 것이 한곳에 있어야 함. 확정된 것과 지나간 것이 섞여 보이지 않게 함</td></tr>
    <tr><td>2026-11-25</td><td>공격 동작을 "뒤로 뺐다가 앞으로 베기"로 변경. 주먹은 팔에 속하고 무기는 주먹에서 따로 돎</td><td>팔이 짧아 머리 위로 들면 얼굴을 가림. 손과 무기가 한 덩어리면 동작이 붙어 보임</td></tr>
    '''+s[j:]
open('pixbypix-sot.html','w').write(s); print(len(s))
# zips
os.chdir('/home/claude')
open('soldier_base/prompt_parts_sheet.txt','w').write(P_FLAT+'\n')
with zipfile.ZipFile('pixbypix-soldier-base.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir('soldier_base')): z.write('soldier_base/'+f,'parts/'+f if f.endswith('.png') else f)
    z.write('/mnt/user-data/uploads/7d3aa584-image.jpg','source/parts_sheet_v2.jpg'); z.write('/mnt/user-data/uploads/8280f3f0-image.jpg','source/soldier_single.jpg'); z.write('/mnt/user-data/uploads/8772b24a-image.jpg','source/parts_sheet_v1_legacy.jpg')
    z.write('rig/rig10.py','code/rig10.py'); z.write('rig/sword.png','code/sword.png'); z.write('rig/soldier_flat2.gif','soldier_flat.gif')
with zipfile.ZipFile('pixbypix-soldier-clay-legacy.zip','w',zipfile.ZIP_DEFLATED) as z:
    for n,i_ in enumerate(['3e4af815','855e88b6','6e9823a9','c81d0a62','a1473ee5','1cc1f62b','cf74ad13'],1): z.write(f'/mnt/user-data/uploads/{i_}-image.jpg',f'source/{n:02d}_{i_}.jpg')
    z.write('/mnt/user-data/uploads/88aeeed9-image.jpg','source/parts_sheet_clay.jpg'); z.write('/mnt/user-data/uploads/10cff101-image.jpg','source/06b_pose_b_variant.jpg')
    for f in ['cut4.py','rig4.py','cut5.py','rig5.py','rig7.py','rig8.py','sword_clay.py','sword.png','soldier_motion4.gif','soldier_motion5.gif','soldier_motion7.gif','soldier_motion8b.gif','sword_before_after.png','clay_vs_flat.png']: z.write('rig/'+f,('code/' if f.endswith(('.py','sword.png')) else 'result/')+f)
    z.writestr('prompts.txt','[arms-spread empty-handed soldier]\n'+P_CLAY_ARMS+'\n\n[clay parts sheet]\n'+P_CLAY_SHEET+'\n')
print(os.path.getsize('pixbypix-soldier-base.zip'),os.path.getsize('pixbypix-soldier-clay-legacy.zip'))
