"""eight staff frames: crafting view, battle silhouette, soldier."""
import math, json
from soldier3 import *
import soldier3 as s3
import soldier5, soldier6
from soldier6 import unit
from frames import tex_stamp, IRON

P = s3.P
C = lambda c, r0, r1: [(c, r) for r in range(r0, r1 + 1)]
FR = [
    dict(id='wand', tier='일반', name='막대', cols=1, rows=5, head=[(0, 0)], orn=[], shaft=C(0, 1, 4)),
    dict(id='novice', tier='일반', name='수습 지팡이', cols=3, rows=6, head=[(1, 0)], orn=[(0, 1), (2, 1)], shaft=C(1, 1, 5)),
    dict(id='crook', tier='희귀', name='갈고리 지팡이', cols=2, rows=8, head=[(1, 2)], orn=[(0, 0), (1, 0), (1, 1)], shaft=C(0, 1, 7)),
    dict(id='double', tier='희귀', name='쌍구슬 지팡이', cols=3, rows=9, head=[(1, 0), (1, 8)], orn=[(0, 1), (2, 1), (0, 7), (2, 7)], shaft=C(1, 1, 7)),
    dict(id='crescent', tier='영웅', name='초승달 지팡이', cols=3, rows=9, head=[(1, 1)], orn=[(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0)], shaft=C(1, 3, 8)),
    dict(id='triple', tier='영웅', name='세 구슬 지팡이', cols=5, rows=8, head=[(0, 0), (2, 0), (4, 0)], orn=[(0, 1), (2, 1), (4, 1)] + [(c, 2) for c in range(5)], shaft=C(2, 3, 7)),
    dict(id='arch', tier='전설', name='대마법사 지팡이', cols=5, rows=10, head=[(c, r) for r in range(3) for c in (1, 2, 3)], orn=[(0, 1), (4, 1), (1, 3), (3, 3), (2, 9)], shaft=C(2, 3, 8)),
    dict(id='ring', tier='전설', name='고리 지팡이', cols=5, rows=10, head=[(c, r) for r in range(3) for c in (1, 2, 3) if (c, r) != (2, 1)], orn=[(0, 1), (4, 1), (1, 3), (3, 3), (2, 9)], shaft=C(2, 3, 8)),
]
PARTS = ('head', 'orn', 'shaft')
for f in FR:
    f['cells'] = sum((f.get(k, []) for k in PARTS), [])
    cs = set(f['cells'])
    seen, todo = set(), [f['cells'][0]]
    while todo:
        c = todo.pop()
        if c in seen:
            continue
        seen.add(c)
        todo += [n for n in ((c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)) if n in cs]
    assert seen == cs, (f['id'], cs - seen)
BYID = {f['id']: f for f in FR}
EDGE = dict(head=(150, 112, 190), orn=(176, 138, 66), shaft=(126, 82, 52))
SLOT = dict(head=((102, 86, 122), (74, 62, 90)), orn=((112, 96, 66), (82, 70, 50)), shaft=((92, 66, 48), (66, 48, 36)))


def col(a):
    return lite(GEM[a[0]], .18) if a else IRON


def craft(f, assign, pitch=44):
    Sx = 3
    W_, H_ = 5 * pitch + 30, 10 * pitch + 30
    ox = (W_ - f['cols'] * pitch) // 2
    oy = (H_ - f['rows'] * pitch) // 2
    b = Image.new('RGBA', (W_ * Sx, H_ * Sx), (0, 0, 0, 0))
    d = ImageDraw.Draw(b)
    part = {c: k for k in PARTS for c in f.get(k, [])}
    box = lambda c, r, g: [(ox + c * pitch - g) * Sx, (oy + r * pitch - g) * Sx, (ox + c * pitch + pitch + g) * Sx, (oy + r * pitch + pitch + g) * Sx]
    for c, r in f['cells']:
        d.rounded_rectangle(box(c, r, 5), radius=9 * Sx, fill=EDGE[part[(c, r)]] + (255,))
    for c, r in f['cells']:
        d.rounded_rectangle(box(c, r, 2), radius=7 * Sx, fill=(14, 11, 13, 255))
    for c, r in f['cells']:
        if not assign.get((c, r)):
            x0, y0, w = ox + c * pitch + 3, oy + r * pitch + 3, pitch - 6
            d.rounded_rectangle([x0 * Sx, y0 * Sx, (x0 + w) * Sx, (y0 + w) * Sx], radius=5 * Sx, fill=SLOT[part[(c, r)]][0] + (255,))
            d.rounded_rectangle([(x0 + 4) * Sx, (y0 + 4) * Sx, (x0 + w - 4) * Sx, (y0 + w - 4) * Sx], radius=3 * Sx, fill=SLOT[part[(c, r)]][1] + (255,))
    im = b.resize((W_, H_), Image.LANCZOS)
    n = int(320 * (pitch - 2) / 200)
    for (c, r) in f['cells']:
        a = assign.get((c, r))
        if a:
            g = Image.open(f'out3/{a[0]}_{a[1]}.png').resize((n, n), Image.LANCZOS)
            im.alpha_composite(g, (int(ox + c * pitch + pitch / 2 - n / 2), int(oy + r * pitch + pitch / 2 - n / 2)))
    return im


