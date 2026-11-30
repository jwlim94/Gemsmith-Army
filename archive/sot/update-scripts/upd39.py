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
rep('버전 1.29 · 최종 수정 2026-11-28','버전 1.30 · 최종 수정 2026-11-28')
anchor='<h5 id="cloth-side-blank-final">'
blk='''<h5 id="scale-rare-front-final">희귀 비늘 갑옷 정면 빈판 확정 (영웅 → 희귀로 내림) <span class="tag ok">확정 2026-11-28</span></h5>
  <p><img src="'''+jpg(A+'scale_rare_belt_blank_2048.jpg',900,90,box=(420,450,1520,1500))+'''" alt="희귀 비늘 갑옷 정면 빈판: 푸른 강철 비늘, 가는 금 줄, 위 띠 가운데 가드 모양 장식, 아래 회색 띠" style="max-width:32%;border-radius:8px"> <img src="'''+jpg(A+'pixbypix-rare-hilt-reference-1024.png',500,86,box=(100,280,940,720))+'''" alt="참고한 희귀 검 손잡이(곡도, 불꽃 검)" style="max-width:24%;border-radius:8px;vertical-align:top"></p>
  <ul>
    <li><strong>결정(사용자):</strong> 기존 비늘 갑옷은 금이 거의 없어 영웅보다 희귀에 가까움 → <strong>희귀로 내림</strong>(그림을 버리지 않음). 영웅은 새로 디자인. 갑옷 사다리 = 일반 천(금 없음) · 희귀 비늘(가는 금 줄) · 영웅(새로: 금 장식) · 전설 금장(전부 금)</li>
    <li><strong>원본:</strong> armor/scale_rare_belt_blank_2048.jpg (upload 9b750e03, 업스케일). 옛 비늘 정면(scale_chibi_blank_2048.jpg)을 대체</li>
    <li><strong>희귀 검 손잡이에서 가져옴:</strong> 가드 안쪽의 가는 금 줄 → 목깃·어깨 띠·위 띠의 가는 금 줄 / 가드 양 끝의 각진 강철 마개 → 위 띠 양 끝 / 금 테 두른 둥근 손잡이 끝 → 목깃의 둥근 장식(보석 X) / 가드의 육각 판 → 위 띠 가운데 장식(안쪽은 강철)</li>
    <li><strong>허리띠:</strong> 위 띠 = 강철 + 가드 모양 장식, 아래 띠 = 끝에서 끝까지 단순한 회색 띠(보석 자리, 위아래 가는 금 줄). 사용자: 장식은 위 띠에, 아래 띠는 그냥 두르는 느낌 — 옆모습에서 이어지기 쉬움. 모든 갑옷 공통</li>
    <li>거쳐 온 길: 가드 모양 판을 아래 띠에 → 가운데만 짧음 → "길게" 해도 안 바뀜(코드로 늘린 그림은 안 씀) → 장식을 위로, 아래는 단순한 띠 → 채택. 짙은 청강 색도 받아 봤으나 이전 색으로(사용자)</li>
  </ul>
  '''+PR('희귀 손잡이 참고 + 가드 모양 아래 띠',ns['SCALE_FRONT_BELT_HILT'])+PR('장식을 위 띠로, 아래 띠는 단순하게 (채택)',ns['SCALE_FRONT_ORNAMENT_UP'])+PR('옆모습 (다음에 돌릴 것)',ns['SCALE_SIDE_MATCH'])
rep(anchor,blk+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>비늘 갑옷을 희귀로 내림</strong>, 정면 빈판 확정(희귀 검 손잡이 장식). 허리띠 장식은 위 띠에, 아래 띠는 단순한 보석 띠</td><td>금이 거의 없어 영웅답지 않았음. 검과 한 세트. 옆모습에서 이어지기 쉬움</td></tr>''')
C='/tmp/bundle/code'
for f in ['scale_rare_belt_blank_2048.jpg','pixbypix-rare-hilt-reference-1024.png','stretch_belt_panel.py']: shutil.copy(A+f,C+'/armor/')
shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
