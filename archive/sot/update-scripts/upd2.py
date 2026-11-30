import re, base64, io, os, shutil, zipfile, html
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s)
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB')
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:60],s.count(old)); s=s.replace(old,new)
print('inline import_weapon source in SOT:', 'def run(blank, grades, grid' in html.unescape(s[-3000000:]) or 'def run(blank, grades, grid' in s)
rep('버전 0.89 · 최종 수정 2026-11-27','버전 0.90 · 최종 수정 2026-11-27')
m=re.search(r'<img src="data:image/jpeg;base64,[A-Za-z0-9+/=]+"( alt="세공 화면의 톱니 대검 여덟 장면)',s); assert m
s=s[:m.start()]+'<img src="'+jpg('/tmp/barbed_shots.jpg',1700)+'"'+m.group(1)+s[m.end():]
rep('<li>톱니 아래의 어두운 삼각형(이빨 밑 그림자)은 금속으로 남음. 희귀·영웅에서는 보석 결이 톱니 윤곽을 따라 조금 물결침(날 가장자리를 줄마다 맞추기 때문)</li>',
'''<li>처음에는 톱니 밑의 어두운 삼각형(이빨 밑 그림자, 밝기 55~78)이 금속으로 남아 보석 사이에 검은 점처럼 보였음 → 사용자: "중간에 안 차고 검은 부분이 있는데 다 채워지게" → <strong>import_weapon.py 에 --blade-outline-v 추가</strong>. 날 안에서 "여기부터 외곽선"으로 보는 밝기 한계(기본 78)를 날에만 50 으로 낮춰, 어두운 경사면까지 보석 자리에 넣음. 진짜 외곽선(30 이하)과 바탕은 그대로 빠짐. 기본값일 때 다른 검의 결과는 바이트까지 같음(불꽃 검으로 확인)</li>
    <li><strong>규칙: 날 안쪽은 전부 보석으로 찬다.</strong> 날 윤곽 안에 금속색 조각이 남으면 안 됨. 톱니·미늘처럼 깊은 그림자가 있는 날은 --blade-outline-v 50 으로 들여옴</li>
    <li>희귀·영웅에서는 보석 결이 톱니 윤곽을 따라 조금 물결침(날 가장자리를 줄마다 맞추기 때문)</li>''')
rep("--height 1300 --grey-v 160 --out art_barbed_hd.json →","--height 1300 --grey-v 160 --blade-outline-v 50 --out art_barbed_hd.json →")
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-27</td><td>날 안쪽은 전부 보석으로 채움. 톱니 대검의 톱니 밑 어두운 부분까지 보석 자리로 넣음(import_weapon.py --blade-outline-v 50)</td><td>보석을 다 끼워도 날 중간에 검은 조각이 남아 덜 찬 것처럼 보였음</td></tr>''')
C='/tmp/bundle/code'
for a,b in [('/home/claude/forge3/import_weapon.py','forge3/'),('/home/claude/forge3/art_barbed_hd.json','forge3/'),('/home/claude/forge3/art_barbed_crystal.json','forge3/')]: shutil.copy(a,C+'/'+b)
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
