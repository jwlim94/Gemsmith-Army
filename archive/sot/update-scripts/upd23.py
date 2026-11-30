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
PR=lambda title,txt:'<details><summary>프롬프트: '+title+'</summary><pre style="white-space:pre-wrap">'+E_(txt)+'</pre></details>\n  '
ns={}; exec(open('/tmp/sotwork/prompts8.py',encoding='utf-8').read(),ns)
rep('버전 1.13 · 최종 수정 2026-11-28','버전 1.14 · 최종 수정 2026-11-28')
blk='''<h4 id="armor-legend">15. 전설 금장 판금 갑옷 · 정면 빈 틀 (전설의 표시를 전설 검 손잡이에서 가져옴) <span class="tag wip">검토중 2026-11-28</span></h4>
  <p>'''+IMG(jpg(A+'legend_blank_2048.jpg',900,90,box=(380,400,1670,1700)),'전설 금장 판금 갑옷의 정면 빈 틀(업스케일 2048)','30%')+' '+IMG(jpg(A+'pixbypix-legend-armor-forge-6-scenes.jpg',1800,84),'세공 화면의 전설 갑옷: 빈 틀, 루비 일반, 에메랄드 희귀, 사파이어 영웅, 루비 전설, 섞은 전설','68%')+'''</p>
  <ul>
    <li><strong>전설의 표시는 무기와 방어구가 같은 말투를 씀</strong>(사용자 제안): 전설 검 손잡이의 <strong>금 날개 + 작은 왕관 + 전부 금</strong>을 갑옷에도 그대로. 한 세트로 읽힘</li>
    <li>원본: armor/legend_blank_2048.jpg (upload 2b9beb70. 1024 판: legend_blank_1024_v2.jpg = c80c8345, 처음 받은 것: legend_blank_1024_v1.jpg = a09c7542)</li>
    <li>칸: <strong>14칸(5, 5, 4)</strong>. 사다리: 일반 4 · 영웅 11 · 전설 14 (희귀 7~8 은 아직 없음)</li>
    <li>보석 재질은 다른 갑옷과 같은 한 장(armor_chibi_4tiers_clean_2048.jpg). 판 밑의 가는 새김 선은 등급이 오를수록 옅어짐(reliefTier)</li>
  </ul>
  <table>
    <tr><th>전설 검</th><th>전설 갑옷</th></tr>
    <tr><td>날개 달린 금 가드 + 왕관</td><td>허리띠 가운데 장식(가로로 긴 모양이 같음). 왕관과 날개 끝이 가슴판 아래쪽을 조금 덮음 = 검에서 왕관이 날 밑동을 덮는 것과 같음</td></tr>
    <tr><td>날 가장자리의 가는 금 선</td><td>가슴판 둘레의 가는 금 선</td></tr>
    <tr><td>손잡이가 전부 금</td><td>목 고리, 어깨 띠, 허리띠가 전부 금(강철 없음). 목 고리 앞에 작은 왕관</td></tr>
    <tr><td>날개의 깃털</td><td>어깨 띠의 깃털 새김</td></tr>
  </table>
  <p><strong>받는 순서 (두 번 돌림)</strong></p>
  <p>'''+IMG(jpg(A+'pixbypix-legend-armor-front-reference-1024.png',700,88,box=(180,180,844,844)),'첫 번째에 붙인 참고 그림: 영웅 빈 틀을 코드로 바꾼 것(비늘 지움, 테두리 금, 전설 대검 가드를 허리띠에, 왕관을 목 고리에)','24%')+' '+IMG(jpg(A+'pixbypix-legend-armor-v1-compare.jpg',1500,86),'왼쪽 영웅 비늘 갑옷, 가운데 처음 받은 전설(세로 23% 김), 오른쪽 코드로 누른 것 = 두 번째에 붙인 참고 그림','72%')+'''</p>
  <ol>
    <li>참고 그림을 코드로 만듦: <code>cd armor; python3 make_legend_ref.py scale_chibi_blank_2048.jpg scale_chibi_prep_regions.png ../forge3/art_king_hd.json pixbypix-legend-armor-front-reference-1024.png</code> (가드 배율 1.5. 가드는 왕의 대검 틀에서 오림. 가운데 은색 판은 금으로: 갑옷의 보석은 가슴판에만)</li>
    <li>첫 번째 프롬프트로 받음 → 디자인은 좋으나 <strong>영웅보다 가로 7%, 세로 23% 큼</strong>(603 x 587, 영웅 564 x 479). 재는 코드: <code>python3 front_measure.py &lt;그림&gt;</code></li>
    <li>받은 것을 영웅의 가로·세로에 맞춰 누름: <code>python3 squash_to_epic.py legend_blank_1024_v1.jpg pixbypix-legend-armor-front-squash-reference-1024.png</code> → 이것을 붙여 세부만 다시 그리게 함(천 갑옷 옆모습 때와 같은 방법: 코드로 바로잡은 그림 자체를 붙이면 유지됨)</li>
    <li>두 번째 결과: <strong>가로 564(같음), 세로 544(+14%)</strong>. 위쪽과 가로는 영웅과 정확히 맞고, 늘어난 것은 두 줄로 두꺼워진 허리띠. 날개 장식이 허리띠 밑으로 내려오던 것도 없어짐 → 업스케일(Pro, Precise, 2x, Fix AI Image Artifacts 켬)</li>
  </ol>
  '''+PR('전설 갑옷 정면, 첫 번째 (쓴 것)',ns['LEGEND_FRONT'])+PR('전설 갑옷 정면, 두 번째: 누른 그림을 붙여 세부만 다시 (쓴 것)',ns['LEGEND_FRONT_REFIT'])+'''<p><strong>세공 화면에 넣기</strong></p>
  <ul>
    <li><code>cd armor; python3 make_plate_regions.py legend_blank_2048.jpg legend_prep.png</code> (판 = 갑옷의 48%. 채워진 목표 그림 없이도 잡힘)</li>
    <li><code>python3 ../forge3/import_weapon.py --blank legend_prep.png --regions legend_prep_regions.png --grid '[["blade",5,3,0]]' --height 1022 --out art_legend_hd.json</code> (높이 1022 = 900 x 544/479: 세로가 14% 길어 가로가 영웅과 같게 나오도록)</li>
    <li><code>python3 plate_material.py art_legend_hd.json armor_chibi_4tiers_clean_2048.jpg art_legend_plate.json</code> → forge2/build.py 의 FR['legend'] (rowcols 5,5,4, disp 1.25)</li>
  </ul>
  <p><strong>병사에게 입힌 모습 (임시 옆모습 조각)</strong></p>
  <p>'''+IMG(jpg(A+'legend_side_temp_2048.png',700,88,box=(480,380,1570,1670)),'전설 갑옷의 임시 옆모습 조각: 영웅 옆모습 조각을 코드로 금색·매끈한 판으로 바꾼 것','22%')+' '+IMG(jpg(A+'pixbypix-legend-armor-on-soldier.jpg',1700,86),'세공 화면에서 병사를 크게 본 모습: 빈 갑옷, 루비 전설, 사파이어 영웅, 섞은 전설(대기), 걷기, 내려침','74%')+'''</p>
  <ul>
    <li>전설의 옆모습 조각은 <strong>아직 Leonardo 에서 받지 않음</strong>. 지금 병사가 입은 것은 임시: <code>cd rig; WID=n_short SILFIT=0 python3 make_legend_side_temp.py ../armor/scale_chibi_side_blank_2048.jpg ../armor/art_scale_chibi_hd.json ../armor/legend_side_temp_2048.png</code> (영웅 옆모습 조각에서 비늘을 지우고 강철을 금으로. 윤곽과 팔 구멍 자리는 그대로) → <code>WID=n_short python3 export_armor_wear.py ../armor/art_legend_hd.json ../armor/legend_side_temp_2048.png ../armor/wear_legend.json .23</code></li>
    <li>이 임시 조각이 전설 옆모습을 받을 때의 참고 그림이 됨(깃털 새김과 왕관 장식은 프롬프트로 더함)</li>
    <li><strong>알려진 한계:</strong> 병사 위에서는 날개 장식이 거의 안 보임. 읽히는 것은 금 고리와 금 허리띠 정도. 더 확실히 하려면 어깨 날개처럼 윤곽이 튀어나와야 하는데, 갑옷을 기본 몸통 윤곽에 맞추는 규칙(13절)과 부딪힘 → 열린 질문</li>
    <li><strong>정할 것:</strong> 세로 14%를 그대로 둘지(전설만 허리띠가 두꺼움) 코드로 12% 누를지 · 14칸(5,5,4) · 목 고리 왕관 밑에 남은 둥근 고리</li>
  </ul>

  <h4 id="forge-mobile">16. 세공 화면을 휴대폰에서 · 병사 크게 보기 <span class="tag wip">검토중 2026-11-28</span></h4>
  <p>'''+IMG(jpg(A+'pixbypix-forge-mobile.jpg',1800,84),'휴대폰 화면: 가로(844 x 390)와 세로(390 x 844, 무대가 90도 돌아감)','80%')+'''</p>
  <ul>
    <li><strong>가로로 든 휴대폰:</strong> 무대(1280 x 720)가 화면에 맞게 줄어듦(전부터 되던 것). <strong>세로로 든 휴대폰:</strong> 화면 폭이 820 미만이고 세로가 가로의 1.15배보다 길면 무대를 시계 방향으로 90도 돌려 꽉 채움 → 휴대폰을 옆으로 눕혀서 봄(화면 회전 잠금과 상관없음). forge2/tpl.html 의 fit(), ROT</li>
    <li>좌표: 화면 → 무대는 toStage(), 요소의 자리는 stRect() 가 회전을 풀어서 돌려줌. 끌어 놓기, 날아가 끼워지는 보석, 반짝이 자리가 모두 이것을 씀</li>
    <li>터치: <code>touch-action:none</code>(끌 때 화면이 밀리지 않게), 길게 눌러도 그림 저장 창이 안 뜨게(<code>-webkit-touch-callout:none</code>, contextmenu 막음), 두 손가락 확대 막음. 보석을 톡 누르면 첫 빈 칸으로, 끌어서 원하는 칸으로, 끼운 칸을 누르면 빠짐(전과 같음)</li>
    <li><strong>병사 크게 보기</strong> 단추(병사 머리 위, #tzb): 병사를 발 자리를 축으로 2.2배 키워 가운데로 옮기고 장비 그림은 흐리게. 다시 누르면 돌아옴. 동작은 그대로 돎</li>
    <li>확인: <code>cd forge2; python3 shoot_legend.py /tmp/out</code> → 1920 에서 여섯 장면, 휴대폰 가로·세로에서 손가락으로 톡(0 → 5개)과 끌어 놓기(5 → 6개, 고른 칸에) 모두 됨, 오류 없음</li>
    <li>휴대폰에서 여는 곳: 세공 화면을 claude.ai 아티팩트로 올림(제목 "pixbypix 세공 화면 시안", https://claude.ai/artifact/XM5XkbFPM6TkXJDXezmDGx). 파일 크기 15.9 MiB 로 한도(16 MiB)에 거의 닿음 → <strong>갑옷이나 검을 더 넣으면 그림 자료를 페이지 밖 파일로 빼야 함</strong></li>
  </ul>
  '''
