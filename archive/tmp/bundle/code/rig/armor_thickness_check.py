# 갑옷을 입으면 몸이 앞뒤로 두꺼워지는 문제: 기본 몸통과 갑옷 조각의 윤곽 폭을 재고, 조각을 가로로 줄여 맞춘 것을 비교한다.
# 사용: WID=n_crown python3 armor_thickness_check.py <옆모습 조각> <out.jpg>
import sys
piece,out=sys.argv[1],sys.argv[2]; sys.argv=[sys.argv[0],piece,'/tmp/x.gif','/tmp/x.jpg']
src=open('armor_side_assemble.py',encoding='utf8').read().split('tail=tail.replace')[0]
import os
def build(wk):
    os.environ['ARMOR_WFIT']=str(wk); g={}; exec(src,g); return g
G0=build(0); base_t=G0['t0']
def wid(im):
    a=np.asarray(im.split()[3])>128; w=a.sum(1); return int(np.percentile(w[w>0],90)),int(w.max())
import numpy as np
from PIL import Image, ImageDraw, ImageFont
print('기본 몸통',base_t.size,wid(base_t),'갑옷',G0['IM']['torso'].size,wid(G0['IM']['torso']))
shots=[]
# 기본 옷
gb={}; exec(open('rig13.py',encoding='utf8').read().split('\nN=32')[0],gb); shots.append(('기본 병사',gb['frame'](gb['idle'](0)),gb))
for k,lab in ((0,'갑옷: 지금'),(1.0,'갑옷: 기본 몸통 폭에 맞춤'),(.94,'갑옷: 조금 더 날씬하게')):
    g=build(k); shots.append((lab,g['frame'](g['idle'](0)),g)); print(lab,g['IM']['torso'].size,wid(g['IM']['torso']))
bg=(38,26,22); S=Image.new('RGB',(1920,640),bg); d=ImageDraw.Draw(S); font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',28)
for i,(lab,f,g) in enumerate(shots):
    GX,GY=g['GX'],g['GY']; z=f.crop((GX-130,GY-300,GX+200,GY+25)); z=z.resize((round(z.width*1.45),round(z.height*1.45)),Image.LANCZOS); S.paste(z,(10+i*478,110),z); d.text((30+i*478,30),lab,font=font,fill=(240,225,190))
S.save(out,quality=92)
