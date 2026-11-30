# 넓은 판용 네 등급 그림을 받기 위한 참고 그림: 갑옷의 판에 '검의 네 등급 재질'(우리 게임의 보석 모습)을 그대로 입혀 2 x 2 로 놓는다.
# 검의 재질을 넓은 판에 늘린 것이라 면이 굵고 흐리지만, 등급마다의 색, 밝기, 광택의 정도가 검과 똑같다 → Leonardo 는 이 등급 느낌을 지킨 채 판에 맞는 결정으로 다시 그린다.
# 사용: python3 make_tier_ref_from_sword.py <검 재질을 입힌 틀.json (forge3/build_crystal.py 의 결과)> <out.png> [굴곡=.45]
import sys, json, io, base64, numpy as np
from PIL import Image
dec=lambda u,m:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert(m))
M=json.load(open(sys.argv[1])); out=sys.argv[2]; RL=float(sys.argv[3]) if len(sys.argv)>3 else .45
K=dec(M['metal'],'RGBA').astype(np.float32); ids=dec(M['ids'],'L'); soft=dec(M['soft'],'L').astype(np.float32)/255; m=ids==1
lum=K[...,:3].mean(2); ref=max(40,np.percentile(lum[m],70)); rel=np.clip(lum/ref,.45,1.25)
S=Image.new('RGB',(1024,1024),(35,33,47)); w,h=M['w'],M['h']; k=430/w
for t,(qx,qy) in enumerate(((0,0),(1,0),(0,1),(1,1))):
    g=dec(M['tex'][t],'RGB').astype(np.float32); gl=.3*g[...,0]+.59*g[...,1]+.11*g[...,2]
    f=np.where(rel<=1,1+RL*(rel-1),1+RL*(rel-1)*1.6*np.maximum(0,1-gl/235)); g=g*f[...,None]
    o=K.copy(); a=(soft*m)[...,None]; o[...,:3]=K[...,:3]*(1-a)+g*a
    im=Image.fromarray(o.clip(0,255).astype(np.uint8),'RGBA').resize((430,round(h*k)),Image.LANCZOS); S.paste(im,(qx*512+41,qy*512+(512-im.height)//2),im)
S.save(out)
