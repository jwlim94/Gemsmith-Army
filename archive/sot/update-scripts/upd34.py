import re, base64, io, os, shutil, zipfile
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); A='/home/claude/armor/'
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB'); im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS) if im.size[0]>w else im
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(o,n):
    global s; assert s.count(o)==1,o[:60]; s=s.replace(o,n)
rep('버전 1.24 · 최종 수정 2026-11-28','버전 1.25 · 최종 수정 2026-11-28')
a='<li>병사: <code>cd rig; WID=n_short python3 export_armor_wear_belt.py ../armor/art_legend_blank2_hd.json ../armor/legend_side_blank_2048.jpg ../armor/wear_legend.json</code></li>'
rep(a,a+'''
    <li><strong>코드로 구멍 둥글게(사용자 지적: 2판도 병사 위에서 어깨가 세로로 길었음):</strong> 2판도 구멍이 폭:높이 0.81 로 아직 세로로 김. rig/armor_side_assemble.py 가 구멍 높이가 폭보다 5% 넘게 크면 구멍 둘레(반지름 1.9배 안, 안쪽 55%는 고르게)만 세로로 눌러 둥글게 함(ROUND_K 0.94, 끄려면 ROUND_HOLE=0). 결과 살색 어깨: 비늘 35x35, 천 37x37, 전설 37x40 픽셀(병사 크기)<br><img src="'''+jpg(A+'pixbypix-three-armors-shoulder.jpg',1300)+'''" alt="천, 비늘, 전설 갑옷의 어깨 비교" style="max-width:60%;border-radius:8px"></li>''')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td>받은 옆모습의 팔 구멍이 세로로 길면 코드가 둥글게 눌러 맞춤</td><td>Leonardo 는 "둥글게"라고 해도 조금 세로로 그림. 갑옷마다 어깨가 같아야 함</td></tr>''')
C='/tmp/bundle/code'
shutil.copy('/home/claude/rig/armor_side_assemble.py',C+'/rig/'); shutil.copy(A+'wear_legend.json',C+'/armor/'); shutil.copy(A+'pixbypix-three-armors-shoulder.jpg',C+'/armor/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
