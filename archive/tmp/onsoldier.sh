python3 ../plate_inner.py side_v2_facefit.jpg ff_grey.jpg 170 1005,1120 >/dev/null && python3 ../make_helm_prep.py ff_grey.jpg ff_grey_mask.png ff_prep.png >/dev/null && python3 - <<'P'
import numpy as np,cv2
from scipy import ndimage as ndi
a=cv2.imread('ff_prep.png'); v=cv2.cvtColor(a,cv2.COLOR_BGR2HSV)[...,2]
d=v<45; de=ndi.binary_erosion(d,iterations=9); lab,n=ndi.label(de); i=lab[1100,1180]
op=ndi.binary_dilation(lab==i,iterations=9)&d
disk=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); op=cv2.morphologyEx(op.astype(np.uint8),cv2.MORPH_CLOSE,disk(5))>0; op=ndi.binary_fill_holes(op)
cv2.imwrite('ff_opening.png',cv2.imread('ff_opening_src.png',0))
P
SCALE=0.278 python3 ../export_helm_wear_side.py art_helm_legend_plate.json ff_prep.png ff_prep_regions.png ff_opening.png /tmp/wear_ff.json -80 88 -197 >/dev/null && python3 - <<'P'
import json,io,base64,numpy as np,cv2
from PIL import Image
R=json.load(open('/home/claude/armor/rig_soldier.json'))['parts']; img=lambda u:Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')
outs=[]
for f,line in (('/tmp/wear_ff.json',True),('/tmp/wear_ff.json',False)):
    W=json.load(open(f)); S=4; c=Image.new('RGBA',(300*S,260*S),(110,70,190,255)); OX,OY=150,330
    def put(im,x,y,w,h): c.alpha_composite(im.resize((round(w*S),round(h*S)),Image.LANCZOS),(round((x+OX)*S),round((y+OY)*S)))
    for k in ('torso','head'):
        P=R[k]; put(img(P['src']),P['ox']-P['w']*P['fx'],P['oy']-P['h']*P['fy'],P['w'],P['h'])
    put(img(W['piece']),W['ox'],W['oy'],W['w'],W['h'])
    if line:
        P=R['head']; hm=Image.new('RGBA',c.size,(0,0,0,0)); hm.alpha_composite(img(P['src']).resize((round(P['w']*S),round(P['h']*S))),(round((P['ox']-P['w']*P['fx']+OX)*S),round((P['oy']-P['h']*P['fy']+OY)*S)))
        m=np.asarray(hm)[...,3]>128; e=m&~cv2.erode(m.astype(np.uint8),np.ones((7,7))).astype(bool); arr=np.asarray(c).copy(); arr[e]=(255,40,40,255); c=Image.fromarray(arr)
    outs.append(c.crop((150,80,1150,1000)).convert('RGB'))
o=Image.new('RGB',(2000,920)); [o.paste(x,(i*1000,0)) for i,x in enumerate(outs)]; o.save('helm_facefit_on_soldier.jpg',quality=88); o.resize((1400,644)).save('/tmp/v/fos.jpg')
P
