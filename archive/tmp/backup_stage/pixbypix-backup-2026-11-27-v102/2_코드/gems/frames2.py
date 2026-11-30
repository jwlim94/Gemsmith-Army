"""ten sword frames: open + locked slots, battle silhouette, soldier."""
import math
from soldier3 import *
import soldier3 as s3
import soldier5, soldier6
from soldier6 import unit
from frames import tex_stamp, IRON
import frames as F1

P = s3.P
R = lambda c, r0, r1: [(c, r) for r in range(r0, r1 + 1)]
FR = [
    dict(id='dagger', tier='일반', name='단검', cols=1, rows=6, blade=R(0, 0, 2), guard=[(0, 3)], grip=[(0, 4)], pommel=[(0, 5)], locked=[]),
    dict(id='short', tier='일반', name='훈련용 검', cols=3, rows=6, blade=R(1, 0, 3), guard=[(0, 4), (1, 4), (2, 4)], grip=[(1, 5)], pommel=[], locked=[]),
    dict(id='saber', tier='희귀', name='곡도', cols=3, rows=8, blade=[(2, 0), (2, 1), (2, 2), (1, 2), (1, 3), (1, 4)], guard=[(0, 5), (1, 5), (2, 5)], grip=[(1, 6)], pommel=[(1, 7)], locked=[]),
    dict(id='long', tier='희귀', name='양손검', cols=3, rows=10, blade=R(1, 0, 4), guard=[(0, 5), (1, 5), (2, 5)], grip=[(1, 6), (1, 7), (1, 8)], pommel=[(1, 9)], locked=[]),
    dict(id='falchion', tier='영웅', name='팔치온', cols=3, rows=8, blade=R(1, 0, 4) + [(2, 1), (2, 2), (2, 3)], guard=[(0, 5), (1, 5), (2, 5)], grip=[(1, 6)], pommel=[(1, 7)], locked=[]),
    dict(id='knight', tier='영웅', name='기사 검', cols=4, rows=9, blade=[(c, r) for r in range(5) for c in (1, 2)], guard=[(c, 5) for c in range(4)], grip=[(1.5, 6), (1.5, 7)], pommel=[(1.5, 8)], locked=[]),
    dict(id='king', tier='전설', name='왕의 대검', cols=5, rows=8, blade=[(2, 0)] + [(c, r) for r in range(1, 5) for c in (1, 2, 3)], horns=[(0, 4), (4, 4)],
         guard=[(c, 5) for c in range(5)], grip=[(2, 6)], pommel=[(2, 7)], locked=[]),
    dict(id='fork', tier='전설', name='쌍날검', cols=5, rows=8, blade=[(1, 0), (1, 1), (3, 0), (3, 1)] + [(c, r) for r in range(2, 5) for c in (1, 2, 3)],
         guard=[(c, 5) for c in range(5)], grip=[(2, 6)], pommel=[(2, 7)], locked=[]),
]
for f in FR:
    f['cells'] = sum((f.get(k, []) for k in ('blade', 'horns', 'guard', 'grip', 'pommel')), [])
BYID = {f['id']: f for f in FR}


def col(a):
    return lite(GEM[a[0]], .18) if a else IRON


