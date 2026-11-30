"""보석탑 단면도 — map screen mock, generated as one SVG."""
import math, random

R = random.Random(11)
INK = '#2b2019'
PAPER = '#e2d1a8'
W, H = 1600, 1000
FD = "'Song Myung','Gowun Batang','Noto Serif KR','Noto Sans CJK KR',serif"       # display
FB = "'Gowun Batang','Noto Serif KR','Noto Sans CJK KR',serif"                    # labels
FH = "'Nanum Pen Script','Gaegu','Noto Sans CJK KR',cursive"                      # handwriting
A = 'assets/'

o = []
add = o.append


def P(pts, close=False):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + (' Z' if close else '')


def smooth(pts):
    """catmull-rom to cubic bezier path"""
    d = f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return d


# ------------------------------------------------------------ tower geometry
CX = 520
HW = [(900, 262), (800, 222), (640, 186), (500, 150), (390, 116), (300, 86), (220, 58), (160, 32), (118, 12)]


def halfw(y):
    for (y0, w0), (y1, w1) in zip(HW, HW[1:]):
        if y1 <= y <= y0:
            t = (y0 - y) / (y0 - y1)
            return w0 + (w1 - w0) * t
    return 0


def cx(y):
    return CX + 14 * math.sin((900 - y) / 150) + (900 - y) * 0.012


left, right = [], []
y = 900
while y > 118:
    jl = R.uniform(-9, 9); jr = R.uniform(-9, 9)
    left.append((cx(y) - halfw(y) + jl, y)); right.append((cx(y) + halfw(y) + jr, y))
    step = R.choice([9, 14, 20, 26])
    if R.random() < .28:      # a ledge
        left.append((cx(y) - halfw(y) + jl - R.uniform(4, 12), y - 3))
    if R.random() < .28:
        right.append((cx(y) + halfw(y) + jr + R.uniform(4, 12), y - 3))
    y -= step
apex = (cx(112), 100)
tower = left + [apex] + right[::-1]
TOWER = P(tower, True)

STRATA = [  # y_bottom, y_top, key, name, trait, colour, explored
    (900, 806, 'rock', '입구 갱도', '사람이 판 굴', '#a08c78', True),
    (806, 640, 'ruby', '루비 광맥', '강타형', '#d8452f', True),
    (640, 506, 'diamond', '다이아 광맥', '보호막형', '#9ccbe6', True),
    (506, 392, 'topaz', '토파즈 광맥', '', '#e9b532', False),
    (392, 302, 'emerald', '에메랄드 광맥', '', '#3faa6c', False),
    (302, 222, 'amethyst', '자수정 광맥', '', '#8d62c8', False),
    (222, 100, 'heart', '꼭대기', '', '#d9c7e8', False),
]


def wavy(y, seed, x0=230, x1=900):
    r = random.Random(seed)
    a1, a2, p1, p2 = r.uniform(4, 8), r.uniform(2, 4), r.uniform(0, 6), r.uniform(0, 6)
    return [(x, y + a1 * math.sin(x / 61 + p1) + a2 * math.sin(x / 23 + p2)) for x in range(x0, x1 + 1, 12)]


