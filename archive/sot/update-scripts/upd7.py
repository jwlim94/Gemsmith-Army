import re, base64, io, os, shutil, zipfile, html
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); E_=html.escape
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB')
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:60],s.count(old)); s=s.replace(old,new)
rep('버전 0.94 · 최종 수정 2026-11-27','버전 0.95 · 최종 수정 2026-11-27')
for nm,f in (('왕의 대검','/tmp/king_shots.jpg'),('화살촉 검','/tmp/arrow_shots.jpg')):
    m=re.search(r'<img src="data:image/jpeg;base64,[A-Za-z0-9+/=]+"( alt="세공 화면의 '+nm+' 여덟 장면)',s); assert m,nm
    s=s[:m.start()]+'<img src="'+jpg(f,1700)+'"'+m.group(1)+s[m.end():]
blk='''<h4>보석 위에 틀의 굴곡 되살리기 <span class="tag wip">검토중 2026-11-27</span> (시안에는 모든 검에 적용됨)</h4>
  <p><img src="'''+jpg('/tmp/relief_big.jpg',1760,88)+'''" alt="굴곡 없음과 굴곡 살림 비교. 화살촉 검, 왕의 대검, 왕관 검, 톱니 대검에 영웅 루비를 전부 끼운 모습" style="max-width:100%;border-radius:8px"></p>
  <ul>
    <li>문제(사용자): 보석을 끼우는 순간 날 안쪽이 가려지고 윤곽만 남아, 빈 틀에 있던 굴곡(경사면, 능선, 미늘 밑과 밑동의 파인 면)이 사라져 고급스러움이 줄어듦</li>
    <li>해결: <strong>빈 틀의 밝고 어두움을 보석 색 위에 곱해서 되살림.</strong> 보석 자리의 픽셀마다 "빈 틀이 그 자리의 평소 밝기보다 얼마나 밝거나 어두운가"를 구해 보석 색에 곱함. 파인 곳은 검은색이 아니라 <strong>조금 어두운 보석색</strong>, 능선은 조금 밝은 보석색이 됨</li>
    <li>식(세공 화면 tpl.html 의 loadArt, renderArt): 밝기 = (R+G+B)/3. 기준 = 그 보석 자리(영역) 안 밝기의 70번째 백분위(최소 40). <strong>굴곡 = clamp(밝기 / 기준, 0.45, 1.3)</strong>. 보석 색 x (1 + RELIEF x (굴곡 - 1)), <strong>RELIEF = 0.75</strong>. 빈 칸(보석 없는 곳)은 빈 틀 그대로. 전설의 빛은 그 위에 그대로 그림</li>
    <li>그리는 순서에서의 자리: 영역·칸 → 네 이웃 칸 섞기 → 등급 두 그림 섞기 → 보석 색 돌리기 → <strong>굴곡 곱하기(새로 넣음)</strong> → 부드러운 가장자리 → 전설 빛</li>
    <li>틀 파일은 그대로(굴곡은 이미 들어 있는 빈 틀 그림 metal 에서 실행 때 계산). 새 그림을 받을 필요 없음</li>
    <li>이 방식이 있으면 날 안의 얕은 음영은 보석 위에서도 살아남. 그래도 <strong>검은 구멍·검은 선은 여전히 금지</strong>(밝기 0.45 아래로는 더 어두워지지 않게 막았지만, 외곽선처럼 검은 선은 보석 위에 검은 자국으로 보임)</li>
    <li>비교 찍기: forge2/shoot_relief.py out.jpg arrow:22 king:22 … --tier 2 (시험용 훅 window.__t.relief(0~1))</li>
    <li><span class="tag open">정할 것</span> 세기(지금 0.75)와 모든 검에 적용할지. 일반 등급처럼 무늬가 없는 보석에서는 굴곡이 가장 잘 보이고, 영웅·전설처럼 결이 강한 보석에서는 결과 겹쳐 조금 복잡해 보일 수 있음</li>
  </ul>
  <h4>고친 것: 전설 검에서 보석 색이 금 날개 가드 위쪽에 칠해지던 것 (2026-11-27)</h4>
  <ul>
    <li>의도가 아니라 오류였음. 금 날개의 윗선에는 채도가 낮은 밝은 반사가 길게 있어, 날 영역이 그 반사를 타고 날개 끝까지 번짐. 그 바람에 날의 영역 상자도 실제 날보다 훨씬 넓게 잡혀(왕의 대검: 가로 21~550 → 고친 뒤 131~433) 왼쪽·오른쪽 칸의 경계도 어긋나 있었음</li>
    <li>고침(import_weapon.py, --blade-sat-max 를 줄 때만 동작): 날에서 "가는 부분"(지름 12 x KS 의 둥근 붓으로 열면 사라지는 곳) 가운데 <strong>금색에서 14 x KS 픽셀 안에 있는 것만</strong> 떼어 냄. 날 끝·미늘처럼 금색에서 먼 뾰족한 곳은 그대로. KS = 그림 긴 변 / 1024</li>
    <li>다른 검은 이 옵션을 쓰지 않아 결과가 그대로(왕관 검으로 확인). 화살촉 검·왕의 대검은 다시 들여옴</li>
  </ul>
  '''
anchor='<h4>전설 두 자루: 비율은 코드로 만든 그림으로 정하고, Leonardo 는 깨끗하게 다시 그리기만 (2026-11-27)</h4>'; rep(anchor,blk+anchor)
i=s.index('<li><span class="tag idea">아이디어</span> 보석 위에 틀의 음영을 살짝 겹쳐 그리면'); j=s.index('</li>',i)+5
s=s[:i]+'<li>(아이디어였던 것) 보석 위에 틀의 음영을 겹쳐 그리기 → 같은 날 넣음. 위 "보석 위에 틀의 굴곡 되살리기" 참고</li>'+s[j:]
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-27</td><td>보석 위에 빈 틀의 굴곡을 곱해 되살림(RELIEF 0.75, 검토중. 시안에는 모든 검에 적용). 전설 검에서 보석 색이 금 날개 가드로 번지던 오류 수정</td><td>보석을 끼우면 날 안쪽 굴곡이 가려져 고급스러움이 줄어듦(사용자). 날개 번짐은 의도가 아닌 오류</td></tr>''')
m=re.search(r'<details><summary>([^<]*import_weapon\.py[^<]*)</summary><pre style="white-space:pre-wrap">',s); e=s.index('</pre></details>',m.end()); s=s[:m.end()]+E_(open('/home/claude/forge3/import_weapon.py',encoding='utf-8').read())+s[e:]
C='/tmp/bundle/code'
for a in ['art_king_hd.json','art_king_crystal.json','art_arrow_hd.json','art_arrow_crystal.json','import_weapon.py']: shutil.copy('/home/claude/forge3/'+a,C+'/forge3/')
for a in ['build.py','tpl.html','shoot_relief.py']: shutil.copy('/home/claude/forge2/'+a,C+'/forge2/')
add='forge2/shoot_relief.py    보석 위에 틀의 굴곡을 되살리는 정도(RELIEF)를 0 과 지금 값으로 나란히 찍음\n'
r=open(C+'/README.txt',encoding='utf-8').read()
if 'shoot_relief' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('forge3/art_arrow_*.json   화살촉 검(전설, 22칸). 빈 틀 원본은 forge3/src/arrow_blank_2048.jpg\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