def craft(f, assign, pitch=44):
    Sx = 3
    W_, H_ = 5 * pitch + 30, 10 * pitch + 30
    ox = (W_ - f['cols'] * pitch) // 2
    oy = (H_ - f['rows'] * pitch) // 2
    b = Image.new('RGBA', (W_ * Sx, H_ * Sx), (0, 0, 0, 0))
    d = ImageDraw.Draw(b)
    box = lambda c, r, g: [(ox + c * pitch - g) * Sx, (oy + r * pitch - g) * Sx, (ox + c * pitch + pitch + g) * Sx, (oy + r * pitch + pitch + g) * Sx]
    part = {}
    for k in ('blade', 'horns', 'guard', 'grip', 'pommel'):
        for c_ in f.get(k, []):
            part[c_] = k
    EDGE = dict(blade=(96, 104, 122), horns=(96, 104, 122), guard=(176, 138, 66), grip=(126, 82, 52), pommel=(176, 138, 66))
    SLOT = dict(blade=((88, 92, 102), (64, 67, 76)), horns=((88, 92, 102), (64, 67, 76)), guard=((112, 96, 66), (82, 70, 50)),
                grip=((92, 66, 48), (66, 48, 36)), pommel=((112, 96, 66), (82, 70, 50)))
    for c, r in f['cells']:
        d.rounded_rectangle(box(c, r, 5), radius=9 * Sx, fill=EDGE[part[(c, r)]] + (255,))
    for c, r in f['cells']:
        d.rounded_rectangle(box(c, r, 2), radius=7 * Sx, fill=(14, 11, 13, 255))
    for c, r in f['cells']:
        x0, y0 = ox + c * pitch + 3, oy + r * pitch + 3
        w = pitch - 6
        if (c, r) in f['locked']:
            d.rounded_rectangle([x0 * Sx, y0 * Sx, (x0 + w) * Sx, (y0 + w) * Sx], radius=5 * Sx, fill=(34, 29, 34, 255), outline=(120, 100, 70, 255), width=2 * Sx)
            cx, cy = x0 + w / 2, y0 + w / 2
            d.arc([(cx - 6) * Sx, (cy - 12) * Sx, (cx + 6) * Sx, (cy + 2) * Sx], 180, 360, fill=(190, 160, 100, 255), width=3 * Sx)
            d.rounded_rectangle([(cx - 9) * Sx, (cy - 4) * Sx, (cx + 9) * Sx, (cy + 10) * Sx], radius=3 * Sx, fill=(190, 160, 100, 255))
        elif not assign.get((c, r)):
            d.rounded_rectangle([x0 * Sx, y0 * Sx, (x0 + w) * Sx, (y0 + w) * Sx], radius=5 * Sx, fill=SLOT[part[(c, r)]][0] + (255,))
            d.rounded_rectangle([(x0 + 4) * Sx, (y0 + 4) * Sx, (x0 + w - 4) * Sx, (y0 + w - 4) * Sx], radius=3 * Sx, fill=SLOT[part[(c, r)]][1] + (255,))
    im = b.resize((W_, H_), Image.LANCZOS)
    n = int(320 * (pitch - 2) / 200)
    for (c, r) in f['cells']:
        a = assign.get((c, r))
        if a and (c, r) not in f['locked']:
            g = Image.open(f'out3/{a[0]}_{a[1]}.png').resize((n, n), Image.LANCZOS)
            im.alpha_composite(g, (int(ox + c * pitch + pitch / 2 - n / 2), int(oy + r * pitch + pitch / 2 - n / 2)))
    return im


def region_tex(f, cells, assign):
    """2D colour grid over the bbox of cells; locked/missing take the nearest open cell"""
    op = [c for c in cells if c not in f['locked']]
    cs = sorted({c for c, r in cells})
    rs = sorted({r for c, r in cells})
    grid = []
    for r in rs:
        row = []
        for c in cs:
            near = min(op, key=lambda k: (abs(k[1] - r) * 1.0 + abs(k[0] - c) * 1.2))
            row.append(col(assign.get(near)))
        grid.append(row)
    return grid


def one(f, cells, assign, default):
    for c in cells:
        if c not in f['locked'] and assign.get(c):
            return col(assign[c])
    return default


