"""base soldier v3 — squat, front-facing, dot eyes."""
from soldier3 import *
import soldier3 as s3
OX = -30
HAND = (342, 358)
WPN = dict(sword=(-14, (2, -4)), axe=(-10, (0, -10)), spear=(-6, (2, -40)), staff=(-5, (2, -44)), bow=(0, (-6, -14)))
EYE = (50, 36, 46)
HEAD = (160, 132, 352, 310, 82)


def unit(helmet=None, armor=None, weapon=None, gems=(), hgem=None, agem=None, ring=(90, 170, 255),
         tint=.3, glow=0):
    cv = Image.new('RGBA', (W * S, W * S), (0, 0, 0, 0))
    p = lambda: P(OX)
    hc = GEM[hgem] if hgem else None
    ac = GEM[agem] if agem else None
    mat = lambda base, gc, t=tint: mix(base, gc, t) if gc else base

    sh = Image.new('RGBA', cv.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    cx = (256 + OX) * S
    d.ellipse([cx - 104 * S, 418 * S, cx + 104 * S, 458 * S], fill=(0, 0, 0, 85))
    if ring:
        d.ellipse([cx - 116 * S, 412 * S, cx + 116 * S, 464 * S], outline=ring + (235,), width=5 * S)
    cv.alpha_composite(sh)

    bc = {'plate': mat(STEEL, ac), 'leather': mat(LEATHER, ac, tint * .8),
          'cloth': mat(CLOTH, ac, tint * 1.5)}.get(armor, TUNIC)
    # legs, shoes
    legc = dark(bc, .15) if armor == 'plate' else SKIN
    stamp(cv, p().rr(214, 380, 248, 426, 8), legc)
    stamp(cv, p().rr(264, 380, 298, 426, 8), legc)
    stamp(cv, p().rr(206, 414, 250, 442, 12), SHOE)
    stamp(cv, p().rr(262, 414, 306, 442, 12), SHOE)
    # sleeves
    slc = bc
    stamp(cv, p().ell(184, 330, 24, 28), dark(slc, .08))
    stamp(cv, p().ell(328, 330, 24, 28), dark(slc, .08))
    # torso
    if armor == 'cloth':
        stamp(cv, p().rr(180, 290, 332, 430, 30), bc)
        stamp(cv, p().poly([(232, 300), (256, 340), (280, 300)]), lite(bc, .5), 3)
        stamp(cv, p().rr(180, 362, 332, 380, 6), ac or GOLD, 4)
        stamp(cv, p().rr(262, 374, 280, 410, 5), ac or GOLD, 4)
    else:
        stamp(cv, p().rr(188, 290, 324, 404, 34), bc)
        if armor == 'plate':
            stamp(cv, p().rr(192, 376, 320, 406, 12), dark(bc, .16), 4)
            stamp(cv, p().rr(188, 362, 324, 380, 5), dark(LEATHER, .28), 4)
            stamp(cv, p().ell(256, 338, 11, 11), ac or GOLD, 4)
            stamp(cv, p().ell(190, 312, 30, 24), lite(bc, .12))
            stamp(cv, p().ell(322, 312, 30, 24), lite(bc, .12))
        elif armor == 'leather':
            stamp(cv, p().line([(204, 316), (306, 366)], 13), dark(bc, .32), 3, None)
            stamp(cv, p().rr(188, 364, 324, 382, 5), dark(bc, .38), 4)
            stamp(cv, p().rr(244, 360, 268, 386, 4), GOLD, 3)
            stamp(cv, p().ell(256, 373, 5, 5), ac or dark(GOLD, .4), 0, None)
        else:
            stamp(cv, p().rr(188, 366, 324, 380, 5), dark(TUNIC, .22), 3)
    # left hand (free)
    stamp(cv, p().ell(170, 360, 23, 23), SKIN)

    # head
    stamp(cv, p().rr(*HEAD), SKIN, 6)
    if helmet is None:
        h = p().rr(*HEAD)
        h.ell(258, 272, 106, 88, 0)
        h.poly([(236, 136), (262, 104), (274, 138)])
        stamp(cv, h, HAIR, 5)
    elif helmet == 'plate':
        c = mat(STEEL, hc)
        stamp(cv, p().ell(256, 116, 30, 26), hc or GEM['ruby'], 5)
        h = p().rr(152, 120, 360, 320, 86)
        h.poly([(100, 208), (420, 208), (420, 340), (100, 340)], 0)
        stamp(cv, h, c, 6)
        stamp(cv, p().rr(150, 208, 186, 286, 12), dark(c, .1), 5)
        stamp(cv, p().rr(326, 208, 362, 286, 12), dark(c, .1), 5)
        stamp(cv, p().rr(144, 194, 368, 216, 8), dark(c, .18), 5)
    elif helmet == 'leather':
        c = mat(LEATHER, hc, tint * .8)
        stamp(cv, p().rr(148, 190, 184, 276, 14), dark(c, .12), 5)
        stamp(cv, p().rr(328, 190, 364, 276, 14), dark(c, .12), 5)
        h = p().rr(154, 124, 358, 320, 84)
        h.poly([(100, 202), (420, 202), (420, 340), (100, 340)], 0)
        stamp(cv, h, c, 6)
        stamp(cv, p().rr(150, 186, 362, 206, 8), dark(c, .32), 5)
        stamp(cv, p().ell(256, 124, 14, 9), dark(c, .32), 4)
        stamp(cv, p().ell(256, 196, 8, 8), hc or GOLD, 3)
    elif helmet == 'cloth':
        c = mat(CLOTH, hc, tint * 1.5)
        h = p().rr(144, 116, 368, 326, 92)
        h.poly([(236, 122), (252, 100), (276, 120)])
        stamp(cv, h, c, 6)
        stamp(cv, p().rr(184, 184, 328, 298, 52), SKIN, 5)
    # eyes
    ex = 6
    stamp(cv, p().ell(226 + ex, 246, 8, 15), EYE, 0, None)
    stamp(cv, p().ell(280 + ex, 246, 8, 15), EYE, 0, None)

    # weapon
    if weapon:
        ang, off = WPN[weapon]
        wl = s3.weapon_layer(weapon, gems).rotate(ang, Image.BICUBIC)
        k = int(W * S * (.95 if weapon == "bow" else 1.2))
        wl = wl.resize((k, k), Image.LANCZOS)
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
    stamp(cv, p().ell(HAND[0], HAND[1], 23, 23), SKIN)
    return cv.resize((W, W), Image.LANCZOS)


if __name__ == '__main__':
    import os
    os.makedirs('s4', exist_ok=True)
    base = unit()
    im = Image.new('RGBA', (780, 420), (0, 0, 0, 0))
    im.alpha_composite(base.resize((420, 420), Image.LANCZOS), (0, 0))
    x = 440
    for s in (128, 96, 64):
        im.alpha_composite(base.resize((s, s), Image.LANCZOS), (x, 400 - s))
        x += s + 16
    im.save('s4/base.png')
    row([unit(helmet='plate'), unit(helmet='leather'), unit(helmet='cloth'),
         unit(armor='plate'), unit(armor='leather'), unit(armor='cloth')], 260).save('s4/parts.png')
    g = Image.new('RGBA', (750, 750), (0, 0, 0, 0))
    for r, h in enumerate(('plate', 'leather', 'cloth')):
        for c, a in enumerate(('plate', 'leather', 'cloth')):
            g.alpha_composite(unit(helmet=h, armor=a).resize((250, 250), Image.LANCZOS), (c * 250, r * 250))
    g.save('s4/grid.png')
    builds = [
        dict(helmet='plate', armor='plate', weapon='sword', gems=('ruby', 'amber', 'topaz'), hgem='ruby', agem='ruby', glow=.5),
        dict(helmet='plate', armor='leather', weapon='axe', gems=('emerald', 'turquoise'), hgem='emerald', agem='emerald', glow=.4),
        dict(helmet='leather', armor='plate', weapon='spear', gems=('diamond', 'sapphire'), hgem='sapphire', agem='sapphire', glow=.5),
        dict(helmet='leather', armor='leather', weapon='bow', gems=('topaz', 'emerald'), hgem='topaz', agem='emerald', glow=.4),
        dict(helmet='cloth', armor='cloth', weapon='staff', gems=('amethyst',), hgem='amethyst', agem='amethyst', glow=.7),
        dict(helmet='cloth', armor='plate', weapon='staff', gems=('amber',), hgem='amber', agem='ruby', glow=.7),
    ]
    us = [unit(**b) for b in builds]
    row(us, 310).save('s4/builds.png')
    tints = [('ruby', ('ruby',)), ('sapphire', ('sapphire', 'diamond')), ('emerald', ('emerald', 'topaz')),
             ('amethyst', ('amethyst', 'ruby')), (None, ())]
    row([unit(helmet='plate', armor='plate', weapon='sword', gems=g2, hgem=c, agem=c, glow=.45 if g2 else 0)
         for c, g2 in tints], 280).save('s4/tint.png')
    bg = Image.new('RGBA', (1500, 260), (96, 150, 66, 255))
    d = ImageDraw.Draw(bg)
    d.rectangle([0, 160, 1500, 260], fill=(108, 164, 72, 255))
    xs = [40, 120, 200, 300, 390, 470]
    for i, (u, x) in enumerate(zip(us[::-1], xs)):
        bg.alpha_composite(u.resize((96, 96), Image.LANCZOS), (x, 110 + (i % 2) * 34))
    for i, b in enumerate(builds):
        u = unit(**dict(b, ring=(240, 84, 84))).transpose(Image.FLIP_LEFT_RIGHT).resize((96, 96), Image.LANCZOS)
        bg.alpha_composite(u, (1500 - xs[::-1][i] - 96, 110 + (i % 2) * 34))
    for u, x in zip(us, (640, 716, 792)):
        bg.alpha_composite(u.resize((64, 64), Image.LANCZOS), (x, 150))
    bg.save('s4/battle.png')
    pv = Image.new('RGB', (1860, 1560), (24, 18, 22))
    y = 0
    for n in ('base', 'parts', 'builds', 'tint', 'battle'):
        a = Image.open(f's4/{n}.png')
        pv.paste(a, (0, y), a)
        y += a.height + 6
    pv.paste(g.resize((500, 500)), (1100, 0), g.resize((500, 500)))
    pv.save('s4/preview.png')
