# 가죽만 밝게(가운데 밝기 올리고 어두운 윤곽은 유지), 옆모습은 정면 색(덜 붉게)에 맞춤. 회색 띠·금·구멍·배경은 안 건드림
import sys,numpy as np,cv2
src,dst,tL,ta,tb=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:6])
im=cv2.imread(src); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(float); lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(float)
H,S,V=hsv[...,0]*2,hsv[...,1]/255,hsv[...,2]/255
m=(((H<30)|(H>285))&(S>.22)&(V>.08)).astype(np.float32)
w=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),(0,0),3)*np.clip((V-.06)/.10,0,1)      # 아주 어두운 윤곽선은 그대로
L=lab[...,0]; sel=m>0
med=np.median(L[sel]); g=np.log(tL/255)/np.log(med/255)        # 가운데 밝기를 tL로 맞추는 감마
L2=255*(L/255)**g
a2=lab[...,1]+(ta-lab[...,1][sel].mean()); b2=lab[...,2]+(tb-lab[...,2][sel].mean())
out=lab.copy(); out[...,0]=L*(1-w)+L2*w; out[...,1]=lab[...,1]*(1-w)+a2*w; out[...,2]=lab[...,2]*(1-w)+b2*w
r=cv2.cvtColor(np.clip(out,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR); cv2.imwrite(dst,r,[cv2.IMWRITE_JPEG_QUALITY,95]); print('median',med,'->',tL,'gamma',round(g,2))
