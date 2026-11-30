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
rep('버전 1.15 · 최종 수정 2026-11-28','버전 1.16 · 최종 수정 2026-11-28')
m=re.search(r'<h3 id="armor-restart">.*?</h3>',s,re.S); assert m and s.count(m.group(0))==1
s=s.replace(m.group(0),m.group(0)+'\n  <p style="border-left:4px solid #d97706;padding:8px 12px;background:rgba(217,119,6,.09)"><strong>갱신 2026-11-28 저녁:</strong> 방어구의 보석은 <strong>가슴판 전체가 아니라 허리띠에만</strong> 넣기로 바뀜 → <a href="#armor-belt-gems">17절</a>. 아래 1~15절의 "가슴판 전체가 큰 수정 판" 방식은 그때까지의 기록(레거시)이고, 병사 조립·몸통 두께·윤곽 맞춤·재는 규칙·등급 재질 그림은 그대로 씀.</p>')
blk='''<h4 id="armor-belt-gems">17. 방어구의 보석은 허리띠에만 · 전설 갑옷 새 디자인 <span class="tag ok">확정 2026-11-28</span></h4>
  <p>'''+IMG(jpg(A+'legend_belt_2048.jpg',900,90,box=(380,400,1670,1700)),'전설 금장 판금 갑옷(업스케일): 어두운 푸른 강철 가슴판 + 금 덩굴, 허리띠에만 보석 띠','30%')+' '+IMG(jpg(A+'pixbypix-legend-belt-forge-6-scenes.jpg',1800,84),'세공 화면: 빈 틀, 루비 일반, 에메랄드 희귀, 사파이어 영웅, 루비 전설, 섞은 전설','68%')+'''</p>
  <ul>
    <li><strong>결정(사용자):</strong> 무기는 날 전체가 보석이라 화려해서 좋지만, <strong>방어구는 면 전체가 보석이면 과함</strong> → 보석 자리를 줄임. 모든 갑옷에 공통으로 있고 입었을 때도 보이는 자리 = <strong>허리띠</strong></li>
    <li><strong>낱알로 박지 않음.</strong> 검의 날처럼 그 부위 자체가 보석 재질의 띠가 되고, 끼운 보석 색이 띠 위에서 섞임(가슴판 때의 등급 재질·색 섞임 코드를 자리만 바꿔 그대로 씀)</li>
    <li>팔 구멍 둘레(정면에서는 어깨 띠)도 검토했으나 뺌: 정면에서 곡선 둘레로 자연스럽게 말리지 않음. 대신 병사 위에서 보석 색이 조금만 보이는 것은 받아들임(아래 비교 그림: 고리가 있으면 더 잘 보임)</li>
    <li>가슴판은 이제 보석 자리가 아니므로 <strong>갑옷 자체의 재질과 무늬</strong>로 그림 → 등급이 갑옷으로 읽힘. 전설 = 어두운 푸른 강철 + 금 덩굴(사용자가 찾은 본보기: 어두운 판금에 금 덩굴이 빽빽한 흉갑)</li>
    <li>전설 갑옷의 보석 칸: <strong>허리띠 7칸 한 줄</strong>(띠 세 토막: 왼쪽 2 · 가운데 육각 판 3 · 오른쪽 2 쯤). 다른 등급의 칸 수는 미정</li>
  </ul>
  <p><strong>병사가 입은 모습</strong> (옆모습 조각은 임시: 코드로 만든 것)</p>
  <p>'''+IMG(jpg(A+'legend_belt_side_temp_2048.png',700,88,box=(480,380,1570,1670)),'임시 옆모습 조각: 정면의 가슴판 무늬를 옮겨 칠하고 허리띠를 빈 띠로','20%')+' '+IMG(jpg(A+'pixbypix-legend-belt-on-soldier.jpg',1700,86),'세공 화면에서 병사 크게 보기: 빈 허리띠, 루비 전설, 사파이어 영웅 / 섞은 전설, 걷기, 내려침','52%')+' '+IMG(jpg(A+'pixbypix-armor-ring-vs-beltonly.jpg',1300,86),'비교(시안): 윗줄 팔 구멍 고리 + 허리띠, 아랫줄 허리띠만','26%')+'''</p>
  <p><strong>만드는 순서 (전설)</strong></p>
  <ol>
    <li>정면 받기: 보석이 없는 전설 빈 틀에서 시작해 여러 번 고쳐 받음(아래 "거쳐 온 길"). 마지막 그림 = armor/legend_belt_2048.jpg (upload eceb6dfe, 업스케일. 1024 판 legend_beltgem_darkgold_1024_v1.jpg = 9b70be15). 크기 567 x 549(1024 기준. 앞의 전설 틀 564 x 544 와 같음)</li>
    <li>보석 자리: <code>cd armor; python3 make_belt_regions.py legend_belt_2048.jpg legend_belt_prep.png</code> (허리띠 높이의 붉은 띠 세 토막을 찾아 영역으로, 빈 틀에서는 연회색 띠로. 갑옷 넓이의 5.9%. 배경 얼룩은 한 색으로 정리: 안 하면 틀이 그림 전체로 오려짐)</li>
    <li>틀: <code>python3 ../forge3/import_weapon.py --blank legend_belt_prep.png --regions legend_belt_prep_regions.png --grid '[["blade",7,1,0]]' --height 1031 --out art_legend_belt_hd.json</code></li>
    <li>재질: <code>python3 plate_material.py art_legend_belt_hd.json armor_chibi_4tiers_clean_2048.jpg art_legend_belt_plate.json --strip 4.5</code> (가슴판용 네 등급 재질의 가운데에서 가로:세로 4.5:1 띠만 떼어 허리띠에 입힘. 통째로 눌러 넣으면 깎인 면이 납작해짐)</li>
    <li>임시 옆모습: <code>cd rig; WID=n_short SILFIT=0 python3 make_legend_belt_side_temp.py ../armor/legend_side_temp_2048.png ../armor/art_legend_hd.json ../armor/legend_prep_regions.png ../armor/legend_blank_2048.jpg ../armor/legend_belt_2048.jpg ../armor/legend_belt_side_temp_2048.png</code> (정면 가슴판을 보석 색 옮기던 자리 계산으로 옆모습 조각에 옮겨 칠함: 정면 왼쪽 반 → 앞, 오른쪽 반 → 등)</li>
    <li>병사용 자료: <code>WID=n_short python3 export_armor_wear_belt.py ../armor/art_legend_belt_hd.json ../armor/legend_belt_side_temp_2048.png ../armor/wear_legend.json</code> (조각의 허리띠 픽셀 → 정면 허리띠의 보석이 있는 열. 세 토막 사이의 금 테는 건너뜀)</li>
    <li>세공 화면: forge2/build.py 의 FR['legend'] (7칸 한 줄). 앞의 판은 <code>LEGEND_OLD=plain</code>(가슴판 14칸) / <code>LEGEND_OLD=wings</code>(날개 돋을새김)로 볼 수 있음. 확인: <code>python3 shoot_belt.py a.jpg b.jpg</code></li>
  </ol>
  <p><strong>거쳐 온 길</strong> (왼쪽부터: 코드로 낱알을 얹은 시안 → 자리를 Leonardo 에 맡김 → 허리띠와 어깨 띠에 낱알 줄 → 이어진 보석 띠 시안과 병사)</p>
  <p>'''+IMG(jpg(A+'pixbypix-armor-gem-spots-mock.jpg',900,84),'코드 시안: 장식 자리에 보관함 보석 그림을 얹음(싸 보여서 버림)','24%')+' '+IMG(jpg(A+'gem_spots_legend_free_result_screenshot.png',520,84,box=(60,850,1120,1900)),'Leonardo 가 자리를 고른 결과: 가슴판에 흩어짐','16%')+' '+IMG(jpg(A+'gem_belt_studs_result_1024.jpg',520,86,box=(200,200,824,824)),'허리띠와 어깨 띠에 낱알 줄','16%')+' '+IMG(jpg(A+'pixbypix-armor-gem-bands-mock.jpg',1500,84),'이어진 보석 띠 시안: 정면, 옆모습 조각, 병사','40%')+'''</p>
  <table>
    <tr><th>시도</th><th>결과</th><th>배운 것</th></tr>
    <tr><td>보관함 보석 그림을 장식 자리에 얹음(코드)</td><td>싸 보임</td><td>박힌 모습은 Leonardo 가 그려야 함</td></tr>
    <tr><td>자리를 Leonardo 에 맡김(7~9개)</td><td>물림과 덩굴 판은 고급스러움. 자리는 가슴판에 흩어짐</td><td>갑옷마다 공통이고 병사에게서 보이는 자리를 규칙으로 정해야 함</td></tr>
    <tr><td>허리띠 한 줄 + 어깨 띠 3개씩(낱알)</td><td>"알박힌" 느낌</td><td>낱알이 아니라 띠 전체가 보석이어야 함</td></tr>
    <tr><td>이어진 보석 띠(코드로 자리 → Leonardo 로 칠함)</td><td>허리띠는 좋음. 어깨 띠는 정면에서 둘레로 말리지 않음</td><td>자리는 코드, 칠은 Leonardo 가 잘 됨</td></tr>
    <tr><td>허리띠만 + 가슴판을 어두운 강철에 금 덩굴</td><td><strong>채택</strong></td><td>어두운 바탕이 금 무늬와 보석을 살리고 영웅(은빛 비늘)과 확실히 구분됨</td></tr>
  </table>
  '''+PR('① 낱알 자리를 정해 준 것 (전설, 코드 시안을 붙임)',ns['GEM_SPOTS_LEGEND_TARGET'])+PR('② 낱알 자리를 맡긴 것',ns['GEM_SPOTS_LEGEND_FREE'])+PR('③ 허리띠 한 줄 + 어깨 띠 낱알',ns['GEM_BELT_RING_LEGEND_TARGET'])+PR('④ 이어진 보석 띠로 다시 칠하기',ns['GEM_BANDS_LEGEND_TARGET'])+PR('⑤ 어깨 띠 전체를 따라 두르기',ns['GEM_BANDS_STRAP_WRAP'])+PR('⑥ 허리띠만 + 은판에 금 덩굴 (안 씀)',ns['GEM_BELT_ONLY_LEGEND_TARGET'])+PR('⑦ 허리띠만 + 어두운 강철에 금 덩굴 (쓴 것)',ns['GEM_BELT_ONLY_LEGEND_DARKGOLD'])+PR('⑧ 금 덩굴을 3분의 1쯤 덜어내기 (업스케일본에 반영된 것으로 보임)',ns['LEGEND_DARKGOLD_LIGHTER'])+'''<p><strong>가슴판 무늬를 찾던 시도</strong> (보석이 가슴판을 덮던 때. 참고 그림과 프롬프트만 만들고 결과는 쓰지 않음): 깃털 판 반복(make_legend_tiles.py), 덩굴 돋을새김 밑그림(make_legend_scroll.py), 날개를 다시 칠하기</p>
  '''+PR('날개 돋을새김을 다시 칠하기',ns['LEGEND_WINGS_REPAINT'])+PR('깃털 판 반복 무늬',ns['LEGEND_TILES_REPAINT'])+PR('덩굴 돋을새김',ns['LEGEND_SCROLL_REPAINT'])+'''<p><strong>남은 일 · 알려진 한계</strong></p>
  <ul>
    <li><strong>영웅 비늘 갑옷과 일반 천 갑옷은 아직 옛 방식</strong>(가슴판 전체가 보석)으로 세공 화면에 들어 있음 → 허리띠 방식으로 다시 받아야 함(가슴판은 진짜 재질로, 허리띠·밑단은 보석 띠로)</li>
    <li>전설의 옆모습 조각은 임시(코드가 정면 무늬를 옮겨 칠한 것이라 무늬가 줄마다 어긋남) → Leonardo 에서 받기. 그때 허리띠를 조금 굵게 그려 병사에게서 색이 더 보이게</li>
    <li>병사 위에서 허리띠는 손·검 손잡이·다리에 일부 가려 색이 작게 보임</li>
    <li>등급별 허리띠 칸 수, 갑옷 능력치(세공 화면은 아직 검의 것을 빌려 씀)</li>
    <li>가운데 육각 판의 뾰족한 양 끝은 보석 자리에 안 들어감(어두운 구석으로 남음)</li>
  </ul>

  '''
