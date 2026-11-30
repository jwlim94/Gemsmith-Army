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
rep('버전 0.95 · 최종 수정 2026-11-27','버전 0.96 · 최종 수정 2026-11-27')
for nm,f in (('왕의 대검','/tmp/king_shots.jpg'),('화살촉 검','/tmp/arrow_shots.jpg')):
    m=re.search(r'<img src="data:image/jpeg;base64,[A-Za-z0-9+/=]+"( alt="세공 화면의 '+nm+' 여덟 장면)',s); assert m,nm
    s=s[:m.start()]+'<img src="'+jpg(f,1700)+'"'+m.group(1)+s[m.end():]
rep('<strong>굴곡 = clamp(밝기 / 기준, 0.45, 1.3)</strong>','<strong>굴곡 = clamp(밝기 / 기준, 0.45, 1.04)</strong>(처음에는 위쪽 한계가 1.3 이었음. 아래 참고)')
rep('파인 곳은 검은색이 아니라 <strong>조금 어두운 보석색</strong>, 능선은 조금 밝은 보석색이 됨</li>','''파인 곳은 검은색이 아니라 <strong>조금 어두운 보석색</strong>이 됨</li>
    <li><strong>어둡게만 한다(밝게는 거의 안 함).</strong> 처음에는 밝은 쪽도 1.3배까지 곱했는데, 전설 보석은 이미 아주 밝아서 틀의 밝은 경사면 자리가 하얗게 타 버림 → 사용자가 "채워지지 않은 흰색 부분"으로 봄. 위쪽 한계를 1.04 로 낮춰 음영만 남김</li>
    <li>전설로 다 채우면 굴곡이 흐릿하게만 보임: 전설의 빛(번짐 + 긴 줄기)을 굴곡 위에 그리기 때문. 전설에서는 빛이 주인공이라 그대로 둠. 가운데의 큰 흰 빛은 굴곡이 아니라 전설의 빛(의도된 것)</li>''')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-27</td><td>굴곡 되살리기는 어둡게만(위쪽 한계 1.3 → 1.04)</td><td>전설 보석에서 틀의 밝은 경사면 자리가 하얗게 타 "안 채워진 부분"처럼 보였음</td></tr>''')
C='/tmp/bundle/code'
for a in ['build.py','tpl.html','shoot_relief.py','shoot_sword.py']: shutil.copy('/home/claude/forge2/'+a,C+'/forge2/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
