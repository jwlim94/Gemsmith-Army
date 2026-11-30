"""pixbypix base soldier v3 — thick outline chibi, big gem weapon, gem-tinted armor."""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np

S = 2
W = 512
OUT = (40, 30, 46)
OX = -34  # shift body left so the weapon has room

GEM = dict(ruby=(226, 50, 74), topaz=(255, 200, 52), amethyst=(162, 92, 224),
           diamond=(214, 236, 255), emerald=(44, 190, 112), amber=(255, 142, 44),
           sapphire=(54, 114, 236), turquoise=(52, 206, 200), iron=(150, 156, 168))
SKIN = (247, 208, 172)
HAIR = (112, 74, 52)
TUNIC = (236, 226, 204)
SHOE = (122, 86, 62)
STEEL = (206, 214, 226)
LEATHER = (178, 126, 82)
CLOTH = (230, 222, 210)
GOLD = (240, 196, 84)
WOOD = (150, 104, 66)


def mix(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def dark(c, t=.3):
    return mix(c, (36, 22, 60), t)


def lite(c, t=.35):
    return mix(c, (255, 255, 255), t)


class P:
    """a mask being drawn in 512-space"""

    def __init__(s, ox=0):
        s.m = Image.new('L', (W * S, W * S), 0)
        s.d = ImageDraw.Draw(s.m)
        s.ox = ox

    def ell(s, cx, cy, rx, ry, f=255):
        cx += s.ox
        s.d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=f)
        return s

    def rr(s, x0, y0, x1, y1, r, f=255):
        s.d.rounded_rectangle([(x0 + s.ox) * S, y0 * S, (x1 + s.ox) * S, y1 * S], r * S, fill=f)
        return s

    def poly(s, pts, f=255):
        s.d.polygon([((x + s.ox) * S, y * S) for x, y in pts], fill=f)
        return s

    def line(s, pts, w, f=255):
        q = [((x + s.ox) * S, y * S) for x, y in pts]
        s.d.line(q, fill=f, width=int(w * S), joint='curve')
        r = w * S / 2
        for x, y in (q[0], q[-1]):
            s.d.ellipse([x - r, y - r, x + r, y + r], fill=f)
        return s


def grad(colors, h):
    n = len(colors)
    if n == 1:
        colors = colors * 2
        n = 2
    ys = np.linspace(0, n - 1, h)
    c = np.array(colors, float)
    i = np.clip(ys.astype(int), 0, n - 2)
    t = (ys - i)[:, None]
    t = t * t * (3 - 2 * t)
    return (c[i] * (1 - t) + c[i + 1] * t)