rep('<h4>배운 것 (Leonardo)</h4>',blk+'<h4>배운 것 (Leonardo)</h4>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>방어구의 보석은 허리띠에만</strong>(가슴판 전체 X, 낱알 X: 이어진 보석 띠). 가슴판은 갑옷 자체의 재질과 무늬. 전설 = 어두운 푸른 강철 + 금 덩굴, 허리띠 7칸 (확정. 같은 날 낮의 "가슴판 전체가 수정 판"을 대체)</td><td>방어구 면 전체가 보석이면 과함. 허리띠는 모든 갑옷에 있고 입었을 때도 보임. 팔 구멍 둘레는 정면에서 곡선으로 말리지 않아 뺌</td></tr>''')
C='/tmp/bundle/code'
for f in ['legend_belt_2048.jpg','legend_beltgem_darkgold_1024_v1.jpg','gem_bands_leonardo_v1_1024.png','gem_bands_leonardo_v2_strapwrap_screenshot.png','gem_belt_studs_result_1024.jpg','gem_spots_legend_free_result_screenshot.png','gem_belt_only_reference_1024.png','gem_bands_front_mock_1024.png','gem_bands_side_mock_2048.png','gem_bands_strap_wrap_reference_1024.png','pixbypix-gem-spots-legend-center-reference-1024.png',
          'mock_gem_spots.py','mock_gem_bands.py','mock_gem_bands_side.py','mock_gem_strap_wrap.py','make_belt_only_ref.py','make_belt_regions.py','plate_material.py','make_legend_tiles.py','make_legend_scroll.py',
          'art_legend_belt_hd.json','art_legend_belt_plate.json','wear_legend.json','legend_belt_side_temp_2048.png','legend_belt_prep_regions.png',
          'pixbypix-legend-belt-forge-6-scenes.jpg','pixbypix-legend-belt-on-soldier.jpg','pixbypix-armor-ring-vs-beltonly.jpg','pixbypix-armor-gem-spots-mock.jpg','pixbypix-armor-gem-bands-mock.jpg','pixbypix-legend-darkgold-size-check.jpg',
          'pixbypix-legend-wings-reference-1024.png','pixbypix-legend-tiles-reference-1024.png','pixbypix-legend-scroll-reference-1024.png']: shutil.copy(A+f,C+'/armor/')
