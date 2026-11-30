import re, base64, io, os, shutil, zipfile, html, sys
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); E_=html.escape; A='/home/claude/armor/'; R='/home/claude/rig/'
def jpg(p,w,q=86,box=None):
    im=Image.open(p).convert('RGB')
    if box: im=im.crop(box)
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(old,new):
    global s
    assert s.count(old)==1,(old[:60],s.count(old)); s=s.replace(old,new)
IMG=lambda src,alt,w='100%':'<img src="'+src+'" alt="'+alt+'" style="max-width:'+w+';border-radius:8px;vertical-align:top">'
rep('버전 1.08 · 최종 수정 2026-11-28','버전 1.09 · 최종 수정 2026-11-28')
rep(jpg('/tmp/f2s_old.jpg',1900,86),jpg(A+'pixbypix-armor-forge-to-soldier.jpg',1900,86))       # 8절의 그림을 확정한 몸 두께로 다시 찍은 것으로 바꿈
blk='''<h4 id="armor-thickness">10. 갑옷을 입어도 몸 두께는 그대로 <span class="tag ok">확정 2026-11-28</span></h4>
  <p>'''+IMG(jpg(A+'pixbypix-armor-thickness-compare.jpg',1800,86),'병사 네 명: 기본 병사, 갑옷 지금(두꺼움), 기본 몸통 폭에 맞춤(확정), 조금 더 날씬하게')+'''</p>
  <ul>
    <li>사용자: "갑옷을 입으면 몸이 앞뒤로 너무 두꺼워진다. 이전 병사처럼." 재 보니 기본 몸통의 윤곽 폭 119, 갑옷을 끼운 것 130(약 9% 두꺼움). 원인: Leonardo 가 조각을 다시 그리며 외곽선을 바깥으로 키웠고, 끼울 때 높이만 맞추고 폭은 그대로 뒀음</li>
    <li><strong>규칙(확정): 갑옷 조각을 끼울 때 가로 폭을 기본 몸통의 윤곽 폭에 맞춘다.</strong> 윤곽 폭 = 줄마다의 불투명 픽셀 수의 90번째 백분위. 세로는 몸통 조각의 높이에 맞추고, 가로만 <code>min(세로 배율, 기본 몸통 폭 / 조각의 폭)</code>으로 줄임. 팔 구멍의 가로 위치도 같은 배율로 옮겨 팔 회전축에 맞춤. 어떤 갑옷을 입어도 병사의 몸집이 같음. 그림을 다시 받지 않고 앞으로의 갑옷에도 자동으로 적용</li>
    <li>코드: rig/armor_side_assemble.py 의 환경 변수 ARMOR_WFIT(기본 1.0 = 기본 몸통 폭, 0 = 줄이지 않음, 0.94 = 그림의 넷째 병사). 비교 그림: <code>WID=n_crown python3 rig/armor_thickness_check.py armor/scale_chibi_side_blank_2048.jpg out.jpg</code></li>
    <li>치르는 값: 가로로만 줄여 팔 구멍이 아주 살짝 세로로 긴 타원이 됨(132 → 120 폭에서는 눈에 안 띔). 더 날씬한 것(112)은 머리가 더 커 보여 고르지 않음</li>
    <li>위 3절의 움직이는 그림(네 동작)과 버린 시도의 그림들은 이 규칙 전의 두께(130)로 찍힌 것. 8절의 "세공 화면 → 병사" 그림은 이 규칙으로 다시 찍음</li>
  </ul>
  '''
rep('<h4>배운 것 (Leonardo)</h4>',blk+'<h4>배운 것 (Leonardo)</h4>')
rep('<li>알게 된 것: 병사 위에서는 팔이 가슴 가운데를 가림.','<li><span class="tag ok">갱신 2026-11-28</span> 이 그림들은 갑옷이 기본 몸통보다 9% 두껍게 끼워진 것. 지금은 가로 폭을 기본 몸통에 맞춤 → 아래 <a href="#armor-thickness">10</a></li>\n    <li>알게 된 것: 병사 위에서는 팔이 가슴 가운데를 가림.')
rep('<strong>(2026-11-28) 갑옷의 팔 구멍 안은 살색 둥근 어깨(기본 병사 공통), 갑옷에 소매가 없으면 맨살</strong>','<strong>(2026-11-28) 갑옷의 팔 구멍 안은 살색 둥근 어깨(기본 병사 공통), 갑옷에 소매가 없으면 맨살, 갑옷을 입어도 몸 두께는 기본 몸통과 같게(가로 폭을 맞춤)</strong>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>갑옷을 입어도 몸 두께는 기본 병사와 같게</strong>: 갑옷 조각의 가로 폭을 기본 몸통의 윤곽 폭에 맞춰 끼움</td><td>받아 온 조각이 9% 두꺼워 병사가 통통해 보였음(사용자). 코드로 맞추면 그림을 다시 받지 않고 모든 갑옷에 적용됨</td></tr>''')
C='/tmp/bundle/code'
for f in ['armor_side_assemble.py','armor_thickness_check.py','armor_dress_from_forge.py']: shutil.copy(R+f,C+'/rig/')
for f in ['pixbypix-armor-thickness-compare.jpg','pixbypix-armor-forge-to-soldier.jpg']: shutil.copy(A+f,C+'/armor/')
add='''rig/armor_thickness_check.py  갑옷을 입었을 때의 몸 두께 비교(기본 병사, 줄이지 않음, 기본 몸통 폭에 맞춤, 더 날씬하게). 확정 = ARMOR_WFIT 1.0(rig/armor_side_assemble.py 의 기본값)
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'armor_thickness_check' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('rig/make_armor_side_ref.py (2026-11-28)  환경 변수 RING=cloth(천 단과 바느질 땀), SXCROP(정면에서 감을 폭)를 더함\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
