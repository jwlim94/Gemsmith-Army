# 옆모습 조각에서 찾은 판을 붉게 칠해 확인. 사용: WID=n_dagger python3 check_side_plate.py <틀.json> <옆모습 조각> <out.jpg>
import sys
fj,piece,out=sys.argv[1:4]; SEAM=float(sys.argv[4]) if len(sys.argv)>4 else .23; sys.argv=[sys.argv[0],piece,'/tmp/x.gif','/tmp/x.jpg']
exec(open('armor_side_assemble.py',encoding='utf8').read().split('tail=tail.replace')[0])
from armor_side_map import side_map
pm,sx,sy,rel,M=side_map(P,hx,hy,hr,fj,check='/tmp/spc.png',seam=SEAM); im=Image.open('/tmp/spc.png'); b=Image.new('RGB',im.size,(40,40,60)); b.paste(im,(0,0),im); b.resize((480,round(480*im.height/im.width))).save(out); print('plate',int(pm.sum()),'hole',round(hx),round(hy),round(hr))
