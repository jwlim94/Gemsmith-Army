import sys, json, re, os
sys.path.insert(0,'/home/claude/uxopts')
import build as B
tpl=open('tpl.html',encoding='utf-8').read()
FR=json.load(open('frames.json'))
FR['knight']['art']=json.load(open('/home/claude/forge3/art_knight_crystal.json'))   # 2026-11-26: 날 = 하나로 이어진 결정 네 등급 (forge3/build_crystal.py). 예전: art_knight.json
EN=dict(topaz='토파즈',amethyst='자수정',diamond='다이아몬드',emerald='에메랄드',amber='호박',sapphire='사파이어',turquoise='터키석')
FR['knight']['art']['texg']={ko:json.load(open(f'/home/claude/forge3/art_knight_{en}.json'))['tex'] for en,ko in EN.items() if os.path.exists(f'/home/claude/forge3/art_knight_{en}.json')}
# 단검(일반 등급, 6칸): 틀은 forge3/art_dagger_hd.json(빈 단검 2048 업스케일본), 보석 자리 그림은 기사 검과 같은 재질 한 벌 (build_crystal.py --src 기사 검 네 등급)
FR['dagger']=dict(id='dagger',name='단검',tier='일반',cols=1,rows=6,disp=.82,cells=[[0,0,'blade'],[0,1,'blade'],[0,2,'blade'],[0,3,'guard'],[0,4,'grip'],[0,5,'pommel']],art=json.load(open('/home/claude/forge3/art_dagger_crystal.json')))
# 보병 검(임시 이름, 일반 등급, 8칸): 잎 모양 날 + 단검과 같은 손잡이 쪽. 틀은 forge3/art_short_hd.json, 보석 자리 그림은 공유 재질
FR['short']=dict(id='short',name='보병 검',tier='일반',cols=2,rows=7,disp=.92,cells=[[.5,0,'blade'],[.5,1,'blade'],[.5,2,'blade'],[.5,3,'blade'],[0,4,'guard'],[1,4,'guard'],[.5,5,'grip'],[.5,6,'pommel']],art=json.load(open('/home/claude/forge3/art_short_crystal.json')))
# 곡도(희귀 등급, 11칸): 휜 날 + 희귀의 손잡이 한 벌(강철 + 황동). 틀은 forge3/art_sabre_hd.json, 보석 자리 그림은 공유 재질. 왼쪽 틀의 날 칸을 살짝 휘게 놓음
FR['sabre']=dict(id='sabre',name='곡도',tier='희귀',cols=3,rows=9,disp=.96,cells=[[1.45,0,'blade'],[1.3,1,'blade'],[1.12,2,'blade'],[1,3,'blade'],[1,4,'blade'],[1,5,'blade'],[0,6,'guard'],[1,6,'guard'],[2,6,'guard'],[1,7,'grip'],[1,8,'pommel']],art=json.load(open('/home/claude/forge3/art_sabre_crystal.json')))
# 불꽃 검(임시 이름, 희귀 등급, 12칸): 물결치는 불꽃 모양 날 + 희귀의 손잡이 한 벌(곡도와 같음)
FR['flame']=dict(id='flame',name='불꽃 검',tier='희귀',cols=3,rows=10,disp=1.0,cells=[[1.25,0,'blade'],[1.1,1,'blade'],[1,2,'blade'],[1,3,'blade'],[1,4,'blade'],[1,5,'blade'],[1,6,'blade'],[0,7,'guard'],[1,7,'guard'],[2,7,'guard'],[1,8,'grip'],[1,9,'pommel']],art=json.load(open('/home/claude/forge3/art_flame_crystal.json')))
# 톱니 대검(영웅 등급, 17칸. 2026-11-27 에 13칸에서 늘림: 날이 넓고 커서 날을 2줄 x 5 로 나눔): 뾰족한 머리 + 양쪽 미늘 + 톱니 날, 영웅의 손잡이 한 벌. 틀은 forge3/art_barbed_hd.json
# 예전(13칸): cols=4,rows=10, 날 [1.5,0..5] 한 줄 6칸, 가드 4, 손잡이 2, 구슬 1
FR['barbed']=dict(id='barbed',name='톱니 대검',tier='영웅',cols=4,rows=9,disp=1.0,cells=[[1,0,'blade'],[2,0,'blade'],[1,1,'blade'],[2,1,'blade'],[1,2,'blade'],[2,2,'blade'],[1,3,'blade'],[2,3,'blade'],[1,4,'blade'],[2,4,'blade'],[0,5,'guard'],[1,5,'guard'],[2,5,'guard'],[3,5,'guard'],[1.5,6,'grip'],[1.5,7,'grip'],[1.5,8,'pommel']],art=json.load(open('/home/claude/forge3/art_barbed_crystal.json')))
# 왕관 검(임시 이름, 영웅 등급, 17칸): 위로 갈수록 넓어지는 곧은 날 + 세 갈래 왕관 끝, 영웅의 손잡이 한 벌. 칸 배치는 예전 기사 검과 같음(날 2줄 x 5, 가드 4, 손잡이 2, 구슬 1)
FR['crown']=dict(id='crown',name='왕관 검',tier='영웅',cols=4,rows=9,disp=1.0,cells=[[1,0,'blade'],[2,0,'blade'],[1,1,'blade'],[2,1,'blade'],[1,2,'blade'],[2,2,'blade'],[1,3,'blade'],[2,3,'blade'],[1,4,'blade'],[2,4,'blade'],[0,5,'guard'],[1,5,'guard'],[2,5,'guard'],[3,5,'guard'],[1.5,6,'grip'],[1.5,7,'grip'],[1.5,8,'pommel']],art=json.load(open('/home/claude/forge3/art_crown_crystal.json')))
# 전설 두 자루(22칸): 전설의 손잡이 한 벌(금 날개 가드 + 왕관). 전설은 가드가 넓어 가드 5칸(영웅은 4칸). 날 2줄 x 7 = 14, 가드 5, 손잡이 2, 구슬 1
# 왕의 대검은 처음에 20칸(날 2줄 x 6)이었으나 2026-11-27 에 22칸으로 올림: 전설은 얻기 힘든 만큼 영웅(17칸)과 칸 수 차이가 커야 함
LEG=sorted([[1.5,r,'blade'] for r in range(7)]+[[2.5,r,'blade'] for r in range(7)]+[[x,7,'guard'] for x in range(5)]+[[2,8,'grip'],[2,9,'grip'],[2,10,'pommel']],key=lambda c:(c[1],c[0]))
FR['arrow']=dict(id='arrow',name='화살촉 검',tier='전설',cols=5,rows=11,disp=1.0,cells=LEG,art=json.load(open('/home/claude/forge3/art_arrow_crystal.json')))
FR['king']=dict(id='king',name='왕의 대검',tier='전설',cols=5,rows=11,disp=1.0,cells=LEG,art=json.load(open('/home/claude/forge3/art_king_crystal.json')))
# 갑옷 시험(2026-11-28): 영웅 비늘 갑옷, 11칸. 보석은 가슴판에만. 판은 줄마다 칸 수가 다름(4, 4, 3) → art.regions[0].rowcols. 틀은 armor/art_scale_chibi_hd.json, 재질은 armor/plate_material.py
ARM=json.load(open('/home/claude/armor/art_scale_chibi_plate.json')); ARM['regions'][0]['rowcols']=[4,4,3]; ARM['reliefTier']=[float(v) for v in os.environ.get('ARMOR_RELIEF','.50,.42,.30,.16').split(',')]   # 등급이 오를수록 판 밑의 무늬(비늘)를 옅게: 일반, 희귀, 영웅, 전설
FR['scale']=dict(id='scale',name='비늘 갑옷',tier='영웅',cols=4,rows=3,disp=1.5,rot=0,cells=[[c,0,'blade'] for c in range(4)]+[[c,1,'blade'] for c in range(4)]+[[c+.5,2,'blade'] for c in range(3)],art=ARM)
# 갑옷 시험 2(2026-11-28): 일반 누비 천 갑옷, 4칸(2, 2). 재질은 비늘 갑옷과 같은 한 장(armor/armor_chibi_4tiers_clean_2048.jpg)을 그대로 씀
if os.path.exists('/home/claude/armor/art_cloth_plate.json'):
    ARC=json.load(open('/home/claude/armor/art_cloth_plate.json')); ARC['regions'][0]['rowcols']=[2,2]; ARC['reliefTier']=ARM['reliefTier']
    FR['cloth']=dict(id='cloth',name='누비 천 갑옷',tier='일반',cols=2,rows=2,disp=1.5,rot=0,cells=[[c,r,'blade'] for r in range(2) for c in range(2)],art=ARC)
