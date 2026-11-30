# 갑옷 조각의 윤곽을 기본 몸통에 맞추기 전과 뒤를 비교. 사용: python3 armor_silhouette_check.py <out.jpg> <옆모습 조각> [<옆모습 조각> ...]
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]; pieces=sys.argv[2:]; os.environ.setdefault('WID','n_short')
src=open('armor_side_assemble.py',encoding='utf8').read().split('tail=tail.replace')[0]
def build(piece,sil):
    os.environ['SILFIT']=sil; sys.argv=['x',piece,'/tmp/x.gif','/tmp/x.jpg']; g={}; exec(src,g); return g
gb={}; sys.argv=['x']; exec(open('rig13.py',encoding='utf8').read().split('\nN=32')[0],gb)
def shot(g): f=g['frame'](g['idle'](0)); GX,GY=g['GX'],g['GY']; return f.crop((GX-110,GY-290,GX+150,GY+20))
cols=[('기본 병사',shot(gb))]
for p in pieces:
    n='천 갑옷' if 'cloth' in p else '비늘 갑옷'; cols.append((n+': 맞추기 전',shot(build(p,'0')))); cols.append((n+': 윤곽을 맞춘 뒤',shot(build(p,'1'))))
os.environ['SILFIT']='1'
bg=(38,26,22); w=1920//len(cols); S=Image.new('RGB',(1920,70+round(310*w/260)),bg); d=ImageDraw.Draw(S); font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',26)
for i,(l,f) in enumerate(cols):
    z=f.resize((w,round(310*w/260)),Image.LANCZOS); S.paste(z,(i*w,70),z); d.text((i*w+12,20),l,font=font,fill=(240,225,190))
S.save(out,quality=92)
