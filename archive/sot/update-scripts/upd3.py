import re, base64, io, os, shutil, zipfile, html, sys
from PIL import Image
sys.path.insert(0,'/tmp/sotwork'); import prompts2 as P
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s)
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB')
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:60],s.count(old)); s=s.replace(old,new)
E_=html.escape
rep('버전 0.90 · 최종 수정 2026-11-27','버전 0.91 · 최종 수정 2026-11-27')
rep('<span class="tag ok">5 / 8 확정</span> <span class="tag wip">나머지 진행 중</span>','<span class="tag ok">6 / 8 확정</span> <span class="tag wip">나머지 진행 중</span>')
m=re.search(r'(<img id="sword-final-lineup" src=")data:image/jpeg;base64,[A-Za-z0-9+/=]+(" alt=")[^"]*(")',s); assert m
s=s[:m.start()]+m.group(1)+jpg('/home/claude/swords8/pixbypix-8-swords-final-lineup.jpg',2241,88)+m.group(2)+'검 8종 한 줄(6종 확정). 단검, 보병 검, 곡도, 불꽃 검, 톱니 대검, 왕관 검은 확정된 빈 틀. 화살촉 검, 왕의 대검은 어둡게 표시된 시안'+m.group(3)+s[m.end():]
rep('그래서 톱니 대검이 들어와도 확정 수는 5 / 8 그대로.</p>','그래서 톱니 대검이 들어와도 확정 수는 5 / 8 그대로였고, 같은 날 왕관 검이 확정되어 6 / 8. 어둡게 보이는 것은 이제 전설 두 자루.</p>')
# 표 6번
i=s.index('<tr><td>6</td><td>쌍날검 (임시 이름)</td><td>영웅</td><td>17</td>'); j=s.index('</tr>',i)+5; old6=s[i:j]
s=s[:i]+'''<tr><td>6</td><td>왕관 검 (임시 이름)</td><td>영웅</td><td>17 (날 2줄 x 5 = 10, 가드 4, 손잡이 2, 구슬 1)</td><td>위로 갈수록 넓어지는 곧고 넓은 날. 끝이 세 갈래 왕관(가운데가 높음). 밑동은 작은 모서리 둘</td><td>영웅 한 벌</td><td><span class="tag ok">확정</span> 세공 화면에 있음</td><td>art_crown_hd.json / art_crown_crystal.json (2048)</td></tr>'''+s[j:]
rep('<p style="font-size:13px;opacity:.8">칸 수는 순서에 붙어 있음','<p style="font-size:13px;opacity:.8">6번은 처음에 쌍날검(끝만 V 로 갈라진 검)으로 잡았다가 왕관 검으로 바꿈(아래 "왕관 검" 참고). 칸 수는 순서에 붙어 있음')
rep('<summary>프롬프트: 쌍날검 한 자루 (다음에 쓸 것)</summary>','<summary>프롬프트: 쌍날검 한 자루 (썼지만 버림. 결과가 소리굽쇠처럼 나옴)</summary>')
rep('<li><strong>제안한 순서</strong>: 5 영웅 톱니 대검 → 6 영웅 쌍날검 → 7 전설 화살촉 검 → 8 전설 왕의 대검.','<li><strong>(뒤에 바뀜)</strong> 6번은 쌍날검 대신 왕관 검으로 확정. 지금 순서: 5 톱니 대검 → 6 왕관 검 → 7 화살촉 검 → 8 왕의 대검</li>\n    <li><strong>제안한 순서</strong>: 5 영웅 톱니 대검 → 6 영웅 쌍날검 → 7 전설 화살촉 검 → 8 전설 왕의 대검.')
blk='''<h4>왕관 검: 후보 → 변형 → 한 곳만 고치기 (2026-11-27)</h4>
  <p><img src="'''+jpg('/tmp/crown_shots.jpg',1700)+'''" alt="세공 화면의 왕관 검 여덟 장면: 빈 틀, 일반, 희귀, 영웅, 전설, 날 끝만 전설, 등급 섞음, 보석 섞은 전설" style="max-width:100%;border-radius:8px"></p>
  <ul>
    <li><strong>쌍날검은 버림.</strong> ① 코드로 그린 날 기준 그림(곧은 막대 + V 홈)을 붙였더니 Leonardo가 그대로 따라 그려 소리굽쇠·자처럼 나옴 → <strong>단순한 도형 기준 그림은 붙이지 않는다</strong>(막대를 주면 막대가 나옴). ② 갈라진 끝을 세 가지로 해석한 시안(제비꼬리, 두 송곳니, 초승달 물림)도 넓은 날에서는 포크·스패너로 보임. 갈라진 끝은 가늘 때만 멋있음</li>
    <li>사용자가 날 후보 여덟 자루의 둘째(끝이 세 갈래 왕관)를 고름. 첫 결과는 왕관이 날의 1/8 로 작고 날이 가드보다 한참 좁아 "가는 기사 검"처럼 보임(못생김)</li>
    <li>그 결과를 붙이고 <strong>"더 과감한 변형 세 가지"</strong>를 한 장에 받음: 큰 왕관 / 위로 넓어지는 날 / 왕관 + 미늘. 사용자가 둘째를 고르고 "손잡이 근처 밑이 애매하다"고 함 → 보석을 입혀 보니 밑동의 큰 갈고리와 가드 사이에 검은 덩어리가 생김 → 둘째를 오려 붙이고 <strong>"밑동의 갈고리만 빼기"</strong> 한 곳만 고쳐 확정, 업스케일</li>
    <li><strong>배운 것 1: 보석이 들어가면 넓고 단순한 날이 제일 예쁨.</strong> 끝 모양의 개성은 빈 틀일 때 크게 보이고, 보석을 끼우면 날의 넓이가 더 중요함. 후보를 고를 때는 빈 틀만 보지 말고 1024 그대로 보석을 입혀 비교함(import_weapon.py → build_crystal.py → compare_sources.py)</li>
    <li><strong>배운 것 2: 순서는 "후보 여러 자루 한 장 → 고른 것을 붙여 변형 세 자루 한 장 → 고른 것을 오려 한 곳만 고치기 → 업스케일".</strong> 한 자루씩 설명으로 뽑는 것보다 훨씬 빨리 수렴함</li>
    <li><span class="tag open">볼 것</span> 영웅 두 자루가 넓어져서, 지금 시안의 전설 두 자루(화살촉 검, 왕의 대검)가 그 옆에서 가늘어 보임. 전설을 뽑을 때 날을 영웅보다 넓고 크게 받아야 함</li>
    <li><span class="tag open">남은 일</span> 세공 화면에서 왕관 끝이 위쪽 이름과 겹침(긴 검 공통 문제). 검 고르는 줄이 일곱 개가 되어 두 줄로 넘어감(기사 검을 줄에서 빼면 한 줄)</li>
    <li>명령: import_weapon.py --blank crown_blank_2048.jpg --grid '[["blade",2,5,0],["strip",4,1,10],["grip",1,2,14],["cab",1,1,16]]' --height 1340 --grey-v 160 --blade-outline-v 50 --out art_crown_hd.json → build_crystal.py --frame art_crown_hd.json --src knight_crystal_4tiers_2048.jpg --out art_crown_crystal.json --common-v 148 → forge2/build.py 에 FR['crown'](4열 9행. 예전 기사 검과 같은 칸 배치) → shoot_sword.py crown 17</li>
  </ul>
  <p><img src="'''+jpg('/home/claude/swords8/pixbypix-crown-3-variations-pretest-1024.jpg',1000,84)+'''" alt="왕관 검 변형 세 자루에 보석을 입힌 사전 시험. 둘째는 밑동 갈고리와 가드 사이에 검은 덩어리가 보임" style="max-width:48%;border-radius:8px"> <img src="'''+jpg('/home/claude/swords8/pixbypix-splittip-3-candidates-pretest-1024.jpg',1000,84)+'''" alt="갈라진 끝 세 후보에 보석을 입힌 사전 시험. 스패너와 포크처럼 보임" style="max-width:48%;border-radius:8px"></p>
  <details><summary>프롬프트: 갈라진 끝 세 후보 (썼지만 버림)</summary><pre style="white-space:pre-wrap">'''+E_(P.SPLIT3)+'''</pre></details>
  <details><summary>프롬프트: 왕관 검 한 자루 첫 시도 (쓴 것. 결과가 밋밋했음)</summary><pre style="white-space:pre-wrap">'''+E_(P.CROWN1)+'''</pre></details>
  <details><summary>프롬프트: 왕관 검 변형 세 자루 (쓴 것)</summary><pre style="white-space:pre-wrap">'''+E_(P.CROWNVAR)+'''</pre></details>
  <details><summary>프롬프트: 고른 변형에서 밑동 갈고리만 빼기 (쓴 것. 이 결과를 업스케일해 확정)</summary><pre style="white-space:pre-wrap">'''+E_(P.CROWNFIX)+'''</pre></details>
  '''
