import re, base64, io, os, shutil, zipfile, html, sys, glob
from PIL import Image
sys.path.insert(0,'/tmp/sotwork'); import prompts5 as P
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); E_=html.escape; A='/home/claude/armor/'; R='/home/claude/rig/'; U='/mnt/user-data/uploads/'
def jpg(p,w,q=86,box=None):
    im=Image.open(p).convert('RGB')
    if box: im=im.crop(box)
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def gif(p): return 'data:image/gif;base64,'+base64.b64encode(open(p,'rb').read()).decode()
def rep(old,new):
    global s
    assert s.count(old)==1,(old[:60],s.count(old)); s=s.replace(old,new)
NOTE=lambda x:'<p style="border-left:4px solid #e0a030;padding:6px 10px;background:rgba(224,160,48,.12);font-size:14px"><strong>갱신 2026-11-28:</strong> '+x+'</p>'
IMG=lambda src,alt,w='100%':'<img src="'+src+'" alt="'+alt+'" style="max-width:'+w+';border-radius:8px;vertical-align:top">'
PR=lambda title,txt:'<details><summary>프롬프트: '+title+'</summary><pre style="white-space:pre-wrap">'+E_(txt)+'</pre></details>\n  '
rep('버전 1.02 · 최종 수정 2026-11-27','버전 1.03 · 최종 수정 2026-11-28')
st=Image.open(A+'pixbypix-armor-side-on-soldier-v2-stills.jpg'); h6=st.height//6
blk='''<h3 id="armor-restart">갑옷 다시 시작: 큰 결정판, 옆모습 조각, 살색 어깨 <span class="tag ok">방식 확정 2026-11-28</span></h3>
  <p>보류했던 갑옷을 "목표 그림 먼저" 순서로 다시 시작함. 시험 대상은 그대로 영웅 비늘 갑옷. 아래가 지금의 기준이고, 위 "갑옷 시험"의 코드 방식(비늘 밭, 굴곡 A~D)은 참고로만 남김.</p>
  <h4>확정한 것 (사용자, 2026-11-28)</h4>
  <table>
    <tr><th>무엇</th><th>결정</th><th>이유</th></tr>
    <tr><td>보석을 박는 방식</td><td><strong>가슴판 전체가 큰 결정판 한 장</strong>(세 방식 중 2번). 그 위에 검과 같은 굴곡 되살리기를 얹어 갑옷의 안쪽 무늬(비늘)가 유리 너머처럼 은은히 비침</td><td>검과 구조가 같음(칼날 = 가슴판, 손잡이 = 테두리). 넓게 이어진 결정이라 검과 한 게임으로 보임. 병사 크기에서 색이 가장 잘 읽힘. 검의 코드를 거의 그대로 씀. 등급은 재질로 갈리므로 안쪽 무늬가 크게 보일 필요는 없음(사용자)</td></tr>
    <tr><td>보석이 들어가는 곳</td><td><strong>판(플레이트)에만.</strong> 허리띠의 홈, 목깃, 판 밑의 바탕, 아래 치마 조각에는 보석 색을 넣지 않음. 그 부분은 등급의 재질로 멋을 냄</td><td>유저는 정면의 판에만 보석을 끼움. 다른 곳까지 보석 색이 번지면 어색함(사용자)</td></tr>
    <tr><td>병사에 입히는 방법</td><td>갑옷마다 그림 두 장: <strong>정면</strong>(세공 화면. 보석을 끼우는 곳)과 <strong>옆모습 조각</strong>(병사용). 옆모습 조각은 병사 몸통 조각과 같은 윤곽이고, 앞판과 등판이 이어진 채 옆으로 돌아 있으며, <strong>팔 구멍이 팔의 회전축 자리</strong>에 있음. 몸통 조각을 빼고 그 자리에 끼움(레고식)</td><td>병사는 팔이 몸통 한가운데에서 나옴. 정면 그림을 그대로 끼우면 팔 구멍(양옆)과 팔이 나오는 곳이 어긋남(사용자)</td></tr>
    <tr><td>팔 구멍과 어깨</td><td>팔 구멍은 처음 크기 그대로. 그 안을 <strong>병사 살색의 둥근 어깨</strong>로 채움. 이 어깨는 갑옷이 아니라 병사 몸의 일부라서 <strong>기본 병사 공통</strong>(갑옷이 바뀌어도 같음)</td><td>맨팔은 구멍보다 얇아 검은 구멍이 크게 남음. 구멍을 줄이면 공격할 때 보이는 자리가 너무 좁음(사용자)</td></tr>
    <tr><td>소매</td><td><strong>갑옷 그림에 있는 것만 입혀짐.</strong> 소매가 없는 갑옷이면 맨살. 코드가 임의로 소매를 만들어 입히지 않음. 소매나 어깨를 덮고 싶으면 그 갑옷의 디자인에 넣음</td><td>유저가 만든 갑옷에 없는 것을 코드가 더하면 원하지 않을 수 있음(사용자)</td></tr>
    <tr><td>병사 위의 색</td><td>정면 갑옷을 왼쪽 반과 오른쪽 반으로 나눔. <strong>왼쪽 반의 색 → 병사의 앞쪽 반(보는 방향), 오른쪽 반의 색 → 병사의 뒤쪽 반(등 쪽)</strong></td><td>앞판과 같은 판을 등에도 붙였다고 보면 옆에서 볼 때 앞판의 한쪽 반과 등판의 다른 쪽 반이 보임. 유저가 끼운 색이 전부 병사에 나타남(사용자)</td></tr>
  </table>
  <h4>검토중, 아직 안 정한 것</h4>
  <ul>
    <li><span class="tag wip">검토중</span> <strong>귀여운 비율.</strong> 처음 받은 갑옷은 어깨 넓고 허리 잘록한 어른 몸통이라 2등신 병사와 안 맞고 무거워 보였음(사용자: "캐릭터나 검은 귀여운 느낌인데 갑옷은 너무 헤비하지 않나"). 세로를 0.66 으로 누른 그림으로 다시 받아 짧고 둥근 모양으로 바꿈. 지금 시험은 전부 이 모양 기준</li>
    <li><span class="tag wip">검토중</span> <strong>넓은 판용 보석 네 등급.</strong> 일반(거친 원석), 영웅(맑은 결정), 전설(빛과 반짝임)은 한눈에 갈림. 희귀는 두 번 실패(한 번은 영웅과 같음, 한 번은 색이 빠져 흰 수정) → 다시 받아야 함. 비늘이 이 그림에서 안 보여도 됨(비늘은 빈 틀에서 코드로 얹음)</li>
    <li><span class="tag wip">검토중</span> <strong>방어구의 그림 수준.</strong> 사용자: "무기가 멋있는 건 이해되는데 방어구까지 고퀄일 필요가 있나." 병사 위에서는 작고 팔에 절반이 가려짐. 조립이 되는지부터 확인했고 수준은 따로 정함. 줄이는 방법 하나: 옆모습 조각을 갑옷마다(8장)가 아니라 등급마다(4장) 한 장</li>
    <li><span class="tag wip">검토중</span> 병사 위의 보석 색은 옆모습 조각의 붉은 자리를 코드로 물들임(미리보기만 있음. 팔 구멍과 이음선의 왼쪽 = 등, 오른쪽 = 앞). 그 크기에서는 칸 단위까지 보일 필요 없음</li>
    <li><span class="tag open">미정</span> 가장 싼 천 갑옷에서도 큰 결정판이 어울리는지 / 소매나 어깨가 있는 갑옷(전설) 시험 / 기본 옷(지금은 회색 긴 소매)을 어떻게 바꿀지 / 갑옷 8종의 구분(보석 창의 모양과 테두리가 맡아야 함) / 투구 / 정면 빈 틀을 세공 화면에 올리는 코드(검의 import_weapon.py 를 넓은 판에 맞추기)</li>
  </ul>
  <h4>1. 보석을 박는 세 가지 방식 → 2번</h4>
  <p>'''+IMG(jpg(U+'71d480c8-image.jpg',1000),'같은 비늘 갑옷에 루비를 세 가지로 박은 그림: 1 비늘마다 보석, 2 가슴 전체가 큰 결정판, 3 강철에 큰 보석 몇 알','62%')+'''</p>
  <ul>
    <li>1 비늘마다 보석: 무늬가 가장 잘 삶. 그러나 작은 알갱이라 검과 다른 게임처럼 보이고, 조각 무늬가 있는 갑옷만 가능, 조각마다 보석을 그리는 코드가 새로 필요</li>
    <li>2 큰 결정판(고름): 검과 같은 구조. 치르는 값 = 보석이 덮은 자리의 재질은 안 보임 → 재질 차이는 테두리가, 여덟 벌의 구분은 보석 창의 모양이 맡아야 함</li>
    <li>3 큰 보석 몇 알: 이해하기 쉽지만 대부분이 강철이라 색이 적고 병사 크기에서 점으로 보임</li>
    <li>2번에 검의 굴곡 식(세기 0.75)을 그대로 얹으면 비늘이 결정 아래로 비침(아래 그림. 비늘 무늬는 1번 그림에서 빌린 미리보기, 코드: armor/mock_relief_m2.py). 실제로는 빈 갑옷의 무늬에서 가져옴</li>
  </ul>
  <p>'''+IMG(jpg(A+'pixbypix-armor-method2-relief-compare.jpg',1500,84),'2번 갑옷에 굴곡을 얹은 비교: 없음, 0.5, 0.75')+'''</p>
  <h4>2. 무거운 모양 → 귀여운 비율, 보석 네 등급</h4>
  <p>'''+IMG(jpg(U+'e295c914-image.jpg',800),'처음 받은 네 등급(어른 몸통 모양). 희귀와 영웅이 거의 같음','32%')+' '+IMG(jpg(U+'f201a8a6-image.jpg',800),'귀여운 비율로 다시 받은 영웅 비늘 갑옷(정면, 보석이 채워진 목표 그림)','32%')+' '+IMG(jpg(U+'8c28711d-image.jpg',800),'귀여운 비율의 네 등급. 희귀가 흰 수정으로 나옴','32%')+'''</p>
  <ul>
    <li>왼쪽: 처음 네 등급(일반, 희귀, 영웅, 전설). 희귀 ≈ 영웅. 가운데: 귀여운 비율의 영웅 갑옷 = <strong>지금의 정면 목표 그림</strong>(armor/armor_chibi_clean_1024_v2.jpg). 오른쪽: 그 모양의 네 등급. 희귀가 색이 빠짐</li>
    <li>정면 그림에서 고칠 것(확정 사항 반영): 허리띠 가운데의 붉은 보석 → 금(보석은 판에만)</li>
  </ul>
  <h4>3. 병사에 입히기: 옆모습 조각</h4>
  <p>'''+IMG(jpg(A+'pixbypix-armor-soldier-side-reference-1024.png',700,box=(212,212,812,812)),'코드로 만든 참고 그림: 병사 몸통 윤곽에 정면 갑옷을 옆으로 돌려 채우고 팔 회전축 자리에 팔 구멍','24%')+' '+IMG(jpg(U+'87630ab5-image.jpg',700,box=(212,212,812,812)),'Leonardo 가 다시 그린 옆모습 조각','24%')+' '+IMG(jpg(A+'pixbypix-armor-halves-color-rule.jpg',1500,84),'색 규칙: 정면의 왼쪽 반 루비, 오른쪽 반 사파이어 → 병사의 앞쪽 반 루비, 뒤쪽 반 사파이어','50%')+'''</p>
  <ul>
    <li>참고 그림은 코드가 만듦(rig/make_armor_side_ref.py): 병사 몸통 조각의 윤곽(높이 500 으로 키움) 안에, 정면 갑옷의 가운데(가로 20%~80%: 목깃, 가슴판, 허리띠)를 원통에 감아 45도 돌려 채움. 등 쪽은 앞판 무늬를 거울처럼 이어 붙임. 팔 구멍 = 팔 회전축을 몸통 조각 안의 좌표로 옮긴 곳에서 11 아래, 가로 반지름 25 · 세로 27(조립 배율 기준. 참고 그림에서는 x 3.4), 강철 고리와 징 여섯, 아래로 허리띠까지 강철 이음 띠</li>
    <li>모양과 방향은 이 그림이 정하고 Leonardo 는 깨끗하게 다시 그리기만 함(검에서 배운 "비율은 글이 아니라 그림으로"). 배경이 흰색으로 바뀌어 와도 자르는 데 문제없음. 병사용 조각은 작게 쓰므로(조립 크기 124 x 147) 업스케일하지 않음</li>
    <li>끼우는 코드(rig/armor_side_assemble.py): 조각을 배경에서 오림 → 조각 안에서 가장 큰 어두운 덩어리(중심 높이 25%~70%)를 팔 구멍으로 찾음 → 조각을 몸통 조각의 높이에 맞춤 → 팔 구멍 중심이 팔 회전축보다 9 아래에 오도록 몸통의 기준점을 옮김 → 구멍 안에 살색 어깨(구멍 반지름의 0.90, 가장자리는 살색의 0.80 배로 그늘) → 소매는 그리지 않음(맨살). 살색은 팔 조각의 밝은 픽셀의 중앙값(250, 204, 165)</li>
    <li>색 규칙 미리보기(rig/armor_halves_demo.py): 붉은 자리의 색상만 바꿈. 조각에서 팔 구멍 중심의 왼쪽 = 등, 오른쪽 = 앞</li>
  </ul>
  <p>'''+IMG(jpg(A+'pixbypix-armor-armhole-options.jpg',1700,84),'팔 구멍 네 가지 비교: 지금, 살색 어깨로 채움(고름), 구멍을 줄임, 줄이고 채움')+'''</p>
  <p>'''+IMG(jpg(A+'pixbypix-armor-bare-arm-vs-sleeve.jpg',1700,84),'맨살 팔과 보석 색 소매 비교')+'''</p>
  <p>'''+IMG(gif(A+'pixbypix-armor-side-on-soldier-v2.gif'),'확정한 조립(옆모습 조각 + 살색 어깨 + 맨살)으로 돌린 네 동작: 대기, 걷기, 공격, 피격과 쓰러짐')+'''</p>
  <ul>
    <li>위에서부터: 팔 구멍 네 가지(사용자가 두 번째 "살색 어깨로 채움"을 고름) · 맨살과 코드 소매 비교(맨살로. 소매는 갑옷 그림에 있을 때만) · 확정한 조립으로 돌린 네 동작</li>
    <li>알게 된 것: 병사 위에서는 팔이 가슴 가운데를 가림. 게임 속 크기에서는 붉은 몸통이 한 덩어리로 읽히고, 정면으로 끼운 것과 돌려 끼운 것의 차이는 작음. 그래도 크게 볼 때(장비 화면)와 조립의 일관성을 위해 옆모습 조각으로 감</li>
  </ul>
  <details><summary>버린 시도: 정면 그대로 끼우기, 24도 돌리기, 어깨 덮개, 코드 소매, 구멍 줄이기</summary>
  <p>'''+IMG(jpg(A+'pixbypix-chibi-armor-on-soldier-turned.jpg',1600,82),'정면 그대로 끼움과 코드로 24도 돌려 끼움')+'''</p>
  <p>'''+IMG(jpg(A+'pixbypix-armor-shoulder-cap-assembly.jpg',1600,82),'돌려 끼움 + 팔 회전축에 어깨 덮개')+'''</p>
  <p>'''+IMG(jpg(A+'pixbypix-armor-sleeve-options.jpg',1600,82),'코드로 만든 소매 세 가지: 회색, 강철 + 금 소맷부리, 보석 색 + 강철·금 소맷부리')+'''</p>
  <ul>
    <li>정면 그대로(rig/armor_on_soldier.py): 팔 구멍이 양옆이라 팔이 가슴판 한가운데에서 나옴</li>
    <li>코드로 24도 돌리기(같은 파일의 turn): 줄마다 원통으로 보고 돌림. 등 쪽 가장자리가 거칠고, 팔 구멍 문제는 그대로</li>
    <li>어깨 덮개를 팔 회전축에 얹기(rig/armor_cap_mock.py): 이음매를 가리는 눈속임. 사용자: "팔이 나오는 곳이 갑옷의 팔 구멍이어야" → 옆모습 조각으로</li>
    <li>코드 소매(rig/armor_sleeve_mock.py): 팔 윤곽에서 만든 소매에 색과 소맷부리를 입힘. 한 벌로 읽히지만 유저가 만들지 않은 것을 코드가 더함 → 쓰지 않음. 소매 있는 갑옷을 만들 때 참고</li>
    <li>구멍을 2/3 로 줄이기(rig/armor_hole_mock.py 의 shrink): 공격할 때 보이는 자리가 좁아 보임 → 쓰지 않음</li>
  </ul></details>
  <h4>배운 것 (Leonardo)</h4>
  <ul>
    <li><strong>목표 그림을 먼저 받으면 방향이 바로 잡힘.</strong> 코드부터 맞추던 지난 시험은 "애매"했고, 세 방식을 한 장에 그리게 하자 한 번에 골라짐</li>
    <li>프롬프트에 "small round cartoon soldier 에게 맞는"이라고 쓰면 다리와 발까지 그림 → 코드로 지운 그림을 붙이고 "허리띠 아래에는 아무것도 없음"으로 다시</li>
    <li>"milky, cloudy"만 쓰면 색이 빠져 흰 수정이 됨 → 낮은 등급이라도 색(같은 붉은색)을 반드시 적음</li>
    <li>네 등급을 한 장에 받을 때 글자 금지를 써도 등급 이름을 적어 넣음. 갑옷 밖이면 잘라 쓰면 됨. 갑옷 안(허리띠)에 들어가면 다시 받음</li>
    <li>여기서도 통한 것: 모양·비율·방향은 코드로 고친 그림 한 장이 정하고, 글은 "KEEP … CHANGE only …"로 그리는 방식만 바꿈</li>
  </ul>
  <h4>다음에 받을 것 (순서대로)</h4>
  <ol>
    <li><strong>정면 빈 갑옷</strong>(보석 없는 틀): 참고 그림 = 정면 목표 그림의 붉은 결정을 회색으로, 허리띠 보석을 금으로 바꾼 것(armor/make_blank_ref.py). 받은 뒤 업스케일(Upscaler → Pro, Precise, 2x, Fix AI Image Artifacts 켬) → 세공 화면에 올림</li>
    <li><strong>희귀 등급 다시</strong>: 넓은 판용 재질 네 등급을 완성</li>
    <li><strong>옆모습 조각의 허리띠 보석 → 금</strong></li>
    <li>그다음: 가장 싼 천 갑옷 한 벌을 같은 순서(정면 목표 → 빈 틀 → 옆모습)로 시험 → 통하면 8종 디자인. 소매·어깨는 전설 갑옷에서 시험. 투구도 같은 방식으로</li>
  </ol>
  <p>'''+IMG(jpg(A+'pixbypix-armor-chibi-blank-reference-1024.png',700,box=(170,190,850,770)),'정면 빈 갑옷을 받기 위한 참고 그림: 가슴판을 회색으로, 허리띠 보석을 금으로','30%')+'''</p>
  '''+PR('보석을 박는 세 가지 방식 (쓴 것)',P.THREE)+PR('네 등급, 첫 모양 (쓴 것)',P.TIERS1)+PR('귀여운 비율로 (쓴 것. 발까지 그려져 나옴)',P.CHIBI)+PR('발 지우기 (쓴 것)',P.NOFEET)+PR('귀여운 비율의 네 등급 (쓴 것. 희귀가 흰 수정으로 나옴)',P.TIERS2)+PR('병사용 옆모습 조각 (쓴 것)',P.SIDE)+PR('정면 빈 갑옷 (다음에 돌릴 것)',P.BLANK)+PR('희귀 등급만 다시 (다음에 돌릴 것)',P.RAREFIX)+PR('옆모습 조각의 허리띠 보석을 금으로 (다음에 돌릴 것)',P.SIDE2)+PR('살짝 돌린 몸통 + 어깨 덮개 (돌리지 않음, 버린 방식)',P.PARTS)+PR('팔 구멍을 줄인 옆모습 조각 (돌리지 않음, 버린 방식)',P.SMALLHOLE)
