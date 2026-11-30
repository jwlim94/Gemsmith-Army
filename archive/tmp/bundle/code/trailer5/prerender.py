# render soldier animation frames WITH transparency (the GIFs have a baked dark background)
import os, sys, math
sys.path.insert(0,'/home/claude/rig')
from PIL import Image
OUT='/home/claude/trailer5/spr/'
def load(script,wid):
    os.environ['WID']=wid; src=open(script).read(); ns={}; sys.argv=sys.argv[:1]; exec(compile(src[:src.index('N=32; S=480')],script,'exec'),ns); return ns
def box(ns): GX,GY=ns['GX'],ns['GY']; return (GX-260,GY-480,GX+460,GY+60)
def run(tag,ns,idle,att,get=lambda r:r):
    b=box(ns)
    for i in range(32):
        get(ns['frame'](idle(i/32))).crop(b).save(f'{OUT}{tag}_idle_{i:02d}.png'); get(ns['frame'](att(i/32))).crop(b).save(f'{OUT}{tag}_att_{i:02d}.png')
    print(tag,'ok',flush=True)
ns=load('rig_staff.py','arch'); run('staff',ns,ns['idle'],ns['attack'])
ns=load('rig_bow.py','light'); run('bow',ns,ns['idle'],ns['attack'],get=lambda r:r[0])
