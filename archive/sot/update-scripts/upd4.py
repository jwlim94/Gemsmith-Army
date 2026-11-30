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
rep('버전 0.91 · 최종 수정 2026-11-27','버전 0.92 · 최종 수정 2026-11-27')
m=re.search(r'(<img id="sword-final-lineup" src=")data:image/jpeg;base64,[A-Za-z0-9+/=]+',s); assert m
s=s[:m.start()]+m.group(1)+jpg('/home/claude/swords8/pixbypix-8-swords-final-lineup.jpg',2241,88)+s[m.end():]
m=re.search(r'<img src="data:image/jpeg;base64,[A-Za-z0-9+/=]+"( alt="세공 화면의 톱니 대검 여덟 장면)',s); assert m
s=s[:m.start()]+'<img src="'+jpg('/tmp/barbed_shots.jpg',1700)+'"'+m.group(1)+s[m.end():]
rep('<td>톱니 대검 (임시 이름)</td><td>영웅</td><td>13 (날 6, 가드 4, 손잡이 2, 구슬 1)</td>','<td>톱니 대검 (임시 이름)</td><td>영웅</td><td>17 (날 2줄 x 5 = 10, 가드 4, 손잡이 2, 구슬 1). 처음에는 13(날 한 줄 6)</td>')
rep('8종에서 빠짐. 보석 재질의 원본이자 레거시로 남김. 세공 화면에는 아직 있음</td>','8종에서 빠짐. 보석 재질의 원본이자 레거시로 남김. 세공 화면의 고르는 줄에서도 뺌(2026-11-27. forge2/build.py 의 목록에서만 뺀 것이고 틀·재질 파일은 그대로)</td>')
rep('칸 수는 순서에 붙어 있음(5번 13, 6번 17, 7번 22, 8번 20).','칸 수는 처음에 순서에 붙여 5번 13, 6번 17, 7번 22, 8번 20 이었으나, <strong>2026-11-27 톱니 대검을 17칸으로 늘림</strong>(사용자: "톱니 대검도 17~18칸 정도 되게". 날이 넓고 커서 13칸은 적었음). 지금: 5번 17, 6번 17, 7번 22, 8번 20. 같은 등급 두 자루의 칸 수가 같아짐.')
rep("--blade-outline-v 50 --out art_barbed_hd.json →","--blade-outline-v 50 --out art_barbed_hd.json (17칸으로 늘린 뒤의 --grid 는 왕관 검과 같은 '[[\"blade\",2,5,0],[\"strip\",4,1,10],[\"grip\",1,2,14],[\"cab\",1,1,16]]', shoot_sword.py barbed 17) →")
rep('<li><span class="tag open">남은 일</span> 세공 화면에서 왕관 끝이 위쪽 이름과 겹침(긴 검 공통 문제). 검 고르는 줄이 일곱 개가 되어 두 줄로 넘어감(기사 검을 줄에서 빼면 한 줄)</li>','<li><span class="tag open">남은 일</span> 세공 화면에서 왕관 끝이 위쪽 이름과 겹침(긴 검 공통 문제). 검 고르는 줄이 일곱 개가 되어 두 줄로 넘어갔으나, 같은 날 기사 검을 줄에서 빼서 다시 한 줄(여섯 개)</li>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-27</td><td>톱니 대검을 13칸 → <strong>17칸</strong>(날 2줄 x 5). 세공 화면의 검 고르는 줄에서 기사 검을 뺌</td><td>톱니 대검은 날이 넓고 커서 13칸이 적었음. 기사 검은 8종에서 빠졌으므로 시안에도 둘 이유가 없음</td></tr>''')
C='/tmp/bundle/code'
for a,b in [('/home/claude/forge3/art_barbed_hd.json','forge3/'),('/home/claude/forge3/art_barbed_crystal.json','forge3/'),('/home/claude/forge2/build.py','forge2/'),('/home/claude/swords8/final_lineup.py','swords8/')]: shutil.copy(a,C+'/'+b)
r=open(C+'/README.txt',encoding='utf-8').read(); r2=r.replace('톱니 대검(영웅, 13칸).','톱니 대검(영웅, 17칸. 처음에는 13칸).'); open(C+'/README.txt','w',encoding='utf-8').write(r2)
rep(html.escape('톱니 대검(영웅, 13칸). 빈 틀 원본은'),html.escape('톱니 대검(영웅, 17칸. 처음에는 13칸). 빈 틀 원본은'))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