anchor='<h4>톱니 대검: 시안의 한 자루를 오려 그대로 키움 (2026-11-27)</h4>'; rep(anchor,blk+anchor)
rep('<li>2026-11-27 구성 변경 뒤(같은 자리, 같은 값): 톱니 대검 193(830), 쌍날검 198(850), 화살촉 검 214(920), 왕의 대검 216(930)</li>','<li>2026-11-27 구성 변경 뒤(같은 자리, 같은 값): 톱니 대검 193(830), 쌍날검 → 왕관 검 198(850), 화살촉 검 214(920), 왕의 대검 216(930). 검이 넓어져 한 줄 그림의 폭은 자동으로 늘어남(final_lineup.py)</li>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-27</td><td>6번 검 = <strong>왕관 검</strong>(영웅, 17칸) 빈 틀 확정, 세공 화면에 추가. 쌍날검은 버림. 검 8종 중 6종 확정. 순서: 5 톱니 대검, 6 왕관 검, 7 화살촉 검, 8 왕의 대검</td><td>끝이 둘로 갈라진 날은 넓히면 포크·스패너처럼 보였음. 세 갈래는 왕관으로 읽히고, 넓고 곧은 날이라 보석이 잘 보임</td></tr>''')
C='/tmp/bundle/code'; U='/mnt/user-data/uploads/'
cp=[('/home/claude/forge3/art_crown_hd.json','forge3/'),('/home/claude/forge3/art_crown_crystal.json','forge3/'),('/home/claude/forge2/build.py','forge2/'),('/home/claude/forge2/tpl.html','forge2/'),('/home/claude/swords8/final_lineup.py','swords8/'),
    ('/home/claude/swords8/pixbypix-blade-reference-6-crowntip.png','swords8/v6/'),('/home/claude/swords8/pixbypix-grade-reference-epic-barbed-greatsword.jpg','swords8/v6/')]