anchor='<h3>방어구 구성 <span class="tag idea">대체됨 2026-11-27</span></h3>'; rep(anchor,blk+anchor)
rep('<h3>갑옷 시험: 영웅 비늘 갑옷 <span class="tag open">보류 2026-11-27</span></h3>','<h3>갑옷 시험: 영웅 비늘 갑옷 <span class="tag open">보류 2026-11-27</span></h3>\n  '+NOTE('갑옷을 다시 시작해 방식을 확정함 → 아래 <a href="#armor-restart">"갑옷 다시 시작"</a>이 지금의 기준. 이 절은 지난 시험의 기록으로 남김(넓은 판에는 "늘리지 않고 덮기"가 필요하다는 것, 도구들은 그대로 유효).'))
rep('<li><span class="tag open">미정</span> 세공 화면의 갑옷 그림(정면, 크고 화려함)과 병사가 입는 그림(납작한 작은 몸통 + 소매)을 한 장으로 쓸지 따로 받을지. 시험용 갑옷으로 확인</li>','<li><span class="tag ok">확정 2026-11-28</span> 세공 화면의 갑옷 그림(정면)과 병사가 입는 그림(옆모습 조각)은 <strong>따로 한 장씩</strong>. 옆모습의 참고 그림은 정면에서 코드로 만듦 → 아래 "갑옷 다시 시작"</li>')
rep('<li><span class="tag wip">검토중</span>소매 만드는 법:','<li><span class="tag ok">갱신 2026-11-28</span> 갑옷의 조립이 바뀜: 갑옷 = <strong>옆모습 몸통 조각 한 장</strong>(팔 구멍이 팔 회전축에 옴) + 구멍 안의 <strong>살색 둥근 어깨</strong>(병사 몸의 일부, 기본 병사 공통). <strong>소매는 갑옷 그림에 있을 때만 입혀지고 없으면 맨살.</strong> 위 표의 "몸통 1장 + 소매"와 아래 "소매 만드는 법"은 소매가 있는 갑옷을 만들 때의 방법으로 남김. 자세한 것은 "갑옷 다시 시작"(이 장의 앞쪽). 기본 옷(지금은 회색 긴 소매)을 어떻게 바꿀지는 미정</li>\n    <li><span class="tag wip">검토중</span>소매 만드는 법:')
# 0장
rep('<tr><td>방어구</td><td>재질 축 없이 등급만, 부위는 투구와 갑옷</td><td>등급 = 재질 사다리(천, 가죽, 사슬·비늘, 금장 판금), 칸 수(갑옷 65%, 투구 35%)</td><td><strong>보석이 박힌 갑옷의 모습(보류)</strong>, 세공 화면 그림과 병사 그림의 관계, 기본 병사 차림을 천으로</td></tr>',
    '<tr><td>방어구</td><td>재질 축 없이 등급만, 부위는 투구와 갑옷. <strong>(2026-11-28) 보석은 가슴판에만, 큰 결정판 한 장 + 무늬가 비침. 병사용은 옆모습 조각을 몸통 자리에 끼움. 소매는 갑옷 그림에 있을 때만. 색 규칙(정면 왼쪽 반 → 병사 앞, 오른쪽 반 → 병사 뒤)</strong></td><td>등급 = 재질 사다리(천, 가죽, 사슬·비늘, 금장 판금), 칸 수(갑옷 65%, 투구 35%), 귀여운 비율, 넓은 판용 보석 네 등급(희귀 다시), 방어구의 그림 수준</td><td>정면 빈 갑옷과 세공 화면 등록, 천 갑옷에서도 통하는지, 소매·어깨 있는 갑옷, 기본 병사 차림을 천으로, 투구</td></tr>')
