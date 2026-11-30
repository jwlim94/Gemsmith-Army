import re, base64, io, os, shutil, zipfile, html
from PIL import Image
SOT='/home/claude/pixbypix-sot.html'; s=open(SOT,encoding='utf-8').read(); n0=len(s); E_=html.escape; W8='/home/claude/swords8/'; U='/mnt/user-data/uploads/'
def jpg(p,w,q=86):
    im=Image.open(p).convert('RGB')
    if im.size[0]>w: im=im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:60],s.count(old)); s=s.replace(old,new)
def row(start,new):
    global s
    i=s.index(start); j=s.index('</tr>',i)+5; s=s[:i]+new+s[j:]
rep('버전 0.93 · 최종 수정 2026-11-27','버전 0.94 · 최종 수정 2026-11-27')
rep('<span class="tag ok">7 / 8 확정</span> <span class="tag wip">화살촉 검 진행 중</span>','<span class="tag ok">8 / 8 확정 2026-11-27</span>')
m=re.search(r'(<img id="sword-final-lineup" src=")data:image/jpeg;base64,[A-Za-z0-9+/=]+(" alt=")[^"]*(")',s); assert m
s=s[:m.start()]+m.group(1)+jpg(W8+'pixbypix-8-swords-final-lineup.jpg',2247,88)+m.group(2)+'검 8종 한 줄(8종 모두 확정). 단검, 보병 검, 곡도, 불꽃 검, 톱니 대검, 왕관 검, 화살촉 검, 왕의 대검'+m.group(3)+s[m.end():]
rep('어둡게 보이는 것은 이제 전설 두 자루.</p>','어둡게 보이는 것은 이제 전설 두 자루. <strong>→ 같은 날 전설 두 자루까지 확정되어 8 / 8.</strong> 이제 그림의 여덟 자루는 모두 확정된 빈 틀(2048 업스케일본).</p>')
rep('2026-11-27 기준(구성 변경 뒤). 밝은 것 = 확정된 빈 틀, 어두운 것 = 예정(시안).','2026-11-27 기준. 여덟 자루 모두 확정된 빈 틀.')
LEG='22 (날 2줄 x 7 = 14, 가드 5, 손잡이 2, 구슬 1)'
row('<tr><td>7</td><td>화살촉 검 (임시 이름)</td>','<tr><td>7</td><td>화살촉 검 (임시 이름)</td><td>전설</td><td>'+LEG+'</td><td>길고 날씬한 날. 높은 화살촉 머리 + 짧은 두 미늘, 밑동이 두 돌기로 벌어짐. 날 안에 틈·홈 없음(얕은 경사면만)</td><td>전설 한 벌</td><td><span class="tag ok">확정</span> 세공 화면에 있음</td><td>art_arrow_hd.json / art_arrow_crystal.json (2048)</td></tr>')
row('<tr><td>8</td><td>왕의 대검</td>','<tr><td>8</td><td>왕의 대검</td><td>전설</td><td>'+LEG+'. 처음에는 20(날 2줄 x 6)</td><td>길고 곧은 정통 대검. 어깨가 있는 뾰족한 끝, 밑동이 두 돌기로 벌어짐. 날 안에 홈·금색 없음</td><td><strong>전설 한 벌(확정)</strong>: 금 날개 가드 + 가운데 왕관 + 육각 홈, 금 고리, 손잡이, 금 고리 안 구슬</td><td><span class="tag ok">확정</span> 세공 화면에 있음</td><td>art_king_hd.json / art_king_crystal.json (2048)</td></tr>')
rep('지금: 5번 17, 6번 17, 7번 22, 8번 20.','그때: 5번 17, 6번 17, 7번 22, 8번 20. <strong>같은 날 왕의 대검도 22칸으로 올림. 최종: 6, 8, 11, 12, 17, 17, 22, 22</strong>(일반 6·8, 희귀 11·12, 영웅 17·17, 전설 22·22).')
m=re.search(r'<img src="data:image/jpeg;base64,[A-Za-z0-9+/=]+"( alt="세공 화면의 왕의 대검 여덟 장면[^"]*" style="[^"]*">)</p>',s); assert m
s=s[:m.start()]+'<img src="'+jpg('/tmp/king_shots.jpg',1700)+'"'+m.group(1)+'</p>\n  <p><img src="'+jpg('/tmp/arrow_shots.jpg',1700)+'" alt="세공 화면의 화살촉 검 여덟 장면: 빈 틀, 일반, 희귀, 영웅, 전설, 날 끝만 전설, 등급 섞음, 보석 섞은 전설" style="max-width:100%;border-radius:8px"></p>\n  <p style="font-size:13px;opacity:.8">위: 왕의 대검(22칸). 아래: 화살촉 검(22칸). 둘 다 2048 빈 틀.</p>'+s[m.end():]
rep("""import_weapon.py --blank king_blank_2048.jpg --grid '[["blade",2,6,0],["strip",5,1,12],["grip",1,2,17],["cab",1,1,19]]' --height 1400""","""import_weapon.py --blank king_blank_2048.jpg(화살촉 검은 arrow_blank_2048.jpg, 나머지는 같음) --grid '[["blade",2,7,0],["strip",5,1,14],["grip",1,2,19],["cab",1,1,21]]'(22칸. 20칸일 때는 '[["blade",2,6,0],["strip",5,1,12],["grip",1,2,17],["cab",1,1,19]]') --height 1400""")
rep("forge2/build.py 의 FR['king'](5열 10행) → shoot_sword.py king 20","forge2/build.py 의 FR['king'], FR['arrow'](5열 11행, 두 자루가 같은 칸 배치 LEG) → shoot_sword.py king 22, shoot_sword.py arrow 22")
rep('<li><span class="tag open">미정</span> 마지막 검(20칸)이 7번(22칸)보다 칸이 적음. 둘을 바꾸거나 둘 다 22 로 맞출 수 있음</li>','''<li><strong>전설의 칸 수 <span class="tag ok">확정 2026-11-27</span>: 두 자루 모두 22칸.</strong> 사용자: "전설인데 영웅이랑 칸 수가 별로 차이 안 나면 큰 메리트가 없다. 얻기 힘든 만큼 메리트가 있어야 한다." 영웅 17 → 전설 22(+5). 왕의 대검은 날에 한 줄(2칸)을 더 얹어 20 → 22. 날이 길어 2줄 x 8(24칸)까지도 들어가므로, 밸런스에서 더 벌려야 하면 그림을 다시 받지 않고 코드에서 칸만 늘릴 수 있음</li>
    <li>화살촉 검: 틈·홈을 메운 그림(프롬프트 D)으로 받은 결과는 날 안에 검은 자국이 하나도 없고, 미늘 밑과 밑동이 얕은 경사면으로만 표현됨. 보석을 끼워도 깨끗함. 이 결과를 업스케일해 확정</li>''')
