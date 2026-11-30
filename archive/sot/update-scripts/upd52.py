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
rep('버전 1.45 · 최종 수정 2026-11-29','버전 1.46 · 최종 수정 2026-11-29')
rep('<span class="tag ok">옆모습 확정 2026-11-29</span> <span class="tag wip">정면 맞추는 중</span></h5>','<span class="tag ok">옆모습 확정 · 세공 화면·병사 반영 2026-11-29</span></h5>')
rep('<li><strong>정면:</strong> 볼판을 같은 비율(62%, 바깥 가장자리 고정, 안쪽 가장자리를 바깥으로)로 코드로 줄인 그림(front_narrow.jpg) → Leonardo 정리 → 업스케일 예정.</li>','''<li><strong>정면은 그대로 두기로 함</strong>(볼판 폭 유지, front_up.jpg). 코드로 줄인 정면(front_narrow.jpg)은 쓰지 않음.</li>
    <li><strong>정면 얼굴 구멍 = 투명</strong>(세공 화면에서 뒤 배경이 보임): 두 볼판 사이에서 짙은 남색(투구 안 어둠)만 잡아 배경과 합치고 매끈하게(닫기·열기·흐림) → front_prep_open.png로 틀 다시 만듦. 턱 아래 울퉁불퉁하던 어둠 가장자리도 같이 사라짐.</li>
    <li><strong>병사:</strong> 옆모습 v2(side_v2_up.jpg)로 볼판 회색·얼굴 구멍을 다시 잡아 병사 자료를 다시 만듦(크기 0.278 고정, 차양 앞 끝 x 88, 얼굴 구멍 윗변 y -197).<br><img src="'''+jpg(F+'pixbypix-helm-legend-forge.jpg',1900,82)+'''" alt="세공 화면(얼굴 구멍 투명)과 병사(옆모습 v2): 빈, 루비, 에메랄드, 사파이어, 섞기" style="max-width:100%;border-radius:8px"></li>''')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-29</td><td>전설 투구 <strong>정면은 볼판 폭 그대로</strong>, 세공 화면에서 <strong>얼굴 구멍은 투명</strong>. 병사는 옆모습 v2</td><td>정면은 지금 비율이 보기 좋음. 까만 구멍과 울퉁불퉁한 가장자리 대신 깔끔하게</td></tr>''')
C='/tmp/bundle/code'
for f in ['front_prep_open.png','front_prep_open_regions.png','v2_grey.jpg','v2_prep_regions.png','v2_opening.png','art_helm_legend_plate.json','wear_helm_legend.json','pixbypix-helm-legend-forge.jpg']: shutil.copy(F+f,C+'/helm/legend/final/')
for f in ['build.py','tpl.html']: shutil.copy('/home/claude/forge2/'+f,C+'/forge2/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
