import re, base64, io, os, shutil, zipfile, html, sys
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); E_=html.escape; A='/home/claude/armor/'; R='/home/claude/rig/'; F2='/home/claude/forge2/'
def jpg(p,w,q=86,box=None):
    im=Image.open(p).convert('RGB')
    if box: im=im.crop(box)
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
gif=lambda p:'data:image/gif;base64,'+base64.b64encode(open(p,'rb').read()).decode()
def rep(old,new):
    global s
    assert s.count(old)==1,(old[:60],s.count(old)); s=s.replace(old,new)
IMG=lambda src,alt,w='100%':'<img src="'+src+'" alt="'+alt+'" style="max-width:'+w+';border-radius:8px;vertical-align:top">'
NOTE=lambda x:'<p style="border-left:4px solid #e0a030;padding:6px 10px;background:rgba(224,160,48,.12);font-size:14px"><strong>갱신 2026-11-28:</strong> '+x+'</p>'
rep('버전 1.10 · 최종 수정 2026-11-28','버전 1.11 · 최종 수정 2026-11-28')
rep('<h4 id="armor-wear">11. 세공 화면에서 "병사가 입은 모습"을 바로 보기 <span class="tag wip">검토중</span></h4>','<h4 id="armor-wear">11. 세공 화면에서 "병사가 입은 모습"을 바로 보기 <span class="tag wip">검토중</span></h4>\n  '+NOTE('왼쪽 판 아래의 멈춰 있는 병사는 <a href="#forge-troop">12. 움직이는 병사</a>로 바뀜. 판을 찾고 색을 옮기는 방법, 팔 구멍 바로잡기는 그대로 씀. 자료의 꼴만 바뀜(세 겹 그림 대신 조각 하나 + 기준점).'))
blk='''<h4 id="forge-troop">12. 세공 화면의 움직이는 병사: 지금 만드는 검과 갑옷을 입고 움직임 <span class="tag wip">검토중</span></h4>
  <p>'''+IMG(jpg(A+'pixbypix-forge-troop_full.jpg',1500,85),'세공 화면: 그림의 왼쪽 아래에 병사가 서서, 방금 만든 루비 단검을 들고 사파이어 비늘 갑옷을 입고 있음','58%')+' '+IMG(gif(A+'pixbypix-forge-troop.gif'),'움직이는 병사: 대기, 걷기, 공격을 되풀이(왕관 검, 비늘 갑옷)','40%')+'''</p>
  <p>'''+IMG(jpg(A+'pixbypix-forge-troop.jpg',1900,86),'아홉 장면: 빈 검과 기본 옷, 검에 전설 보석, 걷기, 들어 올림, 내려침, 갑옷으로 넘어감, 갑옷에 보석, 내려침, 단검으로 넘어감')+'''</p>
  <ul>
    <li>사용자: "세공대에서 병사가 장착한 모습이 애니메이션으로 나오게. 해당 무기와 장비가 병사에게 미리보기로 입혀지고 그걸로 움직이게." → 세공 화면 그림의 왼쪽 아래에 병사를 세움. <strong>지금 세공대에 올라 있는 검을 들고, 마지막으로 올렸던 갑옷을 입음.</strong> 보석을 끼우면 바로 반영. 검에서 갑옷으로(또는 반대로) 넘어가도 다른 쪽은 그대로 남음. 갑옷을 한 번도 안 골랐으면 기본 옷(회색 옷과 소매), 갑옷을 입으면 맨팔</li>
    <li>동작: 대기 2.4초 → 걷기 3.2초 → 대기 0.8초 → 공격 1.6초 → 대기 0.8초 → 공격 1.6초, 되풀이(한 바퀴 10.4초). 공격할 때의 궤적 색 = 그 검에 낀 보석의 평균 색. 쓰러짐은 넣지 않음</li>
    <li>만든 방법: rig/rig13.py 의 조립과 동작을 <strong>세공 화면의 코드로 그대로 옮김</strong>(tpl.html 의 drawTroop, troopPose, P_idle, P_walk, ATT, P_keys). 부품 그림과 기준점은 rig/export_rig.py 가 한 번 내보냄(armor/rig_soldier.json: 뒤쪽 팔, 발 둘, 몸통, 머리, 투구, 팔, 소매 둘, 기본 검, 팔 길이 79.9). 그리는 순서: 뒤쪽 팔 → 발 → 몸통(또는 갑옷 조각) → 머리, 투구 → 궤적 → 검 → 팔</li>
    <li>손에 든 검 = <strong>세공 화면의 그 검 그림 자체</strong>(F.cv)를 줄여 그림. 크기 = 한 줄 그림의 높이 H(단검 430, 보병 검 585, 곡도 660, 불꽃 검 740, 톱니 대검 830, 왕관 검 850, 화살촉 검 935, 왕의 대검 955) → round(820 x H / 850) x 1.12 x 0.5 조립 px. 쥐는 자리 = 손잡이 영역의 가운데. 날 길이 = 날 영역의 높이 x 같은 배율</li>
    <li>갑옷 = renderWear 가 칠한 옆모습 조각(조각 크기 120 x 147)을 몸통 자리에 놓음. 조각의 기준점은 rig/export_armor_wear.py 가 적어 줌(천: 조각의 (0.475, 0.404)가 땅 기준점에서 (−2, −99), 비늘: (0.477, 0.446))</li>
    <li>화면 배치: 병사의 발 = 무대 좌표 (416, 585)(그림 영역의 왼쪽 아래, 왼쪽 판의 바로 오른쪽). 크기 = 조립 px x 0.36(병사 키 약 94, 1920 화면에서 140px). 자리를 내려고 <strong>가운데 그림을 오른쪽으로 40 옮기고</strong>(#hero, #banner, #cmp), 갑옷 그림은 1.5 → 1.25 배로 줄임. 병사 그림판은 340 x 330, 버튼 위에 그려지지만 누르는 것은 막지 않음</li>
    <li>한계: 긴 검(전설)은 서 있을 때 검 끝이 가운데 그림의 왼쪽 아래와 조금 겹침. 들어 올릴 때 검이 왼쪽 판 위로 넘어가다 그림판 끝에서 잘림. 전설의 별빛과 후광은 병사의 갑옷에 아직 없음(검은 그림 자체를 쓰므로 빛이 그대로 나옴). 활, 지팡이, 투구는 아직 없음</li>
    <li>명령: <code>WID=n_short python3 rig/export_rig.py armor/rig_soldier.json</code> · <code>WID=n_short python3 rig/export_armor_wear.py armor/art_cloth_hd.json armor/cloth_side_blank_2048.jpg armor/wear_cloth.json 0</code> · (비늘은 끝의 0 대신 .23) → <code>python3 forge2/build.py</code> → 확인 <code>python3 forge2/shoot_troop.py out.jpg out.gif</code></li>
  </ul>
  '''