rep('<summary>화살촉 검 프롬프트 D: 틈·홈을 메운 그림을 깨끗하게 (다음에 쓸 것. 이 결과를 업스케일하면 확정)</summary>','<summary>화살촉 검 프롬프트 D: 틈·홈을 메운 그림을 깨끗하게 (쓴 것. 이 결과를 업스케일해 확정)</summary>')
rep('<tr><th>날짜</th><th>결정</th><th>이유</th></tr>','''<tr><th>날짜</th><th>결정</th><th>이유</th></tr>
    <tr><td>2026-11-27</td><td><strong>검 8종 빈 틀 전부 확정(8 / 8).</strong> 화살촉 검(전설, 22칸) 확정, 세공 화면에 추가. 왕의 대검을 20칸 → <strong>22칸</strong>. 최종 칸 수: 6, 8, 11, 12, 17, 17, 22, 22</td><td>전설은 얻기 힘든 만큼 영웅(17칸)과 칸 수 차이가 커야 메리트가 있음(사용자)</td></tr>''')
C='/tmp/bundle/code'
for a in ['art_king_hd.json','art_king_crystal.json','art_arrow_hd.json','art_arrow_crystal.json']: shutil.copy('/home/claude/forge3/'+a,C+'/forge3/')
for a in ['build.py','tpl.html']: shutil.copy('/home/claude/forge2/'+a,C+'/forge2/')
shutil.copy(W8+'final_lineup.py',C+'/swords8/'); shutil.copy(U+'b29e55dc-image.jpg',C+'/forge3/src/arrow_blank_2048.jpg'); shutil.copy(U+'01cc9011-image.jpg',C+'/swords8/v6/pixbypix-arrowhead-long-with-gaps-result-1024.jpg')
r=open(C+'/README.txt',encoding='utf-8').read(); add='forge3/art_arrow_*.json   화살촉 검(전설, 22칸). 빈 틀 원본은 forge3/src/arrow_blank_2048.jpg\n'
r=r.replace('왕의 대검(전설, 20칸).','왕의 대검(전설, 22칸. 처음에는 20칸).')
if 'art_arrow_*' not in r: r=r.rstrip('\n')+'\n'+add
open(C+'/README.txt','w',encoding='utf-8').write(r)
rep(E_('왕의 대검(전설, 20칸). 빈 틀 원본은 forge3/src/king_blank_2048.jpg\n'),E_('왕의 대검(전설, 22칸. 처음에는 20칸). 빈 틀 원본은 forge3/src/king_blank_2048.jpg\n'+add))
files=[os.path.join(d,f) for d,_,fs in os.walk(C) for f in fs]; z='/home/claude/pixbypix-code.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as Z:
    for f in sorted(files): Z.write(f,os.path.relpath(f,C))
b=base64.b64encode(open(z,'rb').read()).decode()
s,k1=re.subn(r'(download="pixbypix-code\.zip" href="data:application/zip;base64,)[A-Za-z0-9+/=]+',lambda m:m.group(1)+b,s); assert k1==1
s,k2=re.subn(r'\(파일 \d+개, 이 문서에 들어 있음\)',f'(파일 {len(files)}개, 이 문서에 들어 있음)',s); assert k2>=1
open(SOT,'w',encoding='utf-8').write(s); print('SOT',n0//1024,'→',len(s)//1024,'KB files',len(files))