def stamp(cv, part, color, ol=5, shade=(5, -6), alpha=255, sd=.3):
    m = part.m if isinstance(part, P) else part
    bb = m.getbbox()
    if not bb:
        return
    pad = (ol + 8) * S
    bb = (max(0, bb[0] - pad), max(0, bb[1] - pad), min(m.width, bb[2] + pad), min(m.height, bb[3] + pad))
    mc = m.crop(bb)
    w, h = mc.size
    if ol:
        om = mc.filter(ImageFilter.GaussianBlur(ol * S * .62)).point(lambda v: 255 if v > 26 else 0)
        om = om.filter(ImageFilter.GaussianBlur(.8))
        o = Image.new('RGBA', (w, h), OUT + (0,))
        o.putalpha(om)
        cv.alpha_composite(o, (bb[0], bb[1]))
    if isinstance(color, list):
        ib = mc.getbbox()
        g = np.zeros((h, 1, 3))
        gg = grad(color, ib[3] - ib[1])
        g[:ib[1], 0] = gg[0]
        g[ib[1]:ib[3], 0] = gg
        g[ib[3]:, 0] = gg[-1]
        arr = np.repeat(g, w, axis=1)
    else:
        arr = np.zeros((h, w, 3)) + np.array(color, float)
    base = Image.fromarray(arr.astype('uint8'), 'RGB')
    if shade:
        dk = Image.fromarray((arr * (1 - sd) + np.array((36, 22, 60)) * sd).astype('uint8'), 'RGB')
        sh = Image.new('L', (w, h), 0)
        sh.paste(mc, (shade[0] * S, shade[1] * S))
        lit = ImageChops.darker(mc, sh)
        base = Image.composite(base, dk, lit)
    im = base.convert('RGBA')
    a = mc if alpha == 255 else mc.point(lambda v: v * alpha // 255)
    im.putalpha(a)
    cv.alpha_composite(im, (bb[0], bb[1]))


# ---------------------------------------------------------------- weapons
def weapon_layer(kind, gems):
    """drawn pointing up, grip at (256,256)"""
    cv = Image.new('RGBA', (W * S, W * S), (0, 0, 0, 0))
    g = [GEM[x] for x in gems] or [GEM['iron']]
    gl = [lite(c, .18) for c in g]
    if kind == 'sword':
        stamp(cv, P().rr(248, 240, 264, 310, 5), dark(WOOD, .25), 5)
        stamp(cv, P().ell(256, 317, 12, 12), GOLD, 5)
        stamp(cv, P().poly([(234, 236), (232, 62), (256, 20), (280, 62), (278, 236)]), gl, 6)
        stamp(cv, P().poly([(241, 226), (240, 68), (247, 54), (248, 226)]), (255, 255, 255), 0, None, 120)
        stamp(cv, P().rr(214, 228, 298, 248, 9), GOLD, 5)
        stamp(cv, P().ell(256, 238, 8, 8), g[-1], 3)
    elif kind == 'axe':
        stamp(cv, P().rr(248, 44, 264, 318, 7), WOOD, 5)
        stamp(cv, P().poly([(250, 84), (220, 100), (250, 124)]), gl[:1], 5)
        stamp(cv, P().poly([(262, 66), (300, 40), (338, 62), (350, 112), (334, 160), (298, 184), (262, 152)]), gl, 6)
        stamp(cv, P().poly([(312, 54), (330, 68), (340, 110), (330, 148), (318, 160), (328, 110), (322, 72)]),
              (255, 255, 255), 0, None, 110)
        stamp(cv, P().rr(244, 96, 268, 124, 5), GOLD, 4)
    elif kind == 'spear':
        stamp(cv, P().rr(250, 60, 262, 350, 6), WOOD, 5)
        stamp(cv, P().poly([(256, 2), (282, 60), (264, 90), (248, 90), (230, 60)]), gl, 6)
        stamp(cv, P().poly([(252, 22), (240, 60), (250, 78)]), (255, 255, 255), 0, None, 120)
        stamp(cv, P().rr(244, 88, 268, 104, 5), GOLD, 4)
        stamp(cv, P().poly([(244, 104), (232, 138), (250, 122)]), g[-1], 4)
    elif kind == 'staff':
        stamp(cv, P().rr(250, 80, 262, 356, 6), WOOD, 5)
        stamp(cv, P().poly([(232, 92), (222, 54), (236, 30), (242, 60), (256, 72), (270, 60), (276, 30), (290, 54), (280, 92)]), GOLD, 5)
        stamp(cv, P().ell(256, 40, 25, 25), gl, 5)
        stamp(cv, P().ell(248, 32, 8, 6), (255, 255, 255), 0, None, 170)
        stamp(cv, P().rr(246, 150, 266, 162, 4), g[-1], 4)
    elif kind == 'bow':
        import math
        n = 40
        outer, inner = [], []
        for i in range(n + 1):
            u = -1 + 2 * i / n
            y = 256 + u * 138
            x = 250 + 46 * math.cos(u * math.pi / 2) - 14 * (abs(u) ** 6)
            th = 9 - 4.5 * abs(u)
            outer.append((x + th, y))
            inner.append((x - th, y))
        tip_t, tip_b = (236, 118), (236, 394)
        stamp(cv, P().line([tip_t, tip_b], 3), (236, 232, 222), 2, None)
        stamp(cv, P().poly(outer + inner[::-1]), gl, 6)
        stamp(cv, P().rr(286, 238, 306, 274, 6), dark(WOOD, .2), 4)
        # arrow
        stamp(cv, P().line([(238, 256), (356, 256)], 6), WOOD, 4, None)
        stamp(cv, P().poly([(352, 240), (386, 256), (352, 272)]), gl[-1:], 5)
    return cv


WPN = dict(sword=(-24, (0, 0)), axe=(-20, (0, 0)), spear=(-30, (-4, 4)), staff=(-8, (0, 4)), bow=(-6, (-14, -6)))
HAND = (340, 336)


# ---------------------------------------------------------------- unit
def unit(helmet=None, armor=None, weapon=None, gems=(), hgem=None, agem=None, ring=(90, 170, 255),
         tint=.42, glow=0, body=True):
    cv = Image.new('RGBA', (W * S, W * S), (0, 0, 0, 0))
    p = lambda: P(OX)
    hc = GEM[hgem] if hgem else None
    ac = GEM[agem] if agem else None

    def mat(base, gc, t=tint):
        return mix(base, gc, t) if gc else base

    # ground
    sh = Image.new('RGBA', cv.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    cx = (258 + OX) * S
    d.ellipse([cx - 96 * S, 438 * S, cx + 96 * S, 474 * S], fill=(0, 0, 0, 80))
    if ring:
        d.ellipse([cx - 104 * S, 434 * S, cx + 104 * S, 478 * S], outline=ring + (235,), width=5 * S)
    cv.alpha_composite(sh)

    # body colours by armor
    if armor == 'plate':
        bc = mat(STEEL, ac)
    elif armor == 'leather':
        bc = mat(LEATHER, ac, tint * .8)
    elif armor == 'cloth':
        bc = mat(CLOTH, ac, tint * 1.25)
    else:
        bc = TUNIC

    if body:
        # back arm / back pauldron
        stamp(cv, p().ell(210, 334, 17, 17), SKIN)
        if armor == 'plate':
            stamp(cv, p().ell(212, 304, 25, 21), lite(bc, .1))
        # legs + shoes
        legc = SKIN if armor != 'plate' else dark(bc, .12)
        stamp(cv, p().rr(222, 372, 250, 438, 10), dark(legc, .1))
        stamp(cv, p().rr(262, 372, 292, 440, 10), legc)
        stamp(cv, p().ell(240, 442, 21, 11), SHOE)
        stamp(cv, p().ell(284, 444, 23, 12), SHOE)

    # torso
    if armor == 'cloth':
        stamp(cv, p().poly([(216, 288), (298, 288), (310, 320), (326, 416), (306, 426), (206, 426), (186, 416), (202, 320)]), bc)
        stamp(cv, p().poly([(240, 288), (258, 322), (276, 288)]), lite(bc, .45), 3)
        stamp(cv, p().rr(200, 348, 314, 366, 6), ac or GOLD, 4)
        stamp(cv, p().rr(262, 360, 278, 400, 5), ac or GOLD, 4)
    elif body or armor:
        stamp(cv, p().rr(204, 286, 308, 392, 38), bc)
        if armor == 'plate':
            stamp(cv, p().rr(208, 364, 304, 394, 10), dark(bc, .14), 4)
            stamp(cv, p().rr(204, 352, 308, 368, 5), dark(LEATHER, .25), 4)
            stamp(cv, p().ell(262, 360, 9, 9), ac or GOLD, 3)
            stamp(cv, p().ell(244, 312, 30, 20), (255, 255, 255), 0, None, 70)
        elif armor == 'leather':
            stamp(cv, p().line([(216, 296), (298, 356)], 12), dark(bc, .3), 3, None)
            stamp(cv, p().rr(204, 354, 308, 370, 5), dark(bc, .35), 4)
            stamp(cv, p().rr(250, 350, 272, 374, 4), GOLD, 3)
            stamp(cv, p().ell(262, 362, 5, 5), ac or dark(GOLD, .4), 0, None)
        elif body:
            stamp(cv, p().poly([(244, 286), (260, 306), (276, 286)]), SKIN, 3)
            stamp(cv, p().rr(204, 356, 308, 368, 5), dark(TUNIC, .22), 3)

    # head
    if body:
        stamp(cv, p().ell(262, 196, 94, 86), SKIN, 6)

    # hair / helmets
    if helmet is None and body:
        h = p().ell(254, 184, 100, 92)
        h.ell(308, 232, 86, 66, 0)
        h.poly([(232, 100), (262, 72), (270, 104)])
        stamp(cv, h, HAIR, 5)
    elif helmet == 'plate':
        c = mat(STEEL, hc)
        stamp(cv, p().poly([(176, 150), (184, 96), (230, 66), (290, 70), (326, 104), (300, 112), (252, 104), (214, 124)]),
              hc or GEM['ruby'], 5)
        h = p().ell(258, 184, 104, 96)
        h.poly([(228, 180), (400, 180), (400, 320), (228, 320)], 0)
        stamp(cv, h, c, 6)
        stamp(cv, p().ell(232, 132, 34, 20), (255, 255, 255), 0, None, 80)
        stamp(cv, p().rr(214, 168, 368, 186, 7), dark(c, .16), 5)
        for x in (236, 276, 316, 350):
            stamp(cv, p().ell(x, 177, 4, 4), lite(c, .5), 0, None)
    elif helmet == 'leather':
        c = mat(LEATHER, hc, tint * .8)
        h = p().ell(256, 182, 102, 90)
        h.poly([(222, 172), (400, 172), (400, 320), (222, 320)], 0)
        h.ell(196, 250, 30, 34)
        stamp(cv, h, c, 6)
        stamp(cv, p().rr(210, 158, 364, 176, 7), dark(c, .3), 5)
        stamp(cv, p().ell(256, 94, 13, 9), dark(c, .3), 4)
        stamp(cv, p().ell(288, 167, 8, 8), hc or GOLD, 3)
    elif helmet == 'cloth':
        c = mat(CLOTH, hc, tint * 1.25)
        h = p().ell(252, 192, 110, 102)
        h.poly([(170, 220), (150, 300), (214, 318), (300, 300), (260, 240)])
        stamp(cv, h, c, 6)
        stamp(cv, p().ell(302, 212, 68, 62), SKIN, 5)
        stamp(cv, p().ell(300, 164, 62, 14), dark(c, .2), 0, None, 0)

    # face
    if body:
        fx = 6 if helmet == 'cloth' else 0
        stamp(cv, p().ell(282 + fx, 208, 10, 16), (52, 36, 48), 0, None)
        stamp(cv, p().ell(326 + fx, 208, 9, 16), (52, 36, 48), 0, None)
        stamp(cv, p().ell(285 + fx, 201, 4, 5), (255, 255, 255), 0, None)
        stamp(cv, p().ell(329 + fx, 201, 3.5, 5), (255, 255, 255), 0, None)
        stamp(cv, p().ell(266 + fx, 236, 13, 7), (255, 150, 140), 0, None, 120)
        stamp(cv, p().ell(338 + fx, 236, 9, 7), (255, 150, 140), 0, None, 120)
    if helmet == 'plate':
        c = mat(STEEL, hc)
        stamp(cv, p().rr(298, 176, 310, 232, 6), dark(c, .1), 5)

    # weapon
    if weapon:
        ang, off = WPN[weapon]
        wl = weapon_layer(weapon, gems).rotate(ang, Image.BICUBIC)
        k = int(W * S * 1.24); wl = wl.resize((k, k), Image.LANCZOS)
        hx, hy = HAND[0] + OX + off[0], HAND[1] + off[1]
        full = Image.new('RGBA', cv.size, (0, 0, 0, 0))
        full.paste(wl, (hx * S - k // 2, hy * S - k // 2))
        if glow:
            a = full.getchannel('A').filter(ImageFilter.GaussianBlur(11 * S))
            gc = GEM[gems[0]] if gems else (255, 255, 255)
            gi = Image.new('RGBA', cv.size, lite(gc, .25) + (0,))
            gi.putalpha(a.point(lambda v: int(min(255, v * glow))))
            cv.alpha_composite(gi)
        cv.alpha_composite(full)

    # front arm + hand
    if body or armor:
        if armor == 'plate':
            stamp(cv, p().ell(310, 304, 31, 25), lite(bc, .1))
            stamp(cv, p().ell(302, 296, 12, 7), (255, 255, 255), 0, None, 90)
        elif armor == 'leather':
            stamp(cv, p().ell(312, 310, 24, 20), dark(bc, .12))
        elif armor == 'cloth':
            stamp(cv, p().poly([(292, 300), (330, 304), (346, 344), (300, 350)]), bc)
        elif body:
            stamp(cv, p().ell(312, 312, 20, 17), TUNIC)
    if body:
        stamp(cv, p().ell(HAND[0], HAND[1], 19, 19), SKIN)
    return cv.resize((W, W), Image.LANCZOS)


def row(units, size=300, gap=0, bg=None):
    im = Image.new('RGBA', (len(units) * (size + gap) - gap, size), bg or (0, 0, 0, 0))
    for i, u in enumerate(units):
        im.alpha_composite(u.resize((size, size), Image.LANCZOS), (i * (size + gap), 0))
    return im


if __name__ == '__main__':
    import os
    os.makedirs('s3', exist_ok=True)
    base = unit()
    # 1 base body + small sizes
    im = Image.new('RGBA', (780, 420), (0, 0, 0, 0))
    im.alpha_composite(base.resize((420, 420), Image.LANCZOS), (0, 0))
    x = 440
    for s in (128, 96, 64):
        im.alpha_composite(base.resize((s, s), Image.LANCZOS), (x, 400 - s))
        x += s + 16
    im.save('s3/base.png')
    # 2 parts on body, neutral
    row([unit(helmet='plate'), unit(helmet='leather'), unit(helmet='cloth'),
         unit(armor='plate'), unit(armor='leather'), unit(armor='cloth')], 260).save('s3/parts.png')
    # 3 mix grid
    g = Image.new('RGBA', (3 * 250, 3 * 250), (0, 0, 0, 0))
    for r, h in enumerate(('plate', 'leather', 'cloth')):
        for c, a in enumerate(('plate', 'leather', 'cloth')):
            g.alpha_composite(unit(helmet=h, armor=a).resize((250, 250), Image.LANCZOS), (c * 250, r * 250))
    g.save('s3/grid.png')
    # 4 full builds
    builds = [
        dict(helmet='plate', armor='plate', weapon='sword', gems=('ruby', 'amber', 'topaz'), hgem='ruby', agem='ruby', glow=.5),
        dict(helmet='plate', armor='leather', weapon='axe', gems=('emerald', 'turquoise'), hgem='emerald', agem='emerald', glow=.4),
        dict(helmet='leather', armor='plate', weapon='spear', gems=('diamond', 'sapphire'), hgem='sapphire', agem='diamond', glow=.5),
        dict(helmet='leather', armor='leather', weapon='bow', gems=('topaz', 'emerald'), hgem='topaz', agem='emerald', glow=.4),
        dict(helmet='cloth', armor='cloth', weapon='staff', gems=('amethyst',), hgem='amethyst', agem='amethyst', glow=.7),
        dict(helmet='cloth', armor='plate', weapon='staff', gems=('amber',), hgem='amber', agem='ruby', glow=.7),
    ]
    us = [unit(**b) for b in builds]
    row(us, 310).save('s3/builds.png')
    # 5 same gear, different gems
    tints = [('ruby', ('ruby',)), ('sapphire', ('sapphire', 'diamond')), ('emerald', ('emerald', 'topaz')),
             ('amethyst', ('amethyst', 'ruby')), (None, ())]
    row([unit(helmet='plate', armor='plate', weapon='sword', gems=g, hgem=c, agem=c, glow=.45 if g else 0)
         for c, g in tints], 280).save('s3/tint.png')
    # 6 battle size on ground
    bg = Image.new('RGBA', (1500, 260), (58, 84, 62, 255))
    d = ImageDraw.Draw(bg)
    d.rectangle([0, 150, 1500, 260], fill=(70, 98, 70, 255))
    red = (240, 84, 84)
    left = us + [unit(**builds[0])]
    xs = [40, 120, 200, 300, 390, 470]
    for i, (u, x) in enumerate(zip(us[::-1], xs)):
        bg.alpha_composite(u.resize((96, 96), Image.LANCZOS), (x, 110 + (i % 2) * 34))
    for i, b in enumerate(builds):
        b2 = dict(b, ring=red)
        u = unit(**b2).transpose(Image.FLIP_LEFT_RIGHT).resize((96, 96), Image.LANCZOS)
        bg.alpha_composite(u, (1500 - xs[::-1][i] - 96, 110 + (i % 2) * 34))
    for i, (u, x) in enumerate(zip(us, (640, 716, 792))):
        bg.alpha_composite(u.resize((64, 64), Image.LANCZOS), (x, 150))
    bg.save('s3/battle.png')
    # preview
    pv = Image.new('RGB', (1860, 1560), (24, 18, 22))
    y = 0
    for n in ('base', 'parts', 'builds', 'tint', 'battle'):
        a = Image.open(f's3/{n}.png')
        pv.paste(a, (0, y), a)
        y += a.height + 6
    pv.paste(g.resize((500, 500)), (1100, 0), g.resize((500, 500)))
    pv.save('s3/preview.png')
