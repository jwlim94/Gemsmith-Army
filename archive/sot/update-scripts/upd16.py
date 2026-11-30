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
PR=lambda title,txt:'<details><summary>프롬프트: '+title+'</summary><pre style="white-space:pre-wrap">'+E_(txt)+'</pre></details>\n  '
SIDEBLANK='''[붙인 그림 1장] 보석이 그려진 옆모습 조각의 붉은 자리를 회색으로, 허리띠 보석을 금으로 바꾼 것(armor/pixbypix-armor-side-blank-reference-1024.png, 만드는 코드: python3 armor/make_blank_ref.py armor_chibi_side_1024_v1.jpg out.png .875 nofill)

Edit this image. Do not redraw it differently. KEEP everything exactly as it is: the outline shape, size and position, the round arm hole with its steel ring at the same place and size, the steel seam strip under it, the collar, the belt with its plain gold bar, the background.

CHANGE only the grey body surface around the arm hole: redraw it as an EMPTY, BLANK surface of plain steel scale armor with no gem in it. Rows of large rounded overlapping scales in a flat LIGHT GREY. The lines between the scales are thin mid-grey lines with soft mid-grey shadows, never black. Matte and pale: no crystal, no facets, no white patches, no red, no shine.

The ring, the seam strip, the collar and the belt stay a darker blue-grey polished steel, clearly darker than the pale scale surface. One armor piece only. No text, no labels.'''
rep('버전 1.06 · 최종 수정 2026-11-28','버전 1.07 · 최종 수정 2026-11-28')
blk='''<h4 id="armor-epic-scale">8. 영웅 비늘 갑옷의 완성본 두 장: 정면 빈 틀 + 옆모습 빈 조각 <span class="tag ok">확정 2026-11-28</span></h4>
  <p>'''+IMG(jpg(A+'scale_chibi_blank_2048.jpg',900,88,box=(380,400,1660,1420)),'영웅 비늘 갑옷의 정면 빈 틀(세공 화면용, 2048 업스케일본)','40%')+' '+IMG(jpg(A+'scale_chibi_side_blank_2048.jpg',900,88,box=(480,430,1480,1500)),'영웅 비늘 갑옷의 옆모습 빈 조각(병사용, 2048 업스케일본)','33%')+'''</p>
  <ul>
    <li><strong>이 두 장이 영웅 1번 비늘 갑옷(11칸)의 원본.</strong> 왼쪽 = 정면 빈 틀(세공 화면에서 보석을 끼우는 곳, armor/scale_chibi_blank_2048.jpg). 오른쪽 = 옆모습 빈 조각(병사의 몸통 조각 자리에 끼움, 팔 구멍이 팔 회전축에 옴, armor/scale_chibi_side_blank_2048.jpg). 둘 다 보석이 없는 빈 것이고 허리띠는 금(보석은 판에만)</li>
    <li><strong>갑옷 한 벌에 필요한 그림 = 이 두 장.</strong> 보석 네 등급 재질은 같이 쓰는 한 장(위 7). 정면만으로는 병사에 입힐 수 없음: 병사는 옆을 보고 팔이 몸통 한가운데에서 나오기 때문</li>
    <li>옆모습도 <strong>빈 조각</strong>이어야 하는 이유(사용자가 짚음: "보석을 입히지 않은 옆모습이 있나"): 보석이 그려진 조각을 쓰면 아무것도 안 끼운 갑옷도 붉게 나오고, 일부만 끼운 것, 등급 차이, 전설의 빛을 병사에서 보여 줄 수 없음. 그 전에 받았던 붉은 옆모습 조각(armor_chibi_side_1024_v1.jpg)은 참고 그림을 만드는 데만 씀</li>
    <li>옆모습 조각은 게임에서 작게 쓰여(조립 크기 132 x 147) 업스케일이 꼭 필요하지는 않지만, 받아 온 것이 업스케일본이라 그대로 원본으로 둠</li>
  </ul>
  <p>'''+IMG(jpg(A+'pixbypix-armor-forge-to-soldier.jpg',1900,86),'세공 화면에서 끼운 보석이 병사의 갑옷에 그대로 옮겨진 다섯 가지: 보석 없음, 루비 영웅, 보석 섞음 영웅, 왼쪽 반 사파이어 전설과 오른쪽 반 루비 희귀, 보석 섞음 전설')+'''</p>
  <ul>
    <li><span class="tag wip">검토중</span> <strong>세공 화면에서 끼운 보석을 병사에 그대로 옮기기</strong>(미리보기, rig/armor_dress_from_forge.py). 빈 갑옷은 회색 비늘 그대로, 끼운 자리만 보석이 됨. 등급, 섞인 색, 전설의 빛이 따라옴. 넷째 줄에서 색 규칙 확인: 정면의 왼쪽 반(사파이어) → 병사의 앞쪽, 오른쪽 반(루비) → 등 쪽</li>
    <li>방법: (1) 세공 화면을 열어 갑옷 그림을 '빈 것', '끼운 것'(무늬 굴곡은 끔), '같은 칸에 전부 루비를 넣은 것'으로 받음. 마지막 것과 빈 것의 차이(40 이상이면 1)가 "어느 자리에 보석이 있는가". 다이아몬드처럼 빈 판과 색이 비슷한 보석을 놓치지 않으려고 따로 받음 (2) 옆모습 조각에서 판을 찾음 (3) 판 위의 위치를 옮김: 앞쪽 반(팔 구멍 중심의 오른쪽) = 정면 판의 왼쪽 가장자리 → 가운데, 뒤쪽 반 = 가운데 → 오른쪽 가장자리, 위아래는 그대로(줄마다 정면 판의 좌우 끝에 맞춤) (4) 보석이 있는 곳만 덮고 옆모습 조각의 무늬를 0.45 세기로 얹음</li>
    <li>옆모습 조각에서 판 찾기: 비늘 사이의 선이 테두리 강철과 채도가 겹쳐(재 본 값: 비늘 면 채도 10~37 · 밝기 180~240, 선 채도 49~63 · 밝기 90~150, 고리·허리띠 강철 채도 53~65 · 밝기 136~190) 색으로는 못 찾음 → "판이 아닌 것"을 뺌: 넓게 이어진 푸른 강철(열기 4px 로 가는 선은 사라짐), 금, 어두운 외곽선. 팔 구멍 아래쪽은 줄마다 판의 왼쪽 끝에서 오른쪽 끝까지 채우고 고리(구멍 반지름의 1.34배), 이음 띠(폭 0.46배), 어두운 곳만 뺌</li>
    <li>한계: 판의 절반이 좁은 자리에 눌려 들어가 결정의 면이 가로로 좁아짐. 앞쪽 가운데는 팔에 가림. 게임 속 크기에서는 큰 색 덩어리만 읽힘. 전설의 후광과 둘레의 빛은 아직 병사 쪽에 없음. 실제 게임 코드는 아직 없음(세공 화면을 열어 그림을 받아 오는 방식은 미리보기용)</li>
    <li>명령: <code>WID=n_crown python3 rig/armor_dress_from_forge.py armor/art_scale_chibi_hd.json armor/scale_chibi_side_blank_2048.jpg out.jpg</code></li>
  </ul>
  '''+PR('옆모습 빈 조각 (쓴 것)',SIDEBLANK)
