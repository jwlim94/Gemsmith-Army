import re, base64, io, os, shutil, zipfile, html
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); A='/home/claude/armor/'
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB')
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(o,n):
    global s; assert s.count(o)==1,o[:60]; s=s.replace(o,n)
rep('버전 1.18 · 최종 수정 2026-11-28','버전 1.19 · 최종 수정 2026-11-28')
anchor='<li>만드는 순서는 아래와 같음(make_belt_regions'
rep(anchor,'''<li><strong>빈 허리띠의 모습</strong>(보석을 안 끼웠을 때): 민무늬 연회색이 못생겨서(사용자) → <strong>그림의 루비에서 색만 뺀 빈 유리</strong>(깎인 면이 그대로 보임, 검의 빈 날과 같은 느낌). make_belt_regions.py 기본값(옛 민무늬는 FLAT=1). 그 대신 밑무늬 비침을 약하게: 전설 갑옷 허리띠 reliefTier = .10, .08, .06, .04 (세게 비치면 일반 보석이 분홍으로 밝아짐)<br><img src="'''+jpg(A+'pixbypix-belt-empty-vs-ruby.jpg',900)+'''" alt="위: 루비가 든 그림, 아래: 빈 허리띠(색만 뺀 유리)" style="max-width:40%;border-radius:8px"></li>
    '''+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td>빈 허리띠 = 루비에서 색만 뺀 깎인 유리 (민무늬 회색 X)</td><td>보석을 안 끼운 모습도 보기 좋아야 함</td></tr>''')
C='/tmp/bundle/code'
for f in ['make_belt_regions.py','legend_belt_prep_regions.png','art_legend_belt_hd.json','art_legend_belt_plate.json','pixbypix-belt-empty-vs-ruby.jpg']: shutil.copy(A+f,C+'/armor/')
shutil.copy('/home/claude/forge2/build.py',C+'/forge2/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('SOT ok',len(files))
