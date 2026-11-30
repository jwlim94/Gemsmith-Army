"""넓은 판용 보석 재질 그림을 받을 때 붙이는 그림 두 장을 만든다.
① 배치: 빈 판 네 장을 한 줄로(왼쪽부터 일반, 희귀, 영웅, 전설 자리). build_crystal.py 가 네 자루 그림을 x 위치로 나누는 것과 같은 배치.
② 재질: 기사 검 네 등급 그림에서 날만 오린 것(손잡이를 빼서 Leonardo 가 검을 따라 그리지 않게).
쓰는 법: python3 draw_panel_ref.py"""
import numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw
BG=(37,34,45); S=4; N=1024*S; o=Image.new('RGB',(N,N),BG); d=ImageDraw.Draw(o); w,h,gap=214,236,30; x0=(1024-(4*w+3*gap))//2; y0=(1024-h)//2
for i in range(4):
    x=x0+i*(w+gap); d.rounded_rectangle([(x-5)*S,(y0-5)*S,(x+w+5)*S,(y0+h+5)*S],radius=34*S,fill=(20,17,26)); d.rounded_rectangle([x*S,y0*S,(x+w)*S,(y0+h)*S],radius=30*S,fill=(200,202,214))
o.resize((1024,1024),Image.LANCZOS).save('pixbypix-layout-reference-4-panels.png')
a=np.asarray(Image.open('/mnt/user-data/uploads/a9be17b8-image.jpg').convert('RGB')); hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV); red=((hsv[...,0]<=6)|(hsv[...,0]>=158))&(hsv[...,1]>100)&(hsv[...,2]>55)
red=ndi.binary_opening(red,iterations=4); lab,n=ndi.label(red); ar=ndi.sum(red,lab,range(1,n+1)); sl=ndi.find_objects(lab); b=sl[int(np.argmax(ar))]; ytop,yb=b[0].start,b[0].stop; print('날 범위(가장 큰 붉은 덩어리 = 일반 등급의 날)',ytop,yb)
# 날이 있는 줄만 남김: 전설은 흰빛이 많아 붉은색으로는 못 잡으므로 "바탕이 아닌 것"으로 자른다. 가드는 날 밑동 아래라 줄 범위로 빠짐
bgc=np.median(a[:10,:10].reshape(-1,3),0); fg=np.abs(a.astype(int)-bgc).max(2)>38; rows=np.arange(a.shape[0])[:,None]; keep=fg&(rows>=ytop-80)&(rows<=yb-40)
out=np.empty_like(a); out[:]=BG; out[keep]=a[keep]
c=Image.fromarray(out).crop((0,max(0,ytop-140),a.shape[1],min(a.shape[0],yb+60))); c.thumbnail((1024,1024)); p=Image.new('RGB',(1024,1024),BG); p.paste(c,((1024-c.width)//2,(1024-c.height)//2)); p.save('pixbypix-material-reference-ruby-4-tiers-blades.png'); print('saved')
