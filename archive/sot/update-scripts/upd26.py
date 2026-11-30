import re, base64, io, os, shutil, zipfile, html, sys
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); E_=html.escape; A='/home/claude/armor/'; R='/home/claude/rig/'; F2='/home/claude/forge2/'
def jpg(p,w,q=86,box=None):
    im=Image.open(p).convert('RGB')
    if box: im=im.crop(box)
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(old,new):
    global s
    assert s.count(old)==1,(old[:60],s.count(old)); s=s.replace(old,new)
IMG=lambda src,alt,w='100%':'<img src="'+src+'" alt="'+alt+'" style="max-width:'+w+';border-radius:8px;vertical-align:top">'
rep('버전 1.16 · 최종 수정 2026-11-28','버전 1.17 · 최종 수정 2026-11-28')
blk='''<p><strong>확인하고 고친 것</strong> (같은 날 저녁. 사용자 물음: 등급이 잘 나뉘나, 검처럼 색이 섞이나, 옆모습이 왜 보라색인가, 병사의 허리띠 색이 왜 나뉘어 보이나)</p>
  <p>'''+IMG(jpg(A+'pixbypix-belt-check.jpg',1290,86),'허리띠를 가까이에서: 위에서부터 루비 일반, 희귀, 영웅, 전설, 루비 3 + 사파이어 4, 일곱 색, 루비 일반→전설. 왼쪽 세공 화면, 가운데·오른쪽 병사(대기, 내려침)','46%')+' '+IMG(jpg(A+'legend_belt_side_temp_2048.png',700,88,box=(480,380,1570,1670)),'고친 임시 옆모습 조각: 바탕을 파랑 쪽으로, 허리띠를 한 줄로 이어지게','24%')+'''</p>
  <table>
    <tr><th>물음</th><th>확인한 것</th><th>고친 것</th></tr>
    <tr><td>등급이 눈으로 나뉘나 (세공 화면)</td><td>나뉨: 일반 = 탁한 검붉은 띠, 희귀 = 큰 면 몇 개, 영웅 = 깎인 면이 많고 깊음, 전설 = 가장 밝고 별빛·후광. 다만 띠가 가늘어 희귀와 영웅의 차이는 검보다 작음</td><td>없음(가슴판 때의 등급 재질 그대로)</td></tr>
    <tr><td>검처럼 색이 섞이나</td><td>섞임: 같은 코드(renderArt 의 칸 사이 섞기). 두 색 반반, 일곱 색으로 확인. 이 갑옷은 띠가 세 토막이라 토막 사이에서는 금 테가 끼어듦</td><td>없음</td></tr>
    <tr><td>옆모습이 보라색</td><td>정면 강철 바탕의 색상이 236도(남보라 쪽)이고, 병사 크기로 줄면 밝은 반사광과 섞여 더 밝아짐(밝기 80 → 100) → 보라색으로 보임</td><td>옆모습 조각의 바탕만 파랑 쪽으로 돌리고 어둡게: <strong>색상 236 → 224도, 밝기 100 → 60</strong>(make_legend_belt_side_temp.py 의 BLUE=16, DARK=.86). 정면 그림은 그대로</td></tr>
    <tr><td>병사의 허리띠 색이 나뉘어 보임</td><td><strong>세 가지가 잘못돼 있었음.</strong> ① 보석의 깎인 면이 작은 띠에서 흰 줄무늬가 됨 ② 표본이 토막 사이의 금 테에 떨어지면 빈 회색이 비침 ③ 가슴판 규칙을 그대로 써서 옆구리에서 양 끝 색이 만나 끊김. 조각의 허리띠도 옛 장식 선으로 나뉘어 있었음</td><td>① 한 칸 너비의 0.55배(57픽셀)를 반폭으로 9 x 3 표본 평균(tpl.html renderWear, Wd.spread) ② 보석이 하나라도 잡히면 다 덮음(Wd.full) ③ <strong>곧게 한 방향</strong>: 세공 화면의 왼쪽 → 오른쪽이 병사의 앞 → 뒤(export_armor_wear_belt.py). 조각의 허리띠는 한 줄로 메움</td></tr>
  </table>
  <ul>
    <li>남은 한계: 병사 위에서는 등급이 밝기 차이로만 보임(일반은 어둡고 전설은 밝음). 전설의 별빛은 병사의 허리띠에 아직 없음</li>
    <li>확인 코드: <code>cd forge2; python3 shoot_belt_detail.py out.jpg</code> (일곱 경우를 세공 화면과 병사로 나란히. 완성 축하 반짝이는 가리고 찍음)</li>
    <li>위의 "병사가 입은 모습" 그림은 고치기 전의 것(보라빛, 줄무늬)이라 비교용으로 남김</li>
  </ul>
  <p><strong>만드는 순서 (전설)</strong></p>'''
rep('<p><strong>만드는 순서 (전설)</strong></p>',blk)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td>병사의 허리띠 색: <strong>세공 화면의 왼쪽 → 오른쪽이 병사의 앞 → 뒤로 곧게 이어짐</strong>, 깎인 면은 평균 내어 매끈한 색 띠로. 전설 옆모습 조각의 바탕을 파랑 쪽으로 보정</td><td>줄무늬와 끊김이 있어 세공 화면처럼 자연스럽게 섞여 보이지 않았음. 옆모습이 보라색으로 보였음</td></tr>''')
C='/tmp/bundle/code'
for f in ['wear_legend.json','legend_belt_side_temp_2048.png','pixbypix-belt-check.jpg']: shutil.copy(A+f,C+'/armor/')
for f in ['make_legend_belt_side_temp.py','export_armor_wear_belt.py']: shutil.copy(R+f,C+'/rig/')
for f in ['tpl.html','build.py','shoot_belt.py','shoot_belt_detail.py']: shutil.copy(F2+f,C+'/forge2/')
add='''forge2/tpl.html (2026-11-28 여섯째)  renderWear: 허리띠용 넓은 표본(Wd.spread)과 다 덮기(Wd.full)
forge2/shoot_belt_detail.py  허리띠를 가까이에서: 등급 넷, 두 색, 일곱 색, 등급 섞기를 세공 화면과 병사로 나란히
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'shoot_belt_detail' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('forge2/shoot_belt.py      허리띠 보석 갑옷 여섯 장면과 병사 크게 보기 여섯 장면\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
