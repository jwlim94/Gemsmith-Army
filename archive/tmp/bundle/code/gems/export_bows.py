import json, sys, copy
from weapons_new import *
ids=sys.argv[1:] or [f['id'] for f in frames_bow.FR]; out={}
_st=s3.stamp
def nostring(cv,part,colr,*a,**k):
    if tuple(colr)==(236,232,222): return            # the string is drawn per frame in the rig (it has to bend)
    return _st(cv,part,colr,*a,**k)
for i in ids:
    f0=frames_bow.BYID[i]; f=copy.deepcopy(f0); f['shape']=dict(f['shape'],arrows=0,beam=0); a=build('bow',f0)
    s3.stamp=nostring
    try: w=render('bow',f,a)
    finally: s3.stamp=_st
    bb=w.getbbox(); pad=30; bb=(max(0,bb[0]-pad),max(0,bb[1]-pad),min(w.width,bb[2]+pad),min(w.height,bb[3]+pad)); wc=w.crop(bb); wc.save(f'/home/claude/rig/w_bow_{i}.png')
    sh=f0['shape']; ar=[a[c] for c in sorted(f0['arrow'])]
    out[i]=dict(fx=(296*S-bb[0])/wc.width,fy=(256*S-bb[1])/wc.height,h=wc.height/S*1.12,B=sh['B']*1.12,H=(sh['H']-4)*1.12,head=GEMC[ar[-1][0]],fletch=GEMC[ar[0][0]],lv=max(v[1] for v in ar),name=f0['name'],tier=f0['tier'],arrows=sh.get('arrows',1),heads=[GEMC[v[0]] for v in ar],strcol=(GEMC[a[sorted(f0['string'])[0]][0]] if f0.get('string') else None),big=bool(sh.get('heavy') or sh.get('horn')))
json.dump(out,open('/home/claude/rig/w_bows.json','w'),ensure_ascii=False); print(out)
