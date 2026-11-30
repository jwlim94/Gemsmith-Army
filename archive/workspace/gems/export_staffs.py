import json
from collections import Counter
from weapons_new import *
out={}
for f in frames_staff.FR:
    i=f['id']; a=build('staff',f); w=render('staff',f,a); bb=w.getbbox(); pad=30
    bb=(max(0,bb[0]-pad),max(0,bb[1]-pad),min(w.width,bb[2]+pad),min(w.height,bb[3]+pad)); wc=w.crop(bb); wc.save(f'/home/claude/rig/w_staff_{i}.png')
    hd=[c for c in f.get('head',[])]; mg=Counter(v[0] for c,v in a.items() if c in hd).most_common(1)[0][0] if hd else Counter(v[0] for v in a.values()).most_common(1)[0][0]
    al=np.asarray(wc)[...,3]>128; top=np.where(al.any(1))[0].min()
    out[i]=dict(fx=(256*S-bb[0])/wc.width,bottom=(bb[3]-pad-bb[1])/S*1.12,top=top/S*1.12,h=wc.height/S*1.12,col=GEMC[mg],name=f['name'],tier=f['tier'])
json.dump(out,open('/home/claude/rig/w_staffs.json','w'),ensure_ascii=False); print({k:(round(v['bottom']),round(v['top'])) for k,v in out.items()})
