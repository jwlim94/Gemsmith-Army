import re, base64, io, os, shutil, zipfile, html, sys, glob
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
rep('버전 1.03 · 최종 수정 2026-11-28','버전 1.04 · 최종 수정 2026-11-28')
blk='''<h4>4. 세공 화면에 올리기 (2026-11-28) <span class="tag wip">검토중</span></h4>
  <p>'''+IMG(jpg(A+'scale_chibi_blank_2048.jpg',700,box=(380,400,1660,1420)),'Leonardo 가 그린 정면 빈 갑옷(영웅 비늘 갑옷, 2048 업스케일본)','24%')+' '+IMG(jpg(A+'scale_chibi_prep_check.jpg',700),'찾은 보석 자리(붉게 칠한 곳 = 가슴판)','24%')+' '+IMG(jpg(A+'pixbypix-forge-scale-armor_fullscreen7.jpg',1300,84),'세공 화면에 올린 비늘 갑옷: 11칸에 여러 보석을 섞어 끼운 모습','50%')+'''</p>
  <p>'''+IMG(jpg(A+'pixbypix-forge-scale-armor.jpg',1700,85),'세공 화면의 비늘 갑옷 여덟 장면: 빈 틀, 일반, 희귀, 영웅, 전설, 왼쪽만 전설, 등급 섞음, 보석 섞음')+'''</p>
  <ul>
    <li>이 갑옷 = <strong>영웅 1번, 비늘 갑옷, 11칸</strong>(재질 사다리의 "사슬·비늘 + 강철", 테두리는 영웅 검의 손잡이와 같은 강철 + 금). 세공 화면의 고르는 줄 끝에 "비늘 갑옷 11칸"으로 들어감(시험. 능력치 표시는 검의 것을 빌림)</li>
    <li>칸: 가슴판 하나를 <strong>줄마다 칸 수가 다르게</strong> 나눔 = 4, 4, 3. 그리는 코드에 rowcols 를 더함(tpl.html 의 loadArt, renderArt): 한 줄 안에서 먼저 좌우 두 칸을 섞고, 그다음 위아래 두 줄을 섞음. 갑옷 칸 수(4, 5, 7, 8, 11, 14)는 대부분 직사각형이 아니라 이 방식이 필요. 틀의 art.regions[0].rowcols = [4,4,3]</li>
    <li>보석 자리 찾기(armor/make_plate_regions.py): 재 본 값 = 비늘 면 채도 11~20 · 밝기 180~215, 비늘 사이 선 채도 36~45 · 밝기 54~106, 테두리 강철 채도 60~85, 외곽선 채도 100 이상 · 밝기 45 이하(OpenCV HSV). 판 = 채도 50 미만이고 밝기 48 초과인 가장 큰 덩어리(닫기 4, 열기 7, 1024 기준 px). 보석이 채워진 목표 그림의 붉은 자리를 16px 넓힌 범위 밖으로는 못 나가게 함. 목깃 구슬의 보라색은 채도를 0.12 배로 빼서 진주빛으로(보석처럼 보이지 않게). 판 넓이는 갑옷의 54%</li>
    <li>틀 만들기: 검과 같은 import_weapon.py 에 --regions 로 위 영역 그림을 줌. 캔버스 1058 x 900</li>
    <li>재질(armor/plate_material.py): 네 등급 2 x 2 그림 속의 판을 틀의 판에 <strong>상자째 그대로</strong> 맞춤(같은 갑옷이라 거의 안 늘어남. 결정의 깎인 면이 판의 가장자리를 따라감). 판의 위치는 영웅 칸의 붉은 자리에서 찾아 네 칸에 같이 씀. 가장자리 13px 은 안쪽 색으로 덮어 테두리가 묻어 나오지 않게 함. 지금은 1024 그림을 키운 것이라 흐림 → <strong>희귀를 다시 받은 뒤 네 등급 그림을 업스케일해서 다시 입힐 것</strong></li>
    <li><strong>희귀는 임시</strong>(--rare fix): 흰 수정으로 나온 그림의 면 모양만 살리고 색을 붉은 젖빛으로 입힘(색상 176, 채도 255 x (.86 − .34 v²), 밝기 255 x (.30 + .62 v))</li>
    <li>굴곡(비늘이 비치는 정도): 검은 0.75, <strong>넓은 판은 0.45</strong>(art.relief). 검과 같은 세기면 촘촘한 비늘 선이 어두운 그물이 됨. 일반·희귀·영웅에서는 비늘이 은은히 보이고 전설에서는 거의 안 보임</li>
    <li>전설의 빛: 지금은 그림에 그려진 별빛을 그대로 씀(art.style = 'plate' 라 코드의 빛은 안 얹음). 일부 칸만 전설이면 별빛이 경계에서 잘려 보임 → 검처럼 "붙어 있는 전설 칸마다 코드가 빛을 얹는" 방식으로 바꿀지는 미정</li>
    <li>세공 화면의 다른 변경: 갑옷은 기울이지 않고 똑바로 놓음(m.rot = 0), 크기 disp 1.5</li>
    <li>명령: <code>python3 armor/make_plate_regions.py scale_chibi_blank_2048.jpg scale_chibi_prep.png armor_chibi_clean_1024_v2.jpg</code> → <code>python3 forge3/import_weapon.py --blank scale_chibi_prep.png --regions scale_chibi_prep_regions.png --grid '[["blade",4,3,0]]' --height 900 --out art_scale_chibi_hd.json</code> → <code>python3 armor/plate_material.py art_scale_chibi_hd.json armor_chibi_4tiers_1024_v1.jpg art_scale_chibi_plate.json --rare fix</code> → <code>python3 forge2/build.py</code> → <code>python3 forge2/shoot_armor.py scale 11 out.jpg</code></li>
  </ul>
  <h4>5. 병사 위의 색: 섞인 색도 그대로 옮김 <span class="tag wip">검토중</span></h4>
  <p>'''+IMG(jpg(A+'pixbypix-armor-blend-color-rule.jpg',1700,85),'세 가지 보석이 섞인 정면 판의 색이 병사 조각과 병사에 옮겨진 모습')+'''</p>
  <ul>
    <li>사용자의 물음: "예시는 반씩 딱 나눠 칠했는데, 실제로는 검처럼 섞인 색이 입혔을 때도 그 자리에 잘 반영되나" → 반으로 자르는 것이 아니라 <strong>판 위의 위치를 옮김</strong>(rig/armor_blend_demo.py). 병사의 앞쪽 반(팔 구멍의 오른쪽) = 정면 판의 왼쪽 가장자리 → 가운데, 뒤쪽 반(팔 구멍의 왼쪽) = 가운데 → 오른쪽 가장자리, 위아래는 그대로. 색(색상, 채도)은 세공 화면이 그린 판에서, 밝기와 깎인 면은 옆모습 조각의 것</li>
    <li>한계: 판의 절반이 좁은 자리에 눌려 들어가 잘게 나눈 색은 뭉침. 앞쪽 가운데는 팔에 가림. 게임 속 크기에서는 "앞, 등, 위, 아래"의 큰 색 덩어리만 읽힘. 미리보기 코드이고 실제 게임 코드는 아직 없음</li>
  </ul>
  <h4>6. 등급은 병사에게 보이는 곳에 <span class="tag wip">검토중</span></h4>
  <table>
    <tr><th>부분</th><th>세공 화면 (정면)</th><th>병사 (옆모습)</th></tr>
    <tr><td>목깃</td><td>보임</td><td>머리에 거의 가림. 움직이거나 동작할 때는 보임</td></tr>
    <tr><td>어깨 띠</td><td>보임</td><td>없음. 팔 구멍의 고리로만 남음</td></tr>
    <tr><td>가슴판</td><td>전부 보임</td><td>팔 양옆만 보임</td></tr>
    <tr><td>허리띠</td><td>보임</td><td>전부 보임</td></tr>
    <tr><td>아랫단, 등 쪽 윤곽</td><td>조금</td><td>보임</td></tr>
  </table>
  <ul>
    <li>병사 위에서 등급을 말해 주는 곳 = <strong>허리띠, 팔 구멍 고리, 아랫단과 윤곽, 빈 판의 재질</strong>. 예: 허리띠는 천 끈 → 가죽 띠 → 강철과 금 → 금장. 보석을 다 채우면 판의 재질은 은은하게만 보이므로 앞의 세 곳을 등급마다 확실히 다르게</li>
    <li>사용자: 목깃은 평소에는 안 보이지만 <strong>움직이거나 동작할 때 보이니 거기도 등급 표현에 신경 쓴다</strong></li>
    <li>세공 화면(정면)에서는 목깃, 어깨 띠, 허리띠, 판의 모양까지 전부 써서 등급을 표현</li>
  </ul>
  '''
