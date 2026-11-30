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
rep('버전 1.38 · 최종 수정 2026-11-29','버전 1.39 · 최종 수정 2026-11-29')
i=s.index('<h3>검 8종 최종 실루엣'); j=s.index('<h3',i+10)
blk='''<h3 id="armor-final-lineup-sec">갑옷 4종 최종본 (빈 띠) <span class="tag ok">4 / 4 확정 2026-11-29</span></h3>
  <p>등급마다 한 벌씩, 정면과 옆모습(둘 다 보석이 아직 안 들어간 빈 띠)을 한 컷에 놓은 기준 그림. 왼쪽 일반 → 오른쪽 전설. <strong>이 네 벌이 갑옷 첫 세트의 최종본</strong>이고 세공 화면·병사 착용도 이 그림으로 만든다. 갑옷이 바뀌거나 늘면 armor/final_lineup.py 의 AR 목록을 고치고 다시 실행해 이 그림과 표를 갱신한다.</p>
  <figure style="margin:12px 0"><img id="armor-final-lineup" src="'''+jpg(A+'pixbypix-4-armors-final-lineup.jpg',2400,88)+'''" alt="갑옷 4종 한 줄: 누비 천(일반), 가죽(희귀), 은빛 판금(영웅), 금장 판금(전설), 각각 정면과 옆모습" style="max-width:100%;border-radius:8px"><figcaption style="font-size:13px;opacity:.75">2026-11-29 기준. 네 벌 모두 정면·옆모습 확정.</figcaption></figure>
  <table>
    <tr><th>순서</th><th>갑옷</th><th>등급</th><th>허리띠 보석 칸</th><th>재질 · 장식</th><th>그림 (정면 / 옆모습)</th></tr>
    <tr><td>1</td><td>누비 천 갑옷</td><td>일반</td><td>4</td><td>베이지 누빔 천, 밝은 갈색 가죽 테두리, 금 없음</td><td>cloth_belt_blank_2048.jpg / cloth_side_belt_blank_2048.jpg</td></tr>
    <tr><td>2</td><td>가죽 갑옷</td><td>희귀</td><td>5</td><td>안장 갈색 굳힌 가죽, 리벳, 희귀 검 손잡이식 강철 장식, 가는 금 줄 (코드로 밝게)</td><td>leather_rare_belt_blank_lift_2048.jpg / leather_rare_side_belt_blank_lift_2048.png</td></tr>
    <tr><td>3</td><td>은빛 판금 갑옷</td><td>영웅</td><td>6</td><td>흰 은빛 판금, 금 목깃, 금 마개</td><td>epic_plate_belt_blank_2048.jpg / epic_side_belt_blank_2048.jpg</td></tr>
    <tr><td>4</td><td>금장 판금 갑옷</td><td>전설</td><td>7</td><td>남색 판 + 금 덩굴 무늬, 날개·왕관 장식, 전부 금</td><td>legend_belt_blank_2048.jpg / legend_side_blank_2048.jpg</td></tr>
  </table>
  <p>공통 규칙: 보석은 허리띠 아래 띠에만(몸을 한 바퀴 두르는 띠, 검 날처럼 보석 색이 띠를 채움). 위 띠 = 재질 + 등급 장식. 옆모습 팔 구멍은 둥글게, 네 벌 같은 높이·크기. 보관(레거시): 희귀 비늘 갑옷.</p>
  '''
s=s[:j]+blk+s[j:]
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-29</td><td><strong>갑옷 4종 최종본 확정</strong>(천 · 가죽 · 은빛 판금 · 금장 판금, 정면 + 옆모습 한 컷)</td><td>등급별 한 벌씩 완성, 다음은 투구</td></tr>''')
C='/tmp/bundle/code'
for f in ['final_lineup.py','pixbypix-4-armors-final-lineup.jpg']: shutil.copy(A+f,C+'/armor/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
