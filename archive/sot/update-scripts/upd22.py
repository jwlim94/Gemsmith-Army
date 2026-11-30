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
REFIT='''[붙인 그림 1장] 처음 받은 옆모습 조각을 코드로 바로잡은 것(armor/pixbypix-cloth-armor-side-refit-reference-1024.png, 만드는 코드: WID=n_short python3 rig/make_side_refit_ref.py armor/cloth_side_blank_2048.jpg out.png)

Edit this image. Do not redraw it differently. KEEP the outline shape, size and position of the vest exactly. KEEP the arm hole centred exactly where it is and at the same size. KEEP the collar, the rope belt with its knot on the right, the hem, the colours and the dark background.

CHANGE only the rendering quality. The image is slightly stretched and smeared:
- redraw the arm hole as a clean round circle at the same centre and the same size, with its rolled brown cloth trim and stitches
- redraw the quilted light-grey cloth with clean, even diamond stitching all the way around, front and back
- clean, smooth, thick dark outline all around, with no pale halo outside it

The quilted cloth stays flat LIGHT GREY, matte and pale: an empty blank surface, no gem, no colour, no shine. No metal. One piece only. No text, no labels.'''
rep('버전 1.12 · 최종 수정 2026-11-28','버전 1.13 · 최종 수정 2026-11-28')
blk='''<h4 id="armor-side-recheck">14. 받아 온 옆모습 조각을 재고, 많이 어긋나면 다시 받기 · 천 갑옷 옆모습 둘째 판 <span class="tag ok">확정 2026-11-28</span></h4>
  <p>'''+IMG(jpg(A+'cloth_side_blank_2048_v2.jpg',800,88,box=(500,360,1500,1560)),'일반 누비 천 갑옷의 옆모습 빈 조각, 둘째 판(지금의 원본)','26%')+' '+IMG(jpg(A+'pixbypix-cloth-side-v1-vs-v2.jpg',1500,86),'천 갑옷: 처음 받은 것(코드로 바로잡음)과 다시 받은 것을 병사에 끼운 비교','72%')+'''</p>
  <ul>
    <li><strong>천 갑옷의 옆모습 조각을 다시 받음 → 이것이 원본</strong>(armor/cloth_side_blank_2048_v2.jpg). 처음 것(cloth_side_blank_2048.jpg)은 남겨 둠. 팔 구멍이 가운데에 있어 코드가 구멍을 옮기지 않아도 되고, 등 쪽 누빔이 늘어나지 않음</li>
    <li>통일은 그림이 아니라 <strong>코드가 함</strong>: 받아 온 조각이 어떤 윤곽이든 끼울 때 기본 몸통의 윤곽에 맞춤(13절). 그래서 이미 받은 조각을 통일하려고 다시 받을 필요는 없음. 다시 받는 것은 <strong>많이 어긋나 코드가 무늬를 크게 늘여야 할 때만</strong>(병사를 크게 보여 줄 화면에서 티가 남)</li>
    <li>재는 법: <code>WID=n_short python3 rig/armor_piece_measure.py &lt;옆모습 조각&gt; ...</code> → 팔 구멍의 가로 자리(기준: 폭의 47.6%), 세로 자리, 폭, 줄 폭 비율, 윤곽이 다른 넓이</li>
  </ul>
  <table>
    <tr><th>조각</th><th>팔 구멍 가로 자리 (기준 47.6%)</th><th>폭</th><th>윤곽이 다른 넓이</th><th>판단</th></tr>
    <tr><td>천, 처음 받은 것</td><td>34.7% (12.9 어긋남)</td><td>94%</td><td>8.9%</td><td>구멍을 코드로 옮겨야 했고 등 쪽이 2배 넘게 늘어남 → 다시 받음</td></tr>
    <tr><td>천, 다시 받은 것</td><td>45.4% (2.2 어긋남)</td><td>92%</td><td>5.9%</td><td>그대로 씀</td></tr>
    <tr><td>비늘</td><td>47.6% (정확)</td><td>104%</td><td>14.6%</td><td>그대로 씀(윤곽 차이는 아래 허리띠 쪽. 구멍이 맞아 늘어나는 곳이 적음)</td></tr>
  </table>
  <ul>
    <li>다시 받는 기준(지금의 어림): <strong>팔 구멍의 가로 자리가 4% 넘게 어긋나면</strong>(코드가 구멍을 옮기기 시작하는 값) 다시 받는 것을 권함. 윤곽 차이만 있는 것은 코드로 충분</li>
    <li>다시 받을 때의 참고 그림 = <strong>받아 온 조각을 코드로 바로잡은 것 자체</strong>(rig/make_side_refit_ref.py). 자리와 윤곽이 이미 맞으므로 Leonardo 는 늘어나 뭉개진 곳만 다시 그림 → 구멍을 옮기지 않음. 코드로 처음부터 그린 거친 참고 그림을 붙였을 때는 많이 다시 그리며 구멍을 옮겼음</li>
    <li>남은 흠: 다시 받은 조각의 팔 구멍 단이 조금 달걀꼴. 병사 위에서는 살색 어깨와 팔에 가려 안 보임</li>
  </ul>
  <p>'''+IMG(jpg(A+'pixbypix-cloth-armor-side-refit-reference-1024.png',700,box=(180,180,844,844)),'다시 받을 때 붙인 참고 그림: 처음 받은 조각을 코드로 바로잡은 것','26%')+'''</p>
  '''+PR('천 갑옷 옆모습 다시 받기 (쓴 것)',REFIT)