rep('<tr><td>병사</td><td>납작한 2D 부품 조립, 검·활·지팡이를 쥐는 자세와 동작</td><td>소매를 팔에서 본뜨는 방식</td><td>무기 종류별 동작 차이(단검과 대검), 표정</td></tr>',
    '<tr><td>병사</td><td>납작한 2D 부품 조립, 검·활·지팡이를 쥐는 자세와 동작. <strong>(2026-11-28) 갑옷의 팔 구멍 안은 살색 둥근 어깨(기본 병사 공통), 갑옷에 소매가 없으면 맨살</strong></td><td>소매를 팔에서 본뜨는 방식(소매 있는 갑옷용)</td><td>기본 옷의 소매, 무기 종류별 동작 차이(단검과 대검), 표정</td></tr>')
rep('    <li>먼저 할 것: <strong>A</strong>','    <li><strong>(2026-11-28) E 방어구는 시작됨.</strong> 방식은 확정(6장 "갑옷 다시 시작"). 이어서 할 일은 그 절의 "다음에 받을 것": 정면 빈 갑옷 → 희귀 등급 → 옆모습 조각의 허리띠 → 천 갑옷 시험</li>\n    <li>먼저 할 것: <strong>A</strong>')
# 14장
rep('<li><span class="tag open">미결</span>(2026-11-27 추가) 보석이 박힌 갑옷의 모습(보류), 세공 화면의 갑옷 그림을 병사에게 그대로 입힐 수 있는지, 기본 병사 차림을 천으로 바꾸기</li>',
    '<li><span class="tag ok">해결 2026-11-28</span>보석이 박힌 갑옷의 모습(큰 결정판 + 무늬 비침, 보석은 판에만), 세공 화면의 갑옷 그림과 병사 그림의 관계(정면 1장 + 옆모습 조각 1장, 팔 구멍과 살색 어깨). 6장 "갑옷 다시 시작"</li>\n    <li><span class="tag open">미결</span>(2026-11-28 추가) 천 갑옷에서도 큰 결정판이 어울리는지 / 소매·어깨가 있는 갑옷을 어떻게 그리고 끼울지 / 기본 병사 차림(천, 소매) / 방어구의 그림 수준과 옆모습 조각을 등급마다 한 장으로 줄일지 / 넓은 판용 희귀 등급 / 여러 색을 섞어 끼웠을 때 병사 위의 색을 반씩 말고 더 잘게 나눌지 / 투구</li>')
