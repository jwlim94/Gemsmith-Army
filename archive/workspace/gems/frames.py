"""sword frames by tier: crafting view, battle silhouette, soldier holding it."""
from soldier3 import *
import soldier3 as s3
import soldier5, soldier6
from soldier6 import unit

IRON = (150, 156, 168)
# frame = dict(cols, rows, slots{name:[cells]})
FR = {
    1: dict(name='sword1', cols=3, rows=5, blade=[(1, 0), (1, 1), (1, 2)], guard=[(0, 3), (1, 3), (2, 3)], grip=[(1, 4)], pommel=[]),
    2: dict(name='sword2', cols=3, rows=8, blade=[(1, r) for r in range(5)], guard=[(0, 5), (1, 5), (2, 5)], grip=[(1, 6)], pommel=[(1, 7)]),
    3: dict(name='sword3', cols=5, rows=10, blade=[(2, r) for r in range(6)], guard=[(c, 6) for c in range(5)], grip=[(2, 7), (2, 8)], pommel=[(2, 9)]),
    4: dict(name='sword4', cols=5, rows=8, tip=[(2, 0)], blade=[(c, r) for r in range(1, 5) for c in (1, 2, 3)], horns=[(0, 4), (4, 4)],
            guard=[(c, 5) for c in range(5)], grip=[(2, 6)], pommel=[(2, 7)]),
}
for f in FR.values():
    f['cells'] = sum((f.get(k, []) for k in ('tip', 'blade', 'horns', 'guard', 'grip', 'pommel')), [])


def col(a):
    return lite(GEM[a[0]], .18) if a else IRON


def craft(tier, assign, pitch=40):
    f = FR[tier]
    Sx = 3
    W_, H_ = 5 * pitch + 30, 10 * pitch + 30
    ox = (W_ - f['cols'] * pitch) // 2
    oy = (H_ - f['rows'] * pitch) // 2
    b = Image.new('RGBA', (W_ * Sx, H_ * Sx), (0, 0, 0, 0))
    d = ImageDraw.Draw(b)
    for c, r in f['cells']:
        d.rounded_rectangle([(ox + c * pitch - 5) * Sx, (oy + r * pitch - 5) * Sx, (ox + c * pitch + pitch + 5) * Sx, (oy + r * pitch + pitch + 5) * Sx],
                            radius=9 * Sx, fill=(78, 68, 74, 255))
    for c, r in f['cells']:
        d.rounded_rectangle([(ox + c * pitch - 2) * Sx, (oy + r * pitch - 2) * Sx, (ox + c * pitch + pitch + 2) * Sx, (oy + r * pitch + pitch + 2) * Sx],
                            radius=7 * Sx, fill=(14, 11, 13, 255))
    for c, r in f['cells']:
        if not assign.get((c, r)):
            x0, y0 = ox + c * pitch + 3, oy + r * pitch + 3
            d.rounded_rectangle([x0 * Sx, y0 * Sx, (x0 + pitch - 6) * Sx, (y0 + pitch - 6) * Sx], radius=5 * Sx, fill=(88, 92, 102, 255))
            d.rounded_rectangle([(x0 + 4) * Sx, (y0 + 4) * Sx, (x0 + pitch - 10) * Sx, (y0 + pitch - 10) * Sx], radius=3 * Sx, fill=(64, 67, 76, 255))
    im = b.resize((W_, H_), Image.LANCZOS)
    n = int(320 * (pitch - 2) / 200)
    for (c, r) in f['cells']:
        a = assign.get((c, r))
        if a:
            g = Image.open(f'out3/{a[0]}_{a[1]}.png').resize((n, n), Image.LANCZOS)
            im.alpha_composite(g, (int(ox + c * pitch + pitch / 2 - n / 2), int(oy + r * pitch + pitch / 2 - n / 2)))
    return im


def tex_stamp(cv, part, grid, ol=6):
    """grid = rows of colours; blended seamlessly over the part"""
    s3.stamp(cv, part, grid[0][0], ol, None)
    m = part.m
    bb = m.getbbox()
    t = Image.new('RGB', (len(grid[0]), len(grid)))
    t.putdata([c for row in grid for c in row])
    t = t.resize((bb[2] - bb[0], bb[3] - bb[1]), Image.BICUBIC)
    full = Image.new('RGBA', m.size, (0, 0, 0, 0))
    full.paste(t, (bb[0], bb[1]))
    # soft cel shade on the left edge
    sh = Image.new('L', m.size, 0)
    sh.paste(m, (5 * S, -6 * S))
    lit = ImageChops.darker(m, sh)
    dk = Image.blend(full.convert('RGB'), Image.new('RGB', m.size, (36, 22, 60)), .28)
    out = Image.composite(full.convert('RGB'), dk, lit).convert('RGBA')
    out.putalpha(m)
    cv.alpha_composite(out)


