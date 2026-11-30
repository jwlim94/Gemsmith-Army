import sys, os, math, copy, json
from weapons_new import *
def bow_img(fid, arrows=False):
    f=copy.deepcopy(frames_bow.BYID[fid])
    if not arrows: f['shape']=dict(f['shape'],arrows=0)
    a=build('bow',frames_bow.BYID[fid]); w=render('bow',f,a); bb=w.getbbox(); pad=30
    bb=(max(0,bb[0]-pad),max(0,bb[1]-pad),min(w.width,bb[2]+pad),min(w.height,bb[3]+pad)); wc=w.crop(bb)
    F=1.12; wi=wc.resize((round(wc.width*F/S),round(wc.height*F/S)),Image.LANCZOS)
    return wi,((296*S-bb[0])/wc.width,(256*S-bb[1])/wc.height),f,a
if __name__=='__main__':
    rig=open('/home/claude/rig/rig11.py').read(); ns={}; cwd=os.getcwd(); os.chdir('/home/claude/rig'); sys.argv=sys.argv[:1]
    exec(compile(rig[:rig.index('def frame(')],'rig11','exec'),ns); os.chdir(cwd)
    K=ns['K']; GX,GY=ns['GX'],ns['GY']; A=ns['A']; IM=ns['IM']; put=ns['put']
    GS=1.044; g0=Image.open('/home/claude/soldier_base/arm_grip_pole.png'); IM['grip']=g0.resize((round(g0.width*GS*K),round(g0.height*GS*K)),Image.LANCZOS); SH=(46,-132); A['grip']=((10/176,10/118),SH); HV=(120*GS*K,40*GS*K)
    out=Image.new('RGB',(520*3,500),(38,26,22))
    for n,fid in enumerate(('hunt','long','light')):
        wi,anc,f,a=bow_img(fid); IM['bow']=wi; A['bow']=(anc,(0,0)); ga=-10; r=math.radians(ga)
        hand=(GX+SH[0]+HV[0]*math.cos(r)-HV[1]*math.sin(r),GY+SH[1]+HV[0]*math.sin(r)+HV[1]*math.cos(r))
        cv=Image.new('RGBA',(ns['CW'],ns['CH']),(0,0,0,0)); hp=(GX+A['head'][1][0],GY+A['head'][1][1])
        for lay in (put('footr'),put('footl'),put('torso'),put('bow',7,at=hand),put('grip',ga),put('head'),put('helmet',piv=hp),put('arm',-6),put('sleeve',-6)): cv.alpha_composite(lay)
        sh=Image.new('RGBA',cv.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse([GX-62,GY-8,GX+62,GY+8],fill=(0,0,0,95)); sh.alpha_composite(cv)
        out.paste(sh.crop((GX-200,GY-440,GX+320,GY+60)),(n*520,0),sh.crop((GX-200,GY-440,GX+320,GY+60)))
    out.save('/home/claude/rig/bow_idle.png'); print('ok')