rep('<h4>배운 것 (Leonardo)</h4>',blk+'<h4>배운 것 (Leonardo)</h4>')
rep('<li><strong>정면 빈 갑옷</strong>(보석 없는 틀):','<li><span class="tag ok">받음 2026-11-28</span> 위 "4. 세공 화면에 올리기". <strong>정면 빈 갑옷</strong>(보석 없는 틀):')
rep('정면 빈 갑옷과 세공 화면 등록, 천 갑옷에서도 통하는지','넓은 판용 네 등급 그림의 업스케일본(희귀 포함), 전설의 빛을 코드로 얹을지, 천 갑옷에서도 통하는지')
rep('귀여운 비율, 넓은 판용 보석 네 등급(희귀 다시), 방어구의 그림 수준</td>','귀여운 비율, 넓은 판용 보석 네 등급(희귀 다시), 방어구의 그림 수준, <strong>세공 화면에 영웅 비늘 갑옷 11칸을 올림(줄마다 칸 수가 다른 판: 4, 4, 3)</strong>, 등급은 병사에게 보이는 곳(허리띠, 팔 구멍 고리, 아랫단)에</td>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td>영웅 비늘 갑옷을 세공 화면에 올림(11칸 = 4, 4, 3. 검토중). 병사 위의 색은 판 위의 위치를 그대로 옮김(섞인 색도 반영). 등급 표현은 병사에게 보이는 곳 위주로 하되 목깃도 신경 씀</td><td>갑옷 칸 수는 직사각형이 아닌 경우가 많음. 병사 위에서 목깃은 머리에 가리고 어깨 띠는 고리로만 남음. 그래도 동작할 때 목깃이 보임(사용자)</td></tr>''')
C='/tmp/bundle/code'
for f in ['make_plate_regions.py','plate_material.py','make_blank_ref.py','scale_chibi_blank_2048.jpg','scale_chibi_blank_1024.jpg','scale_chibi_prep_regions.png','scale_chibi_prep_check.jpg','art_scale_chibi_hd.json','art_scale_chibi_plate.json','pixbypix-forge-scale-armor.jpg','pixbypix-armor-blend-color-rule.jpg']: shutil.copy(A+f,C+'/armor/')
for f in ['tpl.html','build.py','shoot_armor.py']: shutil.copy(F2+f,C+'/forge2/')
shutil.copy(R+'armor_blend_demo.py',C+'/rig/')
add='''armor/make_plate_regions.py  정면 빈 갑옷에서 보석 자리(가슴판)를 찾아 영역 번호 그림을 만들고 목깃 구슬의 색을 뺌
armor/plate_material.py   넓은 판에 보석 네 등급 재질을 입힘(네 등급 2 x 2 그림의 판을 틀의 판에 상자째 맞춤). --rare fix = 흰 수정으로 나온 희귀를 붉은 젖빛으로(임시)
armor/art_scale_chibi_*.json  영웅 비늘 갑옷(11칸)의 틀(_hd)과 재질을 입힌 것(_plate). 빈 틀 원본은 armor/scale_chibi_blank_2048.jpg
forge2/shoot_armor.py     세공 화면에서 갑옷 하나를 여덟 장면으로 찍음: python3 shoot_armor.py scale 11 <출력.jpg>
forge2/tpl.html (2026-11-28)  줄마다 칸 수가 다른 영역(rowcols), 그림마다 굴곡 세기(art.relief), 기울기(m.rot)를 더함
rig/armor_blend_demo.py   병사 위의 색 규칙 미리보기 2: 섞인 색을 판 위의 위치대로 옮김
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'make_plate_regions' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('rig/armor_hole_mock.py · armor_sleeve_mock.py · armor_sleeve_bare.py · armor_on_soldier.py · armor_cap_mock.py · make_armor_parts_ref.py   비교용과 버린 시도(팔 구멍 네 가지, 코드 소매, 맨살 비교, 정면·24도 돌려 끼우기, 어깨 덮개)\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
