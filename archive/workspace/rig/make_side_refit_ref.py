# 옆모습 조각을 다시 받기 위한 참고 그림: 받아 온 조각을 코드로 바로잡은 것(팔 구멍 자리 + 윤곽을 기본 몸통에 맞춤)을 그대로 붙인다.
# 모양과 자리는 이미 맞으므로 Leonardo 는 늘어나 뭉개진 곳만 깨끗하게 다시 그리면 된다. 사용: WID=n_short python3 make_side_refit_ref.py <옆모습 조각> <out.png>
import sys
piece,out=sys.argv[1],sys.argv[2]; sys.argv=[sys.argv[0],piece,'/tmp/x.gif','/tmp/x.jpg']
exec(open('armor_side_assemble.py',encoding='utf8').read().split("t0=IM['torso']; s=t0.height/P.height")[0])
k=600/P.height; im=P.resize((round(P.width*k),600),Image.LANCZOS); S=Image.new('RGBA',(1024,1024),(35,33,47,255)); S.alpha_composite(im,((1024-im.width)//2,212)); S.convert('RGB').save(out); print('ref',im.size,'hole at',round(hx*k+(1024-im.width)//2),round(hy*k+212))
