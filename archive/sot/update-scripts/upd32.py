import re, base64, io, os, shutil, zipfile
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); A='/home/claude/armor/'
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB'); im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS) if im.size[0]>w else im
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(o,n):
    global s; assert s.count(o)==1,o[:60]; s=s.replace(o,n)
rep('버전 1.22 · 최종 수정 2026-11-28','버전 1.23 · 최종 수정 2026-11-28')
a='<li><strong>알려진 한계:</strong> 옆모습의 팔 구멍이 기준보다 커서 살색 어깨 둘레에 어두운 테가 조금 보임</li>'
rep(a,'''<li><strong>살색 어깨 고침(사용자 지적):</strong> 확정한 "팔 구멍 크기는 그대로 + 살색 어깨로 채움"이 전설 갑옷에서 안 지켜져 구멍 안이 남색으로 비었음. 원인: 살색을 동그라미(구멍 폭의 0.9)로 그렸는데 전설의 구멍은 세로로 긴 타원이라 위아래를 못 덮음. → rig/armor_side_assemble.py 의 shoulder() 가 <strong>실제 구멍 모양(어두운 덩어리)을 그대로 살색으로 채움</strong>, 가장자리는 조금 어둡게. 금 고리는 그대로 보임. 모든 갑옷에 같은 규칙(비늘·천은 다시 내보낼 때 적용)<br><img src="'''+jpg(A+'pixbypix-legend-shoulder-fix.jpg',1300)+'''" alt="고친 뒤: 대기, 걷기, 내려침" style="max-width:60%;border-radius:8px"></li>''')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td>살색 어깨는 구멍의 실제 모양대로 채움(동그라미 X)</td><td>타원 구멍에서 남색 틈이 보여 확정한 모습과 달랐음</td></tr>''')
C='/tmp/bundle/code'
shutil.copy('/home/claude/rig/armor_side_assemble.py',C+'/rig/'); shutil.copy(A+'wear_legend.json',C+'/armor/'); shutil.copy(A+'pixbypix-legend-shoulder-fix.jpg',C+'/armor/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
