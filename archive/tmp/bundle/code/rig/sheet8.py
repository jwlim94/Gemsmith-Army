"""검 8종 x 애니메이션 4종을 한 장으로: 정지 그림(대기 / 걷기 / 공격 휘두르는 순간 / 쓰러짐)과 작은 움직이는 그림. 쓰는 법: python3 sheet8.py"""
from PIL import Image
IDS=['n_dagger','n_short','n_sabre','n_flame','n_barbed','n_crown','n_arrow','n_king']
G=[Image.open(f'sword_anim_{i}.gif') for i in IDS]; N=G[0].n_frames; W,H=G[0].size
def fr(g,i): g.seek(i); return g.convert('RGB')
# 정지 그림: 칸마다 가장 잘 보이는 순간 (대기 0, 걷기 8, 공격 12 = 휘두른 직후, 쓰러짐 22)
XR=[(-110,420),(-110,420),(-530,590),(-500,410)]; RW=sum(b-a for a,b in XR); X=[0]
for a,b in XR: X.append(X[-1]+round((b-a)*W/RW))     # rig13.py 와 같은 칸 폭
S=Image.new('RGB',(W,H*8))
for r,g in enumerate(G):
    for c,i in enumerate((0,8,12,22)): S.paste(fr(g,i).crop((X[c],0,X[c+1],H)),(X[c],r*H))
S.save('soldier_8_swords_stills.jpg',quality=88); print(S.size)
# 움직이는 그림: 두 줄에 네 자루씩 나누면 너무 작아지므로 한 줄 = 한 자루, 폭 1000
w=1000; h=round(H*w/W); fs=[]
for i in range(N):
    f=Image.new('RGB',(w,h*8))
    for r,g in enumerate(G): f.paste(fr(g,i).resize((w,h),Image.LANCZOS),(0,r*h))
    fs.append(f.quantize(colors=160,method=Image.MEDIANCUT,dither=Image.NONE))
fs[0].save('soldier_8_swords_all.gif',save_all=True,append_images=fs[1:],duration=50,loop=0,optimize=False); print(fs[0].size)
