import re, base64, io, os, shutil, zipfile, html, sys, glob
from PIL import Image
sys.path.insert(0,'/tmp/sotwork'); import prompts4 as P
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); E_=html.escape; A='/home/claude/armor/'
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB')
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(old,new):
    global s
    assert s.count(old)==1,(old[:60],s.count(old)); s=s.replace(old,new)
rep('버전 1.00 · 최종 수정 2026-11-27','버전 1.01 · 최종 수정 2026-11-27')
blk='''<h3>갑옷 시험: 영웅 비늘 갑옷 <span class="tag open">보류 2026-11-27</span></h3>
  <p><strong>상태: 보류.</strong> 사용자: "갑옷은 애매하다. 어떤 식으로 해야 보석이 멋있게 박히는지 감이 안 온다." 방향이 잡힐 때까지 갑옷은 멈추고, 여기까지 알아낸 것과 도구를 남김. 아래의 어떤 것도 확정이 아님.</p>
  <p><img src="'''+jpg(A+'scale_blank_1024_v1.jpg',700)+'''" alt="Leonardo 가 그린 영웅 비늘 갑옷 빈 틀 1024" style="max-width:30%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(A+'pixbypix-scale-armor-gem-areas.png',700)+'''" alt="보석 자리: 빨강 = 비늘 밭, 파랑 = 깃의 구슬과 벨트 홈" style="max-width:30%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(A+'panel_4tiers_1024_v2.jpg',700)+'''" alt="넓은 판용 루비 네 등급 재질 그림(2 x 2): 일반, 희귀, 영웅, 전설" style="max-width:30%;border-radius:8px;vertical-align:top"></p>
  <p><img src="'''+jpg(A+'pixbypix-scale-armor-tier-fx.jpg',1700,84)+'''" alt="비늘 갑옷에 네 등급 보석을 채운 모습. 맨 윗줄은 굴곡을 모든 등급에 같게, 아래 세 줄은 무늬가 등급을 입는 방식(루비, 사파이어, 토파즈)" style="max-width:100%;border-radius:8px"></p>
  <ul>
    <li>빈 틀: 윤곽은 병사 몸통과 같은 짤막한 종 모양으로 잘 나옴. 보석 자리 = 비늘 밭 전체(갑옷의 약 48%) + 깃의 구슬 + 벨트 홈. 문제 둘: 비늘 사이가 검은 선으로 나옴(중간 회색을 요청했음), 강철 테두리가 비늘과 같은 밝은 회색이라 어디가 보석 자리인지 눈으로 구분이 안 됨</li>
    <li><strong>알아낸 것 1: 안쪽 무늬는 보석 위에 살아남음.</strong> 굴곡 되살리기로 비늘 선이 그대로 보임</li>
    <li><strong>알아낸 것 2: 재질 공유는 넓은 판에서 안 됨.</strong> 기사 검의 네 등급 그림을 넓은 밭의 윤곽에 줄 단위로 맞추면 가로로 약 3배 늘어나 면이 찢어져 보임(일반 등급만 괜찮음). 해결: ① 넓은 판용 재질 그림을 따로 한 벌 ② <strong>늘리지 않고 덮기</strong>(비율을 지킨 채 밭을 덮을 만큼 키우고 가운데를 씀. armor/cover_fit.py, 판 가장자리 16% 는 잘라 냄). 검처럼 좁은 날은 지금 방식(줄 단위 맞춤) 그대로</li>
    <li>알아낸 것 3: 굴곡의 기준을 "영역 전체"에서 "그 점의 둘레"로 바꾸면(armor/render_armor.py 의 C) 면의 큰 명암은 약하게만 남고 선·무늬만 남음. 이 갑옷은 가슴판의 그늘이 약해 차이가 작았음. 한쪽에서 빛을 받는 판금이나 둥근 투구에서 필요해질 것</li>
    <li>알아낸 것 4(사용자: "전설이 전설 같지 않고, 일반과 희귀가 차이가 없다"): 무늬를 모든 등급에 똑같이 어둡게 깔면 전설도 어두운 그물을 덮어써 빛나 보이지 않음. 시험한 방식 <strong>"무늬가 등급을 입는다"</strong>(render_armor.py 의 D): 등급이 오를수록 어두운 선은 옅게(세기 1.0 / 0.9 / 0.75 / 0.42), 선 바로 아래의 빛 테는 강하게(0 / 0.38 / 0.62 / 0.95), 전설은 몸 전체를 16% 밝게 + 전설의 빛. 전설은 확실히 전설다워졌으나 일반과 희귀의 차이는 아직 작고, 사용자는 전체적으로 "애매하다"고 봄</li>
    <li>도구(코드 묶음의 armor/, forge3/): prep_field.py(비늘처럼 어두운 선으로 나뉜 조각들을 하나의 밭으로 묶고, 밭 밖의 밝은 금속을 한 단계 어둡게. 영역 번호 그림을 냄) · import_weapon.py --regions(미리 만든 영역 번호 그림을 그대로 씀) · build_crystal.py --no-light-fix, --small-from(구슬·홈 같은 작은 자리는 다른 결과에서 가져옴) · cover_fit.py · render_armor.py · draw_panel_ref.py, make_wide_panel_ref.py(재질 그림을 받을 때 붙인 그림)</li>
    <li>명령: prep_field.py scale_blank_1024_v1.jpg scale_prep_v1.png --rows 0.12 0.74 → import_weapon.py --blank scale_prep_v1.png --regions scale_prep_v1_regions.png --grid '[["cab",1,1,0],["blade",3,3,1],["strip",1,1,10]]' --height 1000 → build_crystal.py (기사 검 재질, 구슬·홈용) → cover_fit.py art_scale_v1_crystal.json panel_4tiers_1024_v2.jpg art_scale_v2_cover.json --inset 0.16 --common-v 148 → render_armor.py</li>
    <li><span class="tag open">안 풀린 것</span> ① 갑옷에서 "보석이 멋있게 박힌 모습"이 무엇인지 그림으로 본 적이 없음(검은 Leonardo 가 그린 기사 검 네 등급 그림이 목표였음) ② 세공 화면의 갑옷 그림을 병사에게 그대로 입힐 수 있는지 ③ 넓은 자리에서의 전설의 빛 크기 ④ 천·가죽 갑옷에 보석 자리를 어떻게 두는지</li>
    <li><span class="tag idea">다시 시작할 때의 제안</span> 코드로 맞추기 전에 <strong>목표 그림부터</strong>: 빈 갑옷을 붙이고 "이 갑옷에 루비를 박은 네 등급"을 Leonardo 에 그리게 해서 어떤 모습이 멋있는지 먼저 고름(기사 검에서 통했던 순서). 보석 자리를 밭 전체가 아니라 가슴판 한 장, 큰 보석 몇 알처럼 다르게 잡은 안도 같이 받아 비교</li>
  </ul>
  <details><summary>프롬프트: 영웅 비늘 갑옷 빈 틀 (쓴 것)</summary><pre style="white-space:pre-wrap">'''+E_(P.ARMOR)+'''</pre></details>
  <details><summary>프롬프트: 넓은 판용 루비 네 등급 재질, 첫 시도 (쓴 것)</summary><pre style="white-space:pre-wrap">'''+E_(P.PANEL1)+'''</pre></details>
  <details><summary>프롬프트: 넓은 판용 재질, 비율을 맞춘 그림으로 다시 (쓴 것)</summary><pre style="white-space:pre-wrap">'''+E_(P.PANEL2)+'''</pre></details>
  '''
