# 세공 화면의 '움직이는 병사'를 위한 자료: 병사의 부품 그림(조립 크기)과 기준점, 팔 길이, 기본 검. 세공 화면(tpl.html 의 drawTroop)이 rig13.py 의 조립과 동작을 그대로 옮겨 그린다.
# 사용: WID=n_short python3 export_rig.py <out.json>
import sys, json, io, base64
out=sys.argv[1]
exec(open('rig13.py',encoding='utf8').read().split('\nN=32')[0])
def uri(im):
    b=io.BytesIO(); im.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
parts={k:dict(src=uri(IM[k]),w=IM[k].width,h=IM[k].height,fx=A[k][0][0],fy=A[k][0][1],ox=A[k][1][0],oy=A[k][1][1]) for k in ('far','sleevefar','footr','footl','torso','head','helmet','arm','sleeve','sword')}
json.dump(dict(parts=parts,ARML=ARML,sword=dict(blade=WM['blade'],col=WM['col']),K=K,swordK=1.12*K*820/850),open(out,'w'))
print('rig',out,{k:(v['w'],v['h']) for k,v in parts.items()},'ARML',round(ARML,1))
