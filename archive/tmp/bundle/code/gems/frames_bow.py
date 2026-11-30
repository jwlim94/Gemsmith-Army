"""eight bow frames: crafting view, battle silhouette, soldier."""
import math, json
from soldier3 import *
import soldier3 as s3
import soldier5, soldier6
from soldier6 import unit
from frames import tex_stamp, IRON
import frames as F1

P = s3.P
C = lambda c, r0, r1: [(c, r) for r in range(r0, r1 + 1)]
FR = [
    dict(id='tiny', tier='일반', name='단궁', cols=3, rows=3, limb=[(0, 0), (1, 0), (1, 2), (0, 2)], grip=[(1, 1)], arrow=[(0, 1), (2, 1)],
         shape=dict(H=84, B=30, t0=10, t1=5)),
    dict(id='hunt', tier='일반', name='사냥 활', cols=3, rows=5, limb=[(0, 0), (1, 0), (1, 1), (1, 3), (1, 4), (0, 4)], grip=[(1, 2)], arrow=[(0, 2), (2, 2)],
         shape=dict(H=106, B=38, t0=10, t1=5)),
    dict(id='long', tier='희귀', name='장궁', cols=3, rows=9, limb=[(0, 0)] + C(1, 0, 3) + C(1, 5, 8) + [(0, 8)], grip=[(1, 4)], arrow=[(0, 4), (2, 4)],
         shape=dict(H=140, B=40, t0=10, t1=4)),
    dict(id='recurve', tier='희귀', name='각궁', cols=4, rows=7,
         limb=[(2, 0), (1, 0), (1, 1), (1, 2), (2, 2), (2, 4), (1, 4), (1, 5), (1, 6), (2, 6)], grip=[(2, 3)], arrow=[(1, 3), (3, 3)],
         shape=dict(H=118, B=42, t0=11, t1=5, R=46)),
    dict(id='war', tier='영웅', name='전쟁 활', cols=5, rows=7, limb=[(0, 0)] + C(1, 0, 6) + [(0, 6), (2, 2), (2, 4)], grip=[(2, 3)], arrow=[(0, 3), (3, 3), (4, 3)],
         shape=dict(H=126, B=48, t0=17, t1=7, heavy=1)),
    dict(id='triple', tier='영웅', name='세발 활', cols=4, rows=7, limb=[(0, 0)] + C(1, 0, 2) + C(1, 4, 6) + [(0, 6)], grip=[(1, 3)],
         arrow=[(2, 1), (0, 3), (2, 3), (3, 3), (2, 5)], shape=dict(H=120, B=42, t0=11, t1=5, arrows=3)),
    dict(id='horn', tier='전설', name='용뿔 활', cols=5, rows=9,
         limb=[(0, 0), (1, 0), (1, 1)] + C(2, 1, 3) + C(2, 5, 7) + [(1, 7), (1, 8), (0, 8)] + C(3, 2, 6), grip=[(2, 4)], arrow=[(0, 4), (1, 4), (4, 4)],
         shape=dict(H=138, B=50, t0=16, t1=6, horn=1, plate=1)),
    dict(id='light', tier='전설', name='빛시위 활', cols=4, rows=7, string=C(0, 0, 6), limb=[(1, 0), (2, 0)] + C(2, 1, 2) + C(2, 4, 5) + [(2, 6), (1, 6)], grip=[(2, 3)],
         arrow=[(1, 3), (3, 3)], shape=dict(H=126, B=46, t0=12, t1=6, beam=1)),
]
PARTS = ('string', 'limb', 'arrow', 'grip')
for f in FR:
    f['cells'] = sum((f.get(k, []) for k in PARTS), [])
    f['locked'] = []
    # every cell must touch another by an edge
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
EDGE = dict(limb=(96, 104, 122), string=(120, 176, 190), arrow=(176, 138, 66), grip=(126, 82, 52))
SLOT = dict(limb=((88, 92, 102), (64, 67, 76)), string=((84, 112, 120), (60, 82, 90)), arrow=((112, 96, 66), (82, 70, 50)), grip=((92, 66, 48), (66, 48, 36)))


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


