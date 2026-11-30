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
rep('버전 1.09 · 최종 수정 2026-11-28','버전 1.10 · 최종 수정 2026-11-28')
rep('<h4 id="armor-common-cloth">9. 일반 누비 천 갑옷: 정면 빈 틀 <span class="tag ok">정면 확정 2026-11-28</span> <span class="tag wip">옆모습 받는 중</span></h4>','<h4 id="armor-common-cloth">9. 일반 누비 천 갑옷: 정면 빈 틀 + 옆모습 빈 조각 <span class="tag ok">확정 2026-11-28</span></h4>')
rep('프롬프트: 천 갑옷의 옆모습 빈 조각 (다음에 돌릴 것)','프롬프트: 천 갑옷의 옆모습 빈 조각 (쓴 것)')
blk='''<h4 id="armor-wear">11. 세공 화면에서 "병사가 입은 모습"을 바로 보기 <span class="tag wip">검토중</span></h4>
  <p>'''+IMG(jpg(A+'pixbypix-forge-wear_full2.jpg',1500,85),'세공 화면: 왼쪽 판 아래에 병사가 그 갑옷을 입은 모습이 같이 나옴(천 갑옷, 보석 섞은 전설)','62%')+' '+IMG(jpg(A+'cloth_side_blank_2048.jpg',700,88,box=(560,440,1400,1460)),'일반 누비 천 갑옷의 옆모습 빈 조각(2048 업스케일본)','27%')+'''</p>
  <p>'''+IMG(jpg(A+'pixbypix-forge-wear.jpg',1900,86),'세공 화면의 병사 미리보기 여섯 장면: 천 갑옷(보석 없음, 루비 희귀, 보석 섞은 전설)과 비늘 갑옷(보석 없음, 사파이어 영웅, 보석 섞은 전설)')+'''</p>
  <ul>
    <li><strong>천 갑옷의 옆모습 빈 조각을 받음</strong>(오른쪽 위, armor/cloth_side_blank_2048.jpg) → 일반 누비 천 갑옷도 두 장이 다 모임. 세공 화면의 고르는 줄: "누비 천 갑옷 4칸", "비늘 갑옷 11칸"</li>
    <li><strong>세공 화면에 병사 미리보기를 넣음</strong>(갑옷일 때만. 왼쪽 판의 위쪽 절반 = 칸, 아래쪽 = 병사). 보석을 끼울 때마다 병사의 갑옷이 바로 다시 칠해짐. 빈 칸은 빈 옷, 등급과 섞인 색은 그대로, 색 규칙(정면의 왼쪽 반 → 앞, 오른쪽 반 → 등)도 그대로. 앞 절(8)의 미리보기를 세공 화면 안으로 옮긴 것</li>
    <li>구조: (1) rig/export_armor_wear.py 가 갑옷마다 한 번 자료를 만듦: 병사를 세 겹(몸통 뒤 = 뒤쪽 팔과 발 / 갑옷 조각 = 살색 어깨 포함 / 몸통 앞 = 머리, 투구, 검, 팔)으로 나눈 그림, 그리고 조각의 판 픽셀마다 정면 틀의 어느 자리에서 색을 가져올지를 적은 그림 두 장(mx: R,G = x 좌표 16비트, B = 판인 정도 / my: R,G = y 좌표, B = 조각의 무늬 밝기 (rel − 0.5) x 400). 크기 440 x 345, 대기 자세 고정, 검은 보병 검 (2) 세공 화면(tpl.html)의 renderArt 가 판의 "보석 색(굴곡을 얹기 전)과 덮인 정도"를 따로 적어 둠(F.gb) (3) renderWear 가 판 픽셀마다 그 자리 둘레 아홉 점을 읽어 평균한 색을 조각 위에 덮고 조각의 무늬를 0.45 세기로 얹음</li>
    <li>판 찾기와 자리 옮기기는 rig/armor_side_map.py 로 묶음(8절의 미리보기와 같이 씀). 고친 것: 색 있는 곳은 색상을 가리지 않고 채도 44 초과(강철뿐 아니라 갈색 천, 밧줄도 빠짐), 누런 금은 채도가 낮아도 뺌, 허리띠 밑의 단은 판이 아님(덩어리의 중심이 높이의 88% 아래면 버림), 이음 띠 폭은 갑옷마다(seam: 강철 이음 띠가 있는 비늘 갑옷 0.23, 띠가 없는 천 갑옷 0)</li>
    <li><strong>팔 구멍의 가로 위치 바로잡기</strong>(rig/armor_side_assemble.py, HOLE_X = 0.476). Leonardo 가 천 갑옷의 팔 구멍을 왼쪽으로 옮겨 그림(참고 그림은 폭의 47%, 결과는 35%. "KEEP exactly"라고 써도 옮김). 구멍을 팔 회전축에 맞추면 몸통이 그만큼 앞으로 밀려 배를 내민 것처럼 보임 → 구멍이 4% 넘게 벗어나면 조각을 가로로 고쳐 그림: 구멍과 둘레(반지름의 1.6배)는 모양 그대로 옮기고 양옆의 판만 늘이거나 줄임. 팔 구멍 찾기도 고침: 큰 그림은 외곽선이 굵어 구멍과 이어지므로 열기의 세기를 크기에 맞추고, 둥글게 꽉 찬 덩어리(상자를 62% 넘게 채움)만 구멍으로 봄</li>
    <li>한계: 전설의 별빛과 후광은 병사 쪽에 아직 없음. 병사는 움직이지 않음(대기 자세 한 장). 병사가 든 검은 고정. 화면에서 병사가 작음(실제 게임 크기와 비슷). 실제 게임의 병사 그리기 코드는 아직 없고, 이 방식을 그대로 옮기면 됨</li>
    <li>명령: <code>WID=n_short python3 rig/export_armor_wear.py armor/art_cloth_hd.json armor/cloth_side_blank_2048.jpg armor/wear_cloth.json 0</code> · <code>WID=n_short python3 rig/export_armor_wear.py armor/art_scale_chibi_hd.json armor/scale_chibi_side_blank_2048.jpg armor/wear_scale.json .23</code> → <code>python3 forge2/build.py</code> → 확인 <code>python3 forge2/shoot_wear.py out.jpg</code>. 판 확인: <code>WID=n_dagger python3 rig/check_side_plate.py &lt;틀.json&gt; &lt;옆모습 조각&gt; out.jpg [이음 띠]</code></li>
  </ul>
  '''
