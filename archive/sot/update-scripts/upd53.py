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
rep('버전 1.46 · 최종 수정 2026-11-29','버전 1.47 · 최종 수정 2026-11-29')
a='<tr><th>날짜</th><th>결정</th><th>이유</th></tr>'
i=s.index('<h5 id="helm-legend-final">')
blk='''<h5 id="helm-legend-facefit">전설 투구: 병사 얼굴형에 맞게 아랫부분 자르기 <span class="tag ok">확정 2026-11-29</span></h5>
  <p><img src="'''+jpg(F+'helm_face_fit_compare.jpg',1500,84)+'''" alt="왼쪽 자르기 전, 가운데 앞 막대 34, 오른쪽 40" style="max-width:62%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(F+'helm_face_fit_forge.jpg',1200,84)+'''" alt="세공 화면 병사: 사파이어, 루비, 공격" style="max-width:36%;border-radius:8px;vertical-align:top"></p>
  <ul>
    <li><strong>왜:</strong> 볼판 끝·앞 막대 아래·턱 쪽 까만 조각이 둥근 얼굴보다 아래로 삐져나와 얼굴형과 안 맞음.</li>
    <li><strong>어떻게(helm/legend/clip_helm_to_face.py):</strong> 병사 자료에서 이마 띠 아래만, 병사 머리 윤곽 + 여유(앞 2px, 뒤 7px) 밖은 잘라냄. 턱 쪽 투구 안 어둠 조각은 투명. 앞 막대(볼판·금테 제외)는 띠 아래 34px에서 끝냄. 4배로 키워 매끈한 곡선으로 자르고 잘린 곳에 어두운 윤곽 + 금 줄. 자르기 전 자료는 wear_helm_legend_raw.json.</li>
    <li><code>python3 ../clip_helm_to_face.py wear_helm_legend_raw.json wear_helm_legend.json 2 7 -197 34</code> — 다른 투구도 병사 자료를 만든 뒤 같은 단계를 거침.</li>
  </ul>
  '''
s=s[:i]+blk+s[i:]
rep(a,a+'''
    <tr><td>2026-11-29</td><td>투구 아랫부분은 <strong>병사 얼굴형(둥근 머리 윤곽)에 맞춰 자름</strong>. 앞 막대는 눈 아래에서 끝남</td><td>얼굴보다 삐져나온 볼판 끝·턱 쪽 조각이 어색함</td></tr>''')
C='/tmp/bundle/code'
shutil.copy('/home/claude/helm/legend/clip_helm_to_face.py',C+'/helm/legend/')
for f in ['wear_helm_legend.json','wear_helm_legend_raw.json','helm_face_fit_compare.jpg','helm_face_fit_forge.jpg']: shutil.copy(F+f,C+'/helm/legend/final/')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
