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
H='/home/claude/helm/'
rep('버전 1.40 · 최종 수정 2026-11-29','버전 1.41 · 최종 수정 2026-11-29')
a='''<li><strong>세공 화면 코드:</strong> 병사 자료에 kind='helm' '''
rep(a,'''<li><strong>병사 높이 고침 (2026-11-29):</strong> 처음엔 돔이 높아(폭 196 x 높이 126) 병사 머리 위에 붕 떠 보였음 → <strong>투구는 기본 회색 투구와 같은 크기(폭 190 x 높이 104)</strong>로 맞춤. 세로로 약 15% 눌러 넣음. 앞으로 모든 투구에 같은 크기 기준. <code>python3 export_helm_wear.py ... wear_helm_cloth.json 190 104</code><br><img src="'''+jpg(H+'helm_cloth_height_fix.jpg',900,84)+'''" alt="왼쪽 기본 회색 투구, 오른쪽 높이를 맞춘 천 투구" style="max-width:55%;border-radius:8px"></li>
    '''+a)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-29</td><td><strong>병사 투구 크기 = 기본 회색 투구와 같게</strong>(190 x 104, 세로로 눌러 맞춤)</td><td>천 투구 돔이 높아 머리 위에 붕 떠 보임</td></tr>''')
C='/tmp/bundle/code'
for f in ['wear_helm_cloth.json','export_helm_wear.py','helm_cloth_height_fix.jpg']: shutil.copy(H+f,C+'/helm/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
