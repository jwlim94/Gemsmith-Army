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
rep('버전 1.20 · 최종 수정 2026-11-28','버전 1.21 · 최종 수정 2026-11-28')
m=re.search(r'<h4 id="armor-belt-gems">.*?</h4>',s,re.S); h=m.group(0)
blk=h+'''
  <h5 id="legend-blank-final">전설 갑옷 정면 빈 틀 확정 (보석을 끼우기 전) <span class="tag ok">확정 2026-11-28</span></h5>
  <p>'''+'<img src="'+jpg(A+'legend_belt_blank_2048.jpg',900,90,box=(380,400,1670,1700))+'" alt="전설 갑옷 정면 빈 틀(업스케일): 허리띠에 무늬 없는 회색 판 세 개" style="max-width:34%;border-radius:8px">'+'''</p>
  <ul>
    <li><strong>원본:</strong> armor/legend_belt_blank_2048.jpg (upload ce90271e, 업스케일 Pro·Precise·2x·Fix AI Image Artifacts). 보석을 끼운 모습의 원본은 legend_belt_2048.jpg(루비, 정면 2판) — 갑옷마다 <strong>"보석판 + 빈판" 두 장</strong>(검과 같은 규칙)</li>
    <li><strong>빈 자리 모습:</strong> 무늬 없는 차분한 회색 판(무광에 가까운 은회색, 부드러운 음영). 흰 보석·유리처럼 반짝이면 "이미 박힌 것"으로 읽혀 안 됨. 무늬가 있으면 보석이 덮지 못함</li>
    <li><strong>모양:</strong> 양옆 판은 네모(루비판의 둥근 끝과 다름), 가운데는 육각 틀 안. 끝에 홈 그림자처럼 어두운 구석이 조금 남음(작아서 괜찮음, 거슬리면 코드로 금색 메움)</li>
    <li><strong>다음에 할 것:</strong> 보석 자리를 <strong>이 그림의 회색 판에서 새로 잡기</strong>(지금 세공 화면의 자리는 루비판의 둥근 모양이라 안 맞음) → 세공 화면 빈 틀을 이 그림으로 교체. 옆모습 빈판 받기(아래 프롬프트)</li>
    <li><strong>거쳐 온 길:</strong> ① 검 빈 날 질감 → 흰 다이아몬드처럼 ② "보석 아님, 강철 판" → 네모 은 막대(가운데 능선) ③ 볼록 은판 + 덩굴 새김 → 무늬가 보석 밑으로 비칠 것 ④ 빈 받침 + 금 구슬 테 → 유리처럼 번쩍, 양옆 타원 ⑤ 무광 → 이상함 ⑥ <strong>②의 결과에서 능선만 지움 → 채택</strong> ⑦ 둥근 모양으로 바꾸기 → 안 바뀌어 ⑥으로 확정</li>
    <li><strong>배운 것:</strong> "gem setting / socket" 같은 말을 쓰면 보석을 그림. "polished, highlight, satin" 을 쓰면 반짝임. 이미 받은 결과에서 한 가지만 지우는 편집이 가장 잘 됨</li>
  </ul>
  '''+''.join(PR('빈 틀 '+k,v) for k,v in ns['BLANK_PROMPTS'].items())+PR('옆모습 빈판 (다음에 돌릴 것)',ns['LEGEND_SIDE_BLANK'])
s=s.replace(h,blk,1)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>전설 갑옷 정면 빈 틀 확정</strong>: 허리띠 보석 자리 = 무늬 없는 차분한 회색 판(흰 보석·유리·무늬 X). 갑옷마다 보석판 + 빈판 두 장</td><td>보석을 끼우기 전 상태가 따로 있어야 함(검과 같음). 반짝이면 이미 박힌 것으로 보이고, 무늬가 있으면 보석이 덮지 못함</td></tr>''')
C='/tmp/bundle/code'
for f in ['legend_belt_blank_2048.jpg']: shutil.copy(A+f,C+'/armor/')
shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok',len(files))