def sword_layer(tier, assign):
    f = FR[tier]
    P = s3.P
    cv = Image.new('RGBA', (W * S, W * S), (0, 0, 0, 0))
    g = lambda cells: [col(assign.get(c)) for c in cells]
    grip_c = [mix(dark(WOOD, .25), c, .35) if assign.get(k) else dark(WOOD, .25) for k, c in zip(f['grip'], g(f['grip']))]
    pom = g(f['pommel'])[0] if f['pommel'] else GOLD
    guard = [g(f['guard'])]
    if tier == 1:
        s3.stamp(cv, P().rr(248, 240, 264, 284, 5), grip_c[0], 5)
        s3.stamp(cv, P().ell(256, 288, 9, 9), GOLD, 5)
        tex_stamp(cv, P().poly([(240, 236), (239, 128), (256, 100), (273, 128), (272, 236)]), [[c] for c in g(f['blade'])])
        s3.stamp(cv, P().poly([(245, 226), (244, 132), (250, 122), (251, 226)]), (255, 255, 255), 0, None, 110)
        tex_stamp(cv, P().rr(226, 230, 286, 246, 7), guard, 5)
    elif tier == 2:
        s3.stamp(cv, P().rr(248, 240, 264, 290, 5), grip_c[0], 5)
        s3.stamp(cv, P().ell(256, 296, 12, 12), pom, 5)
        tex_stamp(cv, P().poly([(238, 236), (237, 66), (256, 26), (275, 66), (274, 236)]), [[c] for c in g(f['blade'])])
        s3.stamp(cv, P().poly([(243, 226), (242, 70), (249, 56), (250, 226)]), (255, 255, 255), 0, None, 115)
        tex_stamp(cv, P().rr(214, 228, 298, 248, 9), guard, 5)
    elif tier == 3:
        s3.stamp(cv, P().rr(247, 240, 265, 298, 5), [grip_c[0], grip_c[1]], 5)
        s3.stamp(cv, P().ell(256, 306, 15, 15), pom, 5)
        s3.stamp(cv, P().ell(251, 301, 5, 4), (255, 255, 255), 0, None, 150)
        tex_stamp(cv, P().poly([(226, 236), (236, 196), (234, 62), (256, 12), (278, 62), (276, 196), (286, 236)]), [[c] for c in g(f['blade'])])
        s3.stamp(cv, P().poly([(241, 226), (240, 66), (249, 46), (250, 226)]), (255, 255, 255), 0, None, 120)
        gd = P().rr(196, 228, 316, 250, 10)
        gd.ell(196, 239, 15, 15)
        gd.ell(316, 239, 15, 15)
        tex_stamp(cv, gd, guard, 5)
        s3.stamp(cv, P().ell(256, 239, 9, 9), lite(guard[0][2], .5), 3)
    else:
        s3.stamp(cv, P().rr(246, 244, 266, 296, 6), grip_c[0], 5)
        s3.stamp(cv, P().poly([(256, 290), (276, 308), (256, 328), (236, 308)]), pom, 5)
        s3.stamp(cv, P().ell(250, 303, 5, 4), (255, 255, 255), 0, None, 160)
        tipc = g(f['tip'])[0]
        rows = [[tipc] * 3] + [[col(assign.get((c, r))) for c in (1, 2, 3)] for r in range(1, 5)]
        tex_stamp(cv, P().poly([(222, 238), (218, 84), (232, 44), (256, 6), (280, 44), (294, 84), (290, 238)]), rows)
        s3.stamp(cv, P().poly([(252, 226), (252, 40), (256, 26), (260, 40), (260, 226)]), (255, 255, 255), 0, None, 95)
        s3.stamp(cv, P().poly([(228, 226), (225, 90), (234, 62), (236, 226)]), (255, 255, 255), 0, None, 110)
        hc_ = g(f['horns'])
        s3.stamp(cv, P().poly([(206, 236), (176, 226), (166, 190), (190, 206), (214, 222)]), hc_[0], 5)
        s3.stamp(cv, P().poly([(306, 236), (336, 226), (346, 190), (322, 206), (298, 222)]), hc_[1], 5)
        gd = P().rr(190, 228, 322, 252, 10)
        tex_stamp(cv, gd, guard, 5)
        s3.stamp(cv, P().poly([(256, 226), (270, 240), (256, 254), (242, 240)]), lite(guard[0][2], .55), 4)
    return cv


CUR = {}
_orig = s3.weapon_layer


def _wl(kind, gems):
    if kind in CUR:
        return sword_layer(*CUR[kind])
    return _orig(kind, gems)