rep('<h4>배운 것 (Leonardo)</h4>',blk+'<h4>배운 것 (Leonardo)</h4>')
rep('<li><strong>옆모습 조각의 허리띠 보석 → 금</strong></li>','<li><span class="tag ok">받음 2026-11-28</span> 옆모습을 빈 조각으로 다시 받으면서 같이 끝남(위 8). <strong>옆모습 조각의 허리띠 보석 → 금</strong></li>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>영웅 비늘 갑옷의 원본 두 장 확정: 정면 빈 틀 + 옆모습 빈 조각.</strong> 갑옷 한 벌 = 이 두 장(보석 재질은 같이 쓰는 한 장). 병사의 보석은 세공 화면에서 그린 판을 옮겨 입힘(검토중)</td><td>옆모습도 빈 것이어야 안 끼운 갑옷, 일부만 끼운 갑옷, 등급, 전설의 빛을 병사에서 보여 줄 수 있음</td></tr>''')
C='/tmp/bundle/code'
for f in ['scale_chibi_side_blank_2048.jpg','pixbypix-armor-side-blank-reference-1024.png','make_blank_ref.py','pixbypix-armor-forge-to-soldier.jpg']: shutil.copy(A+f,C+'/armor/')
shutil.copy(R+'armor_dress_from_forge.py',C+'/rig/')
add='''armor/scale_chibi_blank_2048.jpg + armor/scale_chibi_side_blank_2048.jpg  영웅 비늘 갑옷의 원본 두 장(정면 빈 틀, 옆모습 빈 조각)
rig/armor_dress_from_forge.py  세공 화면에서 끼운 보석을 병사의 옆모습 갑옷 조각에 그대로 옮기는 미리보기
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'armor_dress_from_forge' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('forge2/tpl.html (2026-11-28 둘째)  판의 전설 빛(별빛, 반짝이, 보석 색 후광), 등급별 무늬 세기(art.reliefTier)\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
