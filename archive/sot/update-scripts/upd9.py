import re, base64, io, os, shutil, zipfile, html
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); E_=html.escape; R='/home/claude/rig/'
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB')
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(old,new):
    global s
    assert s.count(old)==1,(old[:60],s.count(old)); s=s.replace(old,new)
rep('버전 0.97 · 최종 수정 2026-11-27','버전 0.98 · 최종 수정 2026-11-27')
gif='data:image/gif;base64,'+base64.b64encode(open(R+'soldier_8_swords_all.gif','rb').read()).decode()
blk='''<h3>새 검 8종을 든 병사: 검마다 애니메이션 4종 <span class="tag ok">2026-11-27</span></h3>
  <p><img src="'''+jpg(R+'sword_sprites_8.jpg',2000,88)+'''" alt="병사가 들 검 그림 8장. 검마다 자기 등급의 보석으로 전부 채움: 단검 루비, 보병 검 에메랄드, 곡도 사파이어, 불꽃 검 호박, 톱니 대검 자수정, 왕관 검 토파즈, 화살촉 검 터키석, 왕의 대검 루비" style="max-width:100%;border-radius:8px"></p>
  <p><img src="'''+gif+'''" alt="새 검 8종을 든 병사의 대기, 걷기, 공격, 피격 애니메이션. 한 줄에 검 하나" style="max-width:100%;border-radius:8px"></p>
  <p><img src="'''+jpg(R+'soldier_8_swords_stills.jpg',1600,86)+'''" alt="같은 것의 정지 그림: 대기, 걷기, 휘두른 직후, 쓰러짐" style="max-width:70%;border-radius:8px"></p>
  <ul>
    <li>검 그림: <strong>검마다 자기 등급의 보석으로 전부 채운 모습</strong>(일반 검 = 일반 보석 … 전설 검 = 전설 보석 + 전설의 빛). 색은 검마다 다르게 골라 구분이 쉽게 함(위 그림의 설명 참고). 세공 화면과 같은 식(틀 + 재질 + 굴곡 + 전설의 빛)을 파이썬으로 옮김: rig/make_sword_sprites.py → w_sword_n_&lt;id&gt;.png, w_swords.json</li>
    <li>크기: 한 줄 그림의 높이 값을 그대로 따름(높이 850 → 그림 820px 기준. 단검 415px … 왕의 대검 921px). 병사 화면에서는 그림 x 0.56. 왕의 대검은 병사 키의 약 2배</li>
    <li>손 위치: 손잡이 보석 자리의 가운데(fx, fy). 궤적 반지름: 날 자리의 높이 x 0.56</li>
    <li><strong>궤적 색(예전 할 일) 해결</strong>: 궤적 색 = 그 검에 낀 보석의 평균 색(채도 x 1.15, 밝기 최소 0.85). 흰색 섞는 비율을 0.55 → 0.22 로 낮춰 탁한 파스텔이 되지 않게 함. (여러 색이 섞인 검에서 색이 이어지는 궤적은 아직 아님)</li>
    <li><strong>칸 밖으로 잘리던 것(예전 할 일) 해결</strong>: rig/rig13.py(= rig12 + 넓은 화면). 가장 긴 왕의 대검이 그리는 범위를 재서 칸마다 필요한 만큼만 자름. 기준점(발밑)에서의 x 범위: 대기·걷기 -110~420, 공격 -530~590, 쓰러짐 -500~410, y 범위 공통 -600~210</li>
    <li>명령: python3 make_sword_sprites.py → 검마다 WID=n_dagger python3 rig13.py (n_short, n_sabre, n_flame, n_barbed, n_crown, n_arrow, n_king) → python3 sheet8.py(여덟 줄을 한 장으로)</li>
    <li>보이는 것: 전설의 빛과 색은 작게 봐도 읽힘. 굴곡이나 톱니 같은 안쪽 디테일은 이 크기에서는 거의 안 보이고 <strong>윤곽과 색, 빛</strong>이 구분을 맡음. 금 날개 손잡이는 작게 봐도 전설로 읽힘</li>
    <li><span class="tag open">볼 것</span> 전설 검이 병사보다 훨씬 커서 휘두를 때 화면을 크게 차지함. 전투에서 여러 병사가 겹칠 때 과한지 확인이 필요. 동작(자세)은 모든 검이 같음: 단검과 대검의 휘두르는 느낌을 다르게 할지는 미정</li>
  </ul>
  '''
