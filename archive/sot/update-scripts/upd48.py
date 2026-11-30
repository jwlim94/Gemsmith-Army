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
rep('버전 1.41 · 최종 수정 2026-11-29','버전 1.42 · 최종 수정 2026-11-29')
rep('<h3 id="helm-sec">투구 <span class="tag ok">일반 확정 2026-11-29</span></h3>','<h3 id="helm-sec">투구 <span class="tag ok">스파르탄식으로 방향 전환 · 전설 정면 확정 2026-11-29</span></h3>')
rep('<p><strong>규칙 (갑옷과 한 세트):</strong> 재질 사다리와 색을 갑옷과 맞춤','<p><span class="tag legacy">레거시(아래 스파르탄식으로 대체됨)</span> <strong>규칙 (갑옷과 한 세트):</strong> 재질 사다리와 색을 갑옷과 맞춤')
rep('<h5 id="helm-cloth-final">일반 누비 천 투구 (정면 = 옆모습) <span class="tag ok">확정 2026-11-29</span></h5>','<h5 id="helm-cloth-final">일반 누비 천 투구 (정면 = 옆모습) <span class="tag legacy">레거시 2026-11-29 · 머리띠 보석이 모자 리본처럼 보여 스파르탄식으로 대체</span></h5>')
i=s.index('<h5 id="helm-cloth-final">')
blk='''<h4 id="helm-spartan">투구 새 방향: 스파르탄식 (2026-11-29)</h4>
  <ul>
    <li><strong>왜 바꿨나:</strong> 머리띠 보석은 병사 크기에서 모자 리본처럼 보여 촌스러움. 볼 가리개가 긴 로마식은 얼굴을 다 덮음. 귀덮개 + 동그란 원판은 헤드폰처럼 보임.</li>
    <li><strong>뼈대(네 등급 공통):</strong> 낮은 둥근 돔(기본 투구 높이) + 이마 판 + <strong>볼판</strong>(눈 뒤에서 턱 쪽으로 뒤로 휘어 내려옴, 눈·앞 볼은 열림) + 짧은 목 가리개 + 등급별 볏. 얼굴이 보여야 병사 캐릭터가 유지됨.</li>
    <li><strong>보석 자리 = 볼판의 회색 면</strong>(무늬 없이 평평). 앞모습은 볼판 좌우 두 개. 테두리·이마 판·금 동그라미(경첩)는 그대로 둠(전설은 금 동그라미 유지 결정).</li>
    <li><strong>칸 수 = 갑옷과 같게: 일반 4 · 희귀 5 · 영웅 6 · 전설 7</strong> (전설은 볼판 좌우 4 + 3). 너무 잘게 보이면 나중에 줄임.</li>
    <li><strong>등급:</strong> 일반 누빔 천 돔 + 천 목 가리개, 볏 없음 / 희귀 가죽 돔 + 가죽 볏 / 영웅 은빛 돔 + 흰 깃털 / 전설 남색·금 덩굴 돔 + 흰 깃털 + 작은 금 날개. 볏에 빨강 금지(루비와 헷갈림).</li>
    <li><strong>병사 크기:</strong> 얼굴째 오린 투구(병사 머리 대신 그림, hideHead)를 그림 속 병사 몸통 폭에 맞춘 뒤 <strong>90%</strong>.</li>
    <li><strong>만드는 순서(Leonardo):</strong> ① 갑옷 4종 한 컷 + 병사 참고 그림으로 병사 네 명에게 씌운 한 장 → ② 편집으로 볼판 넓히기 → ③ 한 명만 남기기 → ④ 부분 편집(지우기가 제일 잘 먹힘, "줄여"는 잘 안 먹힘) → ⑤ 병사 지우고 투구만(옆모습) → ⑥ 옆모습을 붙여 앞모습. 길이·폭 미세 조정은 코드(taper_helm.py, squash_helm.py).</li>
  </ul>
  <p><img src="'''+jpg(H+'v4/lineup_v4.jpg',900,84,box=(0,180,1024,880))+'''" alt="병사 네 명: 천, 가죽, 은빛, 전설 스파르탄식 투구" style="max-width:48%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(L+'legend_set_preview.jpg',900,82)+'''" alt="전설 갑옷·전설 검·전설 투구 병사 미리보기" style="max-width:48%;border-radius:8px;vertical-align:top"></p>
  <h5 id="helm-legend-front-final">전설 투구 (금장 판금 세트) <span class="tag ok">정면 확정 2026-11-29</span> <span class="tag">옆모습 업스케일 대기</span></h5>
  <p><img src="'''+jpg(L+'helm_legend_front_blank_up.jpg',700,90,box=(520,300,1530,1720))+'''" alt="전설 투구 정면 빈 볼판" style="max-width:30%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(L+'helm_legend_side_v1_tight.jpg',700,90,box=(330,170,720,740))+'''" alt="전설 투구 옆모습(코드로 오므리고 짧게)" style="max-width:22%;border-radius:8px;vertical-align:top"> <img src="'''+jpg(L+'legend_neck_pattern_compare.jpg',700,84)+'''" alt="목 가리개 무늬 전후(병사 90%)" style="max-width:40%;border-radius:8px;vertical-align:top"></p>
  <ul>
    <li><strong>정면:</strong> helm/legend/helm_legend_front_blank_up.jpg (업스케일 2048). 남색 돔 + 금 덩굴, 이마 판 T자 금 테, 양옆 금 동그라미, 짧고 안으로 오므린 회색 볼판 두 개, 짧은 목 가리개, 작은 금 날개 한 쌍(좁은 V) + 낮춘 흰 깃털.</li>
    <li><strong>옆모습:</strong> helm/legend/helm_legend_side_v1_tight.jpg — 투구만 남긴 그림을 코드로 띠 아래를 오므림(맨 아래 22%) + 20% 짧게 + 배경 새로 깜. 업스케일본 대기. 볏은 앞모습에 맞춰 약 3/4로 코드로 낮출 예정.</li>
    <li>목 가리개에 금 덩굴 무늬 추가(촌스럽지 않음, 병사 크기에서도 또렷). 퍼진 아래 끝은 지움.</li>
    <li><strong>남은 일:</strong> 옆모습 업스케일 → 볏 낮추기 → 볼판 회색을 표준 빈 회색(밝기 170, 채도 12)으로 → 7칸 나누기 → 세공 화면·병사 연결.</li>
  </ul>
  '''+PR('네 등급 스파르탄식 한 장 (붙이기: 갑옷 4종 한 컷 + 병사 참고)',ns['HELM4_SPARTAN_LINEUP'])+PR('볼판 넓히기 (뒤쪽으로) + 경첩 지우기 + 천 목 가리개',ns['HELM4_WIDEN_CHEEK'])+PR('전설만 남기기',ns['HELM_LEGEND_ISOLATE'])+PR('목 가리개 퍼진 끝 지우기',ns['HELM_LEGEND_NECK_RIM'])+PR('목 가리개 금 무늬',ns['HELM_LEGEND_NECK_FILIGREE'])+PR('병사 지우고 투구만 (옆모습)',ns['HELM_LEGEND_ONLY_SIDE'])+PR('앞모습',ns['HELM_LEGEND_FRONT'])+PR('앞모습 볏·날개를 옆모습에 맞추기',ns['HELM_LEGEND_FRONT_CREST'])+PR('앞모습 깃털 낮추기',ns['HELM_LEGEND_FRONT_PLUME_LOWER'])
s=s[:i]+blk+s[i:]
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-29</td><td><strong>투구 = 스파르탄식</strong>(돔 + 이마 판 + 볼판 + 짧은 목 가리개 + 등급별 볏). <strong>보석 자리 = 볼판</strong>, 칸 수 갑옷과 같게(4/5/6/7), 병사 투구 90%. 머리띠 천 투구는 레거시. <strong>전설 투구 정면 확정</strong></td><td>머리띠 보석은 리본처럼 촌스러움. 볼판은 옆모습(병사)에서 크게 보이고 얼굴도 살아 있음</td></tr>''')
C='/tmp/bundle/code'; os.makedirs(C+'/helm/legend',exist_ok=True)
for f in ['helm_legend_front_blank_up.jpg','helm_legend_side_v1.jpg','helm_legend_side_v1_tight.jpg','legend_soldier_v2.jpg','taper_helm.py','squash_helm.py','export_helm_preview.py','wear_helm_legend_preview_v2.json']: shutil.copy(L+f,C+'/helm/legend/')
shutil.copy(H+'v4/lineup_v4.jpg',C+'/helm/legend/')
for f in ['build.py','tpl.html']: shutil.copy('/home/claude/forge2/'+f,C+'/forge2/')
shutil.copy('/tmp/sotwork/prompts8.py',C+'/armor/prompts_2026-11-28_legend.py')
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k==1
s=re.sub(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s)
open(SOT,'w',encoding='utf-8').write(s); print('ok')