def sword_layer(f, assign):
    cv = Image.new('RGBA', (W * S, W * S), (0, 0, 0, 0))
    bt = region_tex(f, f['blade'], assign)
    gt = region_tex(f, f['guard'], assign)
    gripc = mix(dark(WOOD, .25), one(f, f['grip'], assign, dark(WOOD, .25)), .4)
    pom = one(f, f['pommel'], assign, GOLD)
    st = s3.stamp
    hl = lambda pts, a=115: st(cv, P().poly(pts), (255, 255, 255), 0, None, a)
    i = f['id']
    if i == 'dagger':
        st(cv, P().rr(249, 240, 263, 298, 5), gripc, 5)
        st(cv, P().ell(256, 303, 9, 9), pom, 5)
        tex_stamp(cv, P().poly([(243, 236), (242, 168), (256, 138), (270, 168), (269, 236)]), bt)
        hl([(247, 228), (246, 172), (251, 160), (252, 228)])
        tex_stamp(cv, P().rr(236, 231, 276, 245, 6), gt, 5)
    elif i == 'short':
        st(cv, P().rr(248, 240, 264, 308, 5), gripc, 5)
        st(cv, P().ell(256, 314, 10, 10), GOLD, 5)
        tex_stamp(cv, P().poly([(240, 236), (239, 118), (256, 90), (273, 118), (272, 236)]), bt)
        hl([(245, 226), (244, 122), (250, 112), (251, 226)])
        tex_stamp(cv, P().rr(226, 230, 286, 246, 7), gt, 5)
    elif i == 'saber':
        st(cv, P().rr(248, 240, 264, 310, 5), gripc, 5)
        st(cv, P().ell(256, 317, 11, 11), pom, 5)
        tex_stamp(cv, P().poly([(242, 236), (240, 166), (246, 104), (262, 58), (296, 20), (290, 70), (278, 116), (272, 168), (272, 236)]), bt)
        hl([(246, 228), (245, 168), (251, 112), (264, 74), (257, 120), (252, 228)])
        tex_stamp(cv, P().rr(222, 229, 296, 247, 8), gt, 5)
    elif i == 'long':
        st(cv, P().rr(248, 240, 264, 344, 5), gripc, 5)
        for yy in (268, 292, 316):
            st(cv, P().rr(247, yy, 265, yy + 5, 2), dark(gripc, .3), 0, None)
        st(cv, P().ell(256, 351, 12, 12), pom, 5)
        tex_stamp(cv, P().poly([(237, 236), (236, 58), (256, 14), (276, 58), (275, 236)]), bt)
        hl([(242, 226), (241, 62), (249, 46), (250, 226)])
        tex_stamp(cv, P().rr(212, 228, 300, 248, 9), gt, 5)
    elif i == 'rapier':
        st(cv, P().rr(249, 244, 263, 292, 5), gripc, 5)
        st(cv, P().ell(256, 298, 9, 9), pom, 5)
        tex_stamp(cv, P().poly([(248, 236), (249, 40), (256, 4), (263, 40), (264, 236)]), bt)
        hl([(251, 226), (252, 44), (255, 30), (255, 226)], 130)
        tex_stamp(cv, P().rr(218, 231, 294, 243, 6), gt, 5)
        st(cv, P().ell(256, 244, 26, 13), lite(gt[0][len(gt[0]) // 2], .15), 5)
    elif i == 'falchion':
        st(cv, P().rr(248, 240, 264, 310, 5), gripc, 5)
        st(cv, P().ell(256, 317, 12, 12), pom, 5)
        tex_stamp(cv, P().poly([(242, 236), (242, 74), (258, 50), (290, 60), (300, 104), (296, 160), (282, 204), (274, 236)]), bt)
        hl([(247, 226), (247, 80), (254, 68), (255, 226)])
        tex_stamp(cv, P().rr(218, 228, 298, 248, 9), gt, 5)
    elif i == 'knight':
        st(cv, P().rr(247, 240, 265, 312, 5), gripc, 5)
        st(cv, P().ell(256, 320, 14, 14), pom, 5)
        tex_stamp(cv, P().poly([(229, 236), (227, 66), (240, 34), (256, 12), (272, 34), (285, 66), (283, 236)]), bt)
        st(cv, P().poly([(254, 228), (254, 44), (258, 44), (258, 228)]), (40, 30, 46), 0, None, 70)
        hl([(234, 226), (232, 70), (241, 48), (242, 226)], 120)
        gd = P().rr(204, 228, 308, 250, 10)
        gd.ell(204, 239, 14, 14)
        gd.ell(308, 239, 14, 14)
        tex_stamp(cv, gd, gt, 5)
    elif i == 'flamberge':
        st(cv, P().rr(247, 240, 265, 304, 5), gripc, 5)
        st(cv, P().ell(256, 312, 14, 14), pom, 5)
        L, Rr = [], []
        for k in range(41):
            y = 236 - k * (236 - 56) / 40
            xc = 256 + 10 * math.sin(k / 40 * math.pi * 3.2) * (1 - k / 60)
            hw = 19 - 5 * k / 40
            L.append((xc - hw, y))
            Rr.append((xc + hw, y))
        tex_stamp(cv, P().poly(L + [(256, 10)] + Rr[::-1]), bt)
        hl([(x + 5, y) for x, y in L[2:36]] + [(x + 11, y) for x, y in L[2:36]][::-1], 110)
        gd = P().rr(202, 228, 310, 248, 9)
        gd.poly([(202, 230), (186, 262), (204, 258), (216, 246)])
        gd.poly([(310, 230), (326, 262), (308, 258), (296, 246)])
        tex_stamp(cv, gd, gt, 5)
    elif i == 'king':
        st(cv, P().rr(246, 244, 266, 312, 6), gripc, 5)
        st(cv, P().poly([(256, 306), (275, 323), (256, 340), (237, 323)]), pom, 5)
        tex_stamp(cv, P().poly([(222, 238), (218, 84), (232, 44), (256, 6), (280, 44), (294, 84), (290, 238)]), bt)
        hl([(252, 226), (252, 40), (256, 26), (260, 40), (260, 226)], 95)
        hl([(228, 226), (225, 90), (234, 62), (236, 226)], 110)
        st(cv, P().poly([(206, 236), (176, 226), (166, 190), (190, 206), (214, 222)]), one(f, [(0, 4)], assign, mix(gt[0][0], IRON, .5)), 5)
        st(cv, P().poly([(306, 236), (336, 226), (346, 190), (322, 206), (298, 222)]), one(f, [(4, 4)], assign, mix(gt[0][-1], IRON, .5)), 5)
        tex_stamp(cv, P().rr(190, 228, 322, 252, 10), gt, 5)
        st(cv, P().poly([(256, 226), (270, 240), (256, 254), (242, 240)]), lite(gt[0][len(gt[0]) // 2], .55), 4)
    elif i == 'fork':
        st(cv, P().rr(246, 244, 266, 312, 6), gripc, 5)
        st(cv, P().poly([(256, 306), (275, 323), (256, 340), (237, 323)]), pom, 5)
        tex_stamp(cv, P().poly([(224, 238), (220, 120), (224, 44), (236, 8), (248, 44), (249, 102), (256, 118), (263, 102), (264, 44), (276, 8), (288, 44), (292, 120), (288, 238)]), bt)
        hl([(229, 226), (226, 122), (230, 52), (236, 36), (237, 226)], 115)
        hl([(269, 120), (270, 52), (276, 36), (277, 120)], 100)
        st(cv, P().ell(256, 150, 11, 11), lite(bt[-1][len(bt[-1]) // 2], .55), 4)
        gd = P().rr(196, 228, 316, 250, 10)
        gd.poly([(196, 232), (180, 214), (200, 220), (214, 232)])
        gd.poly([(316, 232), (332, 214), (312, 220), (298, 232)])
        tex_stamp(cv, gd, gt, 5)
    return cv


CUR = {}
_orig = F1._orig


def _wl(kind, gems):
    if kind in CUR:
        return sword_layer(*CUR[kind])
    return _orig(kind, gems)


s3.weapon_layer = _wl
for f in FR:
    soldier5.WPN['sw_' + f['id']] = soldier5.WPN['sword']
soldier6.GRIP['sw_dagger'] = (256, 272)


def main_gem(f, assign):
    from collections import Counter
    c = Counter(a[0] for k, a in assign.items() if a and k not in f['locked'])
    return c.most_common(1)[0][0] if c else None


def fill(f, spec, gt):
    out = {}
    for part, names in spec.items():
        if isinstance(names, str):
            names = [names]
        for k, c in enumerate(f[part]):
            out[c] = (names[k % len(names)], gt)
    return out


GLOW = {'일반': 0, '희귀': .3, '영웅': .5, '전설': .85}
GT = {'일반': 'common', '희귀': 'rare', '영웅': 'epic', '전설': 'legend'}
BUILD = dict(
    dagger=(dict(blade='emerald', guard='emerald', grip='topaz', pommel='topaz'), None, None),
    short=(dict(blade='ruby', guard='ruby', grip='ruby'), None, None),
    saber=(dict(blade=['topaz', 'topaz', 'topaz', 'amber', 'amber', 'amber'], guard='amber', grip='amber', pommel='topaz'), 'leather', None),
    long=(dict(blade=['amber', 'amber', 'ruby', 'ruby', 'ruby'], guard='topaz', grip='ruby', pommel='topaz'), 'leather', 'leather'),
    falchion=(dict(blade=['amethyst', 'amethyst', 'amethyst', 'amethyst', 'amethyst', 'ruby', 'ruby', 'ruby'], guard='amethyst', grip='ruby', pommel='amethyst'), 'leather', 'plate'),
    knight=(dict(blade=['sapphire', 'diamond'] * 3 + ['sapphire', 'sapphire'] * 2, guard=['turquoise', 'sapphire', 'sapphire', 'turquoise'], grip='sapphire', pommel='diamond'), 'plate', 'plate'),
    king=(dict(blade=['topaz'] + ['ruby', 'amber', 'ruby'] * 4, horns='ruby', guard=['topaz', 'ruby', 'topaz', 'ruby', 'topaz'], grip='ruby', pommel='topaz'), 'plate', 'plate'),
    fork=(dict(blade=['amethyst', 'amethyst', 'turquoise', 'turquoise'] + ['amethyst', 'diamond', 'turquoise'] * 3, guard=['amethyst', 'amethyst', 'diamond', 'turquoise', 'turquoise'], grip='diamond', pommel='amethyst'), 'cloth', 'plate'),
)


def card(f):
    spec, hel, arm = BUILD[f['id']]
    a = fill(f, spec, GT[f['tier']])
    glow = GLOW[f['tier']]
    mg = main_gem(f, a)
    im = Image.new('RGBA', (1130, 480), (0, 0, 0, 0))
    im.alpha_composite(craft(f, {}), (0, 5))
    im.alpha_composite(craft(f, a), (240, 5))
    L = sword_layer(f, a)
    if glow:
        al = L.getchannel('A').filter(ImageFilter.GaussianBlur(12 * S))
        gi = Image.new('RGBA', L.size, lite(GEM[mg], .25) + (0,))
        gi.putalpha(al.point(lambda v: int(min(255, v * glow))))
        gi.alpha_composite(L)
        L = gi
    im.alpha_composite(L.crop((106 * S, 0, 406 * S, 380 * S)).resize((300, 380), Image.LANCZOS), (490, 60))
    k = 'sw_' + f['id']
    CUR[k] = (f, a)
    u = unit(helmet=hel, armor=arm, weapon=k, gems=(mg,), hgem=mg, agem=mg, glow=glow)
    im.alpha_composite(u.crop((330, 0, 730, 490)).resize((340, 417), Image.LANCZOS), (790, 28))
    return im


if __name__ == '__main__':
    import os, json
    os.makedirs('fr2', exist_ok=True)
    pv = Image.new('RGB', (2260, 4 * 480), (24, 18, 22))
    meta = []
    for n, f in enumerate(FR):
        c = card(f)
        c.save(f"fr2/{f['id']}.png")
        pv.paste(c, ((n % 2) * 1130, (n // 2) * 480), c)
        cnt = lambda k: len([x for x in f.get(k, []) if x not in f['locked']])
        meta.append(dict(id=f['id'], tier=f['tier'], name=f['name'], max=len(f['cells']), open=len(f['cells']) - len(f['locked'])))
        print(meta[-1])
    json.dump(meta, open('fr2/meta.json', 'w'), ensure_ascii=False)
    pv.resize((1700, 1444)).save('fr2/preview.png')
