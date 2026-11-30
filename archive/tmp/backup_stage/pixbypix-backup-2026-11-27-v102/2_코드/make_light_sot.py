"""기획서의 가벼운 판을 만든다: 글과 표와 프롬프트는 그대로, 그림은 작게(가로 최대 720px, JPEG), 움직이는 그림은 첫 장만, 코드 묶음(zip)은 뺀다.
새 세션에 올리거나, 그림을 다시 가공하지 않는 세션(규칙, 전투, 구현, 화면)에 줄 때 씀. 쓰는 법: python3 make_light_sot.py [가로 720] [품질 62]"""
import re, base64, io, sys
from PIL import Image
W=int(sys.argv[1]) if len(sys.argv)>1 else 720; Q=int(sys.argv[2]) if len(sys.argv)>2 else 62
s=open('/home/claude/pixbypix-sot.html',encoding='utf-8').read(); n=[0,0]
def img(m):
    try:
        im=Image.open(io.BytesIO(base64.b64decode(m.group(2)))); im.seek(0); im=im.convert('RGBA'); bg=Image.new('RGB',im.size,(40,36,48)); bg.paste(im,(0,0),im); im=bg
        if im.width>W: im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
        b=io.BytesIO(); im.save(b,'JPEG',quality=Q); n[0]+=1; return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
    except Exception as e: n[1]+=1; return m.group(0)
s=re.sub(r'data:image/(png|jpeg|jpg|gif|webp);base64,([A-Za-z0-9+/=]+)',img,s)
s,k=re.subn(r'href="data:application/zip;base64,[A-Za-z0-9+/=]+"','href="#" title="가벼운 판에는 코드 묶음이 없음. 원본 기획서나 백업 zip 의 2_코드 를 볼 것"',s)
s=s.replace('<div class="meta">','<div class="meta" style="font-weight:700">가벼운 판 (그림은 작게 줄임, 코드 묶음 없음. 글·표·프롬프트·코드 원문은 원본과 같음) · ',1)
open('/home/claude/pixbypix-sot-light.html','w',encoding='utf-8').write(s); print('그림',n[0],'실패',n[1],'zip',k,'크기',len(s)//1024,'KB')