rep('<h4>배운 것 (Leonardo)</h4>',blk+'<h4>배운 것 (Leonardo)</h4>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-28</td><td>세공 화면에 <strong>움직이는 병사 미리보기</strong>를 넣음(검토중): 지금 만드는 검을 들고 마지막으로 올린 갑옷을 입고 대기, 걷기, 공격을 되풀이</td><td>만들면서 병사에게 어떻게 보이는지 바로 확인(사용자). 병사의 조립과 동작을 화면 코드로 옮겨 두면 실제 게임에도 그대로 씀</td></tr>''')
C='/tmp/bundle/code'
for f in ['rig_soldier.json','wear_cloth.json','wear_scale.json','pixbypix-forge-troop.jpg']: shutil.copy(A+f,C+'/armor/')
for f in ['tpl.html','build.py','shoot_troop.py','shoot_armor.py','shoot_armor_legend.py']: shutil.copy(F2+f,C+'/forge2/')
for f in ['export_rig.py','export_armor_wear.py']: shutil.copy(R+f,C+'/rig/')
add='''rig/export_rig.py          세공 화면의 움직이는 병사용 자료(armor/rig_soldier.json): 병사의 부품 그림과 기준점, 팔 길이, 기본 검
forge2/shoot_troop.py     세공 화면의 움직이는 병사를 아홉 장면과 gif 로 찍음
forge2/tpl.html (2026-11-28 넷째)  drawTroop(병사의 조립과 동작을 rig13.py 에서 옮김), 그림을 오른쪽으로 40 옮김
'''
r=open(C+'/README.txt',encoding='utf-8').read()
if 'export_rig.py' not in r: open(C+'/README.txt','w',encoding='utf-8').write(r.rstrip('\n')+'\n'+add)
anc=E_('forge2/tpl.html (2026-11-28 셋째)  renderWear(병사 미리보기), F.gb(판의 보석 색과 덮인 정도), 갑옷일 때 칸을 위쪽 절반에 놓음\n'); rep(anc,anc+E_(add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