def staff_layer(f, assign):
    cv = Image.new('RGBA', (W * S, W * S), (0, 0, 0, 0))
    st = s3.stamp
    g = lambda cells: [col(assign.get(c)) for c in cells]
    hd = g(f['head'])
    on = g(f['orn']) or [GOLD]
    sh = [[mix(WOOD, c, .6) if assign.get(k) else mix(WOOD, IRON, .35)] for k, c in zip(f['shaft'], g(f['shaft']))]

    def orb(x, y, r, c, ol=5):
        if isinstance(c, list):
            tex_stamp(cv, P().ell(x, y, r, r), c, ol)
        else:
            st(cv, P().ell(x, y, r, r), c, ol)
        st(cv, P().ell(x - r * .32, y - r * .36, r * .34, r * .26), (255, 255, 255), 0, None, 175)

    def shaft(y0, y1, w=6):
        tex_stamp(cv, P().rr(256 - w, y0, 256 + w, y1, 6), sh, 5)
    i = f['id']
    if i == 'wand':
        shaft(152, 322, 6)
        orb(256, 138, 16, hd[0])
    elif i == 'novice':
        shaft(98, 350)
        tex_stamp(cv, P().poly([(238, 114), (228, 76), (240, 70), (249, 98), (263, 98), (272, 70), (284, 76), (274, 114)]), [on], 5)
        orb(256, 62, 20, hd[0])
    elif i == 'crook':
        shaft(70, 352)
        pts = [(256 + 26 - 26 * math.cos(a), 74 - 30 * math.sin(a)) for a in [math.pi * k / 16 for k in range(17)]]
        pts += [(308, 74), (308, 92)]
        tex_stamp(cv, P().line(pts, 13), [on], 5)
        orb(308, 112, 16, hd[0])
    elif i == 'double':
        shaft(84, 338)
        tex_stamp(cv, P().rr(236, 80, 276, 94, 5), [on[:2]], 4)
        tex_stamp(cv, P().rr(238, 328, 274, 342, 5), [on[2:]], 4)
        orb(256, 58, 20, hd[0])
        orb(256, 356, 15, hd[1])
    elif i == 'crescent':
        shaft(116, 352)
        outer = [(256 + 50 * math.cos(a), 66 + 52 * math.sin(a)) for a in [math.radians(-28 + k * (236 / 30)) for k in range(31)]]
        inner = [(256 + 33 * math.cos(a), 54 + 36 * math.sin(a)) for a in [math.radians(-10 + k * (200 / 30)) for k in range(31)]]
        tex_stamp(cv, P().poly(outer + inner[::-1]), [[on[0], on[3], on[6]]], 5)
        orb(256, 58, 17, hd[0])
    elif i == 'triple':
        shaft(112, 346)
        for (x0, x1, yt), c in zip(((218, 208, 72), (256, 256, 62), (294, 304, 72)), (on[0], on[1], on[2])):
            st(cv, P().line([(x0, 108), (x1, yt)], 10), c, 4)
        tex_stamp(cv, P().rr(204, 102, 308, 118, 7), [on[3:]], 5)
        orb(208, 56, 14, hd[0])
        orb(256, 44, 17, hd[1])
        orb(304, 56, 14, hd[2])
    elif i in ('arch', 'ring'):
        shaft(104, 346, 7)
        for sg, c in ((-1, on[0]), (1, on[1])):
            st(cv, P().poly([(256 + sg * 30, 78), (256 + sg * 70, 40), (256 + sg * 62, 80), (256 + sg * 34, 96)]), c, 5)
        tex_stamp(cv, P().rr(236, 98, 276, 114, 6), [[on[2], on[3]]], 5)
        st(cv, P().poly([(256, 338), (272, 354), (256, 372), (240, 354)]), on[4], 5)
        if i == 'arch':
            grid = [[col(assign.get((c, r))) for c in (1, 2, 3)] for r in range(3)]
            orb(256, 58, 36, grid, 6)
        else:
            cells = {c: col(assign.get(c)) for c in f['head']}
            avg = tuple(sum(v[k] for v in cells.values()) // len(cells) for k in range(3))
            grid = [[cells.get((c, r), avg) for c in (1, 2, 3)] for r in range(3)]
            m = P().ell(256, 58, 40, 40)
            m.ell(256, 58, 24, 24, 0)
            tex_stamp(cv, m, grid, 6)
            st(cv, P().ell(256, 58, 9, 9), lite(avg, .6), 3)
    return cv


CUR = {}
_prev = s3.weapon_layer


def _wl(kind, gems):
    if kind in CUR:
        return staff_layer(*CUR[kind])
    return _prev(kind, gems)


s3.weapon_layer = _wl
for f in FR:
    soldier5.WPN['st_' + f['id']] = (-6, (2, -40))
soldier5.WPN['st_wand'] = (-14, (2, -12))


def main_gem(f, assign):
    from collections import Counter
    c = Counter(a[0] for k, a in assign.items() if a and k in f['head'])
    return c.most_common(1)[0][0]


def fill(f, spec, gt):
    out = {}
    for part, names in spec.items():
        if isinstance(names, str):
            names = [names]
        for k, c in enumerate(f[part]):
            out[c] = (names[k % len(names)], gt)
    return out


GLOW = {'일반': .25, '희귀': .45, '영웅': .65, '전설': .9}
GT = {'일반': 'common', '희귀': 'rare', '영웅': 'epic', '전설': 'legend'}
BUILD = dict(
    wand=(dict(head='amber', shaft='amber'), None, None),
    novice=(dict(head='sapphire', orn='topaz', shaft='sapphire'), 'cloth', None),
    crook=(dict(head='emerald', orn='topaz', shaft=['emerald', 'emerald', 'emerald', 'topaz', 'topaz', 'topaz', 'topaz']), 'cloth', 'cloth'),
    double=(dict(head=['ruby', 'sapphire'], orn=['topaz', 'topaz', 'diamond', 'diamond'], shaft=['ruby', 'ruby', 'ruby', 'amethyst', 'sapphire', 'sapphire', 'sapphire']), 'cloth', 'leather'),
    crescent=(dict(head='diamond', orn=['sapphire', 'sapphire', 'sapphire', 'amethyst', 'sapphire', 'sapphire', 'sapphire'], shaft='amethyst'), 'cloth', 'cloth'),
    triple=(dict(head=['ruby', 'topaz', 'emerald'], orn=['ruby', 'topaz', 'emerald', 'ruby', 'ruby', 'topaz', 'emerald', 'emerald'], shaft='topaz'), 'cloth', 'leather'),
    arch=(dict(head=['amethyst', 'ruby', 'amethyst', 'ruby', 'amber', 'ruby', 'amethyst', 'ruby', 'amethyst'], orn=['topaz', 'topaz', 'amber', 'amber', 'topaz'], shaft='amethyst'), 'cloth', 'cloth'),
    ring=(dict(head=['diamond', 'turquoise', 'diamond', 'turquoise', 'turquoise', 'diamond', 'turquoise', 'diamond'], orn=['topaz', 'topaz', 'diamond', 'diamond', 'topaz'], shaft='turquoise'), 'cloth', 'plate'),
)


def card(f):
    spec, hel, arm = BUILD[f['id']]
    a = fill(f, spec, GT[f['tier']])
    glow = GLOW[f['tier']]
    mg = main_gem(f, a)
    im = Image.new('RGBA', (1130, 480), (0, 0, 0, 0))
    im.alpha_composite(craft(f, {}), (0, 5))
    im.alpha_composite(craft(f, a), (240, 5))
    L = staff_layer(f, a)
    al = L.getchannel('A').filter(ImageFilter.GaussianBlur(12 * S))
    gi = Image.new('RGBA', L.size, lite(GEM[mg], .25) + (0,))
    gi.putalpha(al.point(lambda v: int(min(255, v * glow))))
    gi.alpha_composite(L)
    im.alpha_composite(gi.crop((106 * S, 0, 406 * S, 386 * S)).resize((300, 386), Image.LANCZOS), (490, 50))
    k = 'st_' + f['id']
    CUR[k] = (f, a)
    u = unit(helmet=hel, armor=arm, weapon=k, gems=(mg,), hgem=mg, agem=mg, glow=glow)
    im.alpha_composite(u.crop((330, 0, 730, 490)).resize((340, 417), Image.LANCZOS), (790, 28))
    return im


if __name__ == '__main__':
    import os
    os.makedirs('frs', exist_ok=True)
    pv = Image.new('RGB', (2260, 4 * 480), (24, 18, 22))
    meta = []
    for n, f in enumerate(FR):
        c = card(f)
        c.save(f"frs/{f['id']}.png")
        pv.paste(c, ((n % 2) * 1130, (n // 2) * 480), c)
        meta.append(dict(id=f['id'], tier=f['tier'], name=f['name'], max=len(f['cells'])))
        print(meta[-1])
    json.dump(meta, open('frs/meta.json', 'w'), ensure_ascii=False)
    pv.resize((1700, 1444)).save('frs/preview.png')
