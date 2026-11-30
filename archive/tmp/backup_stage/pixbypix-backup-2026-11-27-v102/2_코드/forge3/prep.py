"""Knight sword from Leonardo art: blank metal frame + four ruby-filled grades -> metal layer, 4 grade textures aligned to the frame, cell grid."""
import numpy as np, cv2, json, io, base64
from PIL import Image
from scipy import ndimage as ndi
U='/mnt/user-data/uploads/'
def cut(path):
    a=np.asarray(Image.open(path).convert('RGB')).copy(); h,w=a.shape[:2]; mask=np.zeros((h+2,w+2),np.uint8); bg=a.copy()
    for seed in [(3,3),(w-4,3),(3,h-4),(w-4,h-4),(w//2,3),(w//2,h-4),(3,h//2),(w-4,h//2)]:
        cv2.floodFill(bg,mask,seed,(255,0,255),(14,14,14),(22,18,14),flags=cv2.FLOODFILL_FIXED_RANGE|(255<<8)|4)
    m=(mask[1:-1,1:-1]==0).astype(np.uint8)*255; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m); keep=[i for i in range(1,n) if st[i,4]>400]; return a,np.isin(lab,keep)
# ---- blank frame
A,al=cut(U+'4c27af13-image.jpg'); ys,xs=np.where(al); X0,Y0,X1,Y1=xs.min()-3,ys.min()-3,xs.max()+4,ys.max()+4
A=A[Y0:Y1,X0:X1]; al=al[Y0:Y1,X0:X1]; hsv=cv2.cvtColor(A,cv2.COLOR_RGB2HSV)
grey=(hsv[...,1]<46)&(hsv[...,2]>118)&al; grey=ndi.binary_opening(grey,iterations=2)
lab,n=ndi.label(grey); sl=ndi.find_objects(lab); areas=ndi.sum(grey,lab,range(1,n+1)); order=np.argsort(-areas)[:8]
comps=[(int(areas[i]),sl[i][1].start,sl[i][0].start,sl[i][1].stop,sl[i][0].stop,i+1) for i in order]
print('blank frame',A.shape,'grey comps (area,x0,y0,x1,y1):',[c[:5] for c in comps])
json.dump(dict(box=[int(X0),int(Y0),int(X1),int(Y1)],comps=[[int(v) for v in c] for c in comps]),open('blank.json','w'))
np.save('blank_lab.npy',lab); Image.fromarray(np.dstack([A,al.astype(np.uint8)*255]),'RGBA').save('blank.png')
# ---- ruby grades
T=np.asarray(Image.open(U+'8c68d2bc-image.jpg').convert('RGB')); th=cv2.cvtColor(T,cv2.COLOR_RGB2HSV)
red=((th[...,0]<9)|(th[...,0]>168))&(th[...,1]>95)&(th[...,2]>70); red=ndi.binary_closing(red,iterations=3); red=ndi.binary_fill_holes(red); red=ndi.binary_opening(red,iterations=2)
lab2,n2=ndi.label(red); sl2=ndi.find_objects(lab2); ar2=ndi.sum(red,lab2,range(1,n2+1))
big=[(int(ar2[i]),sl2[i][1].start,sl2[i][0].start,sl2[i][1].stop,sl2[i][0].stop,i+1) for i in range(n2) if ar2[i]>1500]
big.sort(key=lambda c:(c[1]+c[3])/2); print('ruby comps',len(big)); [print('  ',c[:5]) for c in big]
json.dump([[int(v) for v in c] for c in big],open('ruby.json','w')); np.save('ruby_lab.npy',lab2)