rep('<h4>배운 것 (Leonardo)</h4>',blk+'<h4>배운 것 (Leonardo)</h4>')
rep('<li>옆모습 조각에서 <strong>팔 구멍의 자리는 "KEEP exactly"라고 써도 옮겨질 수 있음</strong> → 받은 뒤 코드가 자리를 재서 바로잡음(11절)</li>','<li>옆모습 조각에서 <strong>팔 구멍의 자리는 "KEEP exactly"라고 써도 옮겨질 수 있음</strong> → 받은 뒤 코드가 자리를 재서 바로잡음(11절). 다시 받을 때는 바로잡은 그림 자체를 붙이면 옮기지 않음(14절)</li>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td><strong>천 갑옷의 옆모습 조각을 둘째 판으로 바꿈(원본).</strong> 규칙: 받아 온 조각은 코드가 재서 기본 몸통에 맞추고, 팔 구멍이 많이 어긋날 때만 다시 받음</td><td>통일은 코드가 하므로 이미 받은 것을 전부 다시 받을 필요는 없음. 천 갑옷은 구멍이 12.9% 어긋나 등 쪽이 크게 늘어났음</td></tr>''')
C='/tmp/bundle/code'
for f in ['cloth_side_blank_2048_v2.jpg','wear_cloth.json','pixbypix-cloth-armor-side-refit-reference-1024.png','pixbypix-cloth-side-v1-vs-v2.jpg','pixbypix-forge-troop.jpg']: shutil.copy(A+f,C+'/armor/')
for f in ['armor_piece_measure.py','make_side_refit_ref.py']: shutil.copy(R+f,C+'/rig/')
add='''armor/cloth_side_blank_2048_v2.jpg  일반 누비 천 갑옷의 옆모습 빈 조각, 둘째 판(지금의 원본. 처음 것은 cloth_side_blank_2048.jpg)
rig/armor_piece_measure.py  받아 온 옆모습 조각이 기본 몸통에서 얼마나 어긋났는지 잼(다시 받을지 정하는 기준)
rig/make_side_refit_ref.py  옆모습 조각을 다시 받기 위한 참고 그림(받아 온 조각을 코드로 바로잡은 것)
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'armor_piece_measure' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('rig/armor_silhouette_check.py  갑옷 조각의 윤곽을 기본 몸통에 맞추기 전과 뒤를 비교(SILFIT, rig/armor_side_assemble.py)\n'); rep(anc,anc+E_(add))
s=s.replace('<code>WID=n_short python3 rig/export_armor_wear.py armor/art_cloth_hd.json armor/cloth_side_blank_2048.jpg armor/wear_cloth.json 0</code> · (비늘은 끝의 0 대신 .23)','<code>WID=n_short python3 rig/export_armor_wear.py armor/art_cloth_hd.json armor/cloth_side_blank_2048_v2.jpg armor/wear_cloth.json 0</code> · (비늘은 끝의 0 대신 .23)')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