for f in ['make_legend_belt_side_temp.py','export_armor_wear_belt.py']: shutil.copy(R+f,C+'/rig/')
for f in ['build.py','shoot_belt.py']: shutil.copy(F2+f,C+'/forge2/')
shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
add='''armor/make_belt_regions.py  허리띠만 보석인 갑옷: 그림의 붉은 허리띠를 찾아 보석 자리로, 빈 틀에서는 연회색 띠로 (2026-11-28 저녁의 새 방식)
armor/plate_material.py (--strip 추가)  좁고 긴 자리(허리띠)에 등급 재질을 입힐 때 재질의 가운데 띠만 떼어 씀
armor/legend_belt_2048.jpg  전설 갑옷 새 디자인(어두운 강철 + 금 덩굴, 허리띠 보석 띠) 원본. 틀 art_legend_belt_hd.json / _plate.json
rig/make_legend_belt_side_temp.py, export_armor_wear_belt.py  임시 옆모습 조각(정면 가슴판을 옮겨 칠함) / 허리띠의 보석 색을 병사에게 옮기는 자료
armor/mock_gem_spots.py, mock_gem_bands.py, mock_gem_bands_side.py, mock_gem_strap_wrap.py, make_belt_only_ref.py  보석 자리를 정하던 시안과 참고 그림들
armor/make_legend_tiles.py, make_legend_scroll.py  가슴판 무늬 시도(깃털 판 반복, 덩굴 밑그림)
armor/prompts_2026-11-28_legend.py  이날 전설 갑옷에 쓴 프롬프트 전부(쓴 순서대로, 붙인 그림과 결과를 주석으로)
forge2/shoot_belt.py      허리띠 보석 갑옷 여섯 장면과 병사 크게 보기 여섯 장면
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'make_belt_regions' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('forge2/shoot_legend_quick.py  전설 갑옷 여섯 장면만 찍어 한 장으로\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
