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
rep('버전 1.14 · 최종 수정 2026-11-28','버전 1.15 · 최종 수정 2026-11-28')
blk='''<p><strong>가슴판의 날개 돋을새김 (코드로 그림) · 지금 세공 화면에 들어 있는 판</strong> <span class="tag wip">검토중 2026-11-28</span></p>
  <p>'''+IMG(jpg(A+'legend_wings_blank_2048.png',900,90,box=(380,400,1670,1700)),'가슴판에 날개 돋을새김을 넣은 전설 갑옷 빈 틀(코드로 그림)','27%')+' '+IMG(jpg(A+'pixbypix-legend-wings-forge-6-scenes.jpg',1800,84),'날개 판의 세공 화면: 빈 틀, 루비 일반, 에메랄드 희귀, 사파이어 영웅, 루비 전설, 섞은 전설','54%')+' '+IMG(jpg(A+'legend_wings_leonardo_fail_screenshot.png',600,86,box=(60,850,1120,1900)),'Leonardo 로 시도한 결과(실패): 흰 입체 날개가 갑옷 밖으로 튀어나옴','17%')+'''</p>
  <ul>
    <li>까닭(사용자): 전설 갑옷은 가슴판 안에 무늬가 없어 비늘·누비에 비해 밋밋함. 가는 선은 보석 밑에서 안 보임 → <strong>그림자가 있는 덩어리 무늬</strong>가 필요</li>
    <li>무늬: <strong>가운데 아래에서 위·바깥으로 펼쳐지는 날개 한 쌍</strong>(전설의 말투와 같음). 깃털이 크고 적어 영웅의 비늘과 헷갈리지 않음</li>
    <li>Leonardo 에 말로 시킴 → <strong>실패</strong>: "emboss into the plate, KEEP everything"이라고 써도 흰 입체 날개를 갑옷 위에 얹어 밖으로 튀어나오고 어깨 띠를 덮음(셋째 그림)</li>
    <li>그래서 <strong>코드로 판 안에만 그림</strong>: <code>cd armor; python3 make_legend_wings.py legend_blank_2048.jpg legend_prep_regions.png legend_wings_blank_2048.png 1.6</code> (깃 = 길쭉한 잎 모양, 세 줄 7·6·5개, 각도 12~100도, 끝이 밝고 아래 가장자리가 어두움, 깃 밑에 부드러운 그림자, 가는 금 선 안쪽에만. 세기 1.6). 크기·윤곽·테두리는 그대로라 다시 받을 때의 크기 문제가 없음</li>
    <li>세공 화면: <code>python3 make_plate_regions.py legend_wings_blank_2048.png legend_wings_prep.png</code> → <code>import_weapon.py ... --out art_legend_wings_hd.json</code> → <code>plate_material.py art_legend_wings_hd.json armor_chibi_4tiers_clean_2048.jpg art_legend_wings_plate.json</code> (인자는 위와 같음). forge2/build.py 의 기본값이 이 판(무늬 없는 판은 <code>LEGEND_ART=/home/claude/armor/art_legend_plate.json</code>)</li>
    <li>밑무늬 세기: 전설 갑옷만 <strong>.60, .55, .48, .38</strong>(일반~전설 보석. 다른 갑옷은 .50, .42, .30, .16). 환경 변수 LEGEND_RELIEF. 일반 보석에서는 깃이 또렷이 비치고, 등급이 오를수록 보석의 깎인 면이 앞에 나옴</li>
    <li>병사가 입는 옆모습 조각(임시)에는 아직 날개 무늬가 없음</li>
    <li>정할 것: 코드로 그린 깃을 그대로 쓸지, 이 그림을 붙여 Leonardo 로 다듬을지(다듬으면 크기가 다시 달라질 수 있음)</li>
  </ul>
  '''+PR('가슴판에 날개 새기기, Leonardo (실패한 것. 기록용)',ns['LEGEND_WINGS_FAIL'])+'''
  <h4 id="forge-mobile">'''
rep('<h4 id="forge-mobile">',blk)
rep('파일 크기 15.9 MiB 로 한도(16 MiB)에 거의 닿음 → <strong>갑옷이나 검을 더 넣으면 그림 자료를 페이지 밖 파일로 빼야 함</strong></li>','처음에는 한 파일(15.9 MiB)로 올렸으나 날개 판을 넣으며 한도(16 MiB)를 넘어, <strong>올리는 판은 두 파일로 나눔</strong>: forge2/build.py 가 forge2/forge_pub/index.html(790 KB) + frames.js(틀 그림 자료, 15.6 MB)를 같이 만듦. 내용은 한 파일 판(pixbypix-forge.html)과 같음. 확인: <code>python3 shoot_legend.py /tmp/out file:///home/claude/forge2/forge_pub/index.html</code></li>')
rep('다시 받을 때는 바로잡은 그림 자체를 붙이면 옮기지 않음(14절)</li>','다시 받을 때는 바로잡은 그림 자체를 붙이면 옮기지 않음(14절)</li>\n    <li><strong>판 안의 무늬를 말로 시키면 입체 장식이 되어 틀 밖으로 나옴</strong>("emboss into the plate"라고 써도 날개를 갑옷 위에 얹음) → 판 안의 무늬는 코드로 그림(15절)</li>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>전설 갑옷의 가슴판에 날개 돋을새김을 넣음(코드로 그림).</strong> 전설 갑옷만 밑무늬를 더 진하게 비침. 올리는 세공 화면은 두 파일로 나눔 (검토중)</td><td>무늬가 없어 다른 갑옷보다 밋밋했음. Leonardo 는 날개를 틀 밖으로 튀어나오게 그림</td></tr>''')
C='/tmp/bundle/code'
for f in ['legend_wings_blank_2048.png','art_legend_wings_hd.json','art_legend_wings_plate.json','make_legend_wings.py','pixbypix-legend-wings-forge-6-scenes.jpg','legend_wings_leonardo_fail_screenshot.png']: shutil.copy(A+f,C+'/armor/')
for f in ['build.py','shoot_legend.py','shoot_legend_quick.py']: shutil.copy(F2+f,C+'/forge2/')
add='''armor/make_legend_wings.py  전설 갑옷의 가슴판 안에 날개 돋을새김을 코드로 그림. 결과 armor/legend_wings_blank_2048.png, 틀 art_legend_wings_hd.json / _plate.json (세공 화면의 기본)
forge2/build.py (2026-11-28 여섯째)  전설 갑옷: LEGEND_ART, LEGEND_RELIEF. 올리는 판 forge_pub/index.html + frames.js 를 같이 만듦
forge2/shoot_legend_quick.py  전설 갑옷 여섯 장면만 찍어 한 장으로
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'make_legend_wings' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('forge2/shoot_legend.py    전설 갑옷 여섯 장면(1920)과 휴대폰 가로·세로에서 터치로 끼우기를 확인\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