for a,b in cp: shutil.copy(a,C+'/'+b)
for n in ('crownA','crownB','crownC','crescentA','twinfang','crescentB'): shutil.copy(f'/home/claude/swords8/v6/pixbypix-candidate-6-epic-{n}-1024.png',C+'/swords8/v6/')
for a,b in [('16d4cb22','forge3/src/crown_blank_2048.jpg'),('32ca9be2','swords8/v6/pixbypix-sheet-three-splittip-candidates.jpg'),('b4983a2f','swords8/v6/pixbypix-sheet-three-crown-variations.jpg'),('2a1b212c','swords8/v6/pixbypix-crown-first-result-1024.jpg'),('4005c034','swords8/v6/pixbypix-splittip-fork-result-1024.jpg')]: shutil.copy(U+a+'-image.jpg',C+'/'+b)
add='forge3/art_crown_*.json   왕관 검(영웅, 17칸). 빈 틀 원본은 forge3/src/crown_blank_2048.jpg. 고르는 과정의 그림은 swords8/v6/ (sheet-three-crown-variations, candidate-6-epic-crown*, crown-first-result, 버린 갈라진 끝 후보들)\n'
r=open(C+'/README.txt',encoding='utf-8').read()
if 'art_crown' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
anc=E_('swords8/draw_splittip_ref.py  쌍날검(끝만 갈라진 검) 날 모양 기준 그림을 코드로 그림\n'); rep(anc,anc+E_(add))
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
