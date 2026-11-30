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
ns={}; exec(open('/tmp/sotwork/prompts8.py',encoding='utf-8').read(),ns)
rep('버전 1.19 · 최종 수정 2026-11-28','버전 1.20 · 최종 수정 2026-11-28')
anchor='<li>만드는 순서는 아래와 같음(make_belt_regions'
rep(anchor,'''<li><strong>빈 틀 2 (현재)</strong>: 보석을 안 끼운 허리띠 = <strong>무광 연회색</strong>(깎인 면 선만 옅게. 흰 보석처럼 보이지 않게). 1의 "색만 뺀 유리"는 흰 보석처럼 보여서 바꿈. make_belt_matte_blank.py 로 만들어 세공 화면 빈 틀(legend_belt_prep.png)의 보석 자리에 덮음<br>
      <strong>육각 판 양 끝:</strong> 루비 그림에서 잡은 보석 자리가 뾰족한 양 끝을 빼먹고 있었음(사용자 지적) → make_belt_regions.py 가 가운데 토막을 금 테 안쪽까지 자라게 하고 그 볼록 껍질로 채움(양 끝까지). 보석 자리 = 갑옷 넓이의 6.8%<br>
      Leonardo 에 빈 틀을 말로 시키면 흰 보석처럼 반짝이고 양 끝이 다시 빔 → 코드로 칠한 무광 그림을 붙여 다듬게 함(아래 프롬프트). 안 되면 코드 그림을 그대로 씀<br>
      <img src="'''+jpg(A+'pixbypix-legend-belt-empty-forge.jpg',700)+'''" alt="세공 화면의 빈 허리띠(무광 회색, 육각 판 양 끝까지)" style="max-width:30%;border-radius:8px"> <img src="'''+jpg(A+'pixbypix-legend-belt-blank-reference-1024.png',600,88,box=(200,560,830,800))+'''" alt="Leonardo 에 붙이는 빈 틀 참고 그림(허리띠 부분)" style="max-width:40%;border-radius:8px"></li>
    <details><summary>프롬프트: 빈 틀(무광 회색 빈 자리)을 다듬기</summary><pre style="white-space:pre-wrap">'''+E_(ns['LEGEND_BLANK_FROM_MATTE'])+'''</pre></details>
    '''+anchor)
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td>빈 허리띠 = 무광 연회색(흰 유리 X). 육각 판 보석 자리는 뾰족한 양 끝까지. 갑옷마다 "루비판 + 빈판" 두 장을 준비(검과 같음)</td><td>보석을 안 끼운 상태가 흰 보석처럼 보였고, 육각 판 양 끝이 비어 있었음</td></tr>''')
C='/tmp/bundle/code'
for f in ['make_belt_regions.py','make_belt_matte_blank.py','legend_belt_prep.png','legend_belt_prep_regions.png','legend_belt_blank_matte_2048.png','pixbypix-legend-belt-blank-reference-1024.png','pixbypix-legend-belt-empty-forge.jpg','art_legend_belt_hd.json','art_legend_belt_plate.json','wear_legend.json']: shutil.copy(A+f,C+'/armor/')
shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok',len(files))
