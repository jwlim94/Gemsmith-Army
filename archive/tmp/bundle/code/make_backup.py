"""전체 백업 zip 을 만든다. 지난 백업(pixbypix-backup-2026-11-27.zip, v0.77)을 풀어 바탕으로 삼고, 그 뒤 바뀐 것을 덮어쓰거나 더한다.
쓰는 법: python3 make_backup.py v098   → pixbypix-backup-2026-11-27-v098.zip"""
import os, sys, shutil, zipfile, glob, re
VER=sys.argv[1] if len(sys.argv)>1 else 'v098'; NAME=f'pixbypix-backup-2026-11-27-{VER}'; ST='/tmp/backup_stage/'+NAME; H='/home/claude/'
shutil.rmtree('/tmp/backup_stage',ignore_errors=True); os.makedirs('/tmp/backup_stage')
zipfile.ZipFile(H+'pixbypix-backup-2026-11-27.zip').extractall('/tmp/backup_stage'); os.rename('/tmp/backup_stage/pixbypix-backup-2026-11-27',ST)
D={d.split('_')[0]:ST+'/'+d for d in os.listdir(ST) if os.path.isdir(ST+'/'+d)}; cp=lambda a,b:(os.makedirs(b,exist_ok=True),shutil.copy(a,b))
# 1 기획서
shutil.copy(H+'pixbypix-sot.html',D['1'])
if os.path.exists(H+'pixbypix-sot-light.html'): shutil.copy(H+'pixbypix-sot-light.html',D['1'])      # 가벼운 판(새 세션에 올리는 용)
# 2 코드: 기획서에 들어 있는 코드 묶음과 같은 것으로 통째로 바꿈
shutil.rmtree(D['2']); shutil.copytree('/tmp/bundle/code',D['2']); shutil.copy(H+'make_backup.py',D['2'])
# 3 확정 그림: 검 8종
S3=D['3']+'/검_8종 (2026-11-27 확정)'; F3=H+'forge3/'; U='/mnt/user-data/uploads/'
SW=[('1_단검','dagger','1251e038'),('2_보병검','short','c618853b'),('3_곡도','sabre','0b22de2c'),('4_불꽃검','flame','8791a919'),('5_톱니대검','barbed','558904e3'),('6_왕관검','crown','16d4cb22'),('7_화살촉검','arrow','b29e55dc'),('8_왕의대검','king','733bb1f4')]
for nm,fid,up in SW:
    d=f'{S3}/{nm}'; os.makedirs(d); shutil.copy(U+up+'-image.jpg',f'{d}/{fid}_빈틀_원본_2048.jpg'); cp(F3+f'art_{fid}_hd.json',d); cp(F3+f'art_{fid}_crystal.json',d)
    if os.path.exists(F3+f'art_{fid}_crystal_preview.jpg'): cp(F3+f'art_{fid}_crystal_preview.jpg',d)
    shutil.copy(H+f'rig/w_sword_n_{fid}.png',f'{d}/{fid}_자기등급_보석_채운_그림.png')
for f in ['swords8/pixbypix-8-swords-final-lineup.jpg','rig/pixbypix-8-swords-own-tier-gems.jpg']: cp(H+f,S3)
cp(U+'a9be17b8-image.jpg',S3+'/공유_재질_원본 (기사 검 네 등급 2048)'); cp(U+'3d3902a4-image.jpg',S3+'/공유_재질_원본 (기사 검 네 등급 2048)')
# 4 화면 시안
shutil.copy(H+'forge2/pixbypix-forge.html',D['4'])
# 5 과정 캡처, 6 Leonardo 에 붙인 그림: swords8 의 것을 나눠 담음
P5=D['5']+'/검_8종_만드는_과정'; P6=D['6']+'/검_8종'
for f in sorted(glob.glob(H+'swords8/*.jpg')+glob.glob(H+'swords8/*.png')+glob.glob(H+'swords8/v5/*')+glob.glob(H+'swords8/v6/*')):
    b=os.path.basename(f); ref=bool(re.search(r'reference|blank-|candidate',b)); sub='' if '/v' not in f[len(H+'swords8/'):] else '/'+f[len(H+'swords8/'):].split('/')[0]
    cp(f,(P6 if ref else P5)+sub)
