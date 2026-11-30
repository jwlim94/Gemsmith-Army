import sys; sys.path.insert(0,'/home/claude/trailer')
from PIL import Image, ImageDraw
from sprites import sprite
import gemsword as GS
themed=GS.themed; mixed=GS.mixed; part=GS.part
guard={(2,0):('diamond','epic'),(2,1):('diamond','rare'),(2,2):('sapphire','rare'),(2,3):('diamond','rare'),(2,4):('sapphire','rare'),(2,5):('diamond','rare'),
       (0,6):('sapphire','rare'),(1,6):('diamond','rare'),(2,6):('moonstone','legend'),(3,6):('diamond','rare'),(4,6):('sapphire','rare'),(2,7):('obsidian','rare'),(2,8):('obsidian','rare'),(2,9):('sapphire','epic')}
def soldier(assign,scale,pal='knight',tilt=-14,builder=None):
    cell=scale*2.1; f=cell/66
    sw=(builder(assign) if builder else GS.build(assign,True)); sw=sw.resize((int(sw.width*f),int(sw.height*f)),Image.LANCZOS)
    hx,hy=225*f,(60+8*66)*f          # grip point inside sword image
    # rotate around grip
    big=Image.new('RGBA',(sw.width*3,sw.height*3),(0,0,0,0)); big.alpha_composite(sw,(int(big.width/2-hx),int(big.height/2-hy)))
    big=big.rotate(tilt,resample=Image.BICUBIC)
    spr=sprite('human',pal,scale)
    W=spr.width+int(cell*8); H=spr.height+int(cell*7)
    im=Image.new('RGBA',(W,H),(0,0,0,0)); sx=int(cell*2); sy=H-spr.height
    im.alpha_composite(spr,(sx,sy))
    px,py=sx+14.5*scale,sy+13.5*scale
    im.alpha_composite(big,(int(px-big.width/2),int(py-big.height/2)))
    # hand over grip
    d=ImageDraw.Draw(im); d.rectangle([px-scale,py-scale,px+scale,py+scale],fill=(222,180,140,255),outline=(18,12,10,255),width=max(1,scale//4))
    return im
if __name__=="__main__":
  soldier(themed,16).save('eq_big.png')
  def strip(items,gap=30):
      ims=[soldier(a,s,p) for a,s,p in items]; W=sum(i.width for i in ims)+gap*(len(ims)-1); H=max(i.height for i in ims)
      out=Image.new('RGBA',(W,H),(0,0,0,0)); x=0
      for i in ims: out.alpha_composite(i,(x,H-i.height)); x+=i.width+gap
      return out
  strip([(themed,6,'knight'),(themed,4,'knight')]).save('eq_actual.png')
  strip([(themed,8,'knight'),(guard,8,'hero'),(mixed,8,'berserker'),(part,8,'ember')]).save('eq_builds.png')
  a,b,c=[Image.open(f'eq_{n}.png') for n in ('big','actual','builds')]
  print(a.size,b.size,c.size)
  sh=Image.new('RGB',(a.width+max(b.width,c.width)+60,max(a.height,b.height+c.height+40)),(22,17,19))
  sh.paste(a,(0,0),a); sh.paste(b,(a.width+40,0),b); sh.paste(c,(a.width+40,b.height+30),c); sh.save('eq_preview.jpg',quality=88)
