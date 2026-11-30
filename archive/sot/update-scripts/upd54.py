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
rep('버전 1.47 · 최종 수정 2026-11-29','버전 1.48 · 최종 수정 2026-11-30')
rep('<title>pixbypix — 게임 기획 SOT','<title>Gemsmith Army (작업명 pixbypix) — 게임 기획 SOT')
rep('<h1>pixbypix</h1>','<h1>Gemsmith Army <small style="font-size:.5em;opacity:.7">(작업명 pixbypix · 한국어 부제 "보석 세공")</small></h1>')
# 개요 표: 제목
o='<tr><th style="width:140px">한 줄 피치</th>'
rep(o,'''<tr><th style="width:140px">제목</th><td><span class="tag ok">확정 2026-11-30</span><strong>Gemsmith Army</strong> (한국어 부제: 보석 세공). GitHub 저장소 이름도 Gemsmith Army. 예전 작업명 pixbypix 는 파일·폴더 이름에 그대로 남음<br>
  <small>고른 이유: 쉬운 단어(누구나 읽음), "보석을 다듬는 사람(Gemsmith)"이 "군대(Army)"를 무장시킨다는 게 한 번에 보임. Army 가 있어야 매치3 퍼즐로 오해받지 않음.<br>
  검색해 본 결과(2026-11-30): "Gemsmith Army"는 같은 이름 없음. "Gemsmith" 단독은 스팀 밖에 작은 게임이 있어(s&amp;box 방치형 클리커, itch.io 게임잼) <strong>항상 Army 까지 붙여 씀</strong>. 버린 후보와 이유: Gem Forge·LAPIDARY·Gem Setter(스팀에 이미 있음), Gemwright(itch.io 에 있음), Facet 계열(단어가 어려움), Gem Stack(애니팡 같은 퍼즐로 들림), Gem+War(Gems of War 가 큼), Rune 계열(Rune Craft·RuneSmith 등 붐비고, 돌에 새긴 문자 느낌이라 반짝이는 보석 그림과 안 맞음 → 룬 느낌은 스토어 설명에서 살림), Gemstrike(전투 쪽 후보, 보류)<br>
  남은 할 일: SteamDB 검색, 상표 검색(KIPRIS, USPTO), 도메인·X·유튜브 이름 선점</small></td></tr>
    '''+o)