def rows_tex(cells, assign):
    rs = sorted({r for c, r in cells})
    out = []
    for r in rs:
        cs = [col(assign.get(c)) for c in cells if c[1] == r]
        out.append([tuple(sum(v[i] for v in cs) // len(cs) for i in range(3))])
    return out


def bow_layer(f, assign):
    sh = dict(R=0, heavy=0, arrows=1, horn=0, plate=0, beam=0)
    sh.update(f['shape'])
    H, B, t0, t1 = sh['H'], sh['B'], sh['t0'], sh['t1']
    cv = Image.new('RGBA', (W * S, W * S), (0, 0, 0, 0))
    st = s3.stamp
    xs = 296 - B

    def cx(u):
        a = abs(u)
        rec = sh['R'] * max(0, a - .62) ** 1.5 / (.38 ** 1.5)
        return xs + B * math.cos(u * math.pi / 2) + rec
    outer, inner = [], []
    for i in range(61):
        u = -1 + i / 30
        th = t0 - (t0 - t1) * abs(u) ** 1.2
        outer.append((cx(u) + th, 256 + u * H))
        inner.append((cx(u) - th, 256 + u * H))
    tx = cx(1)
    lt = rows_tex(f['limb'], assign)
    ac = [col(assign.get(c)) for c in sorted(f['arrow'])]
    gc = mix(dark(WOOD, .25), col(assign.get(f['grip'][0])), .45) if assign.get(f['grip'][0]) else dark(WOOD, .25)
    # string
    if sh['beam']:
        tex_stamp(cv, P().poly([(tx - 5, 256 - H), (tx + 5, 256 - H), (tx + 5, 256 + H), (tx - 5, 256 + H)]), rows_tex(f['string'], assign), 4)
    else:
        st(cv, P().line([(tx, 256 - H + 4), (tx, 256 + H - 4)], 3.5), (236, 232, 222), 2, None)
    # limbs
    tex_stamp(cv, P().poly(outer + inner[::-1]), lt, 6)
    st(cv, P().poly([(x - t0 * .1, y) for x, y in outer[6:55]] + [(x - t0 * .55, y) for x, y in outer[6:55]][::-1]), (255, 255, 255), 0, None, 80)
    if sh['horn']:
        for sg in (-1, 1):
            y0 = 256 + sg * H
            st(cv, P().poly([(tx - 8, y0 - sg * 2), (tx + 40, y0 + sg * 26), (tx + 20, y0 - sg * 16), (tx + 6, y0 - sg * 22)]), lt[0 if sg < 0 else -1][0], 5)
    if sh['plate']:
        pc = lt[len(lt) // 2][0]
        st(cv, P().poly([(296 + t0 - 2, 206), (296 + t0 + 18, 232), (296 + t0 + 18, 280), (296 + t0 - 2, 306)]), lite(pc, .15), 5)
    # grip wrap
    gw = t0 + (5 if sh['heavy'] else 3)
    st(cv, P().rr(296 - gw, 236, 296 + gw, 276, 7), gc, 5)
    if sh['heavy']:
        for yy in (228, 284):
            st(cv, P().rr(296 - gw - 1, yy - 6, 296 + gw + 1, yy + 6, 4), GOLD, 4)
    if sh['plate']:
        st(cv, P().ell(296, 256, 9, 9), lite(ac[-1], .4), 3)
    # arrows
    n = sh['arrows']
    xe = 296 + (96 if sh['heavy'] or sh['horn'] else 78)
    for j in range(n):
        ang = math.radians((j - (n - 1) / 2) * 15)
        rot = lambda x, y: (tx + (x - tx) * math.cos(ang) - (y - 256) * math.sin(ang), 256 + (x - tx) * math.sin(ang) + (y - 256) * math.cos(ang))
        hc_ = ac[-1] if n == 1 else ac[min(len(ac) - 1, j + (1 if j else 0) * 1)]
        shaft = lite(ac[0], .3) if sh['beam'] else WOOD
        st(cv, P().line([rot(tx - 8, 256), rot(xe, 256)], 7 if sh['heavy'] else 6), shaft, 4, None)
        hs = 1.35 if sh['heavy'] or sh['horn'] else 1
        st(cv, P().poly([rot(xe - 4, 256 - 15 * hs), rot(xe + 30 * hs, 256), rot(xe - 4, 256 + 15 * hs)]), hc_, 5)
        st(cv, P().poly([rot(tx - 12, 256 - 11), rot(tx + 8, 256), rot(tx - 12, 256 + 11), rot(tx - 2, 256)]), ac[0], 4)
    return cv


CUR = {}
_prev = s3.weapon_layer


def _wl(kind, gems):
    if kind in CUR:
        return bow_layer(*CUR[kind])
    return _prev(kind, gems)


s3.weapon_layer = _wl
for f in FR:
    soldier5.WPN['bw_' + f['id']] = (0, (-41, -20))
    soldier6.GRIP['bw_' + f['id']] = (296, 256)


def main_gem(f, assign):
    from collections import Counter
    c = Counter(a[0] for k, a in assign.items() if a)
    return c.most_common(1)[0][0]


def fill(f, spec, gt):
    out = {}
    for part, names in spec.items():
        if isinstance(names, str):
            names = [names]
        for k, c in enumerate(sorted(f[part], key=lambda c: (c[1], c[0]))):
            out[c] = (names[k % len(names)], gt)
    return out


GLOW = {'일반': 0, '희귀': .3, '영웅': .5, '전설': .85}
GT = {'일반': 'common', '희귀': 'rare', '영웅': 'epic', '전설': 'legend'}
BUILD = dict(
    tiny=(dict(limb='emerald', grip='emerald', arrow='topaz'), None, None),
    hunt=(dict(limb='amber', grip='amber', arrow='ruby'), 'leather', None),
    long=(dict(limb=['emerald', 'emerald', 'emerald', 'emerald', 'emerald', 'topaz', 'topaz', 'topaz', 'topaz', 'topaz'], grip='topaz', arrow='emerald'), 'leather', 'leather'),
    recurve=(dict(limb=['sapphire', 'sapphire', 'sapphire', 'sapphire', 'sapphire', 'amethyst', 'amethyst', 'amethyst', 'amethyst', 'amethyst'], grip='sapphire', arrow='amethyst'), 'cloth', 'leather'),
    war=(dict(limb='ruby', grip='ruby', arrow=['amber', 'amber', 'amber']), 'plate', 'leather'),
    triple=(dict(limb='turquoise', grip='turquoise', arrow=['topaz', 'emerald', 'turquoise', 'turquoise', 'ruby']), 'leather', 'leather'),
    horn=(dict(limb=['ruby', 'ruby', 'ruby', 'amber', 'amber', 'ruby'], grip='amber', arrow=['topaz', 'topaz', 'topaz']), 'plate', 'plate'),
    light=(dict(string=['diamond', 'diamond', 'turquoise', 'diamond', 'turquoise', 'diamond', 'diamond'], limb=['sapphire', 'sapphire', 'amethyst'], grip='sapphire', arrow='diamond'), 'cloth', 'cloth'),
)


def card(f):
    spec, hel, arm = BUILD[f['id']]
    a = fill(f, spec, GT[f['tier']])
    glow = GLOW[f['tier']]
    mg = main_gem(f, a)
    im = Image.new('RGBA', (1130, 480), (0, 0, 0, 0))
    im.alpha_composite(craft(f, {}), (0, 5))
    im.alpha_composite(craft(f, a), (240, 5))
    L = bow_layer(f, a)
    if glow:
        al = L.getchannel('A').filter(ImageFilter.GaussianBlur(12 * S))
        gi = Image.new('RGBA', L.size, lite(GEM[mg], .25) + (0,))
        gi.putalpha(al.point(lambda v: int(min(255, v * glow))))
        gi.alpha_composite(L)
        L = gi
    im.alpha_composite(L.crop((176 * S, 86 * S, 476 * S, 426 * S)).resize((300, 340), Image.LANCZOS), (490, 70))
    k = 'bw_' + f['id']
    CUR[k] = (f, a)
    u = unit(helmet=hel, armor=arm, weapon=k, gems=(mg,), hgem=mg, agem=mg, glow=glow)
    im.alpha_composite(u.crop((330, 0, 730, 490)).resize((340, 417), Image.LANCZOS), (790, 28))
    return im


if __name__ == '__main__':
    import os
    os.makedirs('frb', exist_ok=True)
    pv = Image.new('RGB', (2260, 4 * 480), (24, 18, 22))
    meta = []
    for n, f in enumerate(FR):
        c = card(f)
        c.save(f"frb/{f['id']}.png")
        pv.paste(c, ((n % 2) * 1130, (n // 2) * 480), c)
        meta.append(dict(id=f['id'], tier=f['tier'], name=f['name'], max=len(f['cells'])))
        print(meta[-1])
    json.dump(meta, open('frb/meta.json', 'w'), ensure_ascii=False)
    pv.resize((1700, 1444)).save('frb/preview.png')
