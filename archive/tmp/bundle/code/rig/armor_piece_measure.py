# 받아 온 옆모습 조각이 기본 몸통에서 얼마나 어긋났는지 잰다(다시 받을지 정하는 기준). 사용: WID=n_short python3 armor_piece_measure.py <옆모습 조각> [...]
import sys, os, numpy as np
from PIL import Image
pieces=sys.argv[1:]; os.environ.setdefault('WID','n_short'); os.environ['SILFIT']='0'; os.environ['HOLE_X']='0'
src=open('armor_side_assemble.py',encoding='utf8').read().split("t0=IM['torso']; s=t0.height/P.height")[0]
for p in pieces:
    sys.argv=['x',p,'/tmp/x.gif','/tmp/x.jpg']; g={}; exec(src,g); P=g['P']; hx,hy,hr=g['hx'],g['hy'],g['hr']; T=g['IM']['torso']
    pa=np.asarray(P.split()[3])>128; TW=round(T.width*P.height/T.height); ta=np.asarray(T.split()[3].resize((TW,P.height),Image.LANCZOS))>128
    wp=pa.sum(1); wt=ta.sum(1); r=wp/np.maximum(1,wt); mid=slice(int(P.height*.12),int(P.height*.9))
    # 윤곽이 어긋난 정도: 두 윤곽을 가운데에 맞춰 겹쳤을 때 겹치지 않는 넓이의 비율
    W=max(P.width,TW); A_=np.zeros((P.height,W),bool); B_=np.zeros((P.height,W),bool); A_[:,(W-P.width)//2:(W-P.width)//2+P.width]=pa; B_[:,(W-TW)//2:(W-TW)//2+TW]=ta
    print(os.path.basename(p),'| 팔 구멍 가로 자리',round(hx/P.width*100,1),'% (기준 47.6) | 세로',round(hy/P.height*100,1),'% (기준 42) | 폭',round(P.width/TW*100),'% | 줄 폭 비율',round(float(r[mid].min()),2),'~',round(float(r[mid].max()),2),'| 윤곽이 다른 넓이',round((A_^B_).sum()/B_.sum()*100,1),'%')
