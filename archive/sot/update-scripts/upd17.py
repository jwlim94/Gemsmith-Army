import re, base64, io, os, shutil, zipfile, html, sys
from PIL import Image
sys.path.insert(0,'/tmp/sotwork'); import prompts7 as P7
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
PR=lambda title,txt:'<details><summary>프롬프트: '+title+'</summary><pre style="white-space:pre-wrap">'+E_(txt)+'</pre></details>\n  '
CLOTHSIDE=open('/tmp/sotwork/cloth_side_prompt.txt',encoding='utf-8').read()
rep('버전 1.07 · 최종 수정 2026-11-28','버전 1.08 · 최종 수정 2026-11-28')
blk='''<h4 id="armor-common-cloth">9. 일반 누비 천 갑옷: 정면 빈 틀 <span class="tag ok">정면 확정 2026-11-28</span> <span class="tag wip">옆모습 받는 중</span></h4>
  <p>'''+IMG(jpg(A+'cloth_blank_2048.jpg',900,88,box=(380,400,1660,1420)),'일반 누비 천 갑옷의 정면 빈 틀(2048 업스케일본)','38%')+' '+IMG(jpg(A+'pixbypix-forge-cloth-armor.jpg',1500,84),'천 갑옷을 세공 화면에 올린 여덟 장면','60%')+'''</p>
  <ul>
    <li><strong>일반 1번, 누비 천 갑옷, 4칸</strong>(2칸씩 두 줄, rowcols [2,2]). 가장 싼 갑옷이자 <strong>기본 병사가 입고 있을 만한 옷</strong>(사용자). 금속과 금이 없음: 밝은 회색 누빔 판, 갈색 천 단(목깃, 어깨 띠), 밧줄 허리띠. 원본: armor/cloth_blank_2048.jpg</li>
    <li>받은 방법: 영웅 비늘 갑옷의 빈 틀(1024)을 붙이고 모양·비율은 그대로, 재질만 천으로 바꾸게 함 → 한 번에 나옴. 모양을 물려받아야 같은 보석 재질과 같은 병사 조립을 씀</li>
    <li><strong>보석 재질 한 장을 방어구가 같이 쓰기 → 통함</strong> <span class="tag ok">확정 2026-11-28</span>. 비늘 갑옷용으로 받은 재질(armor/armor_chibi_4tiers_clean_2048.jpg)을 그대로 입힘. 새 갑옷은 <strong>빈 틀(정면) + 빈 조각(옆모습)</strong> 두 장만 받으면 됨. 보석 자리 찾기(make_plate_regions.py)도 값을 안 바꾸고 그대로 됨(판 = 갑옷의 58%, 밧줄 아래의 회색 단은 판에 안 들어감)</li>
    <li>치르는 값: 보석을 다 채우면 큰 결정이 판을 덮어 비늘 갑옷과 비슷해짐 → 등급 차이는 테두리, 허리띠, 칸 수(4 대 11), 윤곽이 맡음. 누빔의 바느질 선은 가늘어 희귀 이상에서는 거의 안 비침(필요하면 이 갑옷만 무늬 세기를 올림). 갈색 단이 가죽처럼 보일 수 있어 희귀(가죽 갑옷)는 놋쇠 징과 버클로 구분할 것</li>
    <li><span class="tag open">미정</span> 이 옷을 기본 병사의 옷으로 쓰면: 조끼라서 기본 병사가 맨팔이 됨(지금은 회색 긴 소매) / 기본 옷에도 보석을 끼울 수 있게 할지</li>
  </ul>
  <p>'''+IMG(jpg(A+'pixbypix-cloth-armor-side-reference-1024.png',700,box=(212,212,812,812)),'천 갑옷 옆모습의 참고 그림(코드로 만든 것)','26%')+' '+IMG(jpg(A+'pixbypix-cloth-armor-side-assembly-check.jpg',1500,84),'참고 그림을 병사 몸통 자리에 그대로 끼워 본 확인','72%')+'''</p>
  <ul>
    <li>옆모습 참고 그림: 이번에는 <strong>빈 정면에서 바로</strong> 만듦(보석이 그려진 옆모습을 거치지 않음). <code>SXCROP=.27 RING=cloth WID=n_dagger python3 rig/make_armor_side_ref.py armor/cloth_blank_2048.jpg out.png check.jpg 45</code>. RING=cloth = 팔 구멍의 단을 갈색 천에 바느질 땀으로, 강철 이음 띠 대신 가는 바느질 선. SXCROP=.27 = 정면의 가운데 46%만 감음(.20 이면 목깃과 어깨 띠 사이의 틈이 등 쪽에 어두운 얼룩으로 나옴)</li>
    <li>오른쪽 확인 그림의 병사 팔은 아직 회색 소매(확인용 코드의 기본값). 실제 조립은 맨살 + 살색 어깨</li>
  </ul>
  '''+PR('천 갑옷의 정면 빈 틀 (쓴 것)',P7.CLOTH.replace('다음에 돌릴 것','쓴 것'))+PR('천 갑옷의 옆모습 빈 조각 (다음에 돌릴 것)',CLOTHSIDE)
rep('<h4>배운 것 (Leonardo)</h4>',blk+'<h4>배운 것 (Leonardo)</h4>')
rep('<li><span class="tag wip">검토중</span> <strong>이 재질 한 장을 방어구 전부가 같이 쓰기</strong>(추천).','<li><span class="tag ok">확정 2026-11-28</span> 천 갑옷에 그대로 입혀 통하는 것을 확인(아래 9). <strong>이 재질 한 장을 방어구 전부가 같이 쓰기</strong>(추천).')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>일반 누비 천 갑옷(4칸)의 정면 빈 틀 확정. 보석 재질 한 장을 방어구 전부가 같이 씀(확정).</strong> 새 갑옷 한 벌 = 정면 빈 틀 + 옆모습 빈 조각 두 장</td><td>비늘 갑옷용 재질을 천 갑옷에 그대로 입혀도 잘 맞음. 기본 병사가 입을 만한 재질(사용자)</td></tr>''')
C='/tmp/bundle/code'
for f in ['cloth_blank_2048.jpg','cloth_blank_1024_v1.jpg','cloth_prep_regions.png','art_cloth_hd.json','art_cloth_plate.json','pixbypix-forge-cloth-armor.jpg','pixbypix-cloth-armor-side-reference-1024.png']: shutil.copy(A+f,C+'/armor/')
for f in ['tpl.html','build.py','shoot_armor.py']: shutil.copy(F2+f,C+'/forge2/')
shutil.copy(R+'make_armor_side_ref.py',C+'/rig/')
add='''armor/cloth_blank_2048.jpg  일반 누비 천 갑옷의 정면 빈 틀(원본). art_cloth_hd.json = 틀, art_cloth_plate.json = 재질을 입힌 것(4칸). 옆모습 참고 그림 = pixbypix-cloth-armor-side-reference-1024.png
rig/make_armor_side_ref.py (2026-11-28)  환경 변수 RING=cloth(천 단과 바느질 땀), SXCROP(정면에서 감을 폭)를 더함
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'cloth_blank_2048' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('rig/armor_dress_from_forge.py  세공 화면에서 끼운 보석을 병사의 옆모습 갑옷 조각에 그대로 옮기는 미리보기\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
