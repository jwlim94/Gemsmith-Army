import re, base64, io, os, shutil, zipfile, html, sys
from PIL import Image
sys.path.insert(0,'/tmp/sotwork'); import prompts6 as P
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
NOTE=lambda x:'<p style="border-left:4px solid #e0a030;padding:6px 10px;background:rgba(224,160,48,.12);font-size:14px"><strong>갱신 2026-11-28:</strong> '+x+'</p>'
rep('버전 1.04 · 최종 수정 2026-11-28','버전 1.05 · 최종 수정 2026-11-28')
blk='''<h4 id="armor-tiers">7. 넓은 판용 보석 네 등급: 검의 등급 느낌으로 다시 <span class="tag wip">검토중</span></h4>
  <p>'''+IMG(jpg(A+'pixbypix-forge-scale-armor.jpg',1500,82),'처음 올린 네 등급: 일반이 돌덩이, 희귀가 분홍 판','49%')+' '+IMG(jpg(A+'pixbypix-forge-scale-armor-v5.jpg',1500,84),'다시 받은 네 등급을 올린 세공 화면 여덟 장면','49%')+'''</p>
  <p>'''+IMG(jpg(A+'pixbypix-armor-tiers-sword-look-reference-1024.png',800),'참고 그림: 갑옷의 판에 검의 네 등급 재질을 그대로 입힌 것','24%')+' '+IMG(jpg(A+'armor_chibi_4tiers_swordlook_1024_v1.jpg',800),'Leonardo 결과 1: 검의 등급 느낌, 비늘이 그려져 있음','24%')+' '+IMG(jpg(A+'armor_chibi_4tiers_clean_1024_v1.jpg',800),'결과 2: 비늘을 뺌','24%')+' '+IMG(jpg(A+'armor_chibi_4tiers_clean_2048.jpg',800),'결과 3: 전설만 더 화려하게 한 뒤 업스케일한 것(지금 쓰는 재질)','24%')+'''</p>
  <ul>
    <li>위 왼쪽 = 처음 올린 것, 오른쪽 = 지금. 사용자: "일반, 희귀, 영웅, 전설 다 이상하다." 원인 = 등급을 "거친 원석, 젖빛" 같은 <strong>글로만</strong> 설명해 검에서 이미 정한 등급 모습(일반 = 매끈한 무광, 희귀 = 큰 면 몇 개와 은은한 반사, 영웅 = 깊고 또렷한 면, 전설 = 가장 밝고 맑음 + 코드의 빛)과 다르게 나옴</li>
    <li>고친 방법: <strong>검의 네 등급 재질을 갑옷의 판에 그대로 입힌 그림</strong>을 코드로 만들어 붙임(forge3/build_crystal.py 로 기사 검 재질을 틀에 입힘 → armor/make_tier_ref_from_sword.py 가 2 x 2 로 놓음). 면은 늘어나 뭉개지지만 등급마다의 색, 밝기, 광택이 검과 같음 → Leonardo 는 뭉개진 면만 깨끗하게 다시 그림. 한 번에 검과 같은 순서가 나옴</li>
    <li>그다음 두 번 더 고침: (1) 판에 그려진 비늘을 뺌(아래 "한 장을 같이 쓰기" 때문) (2) 전설만 더 진하고 잘게 깎이고 안에서 빛나게(사용자: "전설은 처음 그림만큼 더 빛나게"). 가운데 큰 별빛은 그리지 않게 함. 마지막 그림을 업스케일(Pro, Precise, 2x)해서 씀</li>
    <li><strong>전설의 화려함은 코드가 얹음</strong>(검과 같은 구조. tpl.html 의 art.style = 'plate'): 붙어 있는 전설 칸을 한 무리로 묶고(칸 중심 사이의 거리로 이웃을 찾음: 같은 줄은 가로 1.45칸 안, 위아래 줄은 가로 0.95칸 안) 무리의 가운데에 별빛 하나(넓은 번짐 + 가로세로 빛줄기 + 대각 네 줄 + 사이의 가는 여덟 줄 + 밝은 심, 크기 = 판의 짧은 변 x (0.13 + 0.035 x 칸 수, 최대 11칸)). 전설 칸마다 작은 반짝이 셋(칸마다 고정된 자리). 갑옷 둘레의 후광 = <strong>전설 보석의 색으로만</strong>(그림자 번짐 22 + 34 x 전설 칸의 몫, 진하기 0.6 + 0.4 x 몫). 그림에 별빛을 그려 두면 일부 칸만 전설일 때 빛이 잘림 → 코드로 얹으면 전설 칸이 있는 자리에만 뜸</li>
    <li><strong>무늬(비늘)는 등급이 오를수록 옅게</strong>(art.reliefTier): 일반 0.50, 희귀 0.42, 영웅 0.30, 전설 0.16. 전설에서는 빛과 겹쳐 어수선했음. 받은 재질에 비늘이 그려져 있던 때는 0.15 로 낮춰야 했음(둘 다 넣으면 어두운 그물) → 재질에서 비늘을 뺀 뒤 이 값으로</li>
    <li>보석별 그림은 필요 없음: 검처럼 루비 그림 한 장에서 나머지 일곱 보석은 코드가 색상을 돌림</li>
    <li><span class="tag wip">검토중</span> <strong>이 재질 한 장을 방어구 전부가 같이 쓰기</strong>(추천). 비늘을 뺀 이유: 그려져 있으면 천·가죽 갑옷에도 비늘이 나옴. 무늬는 각 갑옷의 빈 틀에서 코드가 얹음. 치르는 값 = 다른 모양의 판에서는 면이 판의 가장자리를 따라가지 않음(이 재질은 이 갑옷의 판 모양에 맞춰 그려짐). 대안 = 갑옷마다 네 등급 그림을 따로(면이 딱 맞지만 갑옷 8 + 투구 8 장, 느낌이 서로 달라질 위험). 다른 갑옷에 입혀 보고 정함</li>
    <li>명령: <code>python3 armor/plate_material.py art_scale_chibi_hd.json armor_chibi_4tiers_clean_2048.jpg art_scale_chibi_plate.json</code> → <code>python3 forge2/build.py</code>(ARMOR_RELIEF 환경 변수로 등급별 무늬 세기를 바꿈) → <code>python3 forge2/shoot_armor.py scale 11 out.jpg</code></li>
    <li>배운 것: <strong>등급의 모습은 글로 설명하지 말고, 이미 정한 등급 재질을 코드로 입힌 그림으로 보여 준다.</strong> 네 등급을 한 장에 받을 때 한 번에 하나씩만 고침(비늘 빼기 → 전설만)</li>
  </ul>
  '''+PR('검의 등급 느낌으로 네 등급 (쓴 것)',P.SWORDLOOK)+PR('판에서 비늘 빼기 (쓴 것)',P.NOSCALE)+PR('전설만 더 화려하게 (쓴 것)',P.LEGEND)
