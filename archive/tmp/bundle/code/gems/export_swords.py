import json, numpy as np
from weapons_new import *
out={}
for i in ('dagger','short','saber','long','falchion','knight','king','fork'):
    f=frames2.BYID[i]; a=build('sword',f); w=render('sword',f,a); bb=w.getbbox(); pad=30; gx,gy=KIND['sword'][3](i)
    bb=(max(0,bb[0]-pad),max(0,bb[1]-pad),min(w.width,bb[2]+pad),min(w.height,bb[3]+pad)); wc=w.crop(bb); wc.save(f'/home/claude/rig/w_sword_{i}.png')
    from collections import Counter
    mg=Counter(v[0] for v in a.values()).most_common(1)[0][0]
    out[i]=dict(fx=(gx*S-bb[0])/wc.width,fy=(gy*S-bb[1])/wc.height,blade=(gy*S-bb[1]-pad)/S*1.12,col=GEMC[mg],name=f['name'],tier=f['tier'],cells=len(f['cells']))
json.dump(out,open('/home/claude/rig/w_swords.json','w'),ensure_ascii=False); print(out)