rep('<h4>배운 것 (Leonardo)</h4>',blk+'<h4>배운 것 (Leonardo)</h4>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>전설 갑옷의 표시 = 전설 검 손잡이와 같은 말투(금 날개, 작은 왕관, 전부 금).</strong> 정면 빈 틀을 받아 세공 화면에 넣음(14칸). 옆모습은 임시 조각. 세공 화면을 휴대폰에서도 쓸 수 있게 하고 병사 크게 보기를 더함 (검토중)</td><td>무기와 방어구가 한 세트로 읽히게. 병사가 입은 모습과 보석이 들어간 모습을 휴대폰에서 바로 보려고</td></tr>''')
C='/tmp/bundle/code'
for f in ['legend_blank_2048.jpg','legend_blank_1024_v1.jpg','legend_blank_1024_v2.jpg','pixbypix-legend-armor-front-reference-1024.png','pixbypix-legend-guard-detail-reference-1024.png','pixbypix-legend-armor-front-squash-reference-1024.png','pixbypix-legend-armor-v1-compare.jpg','legend_side_temp_2048.png','wear_legend.json','art_legend_hd.json','art_legend_plate.json','make_legend_ref.py','front_measure.py','squash_to_epic.py','pixbypix-legend-armor-forge-6-scenes.jpg','pixbypix-legend-armor-on-soldier.jpg','pixbypix-forge-mobile.jpg']: shutil.copy(A+f,C+'/armor/')
shutil.copy(R+'make_legend_side_temp.py',C+'/rig/')
for f in ['tpl.html','build.py','shoot_legend.py']: shutil.copy(F2+f,C+'/forge2/')
add='''armor/legend_blank_2048.jpg  전설 금장 판금 갑옷의 정면 빈 틀(원본. 1024 판 두 장은 legend_blank_1024_v1/v2.jpg)
armor/make_legend_ref.py  전설 갑옷 정면을 받기 위한 참고 그림(영웅 빈 틀을 금 테두리 + 전설 대검 가드로 바꿈)
armor/front_measure.py, squash_to_epic.py  받아 온 정면 갑옷의 크기를 영웅과 비교 / 영웅의 가로·세로에 맞춰 눌러 다시 요청할 그림을 만듦
rig/make_legend_side_temp.py  전설 갑옷의 임시 옆모습 조각(영웅 옆모습 조각을 금색·매끈한 판으로). 결과 armor/legend_side_temp_2048.png, 병사용 자료 armor/wear_legend.json
forge2/tpl.html (2026-11-28 다섯째)  휴대폰: 세로 화면에서 무대를 90도 돌림(fit, ROT, toStage, stRect), 터치 처리. 병사 크게 보기(#tzb, TZOOM)
forge2/shoot_legend.py    전설 갑옷 여섯 장면(1920)과 휴대폰 가로·세로에서 터치로 끼우기를 확인
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'make_legend_ref' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('rig/make_side_refit_ref.py  옆모습 조각을 다시 받기 위한 참고 그림(받아 온 조각을 코드로 바로잡은 것)\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
