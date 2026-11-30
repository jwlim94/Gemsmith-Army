import re, base64, io, os, shutil, zipfile, html, sys
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); E_=html.escape; A='/home/claude/armor/'; R='/home/claude/rig/'; F2='/home/claude/forge2/'
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB')
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(old,new):
    global s
    assert s.count(old)==1,(old[:60],s.count(old)); s=s.replace(old,new)
IMG=lambda src,alt,w='100%':'<img src="'+src+'" alt="'+alt+'" style="max-width:'+w+';border-radius:8px;vertical-align:top">'
NOTE=lambda x:'<p style="border-left:4px solid #e0a030;padding:6px 10px;background:rgba(224,160,48,.12);font-size:14px"><strong>갱신 2026-11-28:</strong> '+x+'</p>'
rep('버전 1.11 · 최종 수정 2026-11-28','버전 1.12 · 최종 수정 2026-11-28')
rep('<h4 id="armor-thickness">10. 갑옷을 입어도 몸 두께는 그대로 <span class="tag ok">확정 2026-11-28</span></h4>','<h4 id="armor-thickness">10. 갑옷을 입어도 몸 두께는 그대로 <span class="tag ok">확정 2026-11-28</span></h4>\n  '+NOTE('폭만 맞추던 것을 <strong>윤곽 전체를 기본 몸통에 맞추는 것</strong>으로 넓힘 → <a href="#armor-silhouette">13</a>. 두께가 같다는 결과는 그대로.'))
blk='''<h4 id="armor-silhouette">13. 갑옷 조각의 윤곽을 기본 몸통에 맞춤 <span class="tag wip">검토중</span></h4>
  <p>'''+IMG(jpg(A+'pixbypix-armor-silhouette-fit.jpg',1900,88),'병사 다섯: 기본 병사, 천 갑옷 맞추기 전(등이 튀어나옴)과 뒤, 비늘 갑옷 맞추기 전과 뒤')+'''</p>
  <ul>
    <li>사용자: "천 갑옷은 왜 등이 튀어나와 있나." 원인: Leonardo 가 그린 옆모습 조각은 갑옷마다 윤곽이 다름. 천 갑옷은 위쪽 등이 좁고 가운데가 부풀어 혹처럼 보였고, 팔 구멍 자리를 바로잡으며 등 쪽을 늘인 것도 겹침. 폭(10절)만 맞춰서는 모양이 안 맞음</li>
    <li><strong>규칙: 갑옷 조각의 윤곽을 기본 몸통의 윤곽과 같게 만든다.</strong> 조각을 기본 몸통의 높이에 맞춘 뒤, 줄마다 조각의 왼쪽 끝과 오른쪽 끝을 기본 몸통의 그 줄의 왼쪽 끝과 오른쪽 끝에 맞춰 가로로만 옮김(끝의 위치는 높이의 3.5%만큼 위아래로 고르게 편 값). 조각은 기본 몸통과 <strong>같은 자리</strong>에 놓음(기준점도 기본 몸통의 것). 어떤 갑옷을 입어도 병사의 몸매가 같음</li>
    <li>팔 구멍은 그 결과 팔 회전축 근처에 옴: 재 본 값 = 비늘 갑옷 가로 −0.1 · 세로 +3.5, 천 갑옷 가로 −0.6 · 세로 −2.6(조립 px). 구멍 반지름이 20쯤이라 눈에 안 띔. 구멍의 가로 자리 바로잡기(11절)는 그 앞 단계로 그대로 둠</li>
    <li>코드: rig/armor_side_assemble.py 의 SILFIT(기본 1 = 맞춤, 0 = 예전처럼 팔 구멍을 팔 회전축에 맞춰 놓음). 판을 찾고 색을 옮기는 계산은 맞춘 뒤의 조각으로 하므로 그대로 맞음. 비교 그림: <code>python3 rig/armor_silhouette_check.py out.jpg armor/cloth_side_blank_2048.jpg armor/scale_chibi_side_blank_2048.jpg</code></li>
    <li>치르는 값: 조각이 줄마다 조금씩 늘거나 줄어 무늬가 살짝 눌림(이 크기에서는 안 보임). 허리띠의 매듭이나 버클처럼 윤곽 밖으로 튀어나오게 그린 것도 윤곽 안으로 들어옴. 어깨나 아랫단으로 윤곽 자체를 다르게 하려는 갑옷(전설)은 이 규칙을 끄거나 그 부분을 따로 붙여야 함</li>
  </ul>
  '''
rep('<h4>배운 것 (Leonardo)</h4>',blk+'<h4>배운 것 (Leonardo)</h4>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td>갑옷 조각의 윤곽을 기본 몸통의 윤곽에 맞춰 끼움(검토중). 조각은 기본 몸통과 같은 자리에 놓음</td><td>천 갑옷의 등이 튀어나와 보였음(사용자). 받아 온 조각마다 윤곽이 달라 몸매가 갑옷마다 달라짐</td></tr>''')
C='/tmp/bundle/code'
for f in ['wear_cloth.json','wear_scale.json','pixbypix-armor-silhouette-fit.jpg','pixbypix-forge-troop.jpg']: shutil.copy(A+f,C+'/armor/')
for f in ['armor_side_assemble.py','armor_silhouette_check.py']: shutil.copy(R+f,C+'/rig/')
add='''rig/armor_silhouette_check.py  갑옷 조각의 윤곽을 기본 몸통에 맞추기 전과 뒤를 비교(SILFIT, rig/armor_side_assemble.py)
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'armor_silhouette_check' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('rig/export_rig.py          세공 화면의 움직이는 병사용 자료(armor/rig_soldier.json): 병사의 부품 그림과 기준점, 팔 길이, 기본 검\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