anchor='<h3>전설 기사 검을 든 병사 시험 (2026-11-27)</h3>'; rep(anchor,blk+anchor)
rep('<li><span class="tag open">남은 일</span>공격 궤적 색이 검 색을 따라가게 하기 (아래 "전설 기사 검을 든 병사 시험")</li>','<li>(끝남 2026-11-27) 공격 궤적 색이 검 색을 따라가게 하기 → "새 검 8종을 든 병사" 참고</li>')
rep('<li><span class="tag open">할 일</span><strong>공격 때 휘두르는 궤적 색이 탁한 분홍회색. 검의 색을 따라가게 고치기</strong>','<li>(끝남 2026-11-27, 위 "새 검 8종을 든 병사") <strong>공격 때 휘두르는 궤적 색이 탁한 분홍회색. 검의 색을 따라가게 고치기</strong>')
# 굴곡 식 갱신
rep('<strong>굴곡 = clamp(밝기 / 기준, 0.45, 1.04)</strong>(처음에는 위쪽 한계가 1.3 이었음. 아래 참고)','<strong>굴곡 = clamp(밝기 / 기준, 0.45, 1.25)</strong>. 굴곡이 1 이하(어두운 곳)면 보석 색 x (1 + RELIEF x (굴곡 - 1)). 굴곡이 1 보다 크면(능선, 밝은 경사면) 보석 색 x (1 + RELIEF x (굴곡 - 1) x 1.6 x max(0, 1 - 보석 밝기 / 235)), 보석 밝기 = 0.3R + 0.59G + 0.11B. <strong>이미 밝은 보석은 더 밝히지 않음</strong>(아래 참고)')
rep('위쪽 한계를 1.04 로 낮춰 음영만 남김</li>','위쪽 한계를 1.04 로 낮춰 음영만 남김 → 그 뒤 밝은 능선도 살리려고 "보석이 어두울수록 더, 밝을수록 덜 밝히는" 식으로 바꿈(전설처럼 밝은 보석에서는 거의 0). 검에서는 이 정도로 마무리하고, 가는 선·새김 무늬·넓은 면은 방어구 때 다시 봄</li>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-27</td><td>새 검 8종을 든 병사 애니메이션(검마다 4종) 완성. 궤적 색이 검에 낀 보석 색을 따름. 굴곡 되살리기는 검에서는 지금 수준으로 마무리(밝은 능선은 타지 않게 조금 살림), 나머지는 방어구 때</td><td>검 8종 빈 틀이 모두 확정됨. 긴 전설 검이 칸 밖으로 잘리던 것도 함께 고침</td></tr>''')
C='/tmp/bundle/code'
for a in ['rig13.py','make_sword_sprites.py','sheet8.py','w_swords.json']+[f'w_sword_n_{k}.png' for k in ('dagger','short','sabre','flame','barbed','crown','arrow','king')]: shutil.copy(R+a,C+'/rig/')
for a in ['build.py','tpl.html','shoot_relief.py','shoot_sword.py']: shutil.copy('/home/claude/forge2/'+a,C+'/forge2/')
add='''rig/make_sword_sprites.py 새 검 8종을 병사가 들 그림(w_sword_n_*.png)으로 만들고 w_swords.json 에 손 위치·날 길이·궤적 색을 적음
rig/rig13.py              병사 + 검 애니메이션 4종(대기, 걷기, 공격, 피격). rig12 + 넓은 화면, 칸마다 알맞게 자름. WID=n_king python3 rig13.py
rig/sheet8.py             여덟 자루의 결과를 한 장(정지 그림, 움직이는 그림)으로
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'rig13.py' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('forge2/shoot_relief.py    보석 위에 틀의 굴곡을 되살리는 정도(RELIEF)를 0 과 지금 값으로 나란히 찍음\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
