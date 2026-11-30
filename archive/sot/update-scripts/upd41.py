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
rep('버전 1.31 · 최종 수정 2026-11-28','버전 1.32 · 최종 수정 2026-11-29')
anchor='<h5 id="scale-rare-side-final">'
blk='''<h5 id="epic-plate-front-final">영웅 갑옷 정면 빈판 확정 (흰 은색 판금) · 갑옷 사다리 다시 정함 <span class="tag ok">확정 2026-11-29</span></h5>
  <p><img src="'''+jpg(A+'epic_plate_belt_blank_2048.jpg',900,90,box=(420,450,1520,1500))+'''" alt="영웅 갑옷 정면 빈판: 흰 은색 판금, 금 목깃, 가운데 능선과 아래 겹친 판에 금 줄, 위 띠 금 마개 장식, 아래 회색 띠" style="max-width:32%;border-radius:8px"> <img src="'''+jpg(A+'pixbypix-epic-hilt-reference-1024.png',500,86,box=(100,280,940,720))+'''" alt="참고한 영웅 검 손잡이(톱니 대검, 왕관 검)" style="max-width:24%;border-radius:8px;vertical-align:top"></p>
  <ul>
    <li><strong>원본:</strong> armor/epic_plate_belt_blank_2048.jpg (upload be30cf18, 업스케일)</li>
    <li><strong>디자인:</strong> 흰 은색(푸른 기 없음) 통판 — 가운데 능선 + 아래 겹친 판에 가는 금 줄, <strong>금 목깃</strong>(희귀는 은 목깃에 금 줄), 위 허리띠 가운데에 <strong>영웅 검 가드처럼 큰 금 마개</strong> 두 개가 달린 육각 장식, 아래 띠 = 회색 보석 띠. 어깨 위 금 덩어리는 윤곽 밖으로 튀어나와 뺌. 가슴 금 방패 문장도 받아 봤으나 쓰지 않음(사용자)</li>
    <li><strong>갑옷 사다리 다시 정함(사용자):</strong> 일반 = 누비 천 · <strong>희귀 = 가죽(새로 만들 것, 처음 계획대로)</strong> · <strong>영웅 = 이 흰 은색 판금</strong> · 전설 = 금장 판금. 바로 앞의 "희귀 비늘"(v1.30~1.31)은 <strong>대체됨</strong> — 비늘 갑옷 그림과 세공 화면 연결은 남겨 두고, 나중에 등급별 두 번째 갑옷을 만들 때 다시 씀. 금의 양: 없음 → (가죽) → 줄 + 금 목깃·금 마개 → 전부</li>
    <li>다음: 영웅 옆모습(희귀 비늘 옆모습을 모양 기준으로) → 세공 화면 연결 → 희귀 가죽 갑옷</li>
  </ul>
  '''+PR('① 희귀 정면 + 영웅 검 손잡이',ns['EPIC_FRONT_NEW'])+PR('② 흰 은색으로 (요약)',ns['EPIC_WHITE_SILVER'])+PR('③ 금 방패 문장 + 금 목깃 (안 씀, 요약)',ns['EPIC_CREST'])+PR('④ 어깨 금 덩어리 빼기 (요약)',ns['EPIC_REMOVE_SHOULDER'])+PR('⑤ 금 목깃만 가져오기 (채택)',ns['EPIC_GOLD_COLLAR'])+PR('옆모습 (다음에 돌릴 것)',ns['EPIC_SIDE'])
rep(anchor,blk+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-29</td><td><strong>영웅 갑옷 정면 확정</strong>(흰 은색 판금 + 금 목깃 + 금 마개). 갑옷 사다리: 천 · 가죽(희귀, 새로) · 판금(영웅) · 금장(전설). 희귀 비늘은 대체됨(두 번째 갑옷 후보로 보관)</td><td>처음 계획(천 → 가죽 → 쇠 → 금)대로 재질이 자연스럽게 올라가게. 판금이 비늘보다 영웅다움</td></tr>''')
C='/tmp/bundle/code'
for f in ['epic_plate_belt_blank_2048.jpg','pixbypix-epic-hilt-reference-1024.png']: shutil.copy(A+f,C+'/armor/')
shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