# 병사가 입은 모습(2026-11-28): rig/export_armor_wear.py 가 만든 자료가 있으면 붙임
for _id in ('scale','cloth'):
    _p='/home/claude/armor/wear_%s.json'%_id
    if _id in FR and os.path.exists(_p): FR[_id]['wear']=json.load(open(_p))
# 고르는 줄에는 새 방식으로 만든 검만 둔다. 예전 방식의 양손검(long)·왕의 대검(king)은 frames.json 에 남아 있고, 새 디자인이 확정되면 그 자리에 들어온다
FR={k:FR[k] for k in ('dagger','short','sabre','flame','barbed','crown','arrow','king','cloth','scale') if k in FR}   # 2026-11-27: 기사 검(knight)은 8종에서 빠져 고르는 줄에서도 뺌. 틀과 재질 파일은 그대로 남아 있음
html=tpl.replace('__START__','arrow')
text=re.sub(r'data:[^"\']+','',html)+''.join(B.NAMES)+''.join(f['name']+f['tier'] for f in FR.values())+'0123456789+-×%.,·?!:()/ 최대초당칸틀일반희귀영웅전설'
chars=''.join(sorted(set(text)))
faces='\n'.join(B.font_face(f,p,n,chars,w,s) for f,p,n,w,s in [('PA',B.NS%'Black',1,900,'normal')])
# 병사 미리보기(2026-11-28): 검마다 한 줄 그림의 높이(swords8/final_lineup.py)를 적어 둠 → 병사가 드는 크기. 병사의 부품은 rig/export_rig.py 가 만든 것
for _id,_h in dict(dagger=430,short=585,sabre=660,flame=740,barbed=830,crown=850,arrow=935,king=955).items():
    if _id in FR: FR[_id]['line']=_h
for _id in ('scale','cloth'):
    if _id in FR: FR[_id]['disp']=1.25      # 그림을 오른쪽으로 40 옮기고 조금 줄여 병사가 설 자리를 냄
html=html.replace('__RIG__',open('/home/claude/armor/rig_soldier.json').read())
html=html.replace('__FONTS__',faces).replace('__GEMS__',json.dumps(B.gems(),ensure_ascii=False)).replace('__FRAMES__',json.dumps(FR,ensure_ascii=False))
open('pixbypix-forge.html','w',encoding='utf-8').write(html); print(len(html)//1024,'KB')