# ------------------------------------------------------------ defs
add(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="보석탑 단면도. 탑을 세로로 자른 지도에 지나온 층과 앞으로 갈 층이 표시되어 있다.">
<defs>
<filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.4" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="rough2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="wash" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="3" seed="21" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="22"/><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="2"/><feColorMatrix values="0 0 0 0 .32  0 0 0 0 .22  0 0 0 0 .12  0 0 0 .55 -.18"/></filter>
<filter id="blotch" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.0065" numOctaves="4" seed="7"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .30  0 0 0 0 .13  0 0 0 1.5 -.62"/></filter>
<filter id="fiber" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9 0.012" numOctaves="2" seed="5"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 .95  0 0 0 0 .8  0 0 0 .5 -.2"/></filter>
<filter id="woodg" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.004 0.22" numOctaves="3" seed="12"/><feColorMatrix values="0 0 0 0 .08  0 0 0 0 .04  0 0 0 0 .03  0 0 0 1.3 -.5"/></filter>
<filter id="drop" x="-10%" y="-10%" width="125%" height="125%"><feGaussianBlur in="SourceAlpha" stdDeviation="9"/><feOffset dx="6" dy="12"/><feComponentTransfer><feFuncA type="linear" slope=".55"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="drop2" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur in="SourceAlpha" stdDeviation="3"/><feOffset dx="1" dy="3"/><feComponentTransfer><feFuncA type="linear" slope=".5"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="7"/></filter>
<radialGradient id="lamp" cx="18%" cy="8%" r="95%"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".30"/><stop offset=".45" stop-color="#ffb060" stop-opacity=".06"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
<radialGradient id="pedge" cx="50%" cy="48%" r="72%"><stop offset=".55" stop-color="#7a5524" stop-opacity="0"/><stop offset="1" stop-color="#6b4518" stop-opacity=".42"/></radialGradient>
<linearGradient id="brass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9cd82"/><stop offset=".5" stop-color="#c79c45"/><stop offset="1" stop-color="#96702a"/></linearGradient>
<linearGradient id="brassD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8d6a2a"/><stop offset="1" stop-color="#c9a24b"/></linearGradient>
<pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><line x1="0" y1="0" x2="0" y2="9" stroke="{INK}" stroke-width="1.1" opacity=".42"/></pattern>
<clipPath id="tw"><path d="{TOWER}"/></clipPath>
<clipPath id="pc1"><circle cx="0" cy="0" r="33"/></clipPath>
</defs>''')

# ------------------------------------------------------------ bench
add('<rect width="1600" height="1000" fill="#33211a"/>')
PL = ['#3a251c', '#2f1e17', '#38231b', '#2c1c16']
for i, yy in enumerate(range(-20, 1000, 172)):
    add(f'<rect x="-10" y="{yy}" width="1620" height="170" fill="{PL[i % 4]}"/>')
add('<rect width="1600" height="1000" filter="url(#woodg)" opacity=".9"/>')
for yy in range(-20, 1000, 172):
    add(f'<rect x="0" y="{yy + 169}" width="1600" height="3" fill="#150c09" opacity=".8"/><rect x="0" y="{yy + 172}" width="1600" height="1.5" fill="#6b4a36" opacity=".35"/>')
for x, yy in ((1110, 152), (300, 324), (1420, 668), (700, 840)):
    add(f'<rect x="{x}" y="{yy - 172}" width="3" height="172" fill="#150c09" opacity=".7"/>')
add('<rect width="1600" height="1000" fill="url(#lamp)"/>')

# ------------------------------------------------------------ parchment
px0, py0, px1, py1 = 44, 34, 1088, 968
edge = []
def side(xa, ya, xb, yb, n):
    for i in range(n):
        t = i / n
        nx, ny = (yb - ya), -(xb - xa)
        L = math.hypot(nx, ny); nx /= L; ny /= L
        j = R.uniform(-2.6, 2.6) + (R.uniform(-9, -3) if R.random() < .06 else 0)
        edge.append((xa + (xb - xa) * t + nx * j, ya + (yb - ya) * t + ny * j))
side(px0, py0, px1, py0, 60); side(px1, py0, px1, py1, 54); side(px1, py1, px0, py1, 60); side(px0, py1, px0, py0, 54)
# a torn corner
PARCH = P(edge, True)
add('<g transform="rotate(-0.7 566 500)">')
add(f'<path d="{PARCH}" fill="{PAPER}" filter="url(#drop)"/>')
add(f'<clipPath id="pp"><path d="{PARCH}"/></clipPath><g clip-path="url(#pp)">')
add(f'<rect x="{px0 - 10}" y="{py0 - 10}" width="{px1 - px0 + 20}" height="{py1 - py0 + 20}" filter="url(#blotch)" opacity=".5"/>')
add(f'<rect x="{px0 - 10}" y="{py0 - 10}" width="{px1 - px0 + 20}" height="{py1 - py0 + 20}" filter="url(#fiber)" opacity=".35"/>')
add(f'<rect x="{px0 - 10}" y="{py0 - 10}" width="{px1 - px0 + 20}" height="{py1 - py0 + 20}" filter="url(#grain)" opacity=".8"/>')
add(f'<rect x="{px0 - 10}" y="{py0 - 10}" width="{px1 - px0 + 20}" height="{py1 - py0 + 20}" fill="url(#pedge)"/>')
# folds
add(f'<line x1="566" y1="{py0}" x2="566" y2="{py1}" stroke="#6b4518" stroke-width="1.2" opacity=".28"/><line x1="568" y1="{py0}" x2="568" y2="{py1}" stroke="#fff6da" stroke-width="1.6" opacity=".35"/>')
add(f'<line x1="{px0}" y1="512" x2="{px1}" y2="512" stroke="#6b4518" stroke-width="1.2" opacity=".24"/><line x1="{px0}" y1="514" x2="{px1}" y2="514" stroke="#fff6da" stroke-width="1.6" opacity=".3"/>')
# a tea ring
add('<circle cx="968" cy="150" r="46" fill="none" stroke="#7a4f1c" stroke-width="5" opacity=".13" filter="url(#rough)"/><circle cx="968" cy="150" r="42" fill="#7a4f1c" opacity=".035"/>')

# ---- sky sketch + ground
add('<g fill="none" stroke="%s" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough2)">' % INK)
for (cxx, cyy, s) in ((330, 232, 1.0), (812, 318, .8)):
    add(f'<path d="M{cxx - 46 * s},{cyy} q{8 * s},{-18 * s} {26 * s},{-10 * s} q{10 * s},{-20 * s} {32 * s},{-6 * s} q{22 * s},{-8 * s} {26 * s},{12 * s}" stroke-width="1.5" opacity=".5"/>'
        f'<path d="M{cxx - 30 * s},{cyy + 9} h{58 * s}" stroke-width="1.2" opacity=".35"/>')
add('</g>')

# ---- strata washes (clipped to tower)
add('<g clip-path="url(#tw)">')
add(f'<path d="{TOWER}" fill="#d9c59a"/>')
bounds = {}
for i, (yb, yt, key, name, trait, colr, seen) in enumerate(STRATA):
    lo = wavy(yb, 30 + i) if i else [(230, 910), (900, 910)]
    hi = wavy(yt, 31 + i) if i < len(STRATA) - 1 else [(230, 90), (900, 90)]
    bounds[key] = (lo, hi)
    poly = lo + hi[::-1]
    add(f'<path d="{P(poly, True)}" fill="{colr}" opacity="{.62 if seen else .3}" filter="url(#wash)" style="mix-blend-mode:multiply"/>')
    add(f'<path d="{P(poly, True)}" fill="none" stroke="{colr}" stroke-width="5" opacity="{.35 if seen else .15}" filter="url(#wash)" style="mix-blend-mode:multiply"/>')
# crystal marks per stratum
add(f'<g fill="none" stroke="{INK}" stroke-width="1.25" stroke-linejoin="round" opacity=".5" filter="url(#rough2)">')
r2 = random.Random(5)
for (yb, yt, key, name, trait, colr, seen) in STRATA:
    n = int((yb - yt) * 0.5)
    for _ in range(n):
        yy = r2.uniform(yt + 10, yb - 8); hw = halfw(yy) - 14
        if hw < 12: continue
        xx = cx(yy) + r2.uniform(-hw, hw); s = r2.uniform(4, 8); a = r2.uniform(0, 3.14)
        op = '' if seen else ' opacity=".45"'
        if key == 'rock':
            add(f'<path d="M{xx - s},{yy} l{s * .6},{-s * .5} l{s * .9},{s * .2}"{op}/>')
        elif key == 'ruby':
            add(f'<path d="M{xx - s},{yy + s * .7} L{xx},{yy - s} L{xx + s},{yy + s * .7} Z"{op}/>')
        elif key == 'diamond':
            pts = [(xx + s * math.cos(a + k * math.pi / 3), yy + s * math.sin(a + k * math.pi / 3)) for k in range(6)]
            add(f'<path d="{P(pts, True)}"{op}/>')
        elif key == 'topaz':
            add(f'<path d="M{xx},{yy - s} L{xx + s * .7},{yy} L{xx},{yy + s} L{xx - s * .7},{yy} Z"{op}/>')
        elif key == 'emerald':
            add(f'<ellipse cx="{xx:.1f}" cy="{yy:.1f}" rx="{s * .7:.1f}" ry="{s:.1f}" transform="rotate({a * 57:.0f} {xx:.1f} {yy:.1f})"{op}/>')
        elif key == 'amethyst':
            add(f'<path d="M{xx},{yy - s * 1.5} L{xx + s * .3},{yy + s} L{xx - s * .3},{yy + s} Z"{op}/>')
add('</g>')
# unexplored: pencil hatch
unex = bounds['topaz'][0] + [(900, 90), (230, 90)]
add(f'<path d="{P(unex, True)}" fill="url(#hatch)" opacity=".5"/>')
add(f'<path d="{P(unex, True)}" fill="{PAPER}" opacity=".28"/>')
# strata boundary lines
add(f'<g fill="none" stroke="{INK}" stroke-linecap="round" filter="url(#rough2)">')
for i, (yb, yt, key, *_r) in enumerate(STRATA[1:], 1):
    seen = STRATA[i][6] or STRATA[i - 1][6]
    ex = '' if seen else 'stroke-dasharray="7 6" opacity=".6"'
    add(f'<path d="{smooth(bounds[key][0])}" stroke-width="{1.9 if seen else 1.2}" {ex}/>')
    if seen:
        add(f'<path d="{smooth([(x, y + 5) for x, y in bounds[key][0]])}" stroke-width=".8" opacity=".45"/>')
add('</g></g>')

# ---- tower outline + rock hachures
add(f'<g fill="none" stroke="{INK}" stroke-linejoin="round" stroke-linecap="round" filter="url(#rough2)">')
add(f'<path d="{TOWER}" stroke-width="3.4"/>')
r3 = random.Random(8)
for (x, y) in right[::1]:
    if y < 510: continue
    for k in range(r3.choice([1, 2, 2, 3])):
        yy = y - r3.uniform(0, 16); L = r3.uniform(8, 22) * (1 if yy > 500 else .6)
        add(f'<path d="M{x + 5 + k * 1.5:.1f},{yy:.1f} l{L:.1f},{L * .55:.1f}" stroke-width="1.1" opacity=".7"/>')
for (x, y) in left:
    if y < 510: continue
    if r3.random() < .55:
        L = r3.uniform(5, 12)
        add(f'<path d="M{x - 4:.1f},{y:.1f} l{-L:.1f},{L * .5:.1f}" stroke-width="1" opacity=".55"/>')
# upper part: lighter sketch strokes over the outline to feel unfinished
for (x, y) in right:
    if y < 500 and r3.random() < .5:
        L = r3.uniform(5, 11)
        add(f'<path d="M{x + 4:.1f},{y:.1f} l{L:.1f},{L * .5:.1f}" stroke-width=".9" opacity=".4"/>')
add('</g>')
# crystal outcrops poking out of the flanks
def outcrop(x, y, sgn, colr, sc=1, op=1):
    g = []
    for (dx, dy, L, w) in ((0, 0, 26, 7), (4, -9, 18, 5), (2, 9, 15, 5)):
        bx, by = x, y + dy
        tx, ty = x + sgn * L * sc, y + dy - 10 * sc
        g.append(f'<path d="M{bx:.1f},{by - w * sc:.1f} L{tx:.1f},{ty:.1f} L{bx:.1f},{by + w * sc:.1f} Z" fill="{colr}" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round" opacity="{op}"/>')
    add('<g filter="url(#rough2)">' + ''.join(g) + '</g>')
for (yy, sgn, colr, sc, op) in ((790, 1, '#d8452f', 1.1, 1), (700, -1, '#d8452f', 1, 1), (600, 1, '#bfe0f2', 1.1, 1), (540, -1, '#bfe0f2', .9, 1),
                                (440, 1, '#e9c458', .9, .6), (340, -1, '#7fc79a', .8, .55), (270, 1, '#b79be0', .7, .55)):
    outcrop(cx(yy) + sgn * (halfw(yy) - 3), yy, sgn, colr, sc, op)
# ground
gl = [(84, 902), (160, 899), (222, 903), (262, 900)]
gr = [(782, 900), (820, 902), (850, 900), (864, 901)]
add(f'<g fill="none" stroke="{INK}" stroke-linecap="round" filter="url(#rough2)"><path d="{smooth(gl)}" stroke-width="2.4"/><path d="{smooth(gr)}" stroke-width="2.4"/>')
for x in list(range(92, 256, 13)) + list(range(790, 862, 13)):
    add(f'<path d="M{x},{903 + R.uniform(0, 3):.1f} l{R.uniform(-3, 3):.1f},{R.uniform(5, 10):.1f}" stroke-width="1" opacity=".55"/>')
add('</g>')

# ---- apex crystal
ax, ay = apex
add(f'<g filter="url(#rough2)"><circle cx="{ax}" cy="{ay - 6}" r="40" fill="#fff3c8" opacity=".5" filter="url(#glow)"/>')
add(f'<g stroke="{INK}" stroke-linecap="round" opacity=".55" stroke-width="1.2">')
for k in range(14):
    a = -math.pi + k * math.pi / 13
    add(f'<line x1="{ax + 34 * math.cos(a):.1f}" y1="{ay - 8 + 34 * math.sin(a):.1f}" x2="{ax + (46 + (k % 2) * 12) * math.cos(a):.1f}" y2="{ay - 8 + (46 + (k % 2) * 12) * math.sin(a):.1f}"/>')
add('</g>')
add(f'<path d="M{ax - 15},{ay + 8} L{ax - 19},{ay - 22} L{ax - 6},{ay - 42} L{ax + 6},{ay - 30} L{ax + 17},{ay - 36} L{ax + 21},{ay - 8} L{ax + 12},{ay + 10} Z" fill="#efe3f6" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
    f'<path d="M{ax - 6},{ay - 42} L{ax - 3},{ay + 9} M{ax + 6},{ay - 30} L{ax + 8},{ay + 9} M{ax - 19},{ay - 22} L{ax - 3},{ay - 14} L{ax + 6},{ay - 30}" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".7"/></g>')

# ---- tunnels and chambers
N = dict(door=(284, 884), gate=(366, 858), r1=(572, 772), r2=(456, 708), rb=(580, 662), d1=(476, 596), db=(566, 538),
         t1=(500, 452), e1=(552, 350), a1=(520, 262), top=(526, 176),
         s1=(318, 826), s2=(676, 716), s3=(396, 566))
main_seen = [N[k] for k in ('door', 'gate', 'r1', 'r2', 'rb')]
main_next = [N[k] for k in ('rb', 'd1', 'db')]
main_unk = [N[k] for k in ('db', 't1', 'e1', 'a1', 'top')]
def tunnel(pts, w=13):
    d = smooth(pts)
    add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="{d}" fill="none" stroke="#f1e6c6" stroke-width="{w - 5.6}" stroke-linecap="round" stroke-linejoin="round"/>')
add('<g filter="url(#rough2)">')
add(f'<path d="{smooth(main_unk)}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round" opacity=".6"/>')
add(f'<path d="{smooth([N["d1"], (440, 584), N["s3"]])}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-dasharray="9 7" stroke-linecap="round" opacity=".75"/>')
add(f'<path d="{smooth(main_next)}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-dasharray="11 8" stroke-linecap="round"/>')
tunnel([N['gate'], (344, 846), N['s1']], 10)
tunnel([N['r2'], (560, 724), (626, 712), N['s2']], 10)
tunnel(main_seen)
# chambers
def chamber(p, rx, ry, seen=True):
    x, y = p
    ex = '' if seen else 'stroke-dasharray="6 5"'
    fl = '#f1e6c6' if seen else PAPER
    add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fl}" stroke="{INK}" stroke-width="{2.6 if seen else 1.6}" {ex}/>')
chamber(N['s1'], 30, 20); chamber(N['s2'], 34, 22); chamber(N['rb'], 44, 27); chamber(N['db'], 44, 27, False); chamber(N['s3'], 28, 19, False)
add('</g>')
# door
dx, dy = N['door']
add(f'<g filter="url(#rough2)"><path d="M{dx - 20},{900} v-26 q20,-22 40,0 v26 Z" fill="#3a2a20" stroke="{INK}" stroke-width="2.4"/><path d="M{dx - 20},{874} h40 M{dx},{866} v34" stroke="#8a6a48" stroke-width="1.6" fill="none"/></g>')

# node markers
def done(p):
    x, y = p
    add(f'<circle cx="{x}" cy="{y}" r="11.5" fill="{INK}"/><path d="M{x - 5.5},{y + .5} l4,4.2 l7.4,-9" fill="none" stroke="#f1e6c6" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')
def hollow(p, r=10, dash=False):
    x, y = p
    ex = 'stroke-dasharray="4 4" opacity=".7"' if dash else ''
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="2.4" {ex}/>')
def qmark(p):
    x, y = p
    hollow(p, 11, True)
    add(f'<text x="{x}" y="{y + 7}" text-anchor="middle" font-family="{FH}" font-size="22" fill="{INK}" opacity=".7">?</text>')
for k in ('gate', 'r1', 'r2'):
    done(N[k])
hollow(N['d1'])
for k in ('t1', 'e1', 'a1'):
    qmark(N[k])
# side 1: freed soldier (done) — little helmet figure
x, y = N['s1']
add(f'<g transform="translate({x},{y})"><circle r="11.5" fill="{INK}"/><path d="M-5.5,.5 l4,4.2 l7.4,-9" fill="none" stroke="#f1e6c6" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')
# side 2: abandoned forge — anvil
x, y = N['s2']
add(f'<g transform="translate({x},{y + 2})" filter="url(#rough2)"><path d="M-17,-9 h26 q8,0 10,5 h-12 q-2,6 -6,7 v5 h7 v5 h-24 v-5 h7 v-5 q-7,-2 -8,-12 Z" fill="{INK}"/></g>')
# side 3: trapped soldier in crystal
x, y = N['s3']
add(f'<g transform="translate({x},{y})" filter="url(#rough2)" opacity=".8"><path d="M0,-15 L10,-5 L7,12 L-7,12 L-10,-5 Z" fill="#cfe6f2" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><circle cx="0" cy="-3" r="3.6" fill="{INK}"/><path d="M-4,9 q4,-9 8,0" fill="{INK}"/></g>')
# boss markers
def boss(p, colr, seen):
    x, y = p
    pts = [(x + 19 * math.cos(math.pi / 6 + k * math.pi / 3), y + 19 * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]
    ex = '' if seen else 'opacity=".75"'
    add(f'<path d="{P(pts, True)}" fill="{colr}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round" {ex}/>')
    add(f'<path d="M{x - 9},{y + 7} L{x - 10},{y - 7} L{x - 4},{y - 1} L{x},{y - 10} L{x + 4},{y - 1} L{x + 10},{y - 7} L{x + 9},{y + 7} Z" fill="{INK}"/>')
boss(N['db'], '#bfe0f2', False)
# current: wax seal on the fire golem
x, y = N['rb']
add(f'<circle cx="{x}" cy="{y}" r="34" fill="#ffb347" opacity=".55" filter="url(#glow)"/>')
seal = [(x + (23 + 2.6 * math.sin(k * 2.3) + 1.6 * math.sin(k * 5.1)) * math.cos(k * math.pi / 14), y + (23 + 2.6 * math.sin(k * 2.3) + 1.6 * math.sin(k * 5.1)) * math.sin(k * math.pi / 14)) for k in range(28)]
add(f'<g filter="url(#drop2)"><path d="{smooth(seal + seal[:1])}" fill="#a82c25"/><circle cx="{x}" cy="{y}" r="16.5" fill="#bf3a30" stroke="#7d1d18" stroke-width="1.5"/>'
    f'<path d="M{x - 9},{y + 7} L{x - 10},{y - 7} L{x - 4},{y - 1} L{x},{y - 10} L{x + 4},{y - 1} L{x + 10},{y - 7} L{x + 9},{y + 7} Z" fill="#6f1712"/>'
    f'<path d="M{x - 13},{y - 9} q6,-7 14,-6" fill="none" stroke="#e8796c" stroke-width="2" stroke-linecap="round" opacity=".8"/></g>')

# ---- labels (handwriting) with leader lines
def note(x, y, txt, size=25, anchor='start', op=1, rot=0, col=INK, halo=None):
    ex = ('transform="rotate(%s %s %s)"' % (rot, x, y)) if rot else ''
    if halo:
        ex += f' stroke="{halo}" stroke-width="5" stroke-linejoin="round" paint-order="stroke"'
    add(f'<text x="{x}" y="{y}" font-family="{FH}" font-size="{size}" fill="{col}" text-anchor="{anchor}" opacity="{op}" {ex}>{txt}</text>')
def lead(pts, op=.8):
    add(f'<path d="{smooth(pts)}" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round" opacity="{op}" filter="url(#rough2)"/>')
HR, HD, HK = '#e3a98f', '#cfdccf', '#d8c8a2'
note(388, 886, '입구', 24, halo=HK)
note(592, 800, '루비 1층', 24, halo=HR)
note(438, 700, '루비 2층', 24, 'end', halo=HR)
note(634, 648, '불 골렘', 31, col='#8f1f19', halo='#ecd9b0')
note(494, 624, '다이아 1층', 24, op=.95, halo=HD)
note(618, 522, '수정 기사', 24, op=.9, halo=HD)
note(322, 795, '병사를 깨웠다', 23, 'middle', halo=HK)
note(772, 672, '버려진 대장간.', 23); note(772, 695, '거푸집이 있을지도', 23)
note(326, 552, '수정 속에', 23, 'end', op=.9); note(326, 575, '누가 있다', 23, 'end', op=.9)

# ---- stratum callouts on the right
DS = {True: '', False: '5 5'}
def callout(ymid, key, name, sub, seen=True, xw=None):
    xr = cx(ymid) + halfw(ymid) + 16
    x2 = 884
    op = 1 if seen else .62
    add(f'<path d="M{xr},{ymid} L{x2 - 10},{ymid + 1.5}" stroke="{INK}" stroke-width="1.2" opacity="{op * .8}" stroke-dasharray="{DS[seen]}" filter="url(#rough2)"/><circle cx="{xr}" cy="{ymid}" r="2.6" fill="{INK}" opacity="{op}"/>')
    if key:
        add(f'<image href="{A}g_{key}_rare.png" x="{x2 - 2}" y="{ymid - 17}" width="30" height="30" opacity="{op}"/>')
    add(f'<text x="{x2 + (34 if key else 0)}" y="{ymid - 1}" font-family="{FB}" font-size="19" font-weight="700" fill="{INK}" opacity="{op}">{name}</text>')
    add(f'<text x="{x2 + (34 if key else 0)}" y="{ymid + 21}" font-family="{FH}" font-size="21" fill="{INK}" opacity="{op * .9}">{sub}</text>')
callout(748, 'ruby', '루비 광맥', '한 방이 무겁다')
callout(584, 'diamond', '다이아 광맥', '보호막이 찬다')
callout(452, 'topaz', '토파즈 광맥', '날갯소리가 난다', False)
callout(350, 'emerald', '에메랄드 광맥', '아직 모름', False)
callout(264, 'amethyst', '자수정 광맥', '아직 모름', False)
note(196 + 34, 446, '여기서부터는', 25, op=.85, rot=-4); note(196 + 36, 472, '소리만 들었다', 25, op=.85, rot=-4)
lead([(352, 452), (372, 450), (388, 454)], .6)
note(ax + 70, ay - 6, '꼭대기.', 26); note(ax + 70, ay + 18, '우리를 가둔 것이 여기 있다', 24)
lead([(ax + 28, ay - 8), (ax + 48, ay - 14), (ax + 66, ay - 12)])

# ---- height ruler (길 = old unit for mine depth)
rx = 196
add(f'<g stroke="{INK}" stroke-linecap="round" filter="url(#rough2)"><line x1="{rx}" y1="900" x2="{rx}" y2="150" stroke-width="1.6"/>')
for i in range(0, 16):
    yy = 900 - i * 50
    add(f'<line x1="{rx - (10 if i % 2 == 0 else 5)}" y1="{yy}" x2="{rx}" y2="{yy}" stroke-width="1.4"/>')
add('</g>')
for i in range(0, 16, 2):
    add(f'<text x="{rx - 16}" y="{900 - i * 50 + 5}" text-anchor="end" font-family="{FB}" font-size="14" fill="{INK}" opacity=".85">{i * 10}길</text>')

# ---- camp at the foot
add(f'<g filter="url(#rough2)" stroke="{INK}" stroke-linejoin="round" stroke-linecap="round">')
for (tx, s, colr) in ((118, 1.0, '#c9b28a'), (172, .82, '#bfa67c')):
    add(f'<path d="M{tx},{900} L{tx + 26 * s},{900 - 40 * s} L{tx + 52 * s},{900} Z" fill="{colr}" stroke-width="2.2"/><path d="M{tx + 26 * s},{900 - 40 * s} L{tx + 26 * s},{900} M{tx + 26 * s},{900 - 40 * s} l{4 * s},{-9 * s}" fill="none" stroke-width="1.6"/>')
add(f'<path d="M236,900 q-3,-13 5,-20 q0,9 7,10 q2,-7 -1,-12 q10,8 6,22 Z" fill="#e0763a" stroke-width="1.6"/><path d="M228,900 l28,0 M232,897 l20,6 M252,897 l-20,6" stroke-width="1.8" fill="none"/>')
add(f'<path d="M100,900 v-62" stroke-width="1.8" fill="none"/><path d="M100,838 l22,6 l-22,8 Z" fill="#5d8fd0" stroke-width="1.6"/></g>')
note(120, 934, '야영지', 23)

# ---- title cartouche
add(f'<text x="92" y="112" font-family="{FD}" font-size="50" fill="{INK}" letter-spacing="2">보석탑 단면도</text>')
add(f'<g stroke="{INK}" filter="url(#rough2)"><line x1="92" y1="128" x2="424" y2="128" stroke-width="2.4"/><line x1="92" y1="134" x2="424" y2="134" stroke-width="1"/></g>')
note(94, 164, '갇힌 지 열이레째, 다시 고쳐 그림', 25, op=.9)
add(f'<g transform="rotate(3 110 220)" filter="url(#rough2)" opacity=".88"><rect x="90" y="188" width="40" height="64" fill="#a82c25"/><rect x="93.5" y="191.5" width="33" height="57" fill="none" stroke="#f0dcc0" stroke-width="1.1"/>'
    f'<text x="110" y="217" text-anchor="middle" font-family="{FD}" font-size="23" fill="#f3e2c6">세</text><text x="110" y="243" text-anchor="middle" font-family="{FD}" font-size="23" fill="#f3e2c6">공</text></g>')

# ---- legend
lx, ly = 872, 800
add(f'<g filter="url(#rough2)"><rect x="{lx}" y="{ly}" width="190" height="146" fill="#eadbb6" stroke="{INK}" stroke-width="1.6"/><rect x="{lx + 4}" y="{ly + 4}" width="182" height="138" fill="none" stroke="{INK}" stroke-width=".7"/></g>')
add(f'<text x="{lx + 95}" y="{ly + 27}" text-anchor="middle" font-family="{FB}" font-size="17" font-weight="700" fill="{INK}" letter-spacing="6">범례</text>')
rows = [('done', '지나온 층'), ('seal', '지금 갈 곳'), ('boss', '수호자'), ('side', '옆 갱도'), ('unk', '가 보지 못한 곳')]
for i, (k, t) in enumerate(rows):
    yy = ly + 48 + i * 21; xx = lx + 24
    if k == 'done':
        add(f'<circle cx="{xx}" cy="{yy}" r="7" fill="{INK}"/>')
    if k == 'seal':
        add(f'<circle cx="{xx}" cy="{yy}" r="7.5" fill="#a82c25"/>')
    if k == 'boss':
        pts = [(xx + 8 * math.cos(math.pi / 6 + j * math.pi / 3), yy + 8 * math.sin(math.pi / 6 + j * math.pi / 3)) for j in range(6)]
        add(f'<path d="{P(pts, True)}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    if k == 'side':
        add(f'<path d="M{xx - 9},{yy} h18" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><path d="M{xx - 9},{yy} h18" stroke="#f1e6c6" stroke-width="2.6" stroke-linecap="round"/>')
    if k == 'unk':
        add(f'<path d="M{xx - 9},{yy} h18" stroke="{INK}" stroke-width="1.8" stroke-dasharray="2 5" stroke-linecap="round"/>')
    add(f'<text x="{xx + 20}" y="{yy + 5}" font-family="{FB}" font-size="15" fill="{INK}">{t}</text>')
add('</g>')   # clip
add('</g>')   # rotate

# brass tacks
def tack(x, y):
    add(f'<g filter="url(#drop2)"><circle cx="{x}" cy="{y}" r="9" fill="url(#brass)" stroke="#5e4416" stroke-width="1.2"/><circle cx="{x - 2.5}" cy="{y - 3}" r="2.6" fill="#fff3c4" opacity=".8"/></g>')
tack(78, 70); tack(1050, 52)
# gem paperweight on the bottom-right corner
add(f'<g filter="url(#drop2)"><image href="{A}g_amber_epic.png" x="1022" y="902" width="64" height="64" transform="rotate(12 1054 934)"/></g>')

# ------------------------------------------------------------ right column
# note card
add('<g transform="rotate(1.1 1345 350)">')
card = [(1130 + R.uniform(-1.4, 1.4), 58 + R.uniform(-1.2, 1.2))]
nx0, ny0, nx1, ny1 = 1126, 56, 1566, 664
cpts = []
for i in range(40): cpts.append((nx0 + (nx1 - nx0) * i / 40, ny0 + R.uniform(-1.2, 1.2)))
for i in range(40): cpts.append((nx1 + R.uniform(-1.2, 1.2), ny0 + (ny1 - ny0) * i / 40))
for i in range(44): cpts.append((nx1 - (nx1 - nx0) * i / 44, ny1 + R.uniform(-1, 1) + (5 * math.sin(i * 1.7) if i % 3 == 0 else 0)))
for i in range(40): cpts.append((nx0 + R.uniform(-1.2, 1.2), ny1 - (ny1 - ny0) * i / 40))
CARD = P(cpts, True)
add(f'<path d="{CARD}" fill="#efe3c4" filter="url(#drop)"/><clipPath id="cc"><path d="{CARD}"/></clipPath><g clip-path="url(#cc)">')
add(f'<rect x="{nx0}" y="{ny0}" width="{nx1 - nx0}" height="{ny1 - ny0}" filter="url(#grain)" opacity=".6"/><rect x="{nx0}" y="{ny0}" width="{nx1 - nx0}" height="{ny1 - ny0}" filter="url(#blotch)" opacity=".28"/>')
add('</g>')
X0 = 1160
note(X0, 104, '지금 갈 곳', 24, op=.75)
add(f'<text x="{X0}" y="158" font-family="{FD}" font-size="46" fill="{INK}">불 골렘</text>')
add(f'<text x="{X0}" y="188" font-family="{FB}" font-size="17" fill="{INK}" opacity=".8">루비 광맥의 수호자, 60길</text>')
# stamp
add(f'<g transform="rotate(-8 1478 122)" opacity=".82" filter="url(#rough2)"><rect x="1420" y="96" width="116" height="52" fill="none" stroke="#a82c25" stroke-width="3"/><rect x="1426" y="102" width="104" height="40" fill="none" stroke="#a82c25" stroke-width="1.2"/>'
    f'<text x="1478" y="132" text-anchor="middle" font-family="{FD}" font-size="27" fill="#a82c25" letter-spacing="3">강타형</text></g>')
# golem sketch (thick outline game style) in an inked frame
gx, gy = 1264, 392
add(f'<g filter="url(#rough2)"><rect x="{X0}" y="210" width="208" height="196" fill="#e6d7b2" stroke="{INK}" stroke-width="1.6"/></g>')
OUT = '#281e2e'
add(f'<g transform="translate({gx},{gy}) scale(1.35)" stroke="{OUT}" stroke-width="2.6" stroke-linejoin="round">'
    f'<ellipse cx="0" cy="2" rx="46" ry="8" fill="#000" opacity=".18" stroke="none"/>'
    f'<rect x="-24" y="-22" width="18" height="22" rx="5" fill="#4a3836"/><rect x="8" y="-22" width="18" height="22" rx="5" fill="#4a3836"/>'
    f'<rect x="-34" y="-78" width="70" height="60" rx="16" fill="#5c4744"/>'
    f'<path d="M-12,-70 L-2,-50 L-14,-36 L-6,-52 Z M14,-66 L22,-48 L12,-30 L18,-48 Z" fill="#ff8e2c" stroke="none"/>'
    f'<ellipse cx="-40" cy="-50" rx="15" ry="20" fill="#6b524e"/><ellipse cx="40" cy="-52" rx="15" ry="20" fill="#6b524e"/>'
    f'<path d="M-46,-74 L-36,-104 L-26,-74 Z M-28,-80 L-18,-112 L-8,-80 Z M20,-78 L30,-106 L40,-78 Z" fill="#e2324a"/>'
    f'<rect x="-24" y="-104" width="46" height="36" rx="12" fill="#6b524e"/>'
    f'<ellipse cx="-12" cy="-86" rx="5" ry="6" fill="#ffd24a" stroke="none"/><ellipse cx="6" cy="-86" rx="5" ry="6" fill="#ffd24a" stroke="none"/></g>')
# facts beside the sketch
fx = X0 + 226
add(f'<text x="{fx}" y="238" font-family="{FB}" font-size="15" fill="{INK}" opacity=".7">체력</text><text x="{fx + 150}" y="238" text-anchor="end" font-family="{FB}" font-size="19" font-weight="700" fill="{INK}">1300</text>')
add(f'<text x="{fx}" y="268" font-family="{FB}" font-size="15" fill="{INK}" opacity=".7">한 방</text><text x="{fx + 150}" y="268" text-anchor="end" font-family="{FB}" font-size="19" font-weight="700" fill="{INK}">46</text>')
add(f'<text x="{fx}" y="298" font-family="{FB}" font-size="15" fill="{INK}" opacity=".7">방어력</text><text x="{fx + 150}" y="298" text-anchor="end" font-family="{FB}" font-size="19" font-weight="700" fill="{INK}">2</text>')
add(f'<g stroke="{INK}" opacity=".35"><line x1="{fx}" y1="247" x2="{fx + 150}" y2="247"/><line x1="{fx}" y1="277" x2="{fx + 150}" y2="277"/><line x1="{fx}" y1="307" x2="{fx + 150}" y2="307"/></g>')
note(fx, 344, '세 번째 공격마다', 24); note(fx, 368, '모두를 내려친다', 24)
# advice lines
note(X0, 442, '오래 버텨야 한다.', 25)
note(X0, 468, '투구에 다이아나 에메랄드,', 25)
note(X0, 494, '검에는 흡혈을 조금.', 25)
add(f'<path d="M{X0},512 h384" stroke="{INK}" stroke-width="1" stroke-dasharray="2 5" opacity=".5"/>')
add(f'<g filter="url(#rough2)"><rect x="{X0}" y="528" width="22" height="22" fill="none" stroke="{INK}" stroke-width="2"/></g>')
add(f'<text x="{X0 + 34}" y="546" font-family="{FB}" font-size="17" fill="{INK}">병사를 한 명도 잃지 않고 이기기</text>')
note(X0 + 34, 572, '해내면 봉인된 원석 하나', 23, op=.85)
# primary button: brass plate
bx, by, bw, bh = X0, 590, 384, 58
add(f'<g filter="url(#drop2)"><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="7" fill="url(#brass)" stroke="#5e4416" stroke-width="2"/><rect x="{bx + 5}" y="{by + 5}" width="{bw - 10}" height="{bh - 10}" rx="4" fill="none" stroke="#7a5a1e" stroke-width="1" opacity=".7"/>'
    f'<rect x="{bx + 3}" y="{by + 3}" width="{bw - 6}" height="14" rx="5" fill="#fff6cf" opacity=".28"/>')
for sx in (bx + 16, bx + bw - 16):
    add(f'<circle cx="{sx}" cy="{by + bh / 2}" r="4.2" fill="url(#brassD)" stroke="#5e4416" stroke-width="1"/><line x1="{sx - 2.6}" y1="{by + bh / 2 - 2.6}" x2="{sx + 2.6}" y2="{by + bh / 2 + 2.6}" stroke="#5e4416" stroke-width="1.2"/>')
add(f'<text x="{bx + bw / 2}" y="{by + 39}" text-anchor="middle" font-family="{FD}" font-size="28" fill="#3a2609" letter-spacing="4">전투 시작</text></g>')
add('</g>')   # card rotate
tack(1346, 62)

# army strip: leather strap with six sockets
sy = 706
add(f'<g filter="url(#drop)"><rect x="1128" y="{sy}" width="436" height="128" rx="12" fill="#4b3023" stroke="#1f120d" stroke-width="2"/><rect x="1136" y="{sy + 8}" width="420" height="112" rx="8" fill="none" stroke="#c9a24b" stroke-width="1.4" stroke-dasharray="7 5" opacity=".55"/></g>')
add(f'<text x="1152" y="{sy + 36}" font-family="{FB}" font-size="17" font-weight="700" fill="#ecdcb4">내 군대</text><text x="1540" y="{sy + 36}" text-anchor="end" font-family="{FB}" font-size="17" fill="#ecdcb4" opacity=".8">3 / 6</text>')
for i in range(6):
    cxx = 1178 + i * 68; cyy = sy + 82
    if i < 3:
        add(f'<circle cx="{cxx}" cy="{cyy}" r="29" fill="#e6d7b2" stroke="#1f120d" stroke-width="2.4"/>'
            f'<g transform="translate({cxx},{cyy})"><g clip-path="url(#pc1)" transform="scale(.86)"><image href="{A}s{i + 1}.png" x="-60" y="-88" width="160" height="196"/></g></g>'
            f'<circle cx="{cxx}" cy="{cyy}" r="29" fill="none" stroke="#c9a24b" stroke-width="2"/>')
    else:
        pts = [(cxx + 24 * math.cos(-math.pi / 2 + k * math.pi / 3), cyy + 24 * math.sin(-math.pi / 2 + k * math.pi / 3)) for k in range(6)]
        add(f'<path d="{P(pts, True)}" fill="#3a2a2a" stroke="#8fb6c9" stroke-width="1.6" stroke-dasharray="4 4" opacity=".9"/><text x="{cxx}" y="{cyy + 8}" text-anchor="middle" font-family="{FH}" font-size="26" fill="#8fb6c9" opacity=".9">?</text>')

# bottom row: forge + geodes
def plaque(x, y, w, h, label, sub, icon):
    add(f'<g filter="url(#drop2)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#4a2f22" stroke="#1f120d" stroke-width="2"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" filter="url(#woodg)" opacity=".7"/>'
        f'<rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 8}" rx="5" fill="none" stroke="url(#brass)" stroke-width="2"/>'
        f'<circle cx="{x + 54}" cy="{y + h / 2}" r="27" fill="#2a1a14" stroke="url(#brass)" stroke-width="1.6"/>{icon}'
        f'<text x="{x + 94}" y="{y + h / 2 - 2}" font-family="{FD}" font-size="25" fill="#f0dfb6">{label}</text>'
        f'<text x="{x + 94}" y="{y + h / 2 + 21}" font-family="{FB}" font-size="14" fill="#f0dfb6" opacity=".72">{sub}</text></g>')
ix, iy = 1128 + 54, 862 + 41
anvil = f'<path transform="translate({ix},{iy + 2}) scale(1.05)" d="M-17,-9 h26 q8,0 10,5 h-12 q-2,6 -6,7 v5 h7 v5 h-24 v-5 h7 v-5 q-7,-2 -8,-12 Z" fill="#e9cd82"/>'
ix2 = 1354 + 54
geode = (f'<g transform="translate({ix2},{iy})"><path d="M-17,4 L-13,-9 L-3,-15 L11,-12 L17,-2 L14,11 L1,15 L-11,12 Z" fill="#8a7c84" stroke="#e9cd82" stroke-width="1.6" stroke-linejoin="round"/>'
         f'<path d="M-2,-14 L2,-4 L-3,3 L5,9 L3,15" fill="none" stroke="#ffcf6a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>')
plaque(1128, 862, 210, 82, '대장간', '조합 바꾸기', anvil)
plaque(1354, 862, 210, 82, '원석 깨기', '안 깬 것 2개', geode)
add(f'<circle cx="1552" cy="866" r="13" fill="#a82c25" stroke="#1f120d" stroke-width="1.6"/><text x="1552" y="872" text-anchor="middle" font-family="{FB}" font-size="15" font-weight="700" fill="#fff">2</text>')
add('</svg>')

SVG = '\n'.join(o)
if __name__ == '__main__':
    open('/home/claude/screens/map.svg', 'w').write(SVG)
    html = f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>body{{margin:0;background:#111}}</style></head><body>{SVG}</body></html>'
    open('/home/claude/screens/map.html', 'w').write(html)
    print(len(SVG) // 1024, 'KB')
