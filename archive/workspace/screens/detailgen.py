"""광맥 상세 지도 (루비, 다이아) — reuses mapgen's paper, markers and right column."""
import math, random, sys
src = open('/home/claude/screens/mapgen.py').read()
i0 = src.index('# ---- sky sketch'); i1 = src.index('# brass tacks'); i2 = src.index("add('</svg>')")
PRE, SUF = src[:i0], src[i1:i2]

def build(zone):
    ns = {'__name__': 'mapgen_lib'}
    exec(src, ns)                      # defines every helper
    exec(PRE, ns)                      # fresh canvas: bench + parchment (groups left open)
    add = ns['add']; INK = ns['INK']; PAPER = ns['PAPER']; P = ns['P']; smooth = ns['smooth']
    note, lead, FD, FB, A = ns['note'], ns['lead'], ns['FD'], ns['FB'], ns['A']
    R = random.Random(zone['seed'])
    C = zone['col']; VOID = '#f3e9cb'
    # ---------- title
    add(f'<text x="92" y="112" font-family="{FD}" font-size="50" fill="{INK}" letter-spacing="2">{zone["name"]}</text>')
    add(f'<g stroke="{INK}" filter="url(#rough2)"><line x1="92" y1="128" x2="{92 + zone["tw"]}" y2="128" stroke-width="2.4"/><line x1="92" y1="134" x2="{92 + zone["tw"]}" y2="134" stroke-width="1"/></g>')
    note(94, 164, zone['sub'], 25, op=.9)
    # ---------- mini tower (where am I + way back)
    mx, my = 968, 66
    add(f'<g filter="url(#rough2)"><rect x="{mx - 62}" y="{my - 8}" width="142" height="128" fill="#eadbb6" stroke="{INK}" stroke-width="1.6"/>')
    bands = ['#a08c78', '#d8452f', '#9ccbe6', '#e9b532', '#3faa6c', '#8d62c8', '#d9c7e8']
    for k in range(7):
        y0 = my + 98 - k * 13; hw0 = 30 - k * 4; hw1 = 30 - (k + 1) * 4
        on = k == zone['band']
        add(f'<path d="M{mx - 28 - hw0},{y0} L{mx - 28 - hw1},{y0 - 13} L{mx - 28 + hw1},{y0 - 13} L{mx - 28 + hw0},{y0} Z" fill="{bands[k]}" opacity="{1 if on else .35}" stroke="{INK}" stroke-width="{2.2 if on else .8}"/>')
    add('</g>')
    add(f'<text x="{mx + 12}" y="{my + 50}" font-family="{FB}" font-size="15" font-weight="700" fill="{INK}">탑 전체</text><text x="{mx + 12}" y="{my + 70}" font-family="{FB}" font-size="15" font-weight="700" fill="{INK}">지도 보기</text>')
    # ---------- rock mass
    cx0, cy0 = 566, 572
    blob = []
    for k in range(72):
        a = k * math.tau / 72
        rr = 1 + .05 * math.sin(3 * a + zone['seed']) + .04 * math.sin(7 * a + 2) + R.uniform(-.012, .012)
        blob.append((cx0 + 478 * rr * math.cos(a), cy0 + 362 * rr * math.sin(a)))
    BL = P(blob, True)
    add(f'<clipPath id="rk"><path d="{BL}"/></clipPath>')
    add(f'<path d="{BL}" fill="#d9c59a"/><g clip-path="url(#rk)">')
    add(f'<path d="{BL}" fill="{C}" opacity=".6" filter="url(#wash)" style="mix-blend-mode:multiply"/>')
    for (bx, by, brx, bry, bc, bo) in zone.get('washes', []):
        add(f'<ellipse cx="{bx}" cy="{by}" rx="{brx}" ry="{bry}" fill="{bc}" opacity="{bo}" filter="url(#wash)" style="mix-blend-mode:multiply"/>')
    # crystal marks in the rock
    add(f'<g fill="none" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round" opacity=".42" filter="url(#rough2)">')
    for _ in range(zone.get('nmarks', 230)):
        x = R.uniform(90, 1044); y = R.uniform(206, 936); s = R.uniform(5, 11); a = R.uniform(0, 3.14)
        if zone['mark'] == 'tri':
            add(f'<path d="M{x - s:.0f},{y + s * .7:.0f} L{x:.0f},{y - s:.0f} L{x + s:.0f},{y + s * .7:.0f} Z"/>')
        else:
            pts = [(x + s * math.cos(a + k * math.pi / 3), y + s * math.sin(a + k * math.pi / 3)) for k in range(6)]
            add(f'<path d="{P(pts, True)}"/>')
    add('</g>')
    zone['under'](ns, R)
    add('</g>')
    add(f'<g fill="none" stroke="{INK}" stroke-linejoin="round" stroke-linecap="round" filter="url(#rough2)"><path d="{BL}" stroke-width="3"/>')
    for k in range(0, 72, 1):
        if R.random() < .6:
            x, y = blob[k]; a = math.atan2(y - cy0, x - cx0); L = R.uniform(6, 16)
            add(f'<path d="M{x + 5 * math.cos(a):.1f},{y + 5 * math.sin(a):.1f} l{L * math.cos(a + .5):.1f},{L * math.sin(a + .5):.1f}" stroke-width="1" opacity=".55"/>')
    add('</g>')
    # ---------- tunnels, chambers
    N = zone['nodes']
    def tun(pts, state, w=17):
        d = smooth(pts) if zone['curvy'] else P(pts)
        if state == 'seen':
            add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{VOID}" stroke-width="{w - 6}" stroke-linecap="round" stroke-linejoin="round"/>')
        elif state == 'next':
            add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/><path d="{d}" fill="none" stroke="{VOID}" stroke-width="{w - 5}" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="9 8" stroke-linecap="round" opacity=".7"/>')
        else:
            add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-dasharray="3 9" stroke-linecap="round" opacity=".7"/>')
    add('<g filter="url(#rough2)">')
    for (pts, st) in zone['edges']:
        if st == 'unk': tun(pts, st)
    for (pts, st) in zone['edges']:
        if st == 'next': tun(pts, st)
    for (pts, st) in zone['edges']:
        if st == 'seen': tun(pts, st)
    for key, (x, y, r, st) in zone['rooms'].items():
        pts = zone['shape'](x, y, r, R)
        ex = '' if st != 'unk' else 'stroke-dasharray="7 6" opacity=".8"'
        add(f'<path d="{P(pts, True)}" fill="{VOID if st != "unk" else PAPER}" stroke="{INK}" stroke-width="{3 if st != "unk" else 1.8}" stroke-linejoin="round" {ex}/>')
    add('</g>')
    zone['over'](ns, R)
    # ---------- markers
    for key, kind in zone['marks'].items():
        x, y = N[key]
        if kind == 'done': ns['done']((x, y))
        elif kind == 'hollow': ns['hollow']((x, y), 11)
        elif kind == 'q': ns['qmark']((x, y))
        elif kind == 'boss': ns['boss']((x, y), zone['bosscol'], False)
        elif kind in ('seal', 'sealboss'):
            add(f'<circle cx="{x}" cy="{y}" r="36" fill="#ffb347" opacity=".6" filter="url(#glow)"/>')
            seal = [(x + (24 + 2.6 * math.sin(k * 2.3) + 1.6 * math.sin(k * 5.1)) * math.cos(k * math.pi / 14), y + (24 + 2.6 * math.sin(k * 2.3) + 1.6 * math.sin(k * 5.1)) * math.sin(k * math.pi / 14)) for k in range(28)]
            inner = (f'<path d="M{x - 9},{y + 7} L{x - 10},{y - 7} L{x - 4},{y - 1} L{x},{y - 10} L{x + 4},{y - 1} L{x + 10},{y - 7} L{x + 9},{y + 7} Z" fill="#6f1712"/>' if kind == 'sealboss'
                     else f'<path d="M{x},{y - 10} L{x + 9},{y} L{x},{y + 10} L{x - 9},{y} Z" fill="#6f1712"/>')
            add(f'<g filter="url(#drop2)"><path d="{smooth(seal + seal[:1])}" fill="#a82c25"/><circle cx="{x}" cy="{y}" r="17" fill="#bf3a30" stroke="#7d1d18" stroke-width="1.5"/>{inner}'
                f'<path d="M{x - 13},{y - 9} q6,-7 14,-6" fill="none" stroke="#e8796c" stroke-width="2" stroke-linecap="round" opacity=".8"/></g>')
        elif kind == 'anvil':
            add(f'<g transform="translate({x},{y + 2}) scale(1.15)" filter="url(#rough2)"><path d="M-17,-9 h26 q8,0 10,5 h-12 q-2,6 -6,7 v5 h7 v5 h-24 v-5 h7 v-5 q-7,-2 -8,-12 Z" fill="{INK}"/></g>')
        elif kind == 'crystal':
            add(f'<g transform="translate({x},{y}) scale(1.3)" filter="url(#rough2)"><path d="M0,-15 L10,-5 L7,12 L-7,12 L-10,-5 Z" fill="#cfe6f2" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><circle cx="0" cy="-3" r="3.6" fill="{INK}"/><path d="M-4,9 q4,-9 8,0" fill="{INK}"/></g>')
        elif kind == 'rare':
            add(f'<circle cx="{x}" cy="{y}" r="26" fill="#fff3c8" opacity=".8" filter="url(#glow)"/>')
            for k, cc in enumerate(('#e86a8a', '#f0c24a', '#62c7b0', '#7d9be8')):
                a0 = k * math.pi / 2 - .4
                add(f'<path d="M{x},{y} L{x + 15 * math.cos(a0):.1f},{y + 15 * math.sin(a0):.1f} L{x + 15 * math.cos(a0 + math.pi / 2):.1f},{y + 15 * math.sin(a0 + math.pi / 2):.1f} Z" fill="{cc}" opacity=".85"/>')
            pts = [(x + 15 * math.cos(-.4 + k * math.pi / 2), y + 15 * math.sin(-.4 + k * math.pi / 2)) for k in range(4)]
            add(f'<path d="{P(pts, True)}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
    for a in zone['labels']: note(*a[0], **a[1])
    for l in zone.get('leads', []): lead(l)
    # close parchment groups, then the shared right column
    add('</g>'); add('</g>')
    suf = SUF
    for a, b in zone.get('card', []):
        assert a in suf, a[:60]; suf = suf.replace(a, b, 1)
    exec(suf, ns)
    add('</svg>')
    return '\n'.join(ns['o'])

# =============================================================== RUBY
def spiky(x, y, r, R):
    n = 16; pts = []
    for k in range(n):
        a = k * math.tau / n + R.uniform(-.08, .08)
        rr = r * (1.22 if k % 2 == 0 else .82) * R.uniform(.92, 1.1)
        pts.append((x + rr * 1.35 * math.cos(a), y + rr * .82 * math.sin(a)))
    return pts
def ruby_under(ns, R):
    add = ns['add']; INK = ns['INK']
    # lava lake along the bottom + a lava fall
    lake = [(60, 960)] + [(x, 872 + 12 * math.sin(x / 47) + 7 * math.sin(x / 19)) for x in range(60, 1080, 14)] + [(1080, 960)]
    add(f'<path d="{ns["P"](lake, True)}" fill="#f08a2c" opacity=".9" filter="url(#wash)"/><path d="{ns["P"](lake, True)}" fill="#ffd36a" opacity=".45" filter="url(#wash)" transform="translate(0,22)"/>')
    add(f'<g fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round" opacity=".6" filter="url(#rough2)">')
    for _ in range(26):
        x = R.uniform(120, 1000); y = R.uniform(890, 930); L = R.uniform(14, 34)
        add(f'<path d="M{x:.0f},{y:.0f} q{L / 4:.0f},-5 {L / 2:.0f},0 q{L / 4:.0f},5 {L / 2:.0f},0"/>')
    add('</g>')
def ruby_over(ns, R):
    add = ns['add']; INK = ns['INK']
    # lava pool that blocks the way to the boss
    x, y = 500, 548
    pool = [(x + (46 + 5 * math.sin(k * 1.9)) * math.cos(k * math.tau / 20), y + (20 + 3 * math.sin(k * 2.7)) * math.sin(k * math.tau / 20)) for k in range(20)]
    add(f'<g filter="url(#rough2)"><path d="{ns["smooth"](pool + pool[:1])}" fill="#f08a2c" stroke="{INK}" stroke-width="2.4"/><path d="M{x - 24},{y - 3} q8,-6 16,0 q8,6 16,0 M{x - 4},{y + 8} q8,-6 16,0" fill="none" stroke="#ffe08a" stroke-width="2.2" stroke-linecap="round"/>'
        f'<circle cx="{x + 30}" cy="{y - 26}" r="4" fill="none" stroke="{INK}" stroke-width="1.4"/><circle cx="{x + 18}" cy="{y - 40}" r="2.6" fill="none" stroke="{INK}" stroke-width="1.2"/></g>')
    # crystal clusters
    for (cx_, cy_, sg, sc) in ((262, 742, -1, 1.2), (668, 668, 1, 1.1), (842, 388, 1, 1.3), (188, 600, -1, 1), (902, 812, 1, 1)):
        ns['outcrop'](cx_, cy_, sg, '#e2324a', sc)
    # lizard doodle beside floor 1
    lx, ly = 300, 868
    add(f'<g transform="translate({lx},{ly})" filter="url(#rough2)" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">'
        f'<path d="M-40,2 q-26,4 -38,-12" fill="none"/><ellipse cx="-12" cy="0" rx="32" ry="13" fill="#c9553c"/><ellipse cx="26" cy="-5" rx="15" ry="10" fill="#c9553c"/>'
        f'<path d="M-30,-10 l6,-13 l6,11 l6,-14 l6,12 l6,-13 l6,12" fill="#e2324a"/><circle cx="31" cy="-8" r="2.4" fill="{INK}" stroke="none"/>'
        f'<path d="M-24,11 l-5,9 M2,12 l4,9 M18,4 l8,10" fill="none"/></g>')
RUBY = dict(
    seed=4, name='루비 광맥', tw=250, sub='20길부터 60길까지, 가까이서 본 그림', col='#d8452f', band=1, mark='tri', curvy=True, bosscol='#f0b0a0',
    washes=[(360, 420, 200, 120, '#8f2a22', .28), (800, 640, 180, 110, '#8f2a22', .22)],
    under=ruby_under, over=ruby_over, shape=spiky,
    nodes=dict(gate=(150, 800), f1=(330, 772), sold=(214, 630), f2=(610, 708), forge=(858, 772), boss=(742, 452), rare=(954, 560), up=(880, 300)),
    rooms=dict(f1=(330, 772, 44, 'seen'), sold=(214, 630, 38, 'seen'), f2=(610, 708, 46, 'seen'), forge=(858, 772, 42, 'next'), boss=(742, 452, 62, 'seen'), rare=(954, 560, 34, 'unk')),
    edges=[([(108, 838), (150, 800), (240, 790), (330, 772)], 'seen'), ([(330, 772), (280, 700), (214, 630)], 'seen'), ([(330, 772), (470, 760), (610, 708)], 'seen'),
           ([(610, 708), (560, 620), (500, 548), (600, 480), (742, 452)], 'seen'), ([(610, 708), (740, 760), (858, 772)], 'next'),
           ([(742, 452), (860, 500), (954, 560)], 'unk'), ([(742, 452), (830, 380), (880, 300), (870, 232)], 'unk')],
    marks=dict(gate='done', f1='done', sold='done', f2='done', forge='anvil', boss='sealboss', rare='rare'),
    labels=[((330, 716, '루비 1층'), dict(size=25, anchor='middle', halo='#e3a98f')), ((398, 880, '용암 도마뱀. 물리면 탄다'), dict(size=23, halo='#f0b070')),
            ((214, 580, '병사를 깨웠다'), dict(size=23, anchor='middle', halo='#e3a98f')), ((610, 650, '루비 2층'), dict(size=25, anchor='middle', halo='#e3a98f')),
            ((858, 836, '버려진 대장간'), dict(size=24, anchor='middle', halo='#e3a98f')), ((858, 860, '거푸집이 있을지도'), dict(size=22, anchor='middle', halo='#e3a98f', op=.9)),
            ((742, 372, '불 골렘'), dict(size=33, anchor='middle', col='#8f1f19', halo='#ecd9b0')),
            ((330, 530, '용암 못.'), dict(size=23, halo='#e3a98f')), ((296, 554, '식을 때만 건넌다'), dict(size=23, halo='#e3a98f')),
            ((954, 618, '벽 너머에서'), dict(size=22, anchor='middle', halo='#e3a98f')), ((954, 641, '무지갯빛이 샌다'), dict(size=22, anchor='middle', halo='#e3a98f')),
            ((906, 262, '다이아 광맥으로'), dict(size=23, op=.85)), ((92, 884, '갱도에서'), dict(size=22, op=.9))],
)

# =============================================================== DIAMOND
def hexa(x, y, r, R):
    return [(x + r * 1.18 * math.cos(math.pi / 6 + k * math.pi / 3), y + r * 1.02 * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]
def dia_under(ns, R):
    add = ns['add']; INK = ns['INK']
    # tall hexagonal pillars standing in the rock
    add(f'<g filter="url(#rough2)" stroke="{INK}" stroke-linejoin="round" opacity=".75">')
    for (x, y, w, h) in ((140, 430, 30, 150), (182, 470, 22, 110), (430, 400, 34, 150), (476, 430, 24, 110), (640, 800, 34, 150), (690, 830, 24, 110), (930, 700, 32, 160), (886, 740, 22, 110), (300, 880, 26, 90), (980, 380, 26, 130)):
        add(f'<path d="M{x - w / 2},{y} L{x - w / 2},{y - h} L{x},{y - h - w * .45} L{x + w / 2},{y - h} L{x + w / 2},{y} Z" fill="#dff0f7" stroke-width="1.8" opacity=".8"/><path d="M{x},{y - h - w * .45} V{y}" stroke-width="1" fill="none" opacity=".6"/>')
    add('</g>')
def dia_over(ns, R):
    add = ns['add']; INK = ns['INK']
    for (cx_, cy_, sg, sc) in ((392, 742, 1, 1.1), (604, 610, 1, 1), (840, 352, 1, 1.2)):
        ns['outcrop'](cx_, cy_, sg, '#cfeaf6', sc)
    # mirror marks in the fork room
    x, y = 560, 640
    add(f'<g stroke="{INK}" stroke-width="1.6" stroke-linecap="round" opacity=".7" filter="url(#rough2)"><path d="M{x - 30},{y + 26} l12,-12 M{x - 22},{y + 28} l8,-8 M{x + 22},{y - 26} l12,-12 M{x + 30},{y - 22} l8,-8" fill="none"/></g>')
OUT = '#281e2e'
TURTLE = ('''add(f'<g transform="translate({gx},{gy}) scale(1.3)" stroke="#281e2e" stroke-width="2.6" stroke-linejoin="round">'
    f'<ellipse cx="0" cy="2" rx="54" ry="8" fill="#000" opacity=".18" stroke="none"/>'
    f'<rect x="-38" y="-22" width="18" height="22" rx="6" fill="#6f8f8a"/><rect x="18" y="-22" width="18" height="22" rx="6" fill="#6f8f8a"/>'
    f'<path d="M34,-34 q26,-8 30,10 q-2,14 -22,10 Z" fill="#8fb0a8"/><circle cx="52" cy="-22" r="3.4" fill="#281e2e" stroke="none"/>'
    f'<path d="M-50,-22 Q-52,-84 0,-88 Q50,-84 46,-22 Z" fill="#bfe0f2"/>'
    f'<path d="M-18,-84 L-8,-62 L-28,-44 L-49,-52 M-8,-62 L16,-62 L28,-84 M16,-62 L30,-42 L46,-50 M-28,-44 L-22,-22 M30,-42 L24,-22 M-28,-44 L30,-42" fill="none" stroke-width="1.8"/>'
    f'<path d="M-30,-74 q10,-8 22,-8" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
    f'<path d="M-62,-30 Q-66,-98 0,-104 Q62,-98 60,-30" fill="none" stroke="#5aa7d6" stroke-width="2.2" stroke-dasharray="7 6" opacity=".9"/></g>')
''')
gi0 = SUF.index("add(f'<g transform=\"translate({gx},{gy}) scale(1.35)\""); gi1 = SUF.index('# facts beside the sketch')
DIA = dict(
    seed=9, name='다이아 광맥', tw=302, sub='60길부터 85길까지, 들여다본 데까지만', col='#9ccbe6', band=2, mark='hex', curvy=False, bosscol='#bfe0f2', nmarks=170,
    washes=[(300, 360, 220, 120, '#7fa3b8', .25), (820, 720, 200, 120, '#7fa3b8', .22)],
    under=dia_under, over=dia_over, shape=hexa,
    nodes=dict(gate=(148, 812), f1=(330, 760), sold=(250, 566), fork=(560, 640), up=(470, 452), low=(790, 640), boss=(760, 392), rare=(960, 520), top=(820, 250)),
    rooms=dict(f1=(330, 760, 50, 'seen'), sold=(250, 566, 40, 'unk'), fork=(560, 640, 52, 'unk'), up=(470, 452, 42, 'unk'), low=(790, 640, 42, 'unk'), boss=(760, 392, 62, 'unk'), rare=(960, 520, 34, 'unk')),
    edges=[([(104, 850), (148, 812), (236, 812), (330, 760)], 'seen'), ([(330, 760), (290, 664), (250, 566)], 'next'), ([(330, 760), (450, 760), (560, 640)], 'next'),
           ([(560, 640), (515, 546), (470, 452)], 'unk'), ([(560, 640), (790, 640)], 'unk'), ([(470, 452), (620, 452), (760, 392)], 'unk'), ([(790, 640), (835, 516), (760, 392)], 'unk'),
           ([(790, 640), (900, 600), (960, 520)], 'unk'), ([(760, 392), (820, 320), (820, 236)], 'unk')],
    marks=dict(gate='done', f1='seal', sold='crystal', fork='hollow', up='q', low='q', boss='boss', rare='rare'),
    labels=[((330, 696, '다이아 1층'), dict(size=28, anchor='middle', col='#8f1f19', halo='#ecd9b0')), ((330, 838, '수정 거북 무리'), dict(size=23, anchor='middle', halo='#cfdccf')),
            ((250, 506, '수정 속에 누가 있다'), dict(size=23, anchor='middle', halo='#cfdccf')),
            ((560, 716, '거울 방. 길이 갈린다'), dict(size=23, anchor='middle', halo='#cfdccf')),
            ((470, 392, '윗길: 적이 많다'), dict(size=22, anchor='middle', halo='#cfdccf', op=.9)), ((790, 706, '아랫길: 적이 단단하다'), dict(size=22, anchor='middle', halo='#cfdccf', op=.9)),
            ((760, 312, '수정 기사'), dict(size=28, anchor='middle', halo='#cfdccf')),
            ((960, 578, '빛이 일곱 갈래로'), dict(size=22, anchor='middle', halo='#cfdccf')), ((960, 601, '갈라진다'), dict(size=22, anchor='middle', halo='#cfdccf')),
            ((846, 232, '토파즈 광맥으로'), dict(size=23, op=.85)), ((88, 896, '루비 광맥에서'), dict(size=22, op=.9))],
    card=[(SUF[gi0:gi1], TURTLE),
          ('font-size="46" fill="{INK}">불 골렘</text>', 'font-size="46" fill="{INK}">다이아 1층</text>'),
          ('루비 광맥의 수호자, 60길', '수정 거북 무리, 65길'),
          ('font-size="27" fill="#a82c25" letter-spacing="3">강타형', 'font-size="23" fill="#a82c25" letter-spacing="1">보호막형'),
          ('fill="{INK}">1300</text>', 'fill="{INK}">620</text>'), ('fill="{INK}">46</text>', 'fill="{INK}">18</text>'),
          ('opacity=".7">방어력</text>', 'opacity=".7">보호막</text>'), ('fill="{INK}">2</text>', 'fill="{INK}">120</text>'),
          ("note(fx, 344, '세 번째 공격마다', 24); note(fx, 368, '모두를 내려친다', 24)", "note(fx, 344, '보호막이 깨져도', 24); note(fx, 368, '곧 다시 찬다', 24)"),
          ("'오래 버텨야 한다.'", "'보호막부터 깨야 한다.'"), ("'투구에 다이아나 에메랄드,'", "'느린 한 방은 다 막힌다.'"), ("'검에는 흡혈을 조금.'", "'빠르게 여러 번 때릴 것.'"),
          ('병사를 한 명도 잃지 않고 이기기', '보호막이 다시 차기 전에 이기기'), ("'해내면 봉인된 원석 하나'", "'해내면 희귀 보석 하나 확정'")],
)
for nm, z in (('ruby', RUBY), ('dia', DIA)):
    if len(sys.argv) > 1 and sys.argv[1] != nm: continue
    svg = build(z)
    open(f'{nm}.html', 'w').write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>body{{margin:0;background:#111}}</style></head><body>{svg}</body></html>')
    print(nm, len(svg) // 1024, 'KB')