rep('<h4>배운 것 (Leonardo)</h4>',blk+'<h4>배운 것 (Leonardo)</h4>')
rep('<h4>4. 세공 화면에 올리기 (2026-11-28) <span class="tag wip">검토중</span></h4>','<h4>4. 세공 화면에 올리기 (2026-11-28) <span class="tag wip">검토중</span></h4>\n  '+NOTE('아래에 적힌 네 등급 재질(돌덩이 일반, 임시 희귀), 굴곡 0.45, "전설의 빛은 그림의 것"은 <a href="#armor-tiers">7. 넓은 판용 보석 네 등급</a>으로 바뀜. 틀 만들기, 칸 나누기, 보석 자리 찾기는 그대로.'))
rep('<li><strong>희귀 등급 다시</strong>: 넓은 판용 재질 네 등급을 완성</li>','<li><span class="tag ok">받음 2026-11-28</span> 네 등급 전부를 검의 등급 느낌으로 다시 받음(위 7). <strong>희귀 등급 다시</strong>: 넓은 판용 재질 네 등급을 완성</li>')
rep('넓은 판용 네 등급 그림의 업스케일본(희귀 포함), 전설의 빛을 코드로 얹을지, 천 갑옷에서도 통하는지','넓은 판용 재질 한 장을 방어구 전부가 같이 쓸지, 천 갑옷에서도 통하는지')
rep('귀여운 비율, 넓은 판용 보석 네 등급(희귀 다시), 방어구의 그림 수준,','귀여운 비율, 넓은 판용 보석 네 등급(검의 등급 느낌으로 다시 받음, 전설의 빛과 후광은 코드, 무늬는 등급이 오를수록 옅게), 방어구의 그림 수준,')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td>넓은 판용 보석 네 등급을 검의 등급 느낌으로 다시 받음(검토중). 전설의 별빛·반짝이·후광은 코드가 얹고, 판 밑의 무늬는 등급이 오를수록 옅게. 재질에는 무늬를 그리지 않음</td><td>글로 설명한 등급은 검과 다른 게임처럼 나옴. 그림에 박은 별빛은 일부 칸만 전설일 때 잘림. 무늬 없는 재질이어야 다른 갑옷과 같이 쓸 수 있음</td></tr>''')
C='/tmp/bundle/code'
for f in ['plate_material.py','make_tier_ref_from_sword.py','pixbypix-armor-tiers-sword-look-reference-1024.png','armor_chibi_4tiers_swordlook_1024_v1.jpg','armor_chibi_4tiers_clean_1024_v1.jpg','armor_chibi_4tiers_clean_1024_v2.jpg','armor_chibi_4tiers_clean_2048.jpg','art_scale_chibi_plate.json','art_scale_chibi_swordmat.json','pixbypix-forge-scale-armor-v5.jpg']: shutil.copy(A+f,C+'/armor/')
for f in ['tpl.html','build.py','shoot_armor.py']: shutil.copy(F2+f,C+'/forge2/')
add='''armor/make_tier_ref_from_sword.py  넓은 판용 네 등급 그림을 받기 위한 참고 그림: 판에 검의 네 등급 재질을 입혀 2 x 2 로(먼저 forge3/build_crystal.py --frame art_scale_chibi_hd.json --out art_scale_chibi_swordmat.json)
armor/armor_chibi_4tiers_clean_2048.jpg  지금 쓰는 넓은 판용 재질(루비 네 등급, 무늬 없음, 업스케일본). _swordlook_ = 비늘이 그려진 판, _clean_1024_v1 = 비늘을 뺀 판, _v2 = 전설을 고친 판
forge2/tpl.html (2026-11-28 둘째)  판의 전설 빛(별빛, 반짝이, 보석 색 후광), 등급별 무늬 세기(art.reliefTier)
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'make_tier_ref_from_sword' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('rig/armor_blend_demo.py   병사 위의 색 규칙 미리보기 2: 섞인 색을 판 위의 위치대로 옮김\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
