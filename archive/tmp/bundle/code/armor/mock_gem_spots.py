# 보석을 가슴판 전체가 아니라 장식 자리에만 박는 방식의 시안 (2026-11-28). 보관함의 보석 그림을 갑옷 빈 틀의 자리에 그대로 얹어 본다.
# 윗줄: 영웅 비늘 갑옷(영웅 사파이어), 아랫줄: 전설 금장 갑옷(전설 루비). 왼쪽: 장식 자리만(목 장식 1 + 허리띠 장식 3 + 어깨 못), 오른쪽: 거기에 가슴 한가운데 큰 보석 1
# 사용: python3 mock_gem_spots.py <out.jpg>
import sys, io, base64, re
sys.path.insert(0, '/home/claude/uxopts'); import build as B
from PIL import Image, ImageDraw, ImageFilter
G = B.gems(); gem = lambda k: Image.open(io.BytesIO(base64.b64decode(G[k].split(',')[1]))).convert('RGBA')
def put(im, g, x, y, d):
    g = g.resize((d, d), Image.LANCZOS); sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); a = g.split()[3].point(lambda v: int(v * .55))
    sh.paste((10, 6, 24, 255), (int(x - d / 2 + d * .03), int(y - d / 2 + d * .07)), a); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(d * .04))); im.alpha_composite(g, (int(x - d / 2), int(y - d / 2)))
def ring(im, x, y, d, col, hi):
    dr = ImageDraw.Draw(im); r = d / 2
    dr.ellipse([x - r - 8, y - r - 8, x + r + 8, y + r + 8], fill=(30, 20, 34, 255)); dr.ellipse([x - r, y - r, x + r, y + r], fill=col); dr.ellipse([x - r * .86, y - r * .86 - 3, x + r * .86, y + r * .86 - 3], fill=hi); dr.ellipse([x - r * .74, y - r * .74, x + r * .74, y + r * .74], fill=(40, 30, 52, 255))
SPOT = dict(
 scale=dict(src='scale_chibi_blank_2048.jpg', gem='3_영웅_사파이어', collar=(1025, 678, 150), belt=[(1025 + dx, 1362, 118) for dx in (-112, 0, 112)],
            studs=[(621, 619), (635, 690), (600, 885), (515, 975), (1428, 619), (1415, 690), (1450, 885), (1536, 975)], stud=64, med=(1025, 1010, 300), metal=((150, 150, 176, 255), (214, 214, 232, 255))),
 legend=dict(src='legend_blank_2048.jpg', gem='4_전설_루비', collar=(1021, 669, 132), belt=[(1022 + dx, 1456, 112) for dx in (-118, 0, 118)],
            studs=[(615, 606), (515, 969), (1431, 606), (1535, 969)], stud=72, med=(1022, 1000, 320), metal=((196, 150, 44, 255), (250, 222, 120, 255))))
tiles = []
for k in ('scale', 'legend'):
    P = SPOT[k]; g = gem(P['gem'])
    for med in (False, True):
        im = Image.open(P['src']).convert('RGBA')
        if med: x, y, d = P['med']; ring(im, x, y, d * 1.18, *P['metal']); put(im, g, x, y, d)
        put(im, g, *P['collar'])
        for x, y, d in P['belt']: put(im, g, x, y, d)
        for x, y in P['studs']: put(im, g, x, y, P['stud'])
        tiles.append(im.convert('RGB').crop((420, 430, 1630, 1600))); im.convert('RGB').resize((1024, 1024), Image.LANCZOS).save(f'pixbypix-gem-spots-{k}-{"center" if med else "basic"}-reference-1024.png')   # Leonardo 에 붙일 낱장
w, h = tiles[0].size; c = Image.new('RGB', (w * 2, h * 2)); [c.paste(t, ((i % 2) * w, (i // 2) * h)) for i, t in enumerate(tiles)]
c.thumbnail((2000, 2000)); c.save(sys.argv[1], quality=90); print(c.size)
