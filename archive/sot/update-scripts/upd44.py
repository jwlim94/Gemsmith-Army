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
rep('버전 1.37 · 최종 수정 2026-11-29','버전 1.38 · 최종 수정 2026-11-29')
anchor='<h5 id="rare-leather-side-final">'
blk='''<h5 id="rare-leather-lift">희귀 가죽 갑옷 밝게 (코드) <span class="tag ok">확정 2026-11-29</span></h5>
  <p><img src="'''+jpg('/tmp/v/lift.jpg',900,86)+'''" alt="왼쪽 원래, 오른쪽 밝게: 위 정면, 아래 옆모습" style="max-width:40%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(A+'pixbypix-leather-forge.jpg',1800,84)+'''" alt="갑옷 네 벌 나란히: 천, 가죽, 가죽(보석), 은빛 판금, 금장 판금 + 병사" style="max-width:58%;border-radius:8px;vertical-align:top"></p>
  <ul>
    <li><strong>왜:</strong> 사용자 "색깔이 혼자 너무 찐하고 디테일이 안 보임". 병사 그림 가운데 밝기: 천 132 · 가죽 60 · 판금 163 · 금장 106 → 가죽만 유난히 어두움. 옆모습은 정면보다 더 어둡고 와인색에 가까웠음</li>
    <li><strong>어떻게:</strong> armor/leather_lift.py — 가죽(붉은 갈색~보랏빛 그늘)만 골라 가운데 밝기를 감마로 올리고, 아주 어두운 윤곽선은 그대로 둠. 옆모습 색은 정면 색(덜 붉게)에 맞춤. 회색 띠·금·강철·구멍·배경은 안 건드림. 정면 64 → 92, 옆모습 53 → 98 (Lab 밝기 가운데값)</li>
    <li>세공 화면·병사는 밝게 한 그림으로 다시 만듦(leather_rare_belt_blank_lift_2048.jpg, leather_rare_side_belt_blank_lift_2048.png). 원본 두 장은 그대로 둠. 병사 가운데 밝기 60 → 94</li>
    <li><code>python3 leather_lift.py 정면.jpg 정면_lift.jpg 92 152 145</code> / <code>python3 leather_lift.py 옆_clean.png 옆_lift.png 98 152 145</code> → 위 가죽 섹션과 같은 명령(그림만 lift로)</li>
  </ul>
  '''
rep(anchor,blk+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-29</td><td><strong>가죽 갑옷 코드로 밝게</strong>(정면·옆모습, 원본 유지)</td><td>혼자 너무 어두워 병사에서 디테일이 안 보임</td></tr>''')
C='/tmp/bundle/code'
for f in ['leather_lift.py','leather_rare_belt_blank_lift_2048.jpg','leather_rare_side_belt_blank_lift_2048.png','art_leather_hd.json','art_leather_plate.json','wear_leather.json','leather_prep_regions.png','pixbypix-leather-forge.jpg']: shutil.copy(A+f,C+'/armor/')
for f in ['build.py','tpl.html']: shutil.copy('/home/claude/forge2/'+f,C+'/forge2/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
