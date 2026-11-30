from PIL import Image, ImageDraw, ImageFilter
P=66; BODY=64
cells=[(2,r) for r in range(6)]+[(c,6) for c in range(5)]+[(2,7),(2,8),(2,9)]
def build(assign,backing=False):
    W,H=5*P+120,10*P+120; ox,oy=60,60
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    if backing:
        S=3; b=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(b)
        for c,r in cells: d.rounded_rectangle([(ox+c*P-7)*S,(oy+r*P-7)*S,(ox+c*P+P+5)*S,(oy+r*P+P+5)*S],radius=10*S,fill=(74,64,68,255))
        for c,r in cells: d.rounded_rectangle([(ox+c*P-4)*S,(oy+r*P-4)*S,(ox+c*P+P+2)*S,(oy+r*P+P+2)*S],radius=8*S,fill=(12,10,11,255))
        im.alpha_composite(b.resize((W,H),Image.LANCZOS))
    n=int(320*BODY/200)
    for (c,r) in cells:
        a=assign.get((c,r))
        if not a: continue
        g=Image.open(f'out3/{a[0]}_{a[1]}.png').resize((n,n),Image.LANCZOS)
        im.alpha_composite(g,(int(ox+c*P+P/2-n/2-1),int(oy+r*P+P/2-n/2-1)))
    return im
mixed={(2,0):('emerald','rare'),(2,1):('topaz','epic'),(2,2):('amethyst','common'),(2,3):('ruby','rare'),(2,4):('turquoise','epic'),(2,5):('amber','rare'),
       (0,6):('sapphire','rare'),(1,6):('ruby','common'),(2,6):('opal','legend'),(3,6):('emerald','epic'),(4,6):('amethyst','rare'),(2,7):('diamond','rare'),(2,8):('amber','common'),(2,9):('alexandrite','rare')}
themed={(2,0):('ruby','epic'),(2,1):('ruby','rare'),(2,2):('ruby','rare'),(2,3):('topaz','rare'),(2,4):('ruby','rare'),(2,5):('ruby','common'),
        (0,6):('topaz','rare'),(1,6):('ruby','rare'),(2,6):('ruby','legend'),(3,6):('ruby','rare'),(4,6):('topaz','rare'),(2,7):('obsidian','rare'),(2,8):('obsidian','rare'),(2,9):('topaz','epic')}
part={k:v for k,v in themed.items() if k in [(2,3),(2,4),(2,5),(1,6),(2,6),(2,7),(2,8)]}
if __name__=="__main__":
  ims=[build(mixed),build(themed),build(themed,True),build(part,True)]
  for n,i in zip(['mixed','themed','themed_backing','partial_backing'],ims): i.save(f'gs_{n}.png')
  sh=Image.new('RGB',(4*450,780),(22,17,19))
  for k,i in enumerate(ims): sh.paste(i,(k*450,0),i)
  sh.save('gs_preview.jpg',quality=88); print(ims[0].size)