for f in ['rig/sword_sprites_8.jpg','rig/pixbypix-soldier-8-swords-stills.jpg']: cp(H+f,P5)
# 7 올려 주신 원본: 지금까지 전부
for f in glob.glob(U+'*'): shutil.copy(f,D['7'])
# 8 이전에 드린 묶음: 새 검 병사 동작
for f in glob.glob(H+'armor/pixbypix-*')+glob.glob(H+'armor/*_1024_v*.jpg'): cp(f,D['5']+'/갑옷_시험 (보류)')
A8=D['8']+'/검8종_병사_동작_2026-11-27'
for f in glob.glob(H+'rig/pixbypix-soldier-sword-*.gif')+[H+'rig/pixbypix-soldier-8-swords-all.gif',H+'rig/pixbypix-soldier-legend-knight-sword.gif']: cp(f,A8)
if os.path.exists(H+'pixbypix-gems-tiers-v2.zip'): shutil.copy(H+'pixbypix-gems-tiers-v2.zip',D['8'])
open(ST+'/README.txt','w',encoding='utf-8').write(f'''pixbypix 전체 백업 (2026-11-27, 기획서 {VER[0]}{VER[1]}.{VER[2:]} 기준). 지난 백업(v0.77)의 내용을 모두 포함하고 그 뒤 바뀐 것을 더함.

1_기획서_SOT/            pixbypix-sot.html. 확정된 것, 검토중인 것, 지나간 시안, 결정 로그, 작업 코드까지 들어 있는 기준 문서. pixbypix-sot-light.html = 같은 글에 그림만 줄인 가벼운 판(새 세션에는 이것을 올림). 0장에 지금 상태와 세션별 시작점
2_코드/                  그림을 가공하고 시안을 만든 코드 전부(기획서 18장에 들어 있는 묶음과 같음). 안의 README.txt 에 파일별 설명. 경로는 /home/claude 기준. make_backup.py = 이 백업을 만든 코드
3_확정_그림/
   검_8종 (2026-11-27 확정)/           검마다: 빈 틀 원본(2048), 틀(art_*_hd.json), 보석 자리 그림(art_*_crystal.json), 자기 등급 보석을 채운 그림. 여덟 자루 한 줄 그림. 공유 재질 원본(기사 검 네 등급)
   보석_네모_4등급_13종 (지금 기준)/   병사가 끼우는 보석 52장. 전설은 2026-11-26 새 그림
   보석_전체_2026-11-25/               적이 다는 보석(모양 6단계)과 예전 전설까지 포함한 이전 파이널 전체
   상자_4등급/                         닫힌 것·열린 것 8장 + 위치 정보(json)
   기사검_부품/                        (레거시) 기사 검은 8종에서 빠졌지만 보석 재질의 원본이라 남김
4_화면_시안/             그대로 열리는 HTML. pixbypix-forge.html(세공대, 검 8종), pixbypix-ui-*.html(스타일 시안과 상자 열기)
5_과정_캡처/             기획서에 넣은 그림과 중간 실험 결과. 검_8종_만드는_과정/ = 사전 시험, 전후 비교, 여덟 장면
6_Leonardo에_붙인_참고그림/  프롬프트와 함께 붙이라고 드린 그림들. 검_8종/ = 날 모양·손잡이·비율 기준 그림과 후보 시안(v5, v6)
7_올려주신_원본/         대화에 올리신 그림 전부(Leonardo 결과, 스크린샷). 파일 이름은 올라올 때 붙은 임의 이름. 어느 것이 무엇인지는 기획서와 2_코드/README.txt 참고
8_이전에_드린_묶음/      병사 기본, 검·활·지팡이 동작, 적 참고, 오려 낸 부품, 점토 병사(레거시), 상자 초기본, 보석 묶음, 검8종_병사_동작_2026-11-27/(새 검 8종 x 애니메이션 4종)

다른 세션에서 이어 갈 때: 1번 기획서만 줘도 규칙·논리·코드가 다 들어 있음. 그림을 다시 가공해야 하면 이 zip 전체를 같이 줄 것.
여기 없는 것: 작업 중간 파일(보석 실험 약 800MB, 병사 조립 중간물 약 140MB). 결과물과 코드는 전부 있음.
''')
out=H+NAME+'.zip'; n=0
with zipfile.ZipFile(out,'w',allowZip64=True) as Z:
    for d,_,fs in os.walk(ST):
        for f in sorted(fs):
            p=os.path.join(d,f); st=f.lower().endswith(('.jpg','.jpeg','.png','.gif','.zip','.webp','.mp4')); Z.write(p,os.path.relpath(p,'/tmp/backup_stage'),zipfile.ZIP_STORED if st else zipfile.ZIP_DEFLATED); n+=1
print(out,n,'files',os.path.getsize(out)//2**20,'MB')