s3.weapon_layer = _wl
for t_ in FR:
    soldier5.WPN[f'sword{t_}'] = soldier5.WPN['sword']


def main_gem(assign):
    from collections import Counter
    return Counter(a[0] for a in assign.values() if a).most_common(1)[0][0] if any(assign.values()) else None


def sword_pic(tier, assign, glow):
    L = sword_layer(tier, assign)
    if glow and main_gem(assign):
        a = L.getchannel('A').filter(ImageFilter.GaussianBlur(12 * S))
        gi = Image.new('RGBA', L.size, lite(GEM[main_gem(assign)], .25) + (0,))
        gi.putalpha(a.point(lambda v: int(min(255, v * glow))))
        gi.alpha_composite(L)
        L = gi
    return L.crop((106 * S, 0, 406 * S, 340 * S)).resize((300, 340), Image.LANCZOS)


def soldier_pic(tier, assign, glow, helmet, armor):
    k = f'sword{tier}'
    CUR[k] = (tier, assign)
    mg = main_gem(assign)
    u = unit(helmet=helmet, armor=armor, weapon=k, gems=(mg,) if mg else (), hgem=mg, agem=mg, glow=glow)
    return u.crop((330, 30, 730, 490)).resize((340, 391), Image.LANCZOS)


def fill(tier, spec, gt):
    """spec: part -> gem name or list of names (cycled); gt = gem tier"""
    f = FR[tier]
    out = {}
    for part, names in spec.items():
        cells = f[part]
        if names is None or isinstance(names, str):
            names = [names]
        for i, c in enumerate(cells):
            n = names[i % len(names)]
            out[c] = (n, gt[i % len(gt)] if isinstance(gt, list) else gt) if n else None
    return out


GLOW = {1: 0, 2: .3, 3: .5, 4: .85}
BUILDS = {
    1: [(dict(blade='ruby', guard=['ruby', 'ruby', 'ruby'], grip='ruby'), 'common', None, None),
        (dict(blade=['topaz', 'topaz', 'emerald'], guard='emerald', grip=None), 'common', 'leather', None)],
    2: [(dict(blade=['amber', 'amber', 'ruby', 'ruby', 'ruby'], guard='topaz', grip='ruby', pommel='ruby'), 'rare', 'leather', 'leather'),
        (dict(blade=['diamond', 'diamond', 'sapphire', 'sapphire', 'sapphire'], guard='turquoise', grip='sapphire', pommel='diamond'), 'rare', 'plate', 'leather')],
    3: [(dict(blade=['amethyst', 'amethyst', 'amethyst', 'amethyst', 'ruby', 'ruby'], guard=['ruby', 'amethyst', 'amethyst', 'amethyst', 'ruby'], grip='amethyst', pommel='ruby'), 'epic', 'plate', 'leather'),
        (dict(blade=['topaz', 'topaz', 'emerald', 'emerald', 'emerald', 'emerald'], guard=['topaz', 'emerald', 'topaz', 'emerald', 'topaz'], grip='emerald', pommel='topaz'), 'epic', 'leather', 'plate')],
    4: [(dict(tip='topaz', blade=['ruby', 'amber', 'ruby'], horns='ruby', guard=['topaz', 'ruby', 'topaz', 'ruby', 'topaz'], grip='ruby', pommel='topaz'), 'legend', 'plate', 'plate'),
        (dict(tip='diamond', blade=['sapphire', 'diamond', 'sapphire'], horns='amethyst', guard=['turquoise', 'sapphire', 'diamond', 'sapphire', 'turquoise'], grip='sapphire', pommel='amethyst'), 'legend', 'plate', 'plate')],
}

if __name__ == '__main__':
    import os
    os.makedirs('fr', exist_ok=True)
    pv = Image.new('RGB', (1790, 4 * 440), (24, 18, 22))
    for tier in FR:
        rowim = Image.new('RGBA', (1790, 430), (0, 0, 0, 0))
        rowim.alpha_composite(craft(tier, {}), (0, 0))
        x = 250
        for spec, gt, hel, arm in BUILDS[tier]:
            a = fill(tier, spec, gt)
            rowim.alpha_composite(craft(tier, a), (x, 0))
            rowim.alpha_composite(sword_pic(tier, a, GLOW[tier]), (x + 190, 50))
            rowim.alpha_composite(soldier_pic(tier, a, GLOW[tier], hel, arm), (x + 420, 30))
            x += 770
        rowim.save(f'fr/tier{tier}.png')
        pv.paste(rowim, (0, (tier - 1) * 440), rowim)
        print(tier, len(FR[tier]['cells']))
    pv.save('fr/preview.png')