anchor='<h3>방어구 구성 <span class="tag wip">검토중</span></h3>'; rep(anchor,blk+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-27</td><td><strong>갑옷은 보류.</strong> 영웅 비늘 갑옷으로 시험한 결과와 도구를 남기고 멈춤. 재질 공유는 넓은 판에서 안 됨(넓은 자리는 늘리지 않고 덮기)</td><td>보석이 갑옷에 어떻게 박혀야 멋있는지 방향이 아직 안 잡힘(사용자)</td></tr>''')
m=re.search(r'<details><summary>([^<]*import_weapon\.py[^<]*)</summary><pre style="white-space:pre-wrap">',s); e=s.index('</pre></details>',m.end()); s=s[:m.end()]+E_(open('/home/claude/forge3/import_weapon.py',encoding='utf-8').read())+s[e:]
C='/tmp/bundle/code'; os.makedirs(C+'/armor',exist_ok=True)
for f in glob.glob(A+'*.py')+[A+x for x in ['scale_blank_1024_v1.jpg','panel_4tiers_1024_v1.jpg','panel_4tiers_1024_v2.jpg','pixbypix-shape-reference-armor-torso.png','pixbypix-grade-reference-epic-crown-sword.jpg','pixbypix-layout-reference-4-panels.png','pixbypix-material-reference-ruby-4-tiers-blades.png','pixbypix-reference-wide-panels-2x2.png','scale_prep_v1.png','scale_prep_v1_regions.png','art_scale_v1_hd.json','art_scale_v1_crystal.json','art_scale_v2_cover.json']]: shutil.copy(f,C+'/armor/')
for a in ['import_weapon.py','build_crystal.py']: shutil.copy('/home/claude/forge3/'+a,C+'/forge3/')
add='armor/                    (보류) 영웅 비늘 갑옷 시험: prep_field.py(조각 밭 묶기), cover_fit.py(재질을 늘리지 않고 덮기), render_armor.py(굴곡 방식 A~D 비교), draw_panel_ref.py·make_wide_panel_ref.py(재질 그림용 기준 그림), 빈 틀·재질 그림·중간 결과\n'
r=open(C+'/README.txt',encoding='utf-8').read()
if 'armor/ ' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('rig/sheet8.py             여덟 자루의 결과를 한 장(정지 그림, 움직이는 그림)으로\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