# 정체성: 전투 손맛
o='<li>전투가 주인공이 아님. 재미의 중심은 <strong>전투 전후</strong>에 있음</li>'
rep(o,'<li><s>전투가 주인공이 아님. 재미의 중심은 <strong>전투 전후</strong>에 있음</s> <span class="tag">대체됨 2026-11-30</span></li>\n    <li><span class="tag ok">확정 2026-11-30</span><strong>자동 전투의 손맛(보는 맛, 듣는 맛)을 가장 먼저 다듬는다.</strong> 내가 모은 보석으로 만든 무기로 싸우는 게임이고 전투는 자동이니, 전투 자체가 시원해야 함: 시원한 소리, 시원한 동작, 데미지가 "박히는" 느낌. 스토리와 밸런스보다 먼저 이 경험에 몰빵. 아래 세 손맛(까기, 만들기, 합치기)은 그대로 유지. 연출 아이디어: 맞을 때 끼운 보석 색으로 터지는 효과, 수정이 깨지는 "쨍" 소리</li>')
# 0장 구현 줄
o='<tr><td>구현</td><td>웹 스택(React + PixiJS + TS, 전투 로직은 순수 TS)'
rep(o,'<tr><td>구현</td><td><strong>(2026-11-30) 엔진은 Unity 6 (C#)로 바꿈</strong>, 첫 시험: 세공 화면(보병 검 1자루, 11장 "Unity 1단계"). <s>웹 스택(React + PixiJS + TS, 전투 로직은 순수 TS)</s> 대체됨')
# 11장 Unity
o='<section id="tech">\n  <h2>11. 기술 구조</h2>'
rep(o,o+'''
  <h3 id="unity">엔진: Unity 6 <span class="tag ok">확정 2026-11-30</span></h3>
  <ul>
    <li><strong>왜:</strong> 데모 출시를 목표로 실제 게임을 만들 단계. Unity 는 PC(Steam)와 모바일 게임에서 가장 많이 쓰여 배워 둘 가치가 큼. 개인 무료 조건(매출+투자 20만 달러 미만), 런타임 요금은 취소됨. 위의 웹 스택(React + PixiJS)은 <span class="tag">대체됨</span></li>
    <li><strong>일하는 방식:</strong> C# 은 Claude 가 짜고, 에디터 작업(배치, 연결, 실행)은 종우가 함. 막히면 스크린샷. 그림·보석 칸 자료·규칙은 그대로 가져가고 새로 만드는 건 코드뿐</li>
    <li><strong>순서:</strong> ① 설치(Unity Hub + Unity 6 LTS, 2D 템플릿) ② 세공 화면 하나 ③ 병사 한 명 리그 + 장비 ④ 자동 전투(손맛 몰빵) ⑤ 데모 묶기(메뉴, 저장, Steam 빌드)</li>
  </ul>
  <h4 id="unity-step1">Unity 1단계: 세공 화면, 보병 검 1자루 <span class="tag wip">진행 2026-11-30</span></h4>
  <p><img src="'''+jpg('/tmp/unity_port_check.jpg',300,86)+'''" alt="Unity 로 옮긴 그리기 코드와 같은 계산으로 그린 보병 검: 날은 루비 일반→전설, 가드 사파이어, 손잡이 토파즈, 끝 다이아몬드" style="max-width:160px;border-radius:8px;float:right;margin-left:12px">
  목표: SOT 의 그래픽을 Unity 에서 <strong>그대로</strong> 낼 수 있는지, 처음 Unity 를 쓰는 사람이 무엇을 하면 되는지 작게 확인.</p>
  <ul>
    <li><strong>그래픽은 안 내려감:</strong> 2D 그림을 픽셀 단위로 합치는 방식이라 엔진과 상관없음. HTML 의 renderArt(이어진 결정: 색과 등급이 칸 사이로 부드럽게 흐름, 틀의 굴곡 0.75, 전설 빛)를 C# 으로 그대로 옮김(SwordArt.cs). 같은 계산을 파이썬으로 돌려 오른쪽 그림처럼 SOT 와 같게 나오는 것을 확인</li>
    <li><strong>들어 있는 것:</strong> GemData.cs(보석 8종 능력치, 색 바꾸기 값), SwordArt.cs(검 그리기), ForgeScreen.cs(화면을 전부 코드로 만듦: 칸 판, 검, 가방 40칸, 능력치, 버튼 셋), Editor/GemsmithArtImport.cs(그림 가져오기 설정 자동: 읽기 가능, 압축 없음, 밉맵 없음), Resources(보병 검 틀·영역 지도·부드러운 가장자리·등급 질감 4장·외곽선, 보석 아이콘 32장). 질감은 webp → png 로 바꿈(Unity 는 webp 를 못 읽음)</li>
    <li><strong>조작:</strong> 가방의 보석 클릭 → 첫 빈칸으로, 채운 칸 클릭 → 가방으로. 버튼: 새 가방, 전부 전설, 비우기</li>
    <li><strong>손맛 시험(전투 손맛 연습 겸):</strong> 칸 튀어오름, 검 커졌다 돌아옴, 화면 흔들림(등급이 높을수록 셈), 보석 색으로 번쩍임, 코드로 만든 "딩" 소리(등급이 높을수록 높고 김, 전설은 반짝 소리 추가), 다 채우면 "완성!" + 화음</li>
    <li><strong>실행:</strong> Unity 프로젝트의 Assets 안에 Gemsmith 폴더를 넣고 → 빈 GameObject 에 ForgeScreen 붙이고 → Play. 저장소에는 Unity 용 .gitignore 도 같이 둠. 묶음: gemsmith-army-unity-step1.zip</li>
    <li><strong>다음:</strong> 끌어다 놓기, 보석이 날아가는 연출, 파티클 → 병사 한 명이 이 검을 들고 허수아비를 때리는 장면(전투 손맛 첫 시험)</li>
  </ul>
''')
a='<tr><th>날짜</th><th>결정</th><th>이유</th></tr>'
rep(a,a+'''
    <tr><td>2026-11-30</td><td>제목 <strong>Gemsmith Army</strong> (한국어 부제 "보석 세공"). GitHub 저장소 이름도 같음</td><td>쉬운 단어, 세공 + 군대가 한 번에 보임, 같은 이름의 게임 없음. 자세한 후보와 이유는 1장 개요 표</td></tr>
    <tr><td>2026-11-30</td><td><strong>자동 전투의 손맛(소리, 동작, 데미지가 박히는 느낌)에 먼저 몰빵.</strong> 스토리·밸런스는 그 뒤</td><td>내가 만든 보석 무기로 싸우는 게임이고 전투는 자동이라, 보는 맛·듣는 맛이 곧 보상. "전투가 주인공이 아님"(2026-11-26)을 대체</td></tr>
    <tr><td>2026-11-30</td><td>엔진 <strong>Unity 6</strong>. 첫 시험은 세공 화면(보병 검 1자루)</td><td>데모 출시 준비 + 모바일까지 쓰이는 기술을 배움. 그래픽은 같은 계산을 옮겨 그대로 유지</td></tr>
    <tr><td>2026-11-30</td><td>RuneSmith(Terahard, 2026-05 발표) 같은 경쟁작이 있어도 계속 감</td><td>겹치는 건 "장비에 박아 강해진다"는 재료뿐. 장르(턴제 RPG·라이프심 vs 보석 칸 퍼즐 + 군대 자동 전투)와 핵심 손맛이 다름. 진짜 위험은 경쟁작이 아니라 범위 → 데모 범위를 작게</td></tr>''')
C='/tmp/bundle/code'
dst=C+'/unity/GemsmithArmy'
if os.path.exists(dst): shutil.rmtree(dst)
shutil.copytree('/home/claude/unity/GemsmithArmy',dst)
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok',len(files))
