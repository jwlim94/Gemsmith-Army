import re, base64, io, os, shutil, zipfile
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); A='/home/claude/armor/'
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB'); im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS) if im.size[0]>w else im
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(o,n):
    global s; assert s.count(o)==1,o[:60]; s=s.replace(o,n)
rep('버전 1.28 · 최종 수정 2026-11-28','버전 1.29 · 최종 수정 2026-11-28')
m=re.search(r'<h4 id="armor-belt-gems">.*?</h4>',s,re.S); h=m.group(0)
s=s.replace(h,h+'''
  <p style="border-left:4px solid #16a34a;padding:8px 12px;background:rgba(22,163,74,.08)"><strong>빈 띠 색 통일 (확정 2026-11-28 밤, 사용자 지적):</strong> 그림마다 회색 띠의 밝기가 달라(전설 옆모습 밝기 164, 천 116) 병사 위 빈 띠 색이 갑옷마다 달랐음 → <strong>코드가 모든 갑옷의 빈 띠를 같은 표준 회색으로 바꾸고 명암만 남김</strong>: 정면(세공 화면) = 밝기 중앙값 176, 채도 12, 색상 115 (armor/make_blank_belt_regions.py, STD_GREY=0 이면 끔), 옆모습(병사) = 밝기 170 (rig/export_armor_wear_belt.py 의 std_grey)<br><img src="'''+jpg(A+'pixbypix-empty-belt-unified.jpg',1100)+'''" alt="통일 뒤: 위 천 갑옷, 아래 전설 갑옷, 왼쪽 세공 화면, 오른쪽 병사" style="max-width:50%;border-radius:8px"></p>''',1)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td>모든 갑옷의 빈 띠는 코드가 같은 표준 회색으로 맞춤</td><td>그림마다 회색이 달라 갑옷마다 빈 자리가 달라 보였음</td></tr>''')
C='/tmp/bundle/code'
for f in ['make_blank_belt_regions.py','art_legend_blank2_hd.json','art_legend_blank2_plate.json','art_cloth_belt_hd.json','art_cloth_belt_plate.json','wear_legend.json','wear_cloth.json','pixbypix-empty-belt-unified.jpg']: shutil.copy(A+f,C+'/armor/')
shutil.copy('/home/claude/rig/export_armor_wear_belt.py',C+'/rig/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
