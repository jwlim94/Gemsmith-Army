import re, base64, io, os, shutil, zipfile, html
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); E_=html.escape; A='/home/claude/armor/'; F2='/home/claude/forge2/'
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
ns={}; exec(open('/tmp/sotwork/prompts8.py',encoding='utf-8').read(),ns)
rep('버전 1.17 · 최종 수정 2026-11-28','버전 1.18 · 최종 수정 2026-11-28')
m=re.search(r'<h4 id="armor-belt-gems">.*?</h4>',s,re.S); h=m.group(0)
blk=h+'''
  <p style="border-left:4px solid #16a34a;padding:8px 12px;background:rgba(22,163,74,.08)"><strong>현재 원본 (정면 2판, 2026-11-28 밤):</strong> 가운데 육각 판의 루비가 뾰족한 양 끝까지 참(1판은 양 끝이 검게 비어 있었음). 토막 세 개는 그대로 — 토막끼리 색이 이어지는 것은 세공 화면 코드가 함. 아래의 1판 그림은 이전 기록.</p>
  <p>'''+IMG(jpg(A+'legend_belt_2048_v2.jpg',900,90,box=(380,400,1670,1700)),'전설 갑옷 정면 2판(업스케일): 육각 판 루비가 끝까지 참','30%')+' '+IMG(jpg(A+'pixbypix-legend-belt-v2-forge-6-scenes.jpg',1800,84),'2판의 세공 화면: 빈 틀, 루비 일반, 에메랄드 희귀, 사파이어 영웅, 루비 전설, 섞은 전설','68%')+'''</p>
  <ul>
    <li>원본: armor/legend_belt_2048.jpg = 2판(upload fd9cb14e). 1판은 legend_belt_2048_v1.jpg 로 남김. 크기 569 x 549(1024 기준), 보석 자리 = 갑옷 넓이의 6.4%(1판 5.9%)</li>
    <li>만드는 순서는 아래와 같음(make_belt_regions → import_weapon → plate_material --strip 4.5 → 임시 옆모습 → export_armor_wear_belt → build)</li>
  </ul>
  '''+PR('정면 2판: 육각 판 루비를 끝까지 채우기 (쓴 것)',ns['LEGEND_FRONT_FILL_HEX'])+PR('옆모습: 허리띠를 정면과 같은 긴 루비로 (다음에 돌릴 것)',ns['LEGEND_SIDE_MATCH_FRONT'])+'''<p><strong>옆모습 1판</strong> (두 장 붙이기로 받음: 모양 = 영웅 비늘 옆모습 조각, 디자인 = 전설 정면): 모양·무늬·금 고리·날개 장식은 좋음, 허리띠가 네모난 낱알 줄 → 위 프롬프트로 고침</p>
  <p>'''+IMG(jpg(A+'legend_side_leonardo_v1_screenshot.png',520,86,box=(60,780,1120,1840)),'옆모습 1판','18%')+'''</p>
  '''+PR('옆모습 1판: 두 장 붙이기',ns['LEGEND_BELT_SIDE_2REF'])
s=s.replace(h,blk,1)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td>전설 갑옷 정면 원본을 2판으로(육각 판 루비가 끝까지 참). 옆모습은 "모양 = 기존 옆모습 조각, 디자인 = 정면" 두 장 붙이기로 받음</td><td>빈 구석이 있으면 보석 자리가 덜 참. 코드로 돌린 거친 그림보다 기존 옆모습 조각의 각도를 쓰는 게 깔끔함(사용자 제안)</td></tr>''')
C='/tmp/bundle/code'
for f in ['legend_belt_2048.jpg','legend_belt_2048_v1.jpg','legend_belt_2048_v2.jpg','legend_side_leonardo_v1_screenshot.png','pixbypix-legend-belt-v2-forge-6-scenes.jpg','art_legend_belt_hd.json','art_legend_belt_plate.json','wear_legend.json','legend_belt_side_temp_2048.png','legend_belt_prep_regions.png','pixbypix-side-shape-reference-scale-1024.png','make_belt_continuous_ref.py']: shutil.copy(A+f,C+'/armor/')
shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py'); shutil.copy(F2+'build.py',C+'/forge2/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
