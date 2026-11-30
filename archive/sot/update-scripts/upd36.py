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
rep('버전 1.26 · 최종 수정 2026-11-28','버전 1.27 · 최종 수정 2026-11-28')
anchor='<h5 id="legend-side-blank-final2">'
blk='''<h5 id="cloth-front-blank-final">일반 누비 천 갑옷 정면 빈판 확정 (허리띠 방식) <span class="tag ok">확정 2026-11-28</span></h5>
  <p><img src="'''+jpg(A+'cloth_belt_blank_2048.jpg',900,90,box=(400,400,1640,1560))+'''" alt="일반 천 갑옷 정면 빈판: 베이지 리넨 누빔, 위 갈색 가죽 띠, 아래 회색 띠" style="max-width:34%;border-radius:8px"></p>
  <ul>
    <li><strong>원본:</strong> armor/cloth_belt_blank_2048.jpg (upload ba97b1b0, 업스케일). 옛 천 갑옷(가슴판 전체가 보석 자리, cloth_blank_2048.jpg)을 대체</li>
    <li>가슴 = 물들이지 않은 <strong>베이지 리넨 누빔</strong>(회색은 보석 자리 전용이라 쓰지 않음. 일반 등급다운 소박한 재질). 목깃·어깨 띠 = 갈색 가죽, 금속 장식 없음</li>
    <li>허리띠 = <strong>위 갈색 가죽 띠 + 아래 회색 띠(보석 자리)</strong>, 끝에서 끝까지 한 줄(일반은 토막 없이 단순하게)</li>
    <li>거쳐 온 길: ① 베이지 + 가운데 회색 버클 → 버클 하나면 옆모습에서 안 보임 ② 두 줄 허리띠 → 가슴이 다시 회색 ③ 베이지로 되돌림 → 채택</li>
    <li>다음: 옆모습 빈판(지금 천 옆모습 + 이 정면 두 장 붙이기), 세공 화면 연결은 세 벌을 다 받은 뒤 한꺼번에</li>
  </ul>
  '''+PR('① 베이지 + 버클',ns['CLOTH_FRONT_BELT'])+PR('② 두 줄 허리띠',ns['CLOTH_FRONT_TWO_BANDS'])+PR('③ 가슴 베이지로 되돌리기 (채택)',ns['CLOTH_FRONT_BEIGE_BACK'])+PR('옆모습 (다음에 돌릴 것)',ns['CLOTH_SIDE_MATCH'])
rep(anchor,blk+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>일반 천 갑옷 정면 빈판 확정</strong>: 베이지 리넨 누빔 + 두 줄 허리띠(위 가죽, 아래 회색 보석 자리)</td><td>허리띠 규칙을 모든 방어구에 맞춤. 회색은 보석 자리 전용</td></tr>''')
C='/tmp/bundle/code'; shutil.copy(A+'cloth_belt_blank_2048.jpg',C+'/armor/'); shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