# 결정 로그
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>갑옷의 보석은 가슴판 전체가 큰 결정판 한 장</strong>(세 방식 중 2번) + 검과 같은 굴곡 되살리기로 안쪽 무늬가 비침. <strong>보석은 판에만</strong>(허리띠, 바탕, 아래 조각에는 넣지 않음)</td><td>검과 같은 구조라 한 게임으로 보이고 코드도 같이 씀. 등급은 재질로 갈리므로 무늬가 크게 보일 필요 없음. 유저는 정면의 판에만 끼움</td></tr>
    <tr><td>2026-11-28</td><td><strong>갑옷은 그림 두 장: 정면(세공 화면) + 옆모습 조각(병사).</strong> 옆모습 조각은 병사 몸통 조각 자리에 끼우고 팔 구멍이 팔 회전축에 옴. 구멍 안은 살색 둥근 어깨(기본 병사 공통, 구멍 크기는 그대로)</td><td>팔이 나오는 곳이 갑옷의 팔 구멍이어야 조립식 설계가 맞음. 구멍을 줄이면 공격할 때 좁아 보임</td></tr>
    <tr><td>2026-11-28</td><td><strong>소매는 갑옷 그림에 있는 것만. 없으면 맨살.</strong> 병사 위의 색은 정면의 왼쪽 반 → 앞쪽 반, 오른쪽 반 → 뒤쪽 반</td><td>유저가 만들지 않은 것을 코드가 더하지 않음. 앞판과 같은 판을 등에도 붙였다고 보면 자연스럽고, 끼운 색이 전부 보임</td></tr>''')
# 코드 묶음
C='/tmp/bundle/code'; os.makedirs(C+'/armor',exist_ok=True); os.makedirs(C+'/rig',exist_ok=True)
for f in glob.glob(A+'*.py'): shutil.copy(f,C+'/armor/')
for f in ['armor_on_soldier.py','armor_cap_mock.py','make_armor_parts_ref.py','make_armor_side_ref.py','armor_side_assemble.py','armor_sleeve_mock.py','armor_sleeve_bare.py','armor_hole_mock.py','armor_halves_demo.py']: shutil.copy(R+f,C+'/rig/')
shutil.copy(U+'71d480c8-image.jpg',A+'armor_3ways_1024.jpg')
for f in ['armor_3ways_1024.jpg','armor_4tiers_target_1024_v1.jpg','armor_chibi_1024_v1.jpg','armor_chibi_clean_1024_v2.jpg','armor_chibi_4tiers_1024_v1.jpg','armor_chibi_side_1024_v1.jpg','pixbypix-armor-blank-scale-1024.jpg','pixbypix-gem-look-reference-epic-ruby-sword.png','pixbypix-armor-crystal-plate-4tiers-reference-1024.png','pixbypix-armor-crystal-plate-relief-4tiers-reference-1024.png','pixbypix-armor-chibi-proportion-reference-1024.png','pixbypix-armor-chibi-no-feet-1024.png','pixbypix-armor-chibi-4tiers-reference-1024.png','pixbypix-armor-soldier-parts-reference-1024.png','pixbypix-armor-soldier-side-reference-1024.png','pixbypix-armor-side-small-hole-reference-1024.png','pixbypix-armor-chibi-blank-reference-1024.png','pixbypix-armor-halves-color-rule.jpg','pixbypix-armor-armhole-options.jpg','pixbypix-armor-bare-arm-vs-sleeve.jpg','pixbypix-armor-method2-relief-compare.jpg']:
    assert os.path.exists(A+f),f; shutil.copy(A+f,C+'/armor/')
add='''armor/ (2026-11-28 추가)  갑옷 다시 시작: Leonardo 결과(armor_3ways, armor_4tiers_target, armor_chibi_*: 정면 목표 그림은 armor_chibi_clean_1024_v2.jpg, 옆모습 조각은 armor_chibi_side_1024_v1.jpg)와 붙인 참고 그림(pixbypix-armor-*-reference-1024.png)
armor/mock_relief_m2.py   큰 결정판 위에 비늘 무늬를 검의 굴곡 식으로 얹는 미리보기
armor/make_blank_ref.py   정면 빈 갑옷을 받기 위한 참고 그림(붉은 결정 → 회색, 허리띠 보석 → 금)
rig/make_armor_side_ref.py  병사용 옆모습 조각의 참고 그림: 몸통 조각 윤곽 + 정면 갑옷을 45도 돌려 채움 + 팔 회전축 자리에 팔 구멍. WID=n_crown python3 make_armor_side_ref.py <정면 갑옷> <out.png> <확인.jpg>
rig/armor_side_assemble.py  옆모습 조각을 몸통 자리에 끼우고(팔 구멍을 팔 회전축에 맞춤, 살색 어깨, 맨살) 네 동작으로 돌림. WID=n_crown python3 armor_side_assemble.py <옆모습 조각> <out.gif> <out.jpg>
rig/armor_halves_demo.py  색 규칙 미리보기(정면 왼쪽 반 → 병사 앞, 오른쪽 반 → 병사 뒤)
rig/armor_hole_mock.py · armor_sleeve_mock.py · armor_sleeve_bare.py · armor_on_soldier.py · armor_cap_mock.py · make_armor_parts_ref.py   비교용과 버린 시도(팔 구멍 네 가지, 코드 소매, 맨살 비교, 정면·24도 돌려 끼우기, 어깨 덮개)
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if '갑옷 다시 시작' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('armor/                    (보류) 영웅 비늘 갑옷 시험: prep_field.py(조각 밭 묶기), cover_fit.py(재질을 늘리지 않고 덮기), render_armor.py(굴곡 방식 A~D 비교), draw_panel_ref.py·make_wide_panel_ref.py(재질 그림용 기준 그림), 빈 틀·재질 그림·중간 결과\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
