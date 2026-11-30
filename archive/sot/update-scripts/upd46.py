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
H='/home/claude/helm/'
rep('버전 1.39 · 최종 수정 2026-11-29','버전 1.40 · 최종 수정 2026-11-29')
i=s.index('<h3 id="armor-final-lineup-sec">'); j=s.index('<h3',i+10)
blk='''<h3 id="helm-sec">투구 <span class="tag ok">일반 확정 2026-11-29</span></h3>
  <p><strong>규칙 (갑옷과 한 세트):</strong> 재질 사다리와 색을 갑옷과 맞춤 (천 → 가죽 → 은빛 판금 → 남색 금장). 보석은 <strong>챙 바로 위, 투구를 한 바퀴 두르는 머리띠</strong>에만 (갑옷 = 몸을 두르는 띠, 투구 = 머리를 두르는 띠). 챙·돔 = 재질, 꼭대기 = 등급 장식(천은 없음). 칸 수는 갑옷보다 하나씩 적게: 일반 3 · 희귀 4 · 영웅 5 · 전설 6. 머리띠는 얇아도 됨: 투구 보석은 병사에서 크게 보여줄 것이 아니고(주인공은 갑옷 허리띠), 세공 화면에서는 정면이 커서 잘 보임.</p>
  <p><strong>옆모습:</strong> 앞뒤가 같은(대칭) 투구는 정면 한 장을 병사 옆모습으로도 씀. 앞 장식, 앞쪽만 긴 챙, 한쪽을 보는 날개처럼 앞뒤가 다른 투구부터 옆모습을 따로 받음.</p>
  <h5 id="helm-cloth-final">일반 누비 천 투구 (정면 = 옆모습) <span class="tag ok">확정 2026-11-29</span></h5>
  <p><img src="'''+jpg(H+'helm_cloth_blank_2048.jpg',700,90,box=(150,420,1900,1560))+'''" alt="누비 천 투구 빈 머리띠" style="max-width:30%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(H+'pixbypix-helm-cloth-forge.jpg',1800,84)+'''" alt="세공 화면과 병사: 빈 띠, 루비 일반, 루비 희귀(빛), 사파이어 전설, 등급 섞기" style="max-width:68%;border-radius:8px;vertical-align:top"></p>
  <ul>
    <li><strong>원본:</strong> helm/helm_cloth_blank_2048.jpg (업스케일). 베이지 누빔 돔, 밝은 갈색 가죽 챙(바느질), 회색 빈 머리띠 + 위 가죽 테. 꼭대기 장식 없음. 띠를 1.5배로 두껍게 고치는 안은 쓰지 않기로 함</li>
    <li><strong>세공 화면:</strong> "누비 천 투구 · 일반", 머리띠 3칸. 고르는 줄 맨 끝</li>
    <li><code>cd helm; SMAX=80 VMIN=85 python3 ../armor/make_blank_belt_regions.py helm_cloth_blank_2048.jpg helm_cloth_prep.png</code> (띠 양 끝이 어두워 기준을 넓힘) → <code>forge3/import_weapon.py --blank helm_cloth_prep.png --regions helm_cloth_prep_regions.png --grid '[["blade",3,1,0]]' --height 1031 --out art_helm_cloth_hd.json</code> → <code>armor/plate_material.py art_helm_cloth_hd.json armor_chibi_4tiers_clean_2048.jpg art_helm_cloth_plate.json --strip 4.5</code></li>
    <li><strong>병사:</strong> helm/export_helm_wear.py — 정면 그림을 오려 병사 회색 투구 자리(아래 가운데 기준)에 폭 196으로 놓고, 머리띠 픽셀마다 세공 화면 머리띠의 어느 자리 색을 쓸지 적음(오른쪽 끝 = 앞 = 세공 화면 왼쪽 칸). 빈 띠 회색은 갑옷과 같은 표준 회색. <code>python3 export_helm_wear.py art_helm_cloth_plate.json helm_cloth_prep.png helm_cloth_prep_regions.png wear_helm_cloth.json</code></li>
    <li><strong>세공 화면 코드:</strong> 병사 자료에 kind='helm' 이면 wornHelm(마지막으로 고른 투구)으로, 병사 머리에 회색 기본 투구 대신 그려짐. 검·갑옷·투구를 각각 마지막 고른 것으로 유지</li>
  </ul>
  '''+PR('천 투구 정면 (붙이기: 병사 회색 투구 + 누비 천 갑옷 정면)',ns['HELM_CLOTH_FRONT'])+'\n  '
s=s[:j]+blk+s[j:]
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-29</td><td><strong>투구 규칙:</strong> 보석은 머리띠(챙 위 한 바퀴), 갑옷과 같은 재질 사다리·색, 칸 3/4/5/6, 대칭 투구는 정면 한 장으로 옆모습 대신. <strong>일반 누비 천 투구 확정</strong>(세공 화면 3칸, 병사 착용)</td><td>갑옷과 같은 규칙이라 세트로 읽히고 코드 재사용. 챙은 옆에서 가는 선, 볏은 정면에서 칸 나누기 어려움</td></tr>''')
C='/tmp/bundle/code'; os.makedirs(C+'/helm',exist_ok=True)
for f in ['helm_cloth_blank_2048.jpg','helm_cloth_prep_regions.png','art_helm_cloth_hd.json','art_helm_cloth_plate.json','wear_helm_cloth.json','export_helm_wear.py','pixbypix-helm-cloth-forge.jpg']: shutil.copy(H+f,C+'/helm/')
for f in ['build.py','tpl.html']: shutil.copy('/home/claude/forge2/'+f,C+'/forge2/')
shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
