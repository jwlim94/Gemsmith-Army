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
F='/home/claude/helm/legend/final/'
rep('버전 1.44 · 최종 수정 2026-11-29','버전 1.45 · 최종 수정 2026-11-29')
i=s.index('<h5 id="helm-legend-final">')
blk='''<h5 id="helm-legend-side-v2">전설 투구 옆모습 v2: 볼판 가늘게 + 뒤통수 넓게 <span class="tag ok">옆모습 확정 2026-11-29</span> <span class="tag wip">정면 맞추는 중</span></h5>
  <p><img src="'''+jpg(F+'side_v2_up.jpg',700,90,box=(640,400,1300,1320))+'''" alt="전설 투구 옆모습 v2" style="max-width:24%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(F+'helm_narrow_preview.jpg',1400,84)+'''" alt="병사 착샷: 이전, v2 사파이어, v2 공격, v2 루비" style="max-width:72%;border-radius:8px;vertical-align:top"></p>
  <ul>
    <li><strong>왜:</strong> 병사에 씌우니 볼판이 입·턱까지 덮어 마스크처럼 답답함("투구가 답답해 보임"). 볼판·목 가리개를 다 떼면 너무 비어 보임 → 볼판만 가늘게, 뒤통수는 더 감싸게.</li>
    <li><strong>방법:</strong> Leonardo에 "가늘게"는 안 먹힘(거의 그대로, 두 가지를 한 번에 시키면 하나만 함) → <strong>코드로 먼저 모양을 잡고 Leonardo로 깔끔하게 다시 그리기</strong>. ① 볼판 앞 가장자리를 뒤로 당겨 폭 62%(뒤 가장자리 고정, 빈 곳은 투구 안 어둠) ② 돔 뒤쪽(중간)부터 이마 띠·목 가리개까지 뒷선을 한 줄로 최대 55px 뒤로(위는 서서히, 맨 아래는 살짝 둥글게; 목 가리개만 늘리면 윗선과 어긋남) ③ 정리 프롬프트 → 업스케일.</li>
    <li><strong>원본:</strong> helm/legend/final/side_v2_up.jpg (업스케일). 병사 자료는 정면 다시 맞춘 뒤 이 그림으로 다시 만듦.</li>
    <li><strong>정면:</strong> 볼판을 같은 비율(62%, 바깥 가장자리 고정, 안쪽 가장자리를 바깥으로)로 코드로 줄인 그림(front_narrow.jpg) → Leonardo 정리 → 업스케일 예정.</li>
  </ul>
  '''+PR('옆모습 정리 (붙이기: 코드로 볼판 줄이고 뒤 늘린 옆모습)',ns['HELM_LEGEND_SIDE_NARROW_CLEAN'])
s=s[:i]+blk+s[i:]
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-29</td><td><strong>전설 투구 옆모습 v2 확정</strong>: 볼판 폭 62%, 뒤통수 쪽 넓게. 정면도 같은 비율로 맞춤(진행 중)</td><td>병사 얼굴이 마스크처럼 가려 답답함. 다 떼면 비어 보여서 중간</td></tr>''')
C='/tmp/bundle/code'
for f in ['side_v2_up.jpg','side_narrow_back.jpg','front_narrow.jpg','helm_narrow_preview.jpg','helm_cover_levels.jpg']: shutil.copy(F+f,C+'/helm/legend/final/')
shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
