"""base soldier v4 — squat, 3/4 turned toward the enemy, idle breathing."""
from soldier3 import *
import soldier3 as s3
import math
OX = -34
HAND = (348, 356)
WPN = dict(sword=(-16, (4, -26)), axe=(-12, (0, -10)), spear=(-8, (2, -40)), staff=(-6, (2, -44)), bow=(0, (-4, -14)))
EYE = (50, 36, 46)
HEAD = (160, 132, 352, 310, 82)


class PP(s3.P):
    def __init__(s, ox=0, oy=0):
        super().__init__(ox)
        s.oy = oy

    def ell(s, cx, cy, rx, ry, f=255):
        return super().ell(cx, cy + s.oy, rx, ry, f)

    def rr(s, x0, y0, x1, y1, r, f=255):
        return super().rr(x0, y0 + s.oy, x1, y1 + s.oy, r, f)

    def poly(s, pts, f=255):
        return super().poly([(x, y + s.oy) for x, y in pts], f)

    def line(s, pts, w, f=255):
        return super().line([(x, y + s.oy) for x, y in pts], w, f)


def unit(helmet=None, armor=None, weapon=None, gems=(), hgem=None, agem=None, ring=(90, 170, 255),
         tint=.3, glow=0, t=None, blink=False):
    cv = Image.new('RGBA', (W * S, W * S), (0, 0, 0, 0))
    if t is None:
        hb = tb = hd = wa = 0
    else:
        w2 = 2 * math.pi
        hb = -5.5 * math.sin(w2 * t)
        tb = -2.6 * math.sin(w2 * t)
        hd = -4.5 * math.sin(w2 * (t - .09))
        wa = 1.6 * math.sin(w2 * (t - .12))
    p = lambda: PP(OX, 0)
    ph = lambda: PP(OX, hb)   # head
    pt = lambda: PP(OX, tb)   # torso
    pa = lambda: PP(OX, hd)   # hands
    hc = GEM[hgem] if hgem else None
    ac = GEM[agem] if agem else None
    mat = lambda base, gc, tt=tint: mix(base, gc, tt) if gc else base

    sh = Image.new('RGBA', cv.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    cx = (260 + OX) * S
    d.ellipse([cx - 104 * S, 418 * S, cx + 104 * S, 458 * S], fill=(0, 0, 0, 85))
    if ring:
        d.ellipse([cx - 116 * S, 412 * S, cx + 116 * S, 464 * S], outline=ring + (235,), width=5 * S)
    cv.alpha_composite(sh)

    bc = {'plate': mat(STEEL, ac), 'leather': mat(LEATHER, ac, tint * .8),
          'cloth': mat(CLOTH, ac, tint * 1.5)}.get(armor, TUNIC)
    legc = dark(bc, .15) if armor == 'plate' else SKIN
    # far leg, near leg (feet point to the enemy side)
    stamp(cv, p().rr(272, 378, 304, 422, 8), dark(legc, .1))
    stamp(cv, p().rr(268, 410, 322, 438, 12), dark(SHOE, .12))
    stamp(cv, p().rr(218, 380, 252, 426, 8), legc)
    stamp(cv, p().rr(212, 414, 266, 442, 12), SHOE)
    # far sleeve (behind torso)
    stamp(cv, pt().ell(330, 330, 24, 27), dark(bc, .12))
    if armor == 'plate':
        stamp(cv, pt().ell(326, 310, 26, 22), bc)
    # torso — details pushed toward the facing side
    fx = 16
    if armor == 'cloth':
        stamp(cv, pt().rr(182, 290, 334, 430 - tb, 30), bc)
        stamp(cv, pt().poly([(232 + fx, 300), (256 + fx, 340), (280 + fx, 300)]), lite(bc, .5), 3)
        stamp(cv, pt().rr(182, 362, 334, 380, 6), ac or GOLD, 4)
        stamp(cv, pt().rr(264 + fx, 374, 282 + fx, 410, 5), ac or GOLD, 4)
    else:
        stamp(cv, pt().rr(190, 290, 326, 404, 34), bc)
        if armor == 'plate':
            stamp(cv, pt().rr(194, 376, 322, 406, 12), dark(bc, .16), 4)
            stamp(cv, pt().rr(190, 362, 326, 380, 5), dark(LEATHER, .28), 4)
            stamp(cv, pt().ell(256 + fx, 338, 11, 11), ac or GOLD, 4)
        elif armor == 'leather':
            stamp(cv, pt().line([(214, 312), (312, 364)], 13), dark(bc, .32), 3, None)
            stamp(cv, pt().rr(190, 364, 326, 382, 5), dark(bc, .38), 4)
            stamp(cv, pt().rr(244 + fx, 360, 268 + fx, 386, 4), GOLD, 3)
            stamp(cv, pt().ell(256 + fx, 373, 5, 5), ac or dark(GOLD, .4), 0, None)
        else:
            stamp(cv, pt().rr(190, 366, 326, 380, 5), dark(TUNIC, .22), 3)
    # near sleeve + hand, over the torso
    stamp(cv, pt().ell(200, 330, 25, 29), bc)
    if armor == 'plate':
        stamp(cv, pt().ell(202, 312, 32, 25), lite(bc, .12))
    stamp(cv, pa().ell(192, 364, 23, 23), SKIN)

    # head
    stamp(cv, ph().rr(*HEAD), SKIN, 6)
    if helmet is None:
        h = ph().rr(*HEAD)
        h.ell(292, 276, 104, 92, 0)
        h.poly([(214, 138), (236, 104), (252, 138)])
        stamp(cv, h, HAIR, 5)
    elif helmet == 'plate':
        c = mat(STEEL, hc)
        stamp(cv, ph().ell(232, 116, 34, 26), hc or GEM['ruby'], 5)
        h = ph().rr(152, 120, 360, 320, 86)
        h.poly([(100, 208), (420, 208), (420, 340), (100, 340)], 0)
        stamp(cv, h, c, 6)
        stamp(cv, ph().rr(150, 208, 212, 290, 14), dark(c, .1), 5)
        stamp(cv, ph().rr(144, 194, 380, 216, 8), dark(c, .18), 5)
    elif helmet == 'leather':
        c = mat(LEATHER, hc, tint * .8)
        stamp(cv, ph().rr(148, 190, 208, 282, 16), dark(c, .12), 5)
        h = ph().rr(154, 124, 358, 320, 84)
        h.poly([(100, 202), (420, 202), (420, 340), (100, 340)], 0)
        stamp(cv, h, c, 6)
        stamp(cv, ph().rr(150, 186, 368, 206, 8), dark(c, .32), 5)
        stamp(cv, ph().ell(244, 124, 14, 9), dark(c, .32), 4)
        stamp(cv, ph().ell(290, 196, 8, 8), hc or GOLD, 3)
    elif helmet == 'cloth':
        c = mat(CLOTH, hc, tint * 1.5)
        h = ph().rr(144, 116, 368, 326, 92)
        h.poly([(196, 130), (176, 96), (232, 118)])
        stamp(cv, h, c, 6)
        stamp(cv, ph().rr(214, 186, 352, 298, 54), SKIN, 5)
    # eyes: near eye bigger, far eye narrower, both pushed toward the facing side
    ry = 3 if blink else 15
    stamp(cv, ph().ell(262, 247, 8, ry), EYE, 0, None)
    stamp(cv, ph().ell(314, 247, 8, ry), EYE, 0, None)

    if weapon:
        ang, off = WPN[weapon]
        wl = s3.weapon_layer(weapon, gems).rotate(ang + wa, Image.BICUBIC)
        k = int(W * S * (.95 if weapon == 'bow' else 1.2))
        wl = wl.resize((k, k), Image.LANCZOS)
        hx, hy = HAND[0] + OX + off[0], HAND[1] + off[1] + hd
        full = Image.new('RGBA', cv.size, (0, 0, 0, 0))
        full.paste(wl, (int(hx * S - k / 2), int(hy * S - k / 2)))
        if glow:
            a = full.getchannel('A').filter(ImageFilter.GaussianBlur(11 * S))
            gc = GEM[gems[0]] if gems else (255, 255, 255)
            gi = Image.new('RGBA', cv.size, lite(gc, .25) + (0,))
            gi.putalpha(a.point(lambda v: int(min(255, v * glow))))
            cv.alpha_composite(gi)
        cv.alpha_composite(full)
    stamp(cv, pa().ell(HAND[0], HAND[1], 23, 23), SKIN)
    return cv.resize((W, W), Image.LANCZOS)


N = 32  # frames per loop; two breaths, one blink


def frames(build, size, phase=0.0, flip=False):
    out = []
    for i in range(N):
        tt = (i / N * 2 + phase) % 1
        bl = ((i + int(phase * 40)) % N) in (20, 21)
        u = unit(t=tt, blink=bl, **build).resize((size, size), Image.LANCZOS)
        out.append(u.transpose(Image.FLIP_LEFT_RIGHT) if flip else u)
    return out


def save_anim(path, fr):
    fr[0].save(path, save_all=True, append_images=fr[1:], duration=75, loop=0, disposal=1, blend=0)


if __name__ == '__main__':
    import os, sys
    import s6wrap
    unit = s6wrap.unit
    os.makedirs('s5', exist_ok=True)
    builds = [
        dict(helmet='plate', armor='plate', weapon='sword', gems=('ruby', 'amber', 'topaz'), hgem='ruby', agem='ruby', glow=.5),
        dict(helmet='plate', armor='leather', weapon='axe', gems=('emerald', 'turquoise'), hgem='emerald', agem='emerald', glow=.4),
        dict(helmet='leather', armor='plate', weapon='spear', gems=('diamond', 'sapphire'), hgem='sapphire', agem='sapphire', glow=.5),
        dict(helmet='leather', armor='leather', weapon='bow', gems=('topaz', 'emerald'), hgem='topaz', agem='emerald', glow=.4),
        dict(helmet='cloth', armor='cloth', weapon='staff', gems=('amethyst',), hgem='amethyst', agem='amethyst', glow=.7),
        dict(helmet='cloth', armor='plate', weapon='staff', gems=('amber',), hgem='amber', agem='ruby', glow=.7),
    ]
    if 'static' in sys.argv or 'all' in sys.argv:
        row([unit(helmet='plate'), unit(helmet='leather'), unit(helmet='cloth'),
             unit(armor='plate'), unit(armor='leather'), unit(armor='cloth')], 260).save('s5/parts.png')
        g = Image.new('RGBA', (750, 750), (0, 0, 0, 0))
        for r, h in enumerate(('plate', 'leather', 'cloth')):
            for c, a in enumerate(('plate', 'leather', 'cloth')):
                g.alpha_composite(unit(helmet=h, armor=a).resize((250, 250), Image.LANCZOS), (c * 250, r * 250))
        g.save('s5/grid.png')
        tints = [('ruby', ('ruby',)), ('sapphire', ('sapphire', 'diamond')), ('emerald', ('emerald', 'topaz')),
                 ('amethyst', ('amethyst', 'ruby')), (None, ())]
        row([unit(helmet='plate', armor='plate', weapon='sword', gems=g2, hgem=c, agem=c, glow=.45 if g2 else 0)
             for c, g2 in tints], 280).save('s5/tint.png')
        us = [unit(**b) for b in builds]
        pv = Image.new('RGB', (1860, 1130), (24, 18, 22))
        y = 0
        for a in (Image.open('s5/parts.png'), row(us, 310), Image.open('s5/tint.png')):
            pv.paste(a, (0, y), a)
            y += a.height + 6
        b = unit().resize((260, 260))
        pv.paste(b, (1580, 0), b)
        # breath extremes side by side
        for i, tt in enumerate((.25, .75)):
            b = unit(t=tt, **builds[0]).resize((260, 260))
            pv.paste(b, (1420 + i * 200, 860), b)
        pv.save('s5/preview.png')
    if 'anim' in sys.argv or 'all' in sys.argv:
        # base
        fb = frames({}, 420)
        save_anim('s5/base.png', fb)
        # builds row
        fs = [frames(b, 310, phase=i * .17) for i, b in enumerate(builds)]
        save_anim('s5/builds.png', [row([f[i] for f in fs], 310) for i in range(N)])
        # battle
        bg0 = Image.new('RGBA', (1500, 260), (96, 150, 66, 255))
        ImageDraw.Draw(bg0).rectangle([0, 160, 1500, 260], fill=(108, 164, 72, 255))
        xs = [40, 120, 200, 300, 390, 470]
        L = [frames(b, 96, phase=i * .23) for i, b in enumerate(builds[::-1])]
        R = [frames(dict(b, ring=(240, 84, 84)), 96, phase=.1 + i * .19, flip=True) for i, b in enumerate(builds)]
        out = []
        for i in range(N):
            bg = bg0.copy()
            for j, x in enumerate(xs):
                bg.alpha_composite(L[j][i], (x, 110 + (j % 2) * 34))
                bg.alpha_composite(R[j][i], (1500 - xs[::-1][j] - 96, 110 + (j % 2) * 34))
            out.append(bg.convert('RGB'))
        save_anim('s5/battle.png', out)
        for n in ('base', 'builds', 'battle'):
            print(n, os.path.getsize(f's5/{n}.png') // 1024, 'KB', Image.open(f's5/{n}.png').n_frames)
