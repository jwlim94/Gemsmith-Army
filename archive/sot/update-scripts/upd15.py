import re, base64, io, os, shutil, zipfile, html, sys
from PIL import Image
sys.path.insert(0,'/tmp/sotwork'); import prompts7 as P
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); E_=html.escape; A='/home/claude/armor/'; F2='/home/claude/forge2/'
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB')
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(old,new):
    global s
    assert s.count(old)==1,(old[:60],s.count(old)); s=s.replace(old,new)
IMG=lambda src,alt,w='100%':'<img src="'+src+'" alt="'+alt+'" style="max-width:'+w+';border-radius:8px;vertical-align:top">'
PR=lambda title,txt:'<details><summary>프롬프트: '+title+'</summary><pre style="white-space:pre-wrap">'+E_(txt)+'</pre></details>\n  '
rep('버전 1.05 · 최종 수정 2026-11-28','버전 1.06 · 최종 수정 2026-11-28')
rep('<h4 id="armor-tiers">7. 넓은 판용 보석 네 등급: 검의 등급 느낌으로 다시 <span class="tag wip">검토중</span></h4>','<h4 id="armor-tiers">7. 넓은 판용 보석 네 등급: 검의 등급 느낌으로 다시 <span class="tag ok">확정 2026-11-28</span></h4>\n  <p><strong>사용자 확정(2026-11-28):</strong> 방어구에 보석을 입히는 로직은 이것으로 한다. 일반, 희귀, 영웅, 전설 네 등급의 모습, 전설의 빛을 코드로 얹는 것, 무늬를 등급이 오를수록 옅게 하는 것, 줄마다 칸 수가 다른 판. 아직 검토중인 것은 "이 재질 한 장을 방어구 전부가 같이 쓰기"(다음 갑옷에서 확인)와 칸 수.</p>')
rep('<h4>4. 세공 화면에 올리기 (2026-11-28) <span class="tag wip">검토중</span></h4>','<h4>4. 세공 화면에 올리기 (2026-11-28) <span class="tag ok">확정 2026-11-28</span></h4>')
rep('크기 = 판의 짧은 변 x (0.13 + 0.035 x 칸 수, 최대 11칸)). 전설 칸마다','크기 = 판의 짧은 변 x (<strong>0.12 + 0.018 x 칸 수</strong>, 최대 11칸). 처음 값(0.13 + 0.035 x 칸 수, 번짐 반지름 2.3배, 진하기 0.62)은 11칸을 다 채우면 흰 번짐이 판 전체를 덮어 보석 색이 안 보였음(사용자: "전설이 너무 빛나서 잘 안 보인다") → 번짐은 가운데에만 옅게(반지름 1.5배, 진하기 0.42), 밝은 심은 작게(0.30배), 빛줄기는 가늘고 길게). 전설 칸마다')
blk='''<p>'''+IMG(jpg(A+'pixbypix-forge-scale-armor-legend-v2.jpg',1700,86),'빛을 줄인 뒤의 전설: 루비 전설, 보석 섞은 전설, 왼쪽만 전설, 비교용 영웅')+'''</p>
  <ul><li>위: 빛을 줄인 뒤(확정한 값). 보석을 섞은 전설에서도 색이 읽히고, 영웅과는 별빛·반짝이·후광으로 갈림. 찍는 코드: forge2/shoot_armor_legend.py</li>
  <li><strong>다음: 가장 싼 천 갑옷(일반, 누비 천)</strong>으로 같은 재질 한 장이 다른 갑옷에도 통하는지 확인. 재질을 같이 쓰므로 새 갑옷은 <strong>빈 틀만</strong> 받으면 됨(목표 그림은 코드가 재질을 입혀 만듦). 붙일 그림 = 영웅 비늘 갑옷의 빈 틀(모양과 비율을 그대로), 프롬프트는 아래</li></ul>
  '''+PR('천 갑옷의 빈 틀 (다음에 돌릴 것)',P.CLOTH)
rep('  <details><summary>프롬프트: 검의 등급 느낌으로 네 등급 (쓴 것)</summary>',blk+'<details><summary>프롬프트: 검의 등급 느낌으로 네 등급 (쓴 것)</summary>')
rep('색 규칙(정면 왼쪽 반 → 병사 앞, 오른쪽 반 → 병사 뒤)</strong></td>','색 규칙(정면 왼쪽 반 → 병사 앞, 오른쪽 반 → 병사 뒤). 세공 화면의 네 등급 방식(검의 등급 느낌의 재질, 전설의 빛·후광은 코드, 무늬는 등급이 오를수록 옅게, 줄마다 칸 수가 다른 판)</strong></td>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>방어구에 보석을 입히는 로직 확정</strong>: 일반·희귀·영웅·전설 네 등급(검과 같은 순서), 전설의 별빛·반짝이·후광은 코드, 무늬는 등급이 오를수록 옅게(0.50, 0.42, 0.30, 0.16), 전설 빛은 보석 색이 보이도록 줄인 값</td><td>세공 화면에서 직접 보고 확인(사용자). 재질 한 장을 방어구 전부가 같이 쓰는지는 다음 갑옷(천)에서 확인</td></tr>''')
C='/tmp/bundle/code'
for f in ['tpl.html','build.py','shoot_armor_legend.py']: shutil.copy(F2+f,C+'/forge2/')
shutil.copy(A+'pixbypix-forge-scale-armor-legend-v2.jpg',C+'/armor/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
