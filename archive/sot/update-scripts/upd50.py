import re, base64, io, os, shutil, zipfile, html
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); A='/home/claude/armor/'; E_=html.escape
def jpg(p,w,q=86,box=None):
    im=Image.open(p).convert('RGB')
    if box: im=im.crop(box)
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(o,n):
    global s; assert s.count(o)==1,o[:60]; s=s.replace(o,n)
PR=lambda t,x:'<details><summary>프롬프트: '+t+'</summary><pre style="white-space:pre-wrap">'+E_(x)+'</pre></details>\n  '
ns={}; exec(open('/tmp/sotwork/prompts8.py',encoding='utf-8').read(),ns)
L='/home/claude/helm/legend/'; F=L+'final/'
rep('버전 1.43 · 최종 수정 2026-11-29','버전 1.44 · 최종 수정 2026-11-29')
rep('<h5 id="helm-legend-front-final">전설 투구 (금장 판금 세트) <span class="tag ok">정면·옆모습 확정 2026-11-29</span></h5>','<h5 id="helm-legend-front-final">전설 투구 (금장 판금 세트) <span class="tag idea">중간본 · 아래 "전설 투구 최종"으로 대체</span></h5>')
i=s.index('<h5 id="helm-legend-front-final">')
blk='''<h5 id="helm-legend-final">전설 투구 "금장 판금 투구" 최종 · 세공 화면·병사 연결 <span class="tag ok">확정 2026-11-29</span></h5>
  <p><img src="'''+jpg(F+'front_grey.jpg',700,90,box=(90,220,1100,1700))+'''" alt="전설 투구 정면 최종(볼판 빈 회색)" style="max-width:26%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(F+'side_grey.jpg',700,90,box=(720,440,1350,1370))+'''" alt="전설 투구 옆모습 최종(볼판 빈 회색)" style="max-width:22%;border-radius:8px;vertical-align:top"> <img src="'''+jpg('/tmp/v/hl_full.jpg',1100,80)+'''" alt="세공 화면 데스크탑: 금장 판금 투구 7칸" style="max-width:48%;border-radius:8px;vertical-align:top"></p>
  <p><img src="'''+jpg(F+'pixbypix-helm-legend-forge.jpg',1900,82)+'''" alt="세공 화면과 병사: 빈 볼판, 루비 일반, 에메랄드 전설, 사파이어 전설, 등급 섞기" style="max-width:100%;border-radius:8px"></p>
  <ul>
    <li><strong>원본(업스케일 2048):</strong> 정면 helm/legend/final/front_up.jpg, 옆모습 side_up.jpg. Leonardo로 볼판 금테를 다시 그리고(정면은 깃털을 날개 끝 높이로 낮춤, 턱 아래 띠 지워 턱 아래가 열림) 업스케일.</li>
    <li><strong>볼판:</strong> 금테 안쪽 회색만 영역으로 잡아(판 안 한 점에서 회색만 채움, plate_inner.py) 표준 빈 회색으로 — 정면 V176·S12·H115, 옆 V170. 금테는 그대로(보석은 안쪽에만).</li>
    <li><strong>세공 화면:</strong> "금장 판금 투구 · 전설 · 7칸". 칸 = 왼쪽 볼판 4칸(위→아래) + 오른쪽 볼판 3칸, 칸 자리 표시는 2열. 재질은 갑옷 판 재질(armor_chibi_4tiers_clean_2048.jpg)을 볼판 모양(가로:세로)에 맞게 가운데를 잘라 입힘(plate_material.py --all-regions, 새 옵션). 머리띠 천 투구(helm_cloth)는 레거시라 고르는 줄에서 뺌(자료는 남김).</li>
    <li><strong>병사:</strong> 옆모습 투구를 오려 <strong>얼굴 구멍(투구 안 어둠)은 투명</strong>으로 뚫어 병사 얼굴·눈이 보이게. 놓는 자리: 목 가리개 뒤 끝 = 리그 x -80, 차양 앞 끝 = x 88, 얼굴 구멍 윗변 = y -197(눈 바로 위) → 크기 0.278. 보이는 볼(병사의 오른뺨) = 정면 왼쪽 볼판(cheekL) 4칸을 위→아래로 이어 받음.</li>
    <li>명령: <code>cd helm/legend/final; python3 ../plate_inner.py front_up.jpg front_grey.jpg 176 318,1325 860,1350; python3 ../plate_inner.py side_up.jpg side_grey.jpg 170 1050,1120; python3 ../make_helm_prep.py front_grey.jpg front_grey_mask.png front_prep.png; (옆도 같게) → forge3/import_weapon.py --blank front_prep.png --regions front_prep_regions.png --grid '[["cheekL",1,4,0],["cheekR",1,3,4]]' --height 1031 --out art_helm_legend_hd.json → armor/plate_material.py ... art_helm_legend_plate.json --all-regions → python3 ../export_helm_wear_side.py art_helm_legend_plate.json side_prep.png side_prep_regions.png side_opening.png wear_helm_legend.json</code></li>
    <li><strong>남은 흠:</strong> 정면 턱 아래 열린 곳의 아래 가장자리가 물결처럼 울퉁불퉁(원본 그림의 투구 안 어둠이 배경으로 번진 모양). 세공 화면에서 크게 보면 보임 → 나중에 다듬기.</li>
  </ul>
  '''+PR('정면: 깃털을 날개 끝 높이로 + 볼판 금테 다시 그리기',ns['HELM_LEGEND_FRONT_CLEAN'])+PR('옆모습: 볼판 금테 다시 그리기',ns['HELM_LEGEND_SIDE_RIM'])+PR('정면: 턱 아래 띠 지우기(턱 아래 열림)',ns['HELM_LEGEND_FRONT_OPEN_CHIN'])
s=s[:i]+blk+s[i:]
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-29</td><td><strong>전설 "금장 판금 투구" 세공 화면·병사 연결</strong>(볼판 좌 4 + 우 3 = 7칸, 금테 안만 보석, 병사는 얼굴 구멍을 뚫어 얼굴이 보임). 머리띠 천 투구는 고르는 줄에서 뺌</td><td>갑옷과 같은 칸 수, 정면(세공)·옆(병사)이 같은 투구로 보이게</td></tr>''')
C='/tmp/bundle/code'; os.makedirs(C+'/helm/legend/final',exist_ok=True)
for f in ['front_up.jpg','side_up.jpg','front_grey.jpg','side_grey.jpg','front_grey_mask.png','side_grey_mask.png','front_prep_regions.png','side_prep_regions.png','side_opening.png','art_helm_legend_hd.json','art_helm_legend_plate.json','wear_helm_legend.json','pixbypix-helm-legend-forge.jpg']: shutil.copy(F+f,C+'/helm/legend/final/')
for f in ['plate_inner.py','make_helm_prep.py','export_helm_wear_side.py','plate_mask2.py','plate_finish.py','gold_rim.py','grey_std.py','plate_mask.py']:
    if os.path.exists(L+f): shutil.copy(L+f,C+'/helm/legend/')
shutil.copy('/home/claude/armor/plate_material.py',C+'/armor/')
for f in ['build.py','tpl.html']: shutil.copy('/home/claude/forge2/'+f,C+'/forge2/')
shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