rep('<h4>배운 것 (Leonardo)</h4>',blk+'<h4>배운 것 (Leonardo)</h4>')
rep('<li>여기서도 통한 것: 모양·비율·방향은 코드로 고친 그림 한 장이 정하고','<li>옆모습 조각에서 <strong>팔 구멍의 자리는 "KEEP exactly"라고 써도 옮겨질 수 있음</strong> → 받은 뒤 코드가 자리를 재서 바로잡음(11절)</li>\n    <li>여기서도 통한 것: 모양·비율·방향은 코드로 고친 그림 한 장이 정하고')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>일반 누비 천 갑옷의 옆모습 빈 조각 확정(두 장 완성).</strong> 세공 화면에 "병사가 입은 모습" 미리보기를 넣음(검토중). 팔 구멍의 가로 위치는 코드가 바로잡음</td><td>보석을 끼우면서 병사에게 어떻게 보이는지 바로 확인. Leonardo 가 팔 구멍을 옮겨 그려 몸통이 앞으로 밀렸음</td></tr>''')
C='/tmp/bundle/code'
for f in ['cloth_side_blank_2048.jpg','wear_cloth.json','wear_scale.json','pixbypix-forge-wear.jpg']: shutil.copy(A+f,C+'/armor/')
for f in ['tpl.html','build.py','shoot_wear.py','shoot_armor.py']: shutil.copy(F2+f,C+'/forge2/')
for f in ['armor_side_map.py','export_armor_wear.py','check_side_plate.py','armor_side_assemble.py','armor_dress_from_forge.py']: shutil.copy(R+f,C+'/rig/')
add='''armor/cloth_side_blank_2048.jpg  일반 누비 천 갑옷의 옆모습 빈 조각(원본)
rig/armor_side_map.py     옆모습 조각에서 판을 찾고 정면 틀의 자리로 옮기는 계산(같이 쓰는 모듈)
rig/export_armor_wear.py  세공 화면의 "병사가 입은 모습"용 자료(armor/wear_<id>.json)를 만듦
rig/check_side_plate.py   옆모습 조각에서 찾은 판을 붉게 칠해 확인
forge2/shoot_wear.py      세공 화면의 병사 미리보기를 여섯 장면으로 찍음
forge2/tpl.html (2026-11-28 셋째)  renderWear(병사 미리보기), F.gb(판의 보석 색과 덮인 정도), 갑옷일 때 칸을 위쪽 절반에 놓음
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'export_armor_wear' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('rig/armor_thickness_check.py  갑옷을 입었을 때의 몸 두께 비교(기본 병사, 줄이지 않음, 기본 몸통 폭에 맞춤, 더 날씬하게). 확정 = ARMOR_WFIT 1.0(rig/armor_side_assemble.py 의 기본값)\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
