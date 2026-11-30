# 세공 화면에서 '병사가 입은 모습'을 바로 보여 주기 위한 자료를 만든다(갑옷 한 벌에 한 번).
# 갑옷 조각(살색 어깨 포함, 병사 크기)과 병사에 놓는 기준점을 내보낸다(병사의 다른 부품과 동작은 export_rig.py 의 자료로 세공 화면이 그림).
# 그리고 갑옷 조각의 판 픽셀마다 정면 틀의 어느 자리에서 보석 색을 가져올지를 그림 두 장(mx, my)에 적는다:
#   mx: R,G = 정면 x 좌표(16비트), B = 판인 정도(0~255)     my: R,G = 정면 y 좌표, B = 조각의 무늬 밝기((rel-.5)*400)
# 세공 화면(tpl.html 의 renderWear)이 보석을 끼울 때마다 이 자료로 병사의 갑옷을 다시 칠한다.
# 사용: WID=n_short python3 export_armor_wear.py <틀.json> <옆모습 빈 조각> <out.json> [이음 띠=.23]
import sys, json, io, base64, cv2
fj,piece,out=sys.argv[1:4]; SEAM=float(sys.argv[4]) if len(sys.argv)>4 else .23; sys.argv=[sys.argv[0],piece,'/tmp/x.gif','/tmp/x.jpg']
exec(open('armor_side_assemble.py',encoding='utf8').read().split('tail=tail.replace')[0])
from armor_side_map import side_map
pm,sx,sy,rel,M=side_map(P,hx,hy,hr,fj,seam=SEAM)
T=IM['torso']; tw,th=T.size                                              # 살색 어깨까지 넣고 병사 크기로 줄인 조각
rs=lambda a,i:cv2.resize(a.astype(np.float32),(tw,th),interpolation=i)
mk=rs(pm,cv2.INTER_AREA); mxs=rs(sx,cv2.INTER_AREA); mys=rs(sy,cv2.INTER_AREA); rl=rs(rel,cv2.INTER_AREA)
(fx,fy),(ox,oy)=A['torso']
enc=lambda v:np.dstack([(v.astype(int)>>8),(v.astype(int)&255)]).astype(np.uint8)
mx=Image.fromarray(np.dstack([enc(np.clip(mxs.round(),0,M['w']-1)),np.clip(mk*255,0,255).astype(np.uint8)]))
my=Image.fromarray(np.dstack([enc(np.clip(mys.round(),0,M['h']-1)),np.clip((rl-.5)*400,0,255).astype(np.uint8)]))
def uri(im):
    b=io.BytesIO(); im.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
# 조각 그림(tw x th)과 같은 크기의 자리 그림 두 장, 그리고 조각을 병사에 놓는 기준점(조각 안의 비율 fx,fy 가 땅 위의 기준점에서 ox,oy 에 옴)
json.dump(dict(w=tw,h=th,fx=float(fx),fy=float(fy),ox=float(ox),oy=float(oy),piece=uri(T),mx=uri(mx),my=uri(my)),open(out,'w'))
print('wear',out,'piece',T.size,'anchor',round(float(fx),3),round(float(fy),3),ox,oy,'plate px',int((mk>.5).sum()))
