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
H='/home/claude/helm/'; L=H+'legend/'
rep('버전 1.42 · 최종 수정 2026-11-29','버전 1.43 · 최종 수정 2026-11-29')
rep('<h5 id="helm-legend-front-final">전설 투구 (금장 판금 세트) <span class="tag ok">정면 확정 2026-11-29</span> <span class="tag wip">옆모습 업스케일 대기</span></h5>','<h5 id="helm-legend-front-final">전설 투구 (금장 판금 세트) <span class="tag ok">정면·옆모습 확정 2026-11-29</span></h5>')
a='<li><strong>옆모습:</strong> helm/legend/helm_legend_side_v1_tight.jpg'
rep(a,'''<li><strong>옆모습 최종 (2026-11-29):</strong> helm/legend/helm_legend_side_final.jpg — 코드로 오므리고 짧게 한 옆모습을 Leonardo로 다시 깔끔하게 그리면서 볏을 3/4로 낮춤 → 업스케일(helm_legend_side_up.jpg) → 앞모습과 비교하니 이마 띠 위 돔이 1.5배 높아서 <strong>이마 띠(y985) 위쪽(돔 + 볏)만 코드로 72%로 누름</strong>(squash_top.py). 금 동그라미·아래 끝을 맞추면 앞모습과 돔 높이가 맞음.<br><img src="'''+jpg(L+'helm_legend_side_final.jpg',700,90,box=(640,380,1400,1400))+'''" alt="전설 투구 옆모습 최종" style="max-width:26%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(L+'front_side_check2.jpg',900,86)+'''" alt="앞모습과 옆모습을 금 동그라미·아래 끝에 맞춘 비교" style="max-width:46%;border-radius:8px;vertical-align:top"></li>
    <li><span class="tag idea">대체됨</span> 옆모습 중간본: helm/legend/helm_legend_side_v1_tight.jpg''')
rep('<li><strong>남은 일:</strong> 옆모습 업스케일 → 볏 낮추기 → 볼판 회색을','<li><strong>남은 일:</strong> 볼판 회색을')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-29</td><td><strong>전설 투구 옆모습 확정</strong>(볏 3/4, 이마 띠 위 72%로 눌러 앞모습과 돔 높이 맞춤)</td><td>세공 화면은 앞모습, 병사는 옆모습이라 둘이 같은 투구로 보여야 함</td></tr>''')
ns['HELM_LEGEND_SIDE_CLEAN']="""Keep this helmet exactly as it is: the same shape, size, position, colours, the navy dome with gold filigree, the gold disc, the brow plate, the plain grey cheek plate, the short navy neck guard with its gold filigree, all the gold edges, the small gold wing, and the dark blue background.
Change ONLY the white plume: make it SHORTER, about three quarters of its current height, so it rises less above the dome. Keep the same white feathers sweeping back.
Also clean up the drawing: every outline and gold edge smooth and continuous, the background one even dark blue.
No gems, no glow. No text, no letters, no labels."""
i=s.index('<h5 id="helm-legend-front-final">'); j=s.index('<details>',i)
s=s[:j]+PR('옆모습 다시 깔끔하게 + 볏 3/4 (붙이기: 코드로 다듬은 옆모습)',ns['HELM_LEGEND_SIDE_CLEAN'])+s[j:]
C='/tmp/bundle/code'
for f in ['helm_legend_side_up.jpg','helm_legend_side_final.jpg','squash_top.py','front_side_check2.jpg']: shutil.copy(L+f,C+'/helm/legend/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
