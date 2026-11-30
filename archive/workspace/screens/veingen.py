"""루비 광맥 상세 지도 v2 — mine cross-section (rooms with interiors, dense hachure, brush lettering)."""
import math, random
src = open('/home/claude/screens/mapgen.py').read()
def sub(a, b, must=True):
    global src
    if must: assert a in src, a[:60]
    src = src.replace(a, b)
DK = "'East Sea Dokdo','Noto Sans CJK KR',sans-serif"
sub('''FD = "'Song Myung','Gowun Batang','Noto Serif KR','Noto Sans CJK KR',serif"''', f'FD = "{DK}"')
sub('''FH = "'Nanum Pen Script','Gaegu','Noto Sans CJK KR',cursive"''', f'FH = "{DK}"')
sub('font-family="{FH}" font-size="{size}" fill="{col}"', 'font-family="{FH}" font-size="{size * 1.32:.0f}" fill="{col}"')
sub('font-size="46" fill="{INK}">불 골렘', 'font-size="58" fill="{INK}">불 골렘')
sub('font-size="27" fill="#a82c25" letter-spacing="3">강타형', 'font-size="36" fill="#a82c25" letter-spacing="3">강타형')
sub('font-size="28" fill="#3a2609" letter-spacing="4">전투 시작', 'font-size="40" fill="#3a2609" letter-spacing="6">전투 시작')
sub('font-family="{FD}" font-size="25" fill="#f0dfb6">{label}', 'font-family="{FD}" font-size="34" fill="#f0dfb6">{label}')
i0 = src.index('# ---- sky sketch'); i1 = src.index('# brass tacks'); i2 = src.index("add('</svg>')")
PRE, SUF = src[:i0], src[i1:i2]
ns = {'__name__': 'lib'}; exec(src, ns); exec(PRE, ns)
add = ns['add']; INK = ns['INK']; PAPER = ns['PAPER']; P = ns['P']; smooth = ns['smooth']; note = ns['note']; FD = ns['FD']; FB = ns['FB']
R = random.Random(21)
VOID = '#f4ead0'; RED = '#e2324a'; HALO = '#dfa487'

# ------------------------------------------------ title, mini tower
add(f'<text x="90" y="122" font-family="{FD}" font-size="86" fill="{INK}">루비 광맥</text>')
add(f'<g stroke="{INK}" filter="url(#rough2)"><path d="M92,136 q120,-7 250,-1" fill="none" stroke-width="3.2" stroke-linecap="round"/></g>')
note(96, 170, '스무 길부터 예순 길까지, 지나온 대로 그림', 24, op=.9)
mx, my = 968, 50
add(f'<g filter="url(#rough2)"><rect x="{mx - 62}" y="{my - 4}" width="142" height="112" fill="#eadbb6" stroke="{INK}" stroke-width="1.6"/>')
bands = ['#a08c78', '#d8452f', '#9ccbe6', '#e9b532', '#3faa6c', '#8d62c8', '#d9c7e8']
for k in range(7):
    y0 = my + 96 - k * 12; hw0 = 30 - k * 4; hw1 = 30 - (k + 1) * 4; on = k == 1
    add(f'<path d="M{mx - 28 - hw0},{y0} L{mx - 28 - hw1},{y0 - 12} L{mx - 28 + hw1},{y0 - 12} L{mx - 28 + hw0},{y0} Z" fill="{bands[k]}" opacity="{1 if on else .35}" stroke="{INK}" stroke-width="{2.2 if on else .8}"/>')
add('</g>')
add(f'<text x="{mx + 8}" y="{my + 50}" font-family="{FD}" font-size="26" fill="{INK}">탑 전체</text><text x="{mx + 8}" y="{my + 74}" font-family="{FD}" font-size="26" fill="{INK}">지도로</text>')

# ------------------------------------------------ rock block
BX0, BX1, BY0, BY1 = 178, 1048, 192, 944
edge = []
def side(xa, ya, xb, yb, n, amp):
    for i in range(n):
        t = i / n; nx, ny = (yb - ya), -(xb - xa); L = math.hypot(nx, ny); j = R.uniform(-amp, amp)
        edge.append((xa + (xb - xa) * t + nx / L * j, ya + (yb - ya) * t + ny / L * j))
