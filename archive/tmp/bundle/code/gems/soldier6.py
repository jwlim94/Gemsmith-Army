"""motions for the squat soldier: idle, walk, attack, hit, death + duel."""
from soldier3 import *
import soldier3 as s3
from soldier5 import PP, HEAD, EYE, WPN
import math
OX = -34
HAND = (338, 356)
GRIP = dict(bow=(296, 256))   # where the fist sits on the weapon layer (default: sword grip)
WW, OFF, HH = 1000, 250, 640       # wide frame and where the 512 box sits in it
FEET = (226, 440)


def unit(helmet=None, armor=None, weapon=None, gems=(), hgem=None, agem=None, ring=(90, 170, 255),
         tint=.3, glow=0, t=0.0, pose=None):
    q = dict(hx=0, hy=0, tx=0, ty=0, ax=0, ay=0, bx=0, by=0, wa=0, f1=(0, 0), f2=(0, 0), eyes='open',
             lean=0, dx=0, dy=0, flash=0, alpha=1, trail=None)
    q.update(pose or {})
    w2 = 2 * math.pi
    hb = -5.5 * math.sin(w2 * t) + q['hy']
    tb = -2.6 * math.sin(w2 * t) + q['ty']
    hd = -4.5 * math.sin(w2 * (t - .09))
    wa = 1.6 * math.sin(w2 * (t - .12)) + q['wa']
    cv = Image.new('RGBA', (W * S, W * S), (0, 0, 0, 0))
    p = lambda: PP(OX, 0)
    pf1 = lambda: PP(OX + q['f1'][0], q['f1'][1])
    pf2 = lambda: PP(OX + q['f2'][0], q['f2'][1])
    ph = lambda: PP(OX + q['hx'], hb)
    pt = lambda: PP(OX + q['tx'], tb)
    pa = lambda: PP(OX + q['ax'], hd + q['ay'])
    pb = lambda: PP(OX + q['tx'] + q['bx'], hd + q['by'])
    hc = GEM[hgem] if hgem else None
    ac = GEM[agem] if agem else None
    mat = lambda base, gc, tt=tint: mix(base, gc, tt) if gc else base

    bc = {'plate': mat(STEEL, ac), 'leather': mat(LEATHER, ac, tint * .8),
          'cloth': mat(CLOTH, ac, tint * 1.5)}.get(armor, TUNIC)
    legc = dark(bc, .15) if armor == 'plate' else SKIN
    stamp(cv, pf2().rr(272, 378, 304, 422, 8), dark(legc, .1))
    stamp(cv, pf2().rr(268, 410, 322, 438, 12), dark(SHOE, .12))
    stamp(cv, pf1().rr(218, 380, 252, 426, 8), legc)
    stamp(cv, pf1().rr(212, 414, 266, 442, 12), SHOE)
    stamp(cv, PP(OX + q['tx'] + q['ax'] * .5, tb + q['ay'] * .5).rr(312, 318, 338, 362, 12), dark(bc, .12))
    stamp(cv, PP(OX + q['tx'] + q['bx'] * .5, tb + q['by'] * .5).rr(178, 318, 204, 366, 12), dark(bc, .06))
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
            stamp(cv, pt().rr(214, 286, 302, 302, 8), lite(bc, .22), 4)
            stamp(cv, pt().ell(256 + fx, 338, 11, 11), ac or GOLD, 4)
        elif armor == 'leather':
            stamp(cv, pt().line([(214, 312), (312, 364)], 13), dark(bc, .32), 3, None)
            stamp(cv, pt().rr(190, 364, 326, 382, 5), dark(bc, .38), 4)
            stamp(cv, pt().rr(244 + fx, 360, 268 + fx, 386, 4), GOLD, 3)
        else:
            stamp(cv, pt().rr(190, 366, 326, 380, 5), dark(TUNIC, .22), 3)
    stamp(cv, pb().ell(196, 362, 22, 22), SKIN)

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
    if q['eyes'] == 'x':
        for ex in (262, 314):
            stamp(cv, ph().line([(ex - 9, 238), (ex + 9, 256)], 6), EYE, 0, None)
            stamp(cv, ph().line([(ex + 9, 238), (ex - 9, 256)], 6), EYE, 0, None)
    else:
        ry = 3 if q['eyes'] == 'closed' else 15
        stamp(cv, ph().ell(262, 247, 8, ry), EYE, 0, None)
        stamp(cv, ph().ell(314, 247, 8, ry), EYE, 0, None)

    # move the 512 box into the wide frame
    wide = Image.new('RGBA', (WW * S, HH * S), (0, 0, 0, 0))
    wide.paste(cv, (OFF * S, 0))
    if weapon:
        ang, off = WPN[weapon]
        tot = ang + wa
        hx = OFF + HAND[0] + OX + off[0] + q['ax']
        hy = HAND[1] + off[1] + hd + q['ay']
        if q['trail']:
            a0, a1, st = q['trail']
            a0 += ang
            a1 += ang
            pts_o, pts_i = [], []
            for i in range(25):
                a = math.radians(a0 + (a1 - a0) * i / 24)
                dxv, dyv = -math.sin(a), -math.cos(a)
                r_in = 215 + 60 * (1 - i / 24)
                pts_o.append(((hx + dxv * 292) * S, (hy + dyv * 292) * S))
                pts_i.append(((hx + dxv * r_in) * S, (hy + dyv * r_in) * S))
            tr = Image.new('L', wide.size, 0)
            ImageDraw.Draw(tr).polygon(pts_o + pts_i[::-1], fill=int(170 * st))
            tr = tr.filter(ImageFilter.GaussianBlur(3 * S))
            gc = lite(GEM[gems[0]] if gems else (255, 255, 255), .6)
            ti = Image.new('RGBA', wide.size, gc + (0,))
            ti.putalpha(tr)
            wide.alpha_composite(ti)
        raw = s3.weapon_layer(weapon, gems)
        k = int(W * S * (.95 if weapon == 'bow' else .88 if weapon.startswith('bw_') else 1.2))
        wl = raw.rotate(tot, Image.BICUBIC).resize((k, k), Image.LANCZOS)
        full = Image.new('RGBA', wide.size, (0, 0, 0, 0))
        full.paste(wl, (int(hx * S - k / 2), int(hy * S - k / 2)))
        # fist wrapped around the grip: drawn on the weapon layer so it turns with it
        gx, gy = GRIP.get(weapon, (256, 279) if 'sw' in weapon else (256, 263))
        fl = Image.new('RGBA', raw.size, (0, 0, 0, 0))
        stamp(fl, s3.P().ell(gx + 1, gy, 19, 16), SKIN, 4)
        stamp(fl, s3.P().ell(gx - 9, gy - 7, 9, 7), SKIN, 3)
        fl = fl.rotate(tot, Image.BICUBIC).resize((k, k), Image.LANCZOS)
        fist = Image.new('RGBA', wide.size, (0, 0, 0, 0))
        fist.paste(fl, (int(hx * S - k / 2), int(hy * S - k / 2)))
        if glow:
            a = full.getchannel('A').filter(ImageFilter.GaussianBlur(11 * S))
            gc = GEM[gems[0]] if gems else (255, 255, 255)
            gi = Image.new('RGBA', wide.size, lite(gc, .25) + (0,))
            gi.putalpha(a.point(lambda v: int(min(255, v * glow))))
            wide.alpha_composite(gi)
        wide.alpha_composite(full)
        wide.alpha_composite(fist)
    else:
        hp = PP(OFF + OX + q['ax'], hd + q['ay'])
        hp.m = Image.new('L', wide.size, 0)
        hp.d = ImageDraw.Draw(hp.m)
        stamp(wide, hp.ell(HAND[0], HAND[1], 23, 23), SKIN)

    # whole-body transforms
    if q['flash']:
        a = wide.getchannel('A')
        wh = Image.new('RGBA', wide.size, (255, 255, 255, 0))
        wh.putalpha(a.point(lambda v: int(v * q['flash'])))
        wide.alpha_composite(wh)
    px, py = (OFF + FEET[0]) * S, FEET[1] * S
    if q['lean']:
        wide = wide.rotate(-q['lean'], Image.BICUBIC, center=(px, py))
    if q['dx'] or q['dy']:
        sh2 = Image.new('RGBA', wide.size, (0, 0, 0, 0))
        sh2.paste(wide, (int(q['dx'] * S), int(q['dy'] * S)))
        wide = sh2
    out = Image.new('RGBA', wide.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    cx = (OFF + 260 + OX) * S
    d.ellipse([cx - 104 * S, 418 * S, cx + 104 * S, 458 * S], fill=(0, 0, 0, 85))
    if ring:
        d.ellipse([cx - 116 * S, 412 * S, cx + 116 * S, 464 * S], outline=ring + (235,), width=5 * S)
    out.alpha_composite(wide)
    if q['alpha'] < 1:
        out.putalpha(out.getchannel('A').point(lambda v: int(v * max(0, q['alpha']))))
    return out.resize((WW, HH), Image.LANCZOS)


# ------------------------------------------------------------ keyframes
def interp(keys, f):
    keys = sorted(keys, key=lambda k: k[0])
    if f <= keys[0][0]:
        return dict(keys[0][1])
    if f >= keys[-1][0]:
        return dict(keys[-1][1])
    for (f0, a, *e0), (f1, b, *e1) in zip(keys, keys[1:]):
        if f0 <= f <= f1:
            u = (f - f0) / (f1 - f0)
            mode = e1[0] if e1 else 'smooth'
            if mode == 'smooth':
                u = u * u * (3 - 2 * u)
            elif mode == 'in':
                u = u * u
            elif mode == 'out':
                u = 1 - (1 - u) ** 2
            out = {}
            for k in set(a) | set(b):
                va, vb = a.get(k, 0 if k not in ('alpha',) else 1), b.get(k, 0 if k not in ('alpha',) else 1)
                if k == 'eyes':
                    out[k] = a.get(k, 'open')
                elif k in ('f1', 'f2'):
                    va, vb = a.get(k, (0, 0)), b.get(k, (0, 0))
                    out[k] = (va[0] + (vb[0] - va[0]) * u, va[1] + (vb[1] - va[1]) * u)
                elif k == 'trail':
                    out[k] = None
                else:
                    out[k] = va + (vb - va) * u
            return out


WIND = dict(wa=52, ax=-34, ay=-36, lean=-7, tx=-6, hx=-9, ty=2, bx=-6)
HITP = dict(wa=-78, ax=36, ay=16, lean=11, tx=12, hx=17, hy=4, dx=16, f2=(14, 0), bx=-14, by=-6)
FOLL = dict(wa=-90, ax=38, ay=22, lean=12, tx=12, hx=17, hy=5, dx=16, f2=(14, 0), bx=-16, by=-6)
ATTACK = [(0, {}), (5, WIND), (6, WIND), (8, HITP, 'lin'), (10, FOLL, 'out'), (17, {}), (25, {})]
ATT_TRAIL = {7: (52, -14, 1.0), 8: (52, -78, 1.0), 9: (20, -86, .6), 10: (-30, -90, .3)}
HIT = [(0, {}), (3, {}), (4, dict(flash=1, dx=-6, lean=-6, eyes='closed'), 'lin'),
       (6, dict(dx=-20, lean=-14, hx=-10, hy=-4, wa=14, eyes='closed', by=-14, bx=-6), 'out'),
       (9, dict(dx=-14, lean=-8, eyes='closed')), (14, {}), (19, {})]
DEATH = [(0, {}), (3, {}), (4, dict(flash=1, dx=-6, lean=-8, eyes='x'), 'lin'),
         (7, dict(dx=-22, lean=-30, dy=-34, wa=25, eyes='x', by=-20, f2=(8, -8)), 'out'),
         (12, dict(dx=-30, lean=-92, dy=-100, wa=60, eyes='x', by=-10), 'in'),
         (14, dict(dx=-32, lean=-85, dy=-104, wa=56, eyes='x')),
         (16, dict(dx=-32, lean=-90, dy=-100, wa=60, eyes='x')),
         (26, dict(dx=-32, lean=-90, dy=-100, wa=60, eyes='x', alpha=1)),
         (34, dict(dx=-32, lean=-90, dy=-100, wa=60, eyes='x', alpha=0)),
         (41, dict(dx=-32, lean=-90, dy=-100, wa=60, eyes='x', alpha=0))]


def walk_pose(f, n=16):
    ph = 2 * math.pi * f / n
    return dict(f1=(13 * math.sin(ph), -9 * max(0, math.cos(ph))),
                f2=(-13 * math.sin(ph), -9 * max(0, -math.cos(ph))),
                ty=-3 * abs(math.sin(ph)), hy=-5 * abs(math.sin(ph - .5)), lean=5,
                ay=3 * math.sin(2 * ph), by=-3 * math.sin(2 * ph), bx=8 * math.sin(ph), wa=3 * math.sin(ph), hx=4)


def pose_at(motion, f):
    """returns (pose, breath_t)"""
    if motion == 'idle':
        return ({'eyes': 'closed'} if f % 40 in (25, 26) else {}), (f / 20) % 1
    if motion == 'walk':
        return walk_pose(f), 0.0
    keys = dict(attack=ATTACK, hit=HIT, death=DEATH)[motion]
    q = interp(keys, f)
    if motion == 'attack' and f in ATT_TRAIL:
        q['trail'] = ATT_TRAIL[f]
    return q, 0.0


LEN = dict(idle=40, walk=16, attack=26, hit=20, death=42)
SWORD = dict(helmet='plate', armor='plate', weapon='sword', gems=('ruby', 'amber', 'topaz'), hgem='ruby', agem='ruby', glow=.5)
_cache = {}


def frame(build_key, build, motion, f, flip=False):
    key = (build_key, motion, f, flip)
    if key not in _cache:
        q, bt = pose_at(motion, f)
        im = unit(t=bt, pose=q, **build).resize((600, 384), Image.LANCZOS)
        _cache[key] = im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
    return _cache[key]


def save_anim(path, fr, dur=60):
    fr[0].save(path, save_all=True, append_images=fr[1:], duration=dur, loop=0, disposal=1, blend=0)


if __name__ == '__main__':
    import os
    os.makedirs('s6', exist_ok=True)
    for m in LEN:
        fr = [frame('b', SWORD, m, f) for f in range(LEN[m])]
        save_anim(f's6/{m}.png', fr)
    # key-pose strip for checking
    picks = [('idle', 0), ('walk', 4), ('attack', 5), ('attack', 8), ('attack', 10), ('hit', 6), ('death', 7), ('death', 12), ('death', 20)]
    pv = Image.new('RGB', (600 * 3, 384 * 3), (24, 18, 22))
    for i, (m, f) in enumerate(picks):
        a = frame('b', SWORD, m, f)
        pv.paste(a, ((i % 3) * 600, (i // 3) * 384), a)
    pv.save('s6/preview.png')
    # duel
    RED = dict(helmet='leather', armor='leather', weapon='sword', gems=('sapphire', 'diamond'), hgem='sapphire', agem='sapphire',
               glow=.5, ring=(240, 84, 84))
    T = 100
    bg0 = Image.new('RGBA', (1100, 400), (96, 150, 66, 255))
    ImageDraw.Draw(bg0).rectangle([0, 250, 1100, 400], fill=(108, 164, 72, 255))

    def blue(f):
        for s0 in (10, 44):
            if s0 <= f < s0 + 26:
                return 'attack', f - s0
        return 'idle', f

    def red(f):
        if 18 <= f < 18 + 16:
            return 'hit', f - 18 + 4
        if f >= 52:
            return 'death', min(41, f - 52 + 4)
        return 'idle', f + 7
    out = []
    for f in range(T):
        bg = bg0.copy()
        rm, rf = red(f)
        bm, bf = blue(f)
        bg.alpha_composite(frame('r', RED, rm, rf, flip=True), (352, 10))
        bg.alpha_composite(frame('b', SWORD, bm, bf), (130, 10))
        for s0 in (18, 52):
            k = f - s0
            if 0 <= k < 4:
                d = ImageDraw.Draw(bg)
                cx, cy, r = 640, 205, 26 + k * 12
                pts = []
                for i in range(16):
                    a = math.pi * i / 8 + .3
                    rr_ = r if i % 2 == 0 else r * .42
                    pts.append((cx + rr_ * math.cos(a), cy + rr_ * math.sin(a)))
                sp = Image.new('RGBA', bg.size, (0, 0, 0, 0))
                ImageDraw.Draw(sp).polygon(pts, fill=(255, 246, 200, int(255 * (1 - k / 4))))
                bg.alpha_composite(sp)
        out.append(bg.convert('RGB'))
    save_anim('s6/duel.png', out)
    for n in list(LEN) + ['duel']:
        print(n, os.path.getsize(f's6/{n}.png') // 1024, 'KB')
    pv2 = Image.new('RGB', (1100, 400 * 4))
    for i, f in enumerate((17, 19, 53, 62)):
        pv2.paste(out[f], (0, i * 400))
    pv2.save('s6/preview2.png')
