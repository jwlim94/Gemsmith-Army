import sys, os, json, io, base64
import numpy as np
from PIL import Image, ImageDraw
sys.argv=['x','/home/claude/armor/cloth_side_blank_2048.jpg','/tmp/x.gif','/tmp/x.jpg']
os.environ['WID']='n_short'
src=open('armor_side_assemble.py',encoding='utf8').read().split('tail=tail.replace')[0]
def build(piece,env={}):
    for k,v in env.items(): os.environ[k]=v
    sys.argv[1]=piece; g={}; exec(src,g); return g
gb={}; exec(open('rig13.py',encoding='utf8').read().split('\nN=32')[0],gb)
def shot(g):
    f=g['frame'](g['idle'](0)); GX,GY=g['GX'],g['GY']; return f.crop((GX-110,GY-290,GX+150,GY+20))
def sil(g):
    # 몸통만: 윤곽 비교
    t=g['IM']['torso']; (fx,fy),(ox,oy)=g['A']['torso']; return t,(round(ox-t.width*fx),round(oy-t.height*fy))
shots=[('기본',shot(gb),gb)]
for lab,p in (('비늘','/home/claude/armor/scale_chibi_side_blank_2048.jpg'),('천','/home/claude/armor/cloth_side_blank_2048.jpg')):
    g=build(p); shots.append((lab,shot(g),g))
S=Image.new('RGB',(260*3*2,310*2+300),(40,30,30))
for i,(l,f,g) in enumerate(shots):
    z=f.resize((520,620),Image.LANCZOS); S.paste(z,(i*520,0),z)
# 윤곽 겹치기
cols=[(255,255,255),(90,160,255),(255,120,60)]; O=Image.new('RGB',(600,300),(20,20,20)); d=ImageDraw.Draw(O)
for i,(l,f,g) in enumerate(shots):
    t,(x,y)=sil(g); a=np.asarray(t.split()[3])>128
    from scipy import ndimage as ndi
    e=a&~ndi.binary_erosion(a,iterations=1); ys,xs=np.where(e)
    for yy,xx in zip(ys,xs): O.putpixel((int(150+(x+xx)*1.0),int(250+(y+yy)*1.0)),cols[i])
    print(l,'torso size',t.size,'pos',x,y,'x range',x,x+t.width,'y range',y,y+t.height)
S.paste(O.resize((1200,600),Image.NEAREST).crop((0,150,1200,450)),(0,620)); S.save('/tmp/cmp_back.jpg',quality=88)