side(BX0, BY0, BX1, BY0, 44, 5); side(BX1, BY0, BX1, BY1, 36, 4); side(BX1, BY1, BX0, BY1, 44, 5); side(BX0, BY1, BX0, BY0, 36, 4)
BL = P(edge, True)
add(f'<clipPath id="rk"><path d="{BL}"/></clipPath><path d="{BL}" fill="#dcc79c"/><g clip-path="url(#rk)">')
add(f'<path d="{BL}" fill="#d0492f" opacity=".62" filter="url(#wash)" style="mix-blend-mode:multiply"/>')
for _ in range(9):   # uneven strata blotches
    x = R.uniform(200, 1020); y = R.uniform(220, 920)
    add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R.uniform(120, 260):.0f}" ry="{R.uniform(30, 70):.0f}" fill="{R.choice(["#8a2a20", "#7a2b24", "#b8541f", "#f0b26a"])}" opacity="{R.uniform(.16, .3):.2f}" filter="url(#wash)" style="mix-blend-mode:multiply" transform="rotate({R.uniform(-8, 8):.0f} {x:.0f} {y:.0f})"/>')
add(f'<rect x="170" y="900" width="900" height="60" fill="#f08a2c" opacity=".75" filter="url(#wash)"/>')
# strata lines
add(f'<g fill="none" stroke="{INK}" stroke-linecap="round" filter="url(#rough2)">')
for k, yb in enumerate((250, 330, 470, 630, 790, 905)):
    a1, p1 = R.uniform(5, 11), R.uniform(0, 6)
    pts = [(x, yb + a1 * math.sin(x / 83 + p1) + 4 * math.sin(x / 29 + p1 * 2) + (x - 600) * .018 * (k % 3 - 1)) for x in range(170, 1060, 16)]
    add(f'<path d="{smooth(pts)}" stroke-width="1.5" opacity=".5"/><path d="{smooth([(x, y + 6) for x, y in pts])}" stroke-width=".8" opacity=".32" stroke-dasharray="14 6"/>')
add('</g>')
# flow hachure
def field(x, y):
    return .45 + .7 * math.sin(x / 150 + y / 95) + .45 * math.sin(x / 61 - y / 140 + 2)
for (n, w, op, lo, hi) in ((3600, 1.15, .5, 6, 13), (900, 1.7, .55, 8, 17)):
    d = []
    for _ in range(n):
        x = R.uniform(176, 1050); y = R.uniform(190, 946); a = field(x, y) + R.uniform(-.22, .22); L = R.uniform(lo, hi)
        d.append(f'M{x:.0f},{y:.0f}l{L * math.cos(a):.1f},{L * math.sin(a):.1f}')
    add(f'<path d="{"".join(d)}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>')
# little triangular ruby flecks
d = []
for _ in range(240):
    x = R.uniform(186, 1040); y = R.uniform(200, 900); s = R.uniform(3.5, 7.5)
    d.append(f'M{x - s:.0f},{y + s * .7:.0f}L{x:.0f},{y - s:.0f}L{x + s:.0f},{y + s * .7:.0f}Z')
add(f'<path d="{"".join(d)}" fill="#e8523f" fill-opacity=".55" stroke="{INK}" stroke-width="1.1" stroke-linejoin="round" opacity=".8"/>')

# ------------------------------------------------ rooms
def cave(x0, x1, fy, h, spikes=True):
    pts = []
    x = x0
    while x < x1:
        pts.append((x, fy + R.uniform(-1.5, 1.5))); x += R.uniform(16, 28)
    pts.append((x1, fy)); pts.append((x1 + R.uniform(2, 7), fy - h * .45))
    n = max(6, int((x1 - x0) / 15))
    for k in range(n + 1):
        t = k / n; xx = x1 - (x1 - x0) * t
        hh = h * (.5 + .5 * math.sin(math.pi * (.08 + .84 * t)) ** .7) * R.uniform(.93, 1.06)
        if spikes and k % 2 == 1 and 0 < k < n: hh -= R.uniform(9, 22)
        pts.append((xx + R.uniform(-2, 2), fy - hh))
    pts.append((x0 - R.uniform(2, 7), fy - h * .45))
    return pts
ROOMS = dict(   # x0, x1, floor, height, state
    f1=(262, 470, 884, 78, 'seen'), sold=(880, 1012, 884, 70, 'seen'),
    f2=(622, 824, 724, 82, 'seen'), f3=(346, 530, 724, 92, 'seen'), rest=(200, 292, 724, 60, 'seen'),
    mid=(398, 668, 564, 100, 'seen'), forge=(812, 980, 564, 76, 'next'),
    f4=(790, 972, 404, 80, 'seen'), f5=(520, 716, 404, 84, 'seen'), f6=(304, 452, 404, 76, 'seen'), rare=(196, 262, 404, 54, 'unk'),
    boss=(520, 850, 290, 88, 'seen'))
SH = {k: cave(v[0], v[1], v[2], v[3]) for k, v in ROOMS.items()}
# radiating hachures around every room
d1, d2 = [], []
for k, pts in SH.items():
    if ROOMS[k][4] == 'unk': continue
    cxx = sum(p[0] for p in pts) / len(pts); cyy = sum(p[1] for p in pts) / len(pts)
    m = len(pts)
    for i in range(m):
        (xa, ya), (xb, yb) = pts[i], pts[(i + 1) % m]
        L = math.hypot(xb - xa, yb - ya); nseg = max(1, int(L / 5))
        for j in range(nseg):
            t = (j + R.random()) / nseg; x = xa + (xb - xa) * t; y = ya + (yb - ya) * t
            a = math.atan2(y - cyy, (x - cxx) * .5) + R.uniform(-.25, .25)
            l1 = R.uniform(5, 13); d1.append(f'M{x + 3 * math.cos(a):.0f},{y + 3 * math.sin(a):.0f}l{l1 * math.cos(a):.1f},{l1 * math.sin(a):.1f}')
            if R.random() < .4:
                l2 = R.uniform(5, 10); q = R.uniform(17, 26); d2.append(f'M{x + q * math.cos(a):.0f},{y + q * math.sin(a):.0f}l{l2 * math.cos(a):.1f},{l2 * math.sin(a):.1f}')
add(f'<path d="{"".join(d1)}" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round" opacity=".8"/><path d="{"".join(d2)}" fill="none" stroke="{INK}" stroke-width="1.2" stroke-linecap="round" opacity=".55"/>')

# ------------------------------------------------ galleries and inclines
def corridor(pts, state='seen', w=20, rungs=None):
    d = P(pts)
    if state == 'unk':
        add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="3 9" stroke-linecap="round" opacity=".8"/>'); return
    add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="butt" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{VOID}" stroke-width="{w - 6}" stroke-linecap="butt" stroke-linejoin="round"/>')
    if state == 'next':
        add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="8 7" opacity=".7"/>')
    # timbers / ladder rungs
    t = []
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        L = math.hypot(xb - xa, yb - ya); ux, uy = (xb - xa) / L, (yb - ya) / L; nx, ny = -uy, ux
        slope = abs(uy) > .25
        step = 9 if slope else 34; q = step / 2 if slope else 16
        while q < L - 6:
            x = xa + ux * q; y = ya + uy * q; hw = (w - 6) / 2
            if slope:
                t.append(f'M{x + nx * hw * .75:.1f},{y + ny * hw * .75:.1f}L{x - nx * hw * .75:.1f},{y - ny * hw * .75:.1f}')
            else:
                t.append(f'M{x - 3:.1f},{y + hw:.1f}V{y - hw + 2:.1f}H{x + 5:.1f}V{y + hw:.1f}')
            q += step
        if slope:
            hw = (w - 6) / 2 * .75
            t.append(f'M{xa + nx * hw + ux * 4:.1f},{ya + ny * hw + uy * 4:.1f}L{xb + nx * hw - ux * 4:.1f},{yb + ny * hw - uy * 4:.1f}M{xa - nx * hw + ux * 4:.1f},{ya - ny * hw + uy * 4:.1f}L{xb - nx * hw - ux * 4:.1f},{yb - ny * hw - uy * 4:.1f}')
    add(f'<path d="{"".join(t)}" fill="none" stroke="#6a4326" stroke-width="2" stroke-linecap="round" opacity=".95"/>')
add('<g filter="url(#rough2)">')
C = 10   # corridor centre above floor
corridor([(176, 884 - C), (262, 884 - C)])
corridor([(470, 884 - C), (880, 884 - C)])
corridor([(716, 884 - C), (822, 724 - C)])                      # incline A
corridor([(530, 724 - C), (622, 724 - C)]); corridor([(292, 724 - C), (346, 724 - C)])
corridor([(318, 724 - C), (400, 564 - C)])                      # incline B
corridor([(668, 564 - C), (812, 564 - C)], 'next')
corridor([(700, 564 - C), (792, 404 - C)])                      # incline C
corridor([(716, 404 - C), (790, 404 - C)]); corridor([(452, 404 - C), (520, 404 - C)])
corridor([(262, 404 - C), (304, 404 - C)], 'unk')
corridor([(440, 404 - C), (522, 290 - C)])                      # incline D
corridor([(850, 290 - C), (900, 290 - C), (930, 192)], 'unk')
for k, pts in SH.items():
    st = ROOMS[k][4]
    ex = '' if st != 'unk' else 'stroke-dasharray="7 6" opacity=".85"'
    add(f'<path d="{P(pts, True)}" fill="{VOID if st != "unk" else "#e6cfa6"}" stroke="{INK}" stroke-width="{3.2 if st != "unk" else 1.8}" stroke-linejoin="round" {ex}/>')
add('</g>')
# soft ceiling shadow in rooms
for k, pts in SH.items():
    if ROOMS[k][4] == 'unk': continue
    x0, x1, fy, h, _ = ROOMS[k]
    add(f'<clipPath id="c_{k}"><path d="{P(pts, True)}"/></clipPath><g clip-path="url(#c_{k})"><rect x="{x0 - 10}" y="{fy - h - 12}" width="{x1 - x0 + 20}" height="{h * .5}" fill="#8a3a20" opacity=".2" filter="url(#wash)"/>'
        f'<rect x="{x0 - 10}" y="{fy - 7}" width="{x1 - x0 + 20}" height="10" fill="#6a4326" opacity=".22"/></g>')

# ------------------------------------------------ interior props
def G(inner, x, y, s=1, flip=False):
    add(f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})" stroke="{INK}" stroke-width="{2 / s:.2f}" stroke-linejoin="round" stroke-linecap="round" filter="url(#rough2)">{inner}</g>')
def crystals(x, y, n=3, s=1, col=RED, down=False):
    g = ''
    for k in range(n):
        dx = (k - (n - 1) / 2) * 9 + R.uniform(-2, 2); hh = R.uniform(14, 30) * (1 if k != n // 2 else 1.25); lean = dx * .5; w = R.uniform(4.5, 7)
        sg = 1 if down else -1
        g += f'<path d="M{dx - w:.1f},0 L{dx + lean:.1f},{sg * hh:.1f} L{dx + w:.1f},0 Z" fill="{col}"/><path d="M{dx:.1f},0 L{dx + lean:.1f},{sg * hh:.1f}" fill="none" stroke-width="{1 / s:.2f}" opacity=".6"/>'
    G(g, x, y, s)
LIZ = ('<path d="M-40,2 q-26,4 -38,-12" fill="none"/><ellipse cx="-12" cy="0" rx="32" ry="13" fill="#c9553c"/><ellipse cx="26" cy="-5" rx="15" ry="10" fill="#c9553c"/>'
       f'<path d="M-30,-10 l6,-13 l6,11 l6,-14 l6,12 l6,-13 l6,12" fill="{RED}"/><circle cx="31" cy="-8" r="2.4" fill="{INK}" stroke="none"/><path d="M-24,11 l-5,9 M2,12 l4,9 M18,4 l8,10" fill="none"/>')
def lava_pool(x, y, w):
    G(f'<path d="M{-w / 2},0 q{w / 2},9 {w},0 Z" fill="#f08a2c"/><path d="M{-w / 2},0 h{w}" stroke="#ffe08a" stroke-width="2.5"/><path d="M{-w / 4},-7 a3,3 0 1,0 .1,0 M{w / 5},-13 a2,2 0 1,0 .1,0" fill="none" stroke-width="1.2"/>', x, y)
# f1: lizard den
G(LIZ, 392, 870, .62); G(LIZ, 318, 872, .45, True); crystals(446, 882, 3, .9)
G('<ellipse cx="0" cy="0" rx="9" ry="6" fill="#f3e2c0"/><ellipse cx="14" cy="2" rx="8" ry="5.5" fill="#f3e2c0"/><ellipse cx="6" cy="-7" rx="8" ry="5.5" fill="#f3e2c0"/>', 284, 876)
# sold: broken crystal, freed
G('<path d="M-16,0 L-20,-26 L-8,-44 L-2,-22 L4,-30 L8,0 Z" fill="#cfe6f2"/><path d="M18,0 l8,-14 l8,14 Z M34,0 l5,-8 l6,8 Z M-34,0 l5,-9 l7,9 Z" fill="#cfe6f2"/><path d="M-8,-44 L-6,0 M-20,-26 L-2,-22" fill="none" stroke-width="1.1" opacity=".7"/>', 950, 882)
crystals(1000, 822, 3, .8, RED, True)
# f2: hot passage with vents
for vx in (668, 716, 772):
    G('<path d="M-9,0 q9,-9 18,0 Z" fill="#5a3a2c"/><path d="M0,-6 q-7,-12 2,-22 q7,-9 -2,-20" fill="none" stroke="#c9553c" stroke-width="2.2"/><path d="M7,-8 q-4,-10 3,-18" fill="none" stroke="#c9553c" stroke-width="1.6" opacity=".7"/>', vx, 722)
crystals(800, 722, 2, .8); G(LIZ, 640, 712, .42)
# f3: lava fall
add(f'<g clip-path="url(#c_f3)" filter="url(#rough2)"><path d="M424,628 q-6,50 2,96 h30 q8,-50 0,-96 Z" fill="#f08a2c" stroke="{INK}" stroke-width="2"/><path d="M434,640 v76 M444,636 v82" stroke="#ffe08a" stroke-width="2.4" fill="none"/></g>')
lava_pool(440, 722, 96); crystals(372, 722, 3, .9); crystals(506, 722, 2, .8)
# rest: tent + spring
G('<path d="M-22,0 L-6,-30 L10,0 Z" fill="#c9b28a"/><path d="M-6,-30 V0" fill="none" stroke-width="1.3"/><path d="M16,0 q-2,-11 4,-16 q0,7 5,8 q5,5 1,8 Z" fill="#e0763a"/>', 236, 722)
# mid: mother lizard, bones
G(LIZ, 560, 540, 1.25); crystals(636, 562, 4, 1.1); crystals(420, 562, 3, .9); crystals(470, 476, 3, .9, RED, True)
G('<path d="M-12,0 h24 M-12,-3 v6 M12,-3 v6 M-4,-8 q4,-7 8,0 q0,5 -8,0 Z" fill="#f3e2c0"/>', 446, 558)
# forge: furnace, anvil, mold rack
G('<path d="M-22,0 V-34 q22,-20 44,0 V0 Z" fill="#7a6a62"/><path d="M-9,0 v-14 q9,-10 18,0 v14 Z" fill="#2b2019"/><rect x="-8" y="-66" width="14" height="24" fill="#7a6a62"/>', 936, 562, .95)
G(f'<path d="M-17,-9 h26 q8,0 10,5 h-12 q-2,6 -6,7 v5 h7 v5 h-24 v-5 h7 v-5 q-7,-2 -8,-12 Z" fill="{INK}"/>', 872, 550)
G('<rect x="-12" y="-34" width="24" height="34" fill="none"/><path d="M-12,-22 h24 M-12,-11 h24" fill="none"/><rect x="-8" y="-32" width="6" height="8" fill="#8f9bb5"/><rect x="2" y="-20" width="6" height="7" fill="#d0a548"/>', 832, 562, .9)
# f4: red pillar forest
for px in (816, 846, 884, 920, 948):
    hh = R.uniform(52, 70); w = R.uniform(7, 11)
    G(f'<path d="M{-w},0 L{-w * .7},{-hh} L0,{-hh - 9} L{w * .7},{-hh} L{w},0 Z" fill="{R.choice([RED, "#c9553c", "#ef6b5a"])}"/><path d="M0,{-hh - 9} V0" fill="none" stroke-width="1" opacity=".6"/>', px, 402)
G(LIZ, 900, 392, .4, True)
# f5: plank bridge over a lava pit
add(f'<g clip-path="url(#c_f5)" filter="url(#rough2)"><path d="M572,404 l8,22 h76 l8,-22 Z" fill="#f08a2c" stroke="{INK}" stroke-width="2.2"/><path d="M586,414 q8,-5 16,0 q8,5 16,0 q8,-5 16,0" fill="none" stroke="#ffe08a" stroke-width="2"/></g>')
G('<path d="M-52,0 q52,10 104,0" fill="none" stroke="#6a4326" stroke-width="4"/><path d="M-40,1 v7 M-26,3 v7 M-12,4 v7 M2,5 v7 M16,4 v7 M30,3 v7 M44,1 v7" stroke="#6a4326" stroke-width="2" fill="none"/><path d="M-52,0 v-16 M52,0 v-16 M-52,-16 q52,10 104,0" fill="none" stroke-width="1.4"/>', 618, 398)
crystals(540, 402, 2, .8); crystals(700, 402, 3, .9); crystals(604, 326, 3, .9, RED, True)
# f6: the golem's threshold
G('<path d="M-20,0 V-52 h40 V0" fill="none" stroke="#5c4744" stroke-width="7"/><path d="M-20,0 V-52 h40 V0" fill="none" stroke-width="1.5"/><path d="M-10,-52 l10,-12 l10,12 Z" fill="#e2324a"/><circle cx="0" cy="-28" r="6" fill="#ffd24a"/>', 414, 402, .95)
crystals(330, 402, 3, .9)
# boss: golem among giant crystals
for (px, sc) in ((552, 1.5), (600, 1.1), (806, 1.6), (764, 1.1)):
    crystals(px, 288, 3, sc)
crystals(690, 208, 4, 1.1, RED, True)
OUT = '#281e2e'
add(f'<g transform="translate(700,286) scale(.6)" stroke="{OUT}" stroke-width="3.6" stroke-linejoin="round"><rect x="-24" y="-22" width="18" height="22" rx="5" fill="#4a3836"/><rect x="8" y="-22" width="18" height="22" rx="5" fill="#4a3836"/>'
    f'<rect x="-34" y="-78" width="70" height="60" rx="16" fill="#5c4744"/><path d="M-12,-70 L-2,-50 L-14,-36 L-6,-52 Z M14,-66 L22,-48 L12,-30 L18,-48 Z" fill="#ff8e2c" stroke="none"/>'
    f'<ellipse cx="-40" cy="-50" rx="15" ry="20" fill="#6b524e"/><ellipse cx="40" cy="-52" rx="15" ry="20" fill="#6b524e"/><path d="M-46,-74 L-36,-104 L-26,-74 Z M-28,-80 L-18,-112 L-8,-80 Z M20,-78 L30,-106 L40,-78 Z" fill="#e2324a"/>'
    f'<rect x="-24" y="-104" width="46" height="36" rx="12" fill="#6b524e"/><ellipse cx="-12" cy="-86" rx="5" ry="6" fill="#ffd24a" stroke="none"/><ellipse cx="6" cy="-86" rx="5" ry="6" fill="#ffd24a" stroke="none"/></g>')
add('</g>')   # rock clip
add(f'<path d="{BL}" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round" filter="url(#rough2)"/>')

# ------------------------------------------------ markers
for (x, y) in ((216, 862), (300, 838), (908, 846), (792, 690), (372, 676), (268, 690), (436, 504), (942, 368), (548, 362), (334, 366)):
    add(f'<circle cx="{x}" cy="{y}" r="10" fill="{INK}"/><path d="M{x - 4.8},{y + .4} l3.5,3.7 l6.4,-7.8" fill="none" stroke="#f1e6c6" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>')
x, y = 596, 246
add(f'<circle cx="{x}" cy="{y}" r="34" fill="#ffb347" opacity=".65" filter="url(#glow)"/>')
seal = [(x + (22 + 2.6 * math.sin(k * 2.3) + 1.6 * math.sin(k * 5.1)) * math.cos(k * math.pi / 14), y + (22 + 2.6 * math.sin(k * 2.3) + 1.6 * math.sin(k * 5.1)) * math.sin(k * math.pi / 14)) for k in range(28)]
add(f'<g filter="url(#drop2)"><path d="{smooth(seal + seal[:1])}" fill="#a82c25"/><circle cx="{x}" cy="{y}" r="15.5" fill="#bf3a30" stroke="#7d1d18" stroke-width="1.5"/>'
    f'<path d="M{x - 9},{y + 7} L{x - 10},{y - 7} L{x - 4},{y - 1} L{x},{y - 10} L{x + 4},{y - 1} L{x + 10},{y - 7} L{x + 9},{y + 7} Z" fill="#6f1712"/></g>')
# rare gem in the hidden room
x, y = 229, 380
add(f'<circle cx="{x}" cy="{y}" r="22" fill="#fff3c8" opacity=".85" filter="url(#glow)"/>')
for k, cc in enumerate(('#e86a8a', '#f0c24a', '#62c7b0', '#7d9be8')):
    a0 = k * math.pi / 2 - .4
    add(f'<path d="M{x},{y} L{x + 13 * math.cos(a0):.1f},{y + 13 * math.sin(a0):.1f} L{x + 13 * math.cos(a0 + math.pi / 2):.1f},{y + 13 * math.sin(a0 + math.pi / 2):.1f} Z" fill="{cc}"/>')
add(f'<path d="{P([(x + 13 * math.cos(-.4 + k * math.pi / 2), y + 13 * math.sin(-.4 + k * math.pi / 2)) for k in range(4)], True)}" fill="none" stroke="{INK}" stroke-width="2"/>')

# ------------------------------------------------ lettering
def lab(x, y, t, size=25, anchor='middle', col=INK, op=1):
    note(x, y, t, size, anchor, op, 0, col, HALO)
lab(366, 928, '도마뱀 굴', 26); lab(946, 928, '병사를 깨운 곳', 23)
lab(724, 768, '달군 통로', 26); lab(440, 768, '용암 폭포', 26); lab(246, 768, '쉬어 간 곳', 22)
lab(532, 608, '어미 도마뱀의 방', 27); lab(896, 608, '버려진 대장간', 25); lab(896, 632, '아직 안 가 봄', 20, op=.85)
lab(882, 448, '붉은 기둥 숲', 25); lab(618, 452, '외나무다리', 25); lab(374, 448, '골렘의 문턱', 24)
lab(228, 448, '무지갯빛이', 20); lab(228, 468, '샌다', 20)
note(506, 262, '불 골렘', 36, 'end', 1, 0, '#8f1f19', '#ecd9b0')
note(946, 226, '다이아 광맥으로', 22, 'start', .9, 0, INK, HALO)
# depth scale on the left margin
for (yy, t) in ((884, '스무 길'), (724, '서른 길'), (564, '마흔 길'), (404, '쉰 길'), (290, '예순 길')):
    add(f'<path d="M150,{yy} H176" stroke="{INK}" stroke-width="1.8" filter="url(#rough2)"/><path d="M158,{yy - 80} V{yy}" stroke="{INK}" stroke-width="1" opacity=".5" stroke-dasharray="2 5"/>')
    note(144, yy + 8, t, 23, 'end')
note(186, 963, '갱도에서 올라옴', 20, 'start', .85)
add('</g>'); add('</g>')
exec(SUF, ns); add('</svg>')
svg = '\n'.join(ns['o'])
html = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>@font-face{font-family:"East Sea Dokdo";src:url("file:///home/claude/fonts_dokdo/EastSeaDokdo-Regular.ttf")}body{margin:0;background:#111}</style></head><body>' + svg + '</body></html>')
open('ruby2.html', 'w').write(html); print(len(svg) // 1024, 'KB')
