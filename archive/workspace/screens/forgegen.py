"""세공사의 작업대 — forge screen mock (SVG)."""
import math, random, re
R = random.Random(3)
INK = '#2b2019'; A = 'assets/'
FD = "'Noto Sans CJK KR',sans-serif"; FB = FD; FH = FD
src = open('/home/claude/screens/mapgen.py').read()
DEFS = re.search(r"<defs>.*?</defs>", src, re.S).group(0)
DEFS = DEFS.replace('{INK}', INK).replace('{TOWER}', 'M0,0').replace('{{', '{').replace('}}', '}')
o = []; add = o.append
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" width="1600" height="1000" role="img" aria-label="세공사의 작업대. 가죽 깔개 위 검 틀에 보석을 끼우고, 오른쪽 보석함에서 보석을 고른다.">')
add(DEFS)
add('''<defs>
<linearGradient id="iron" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6d6a72"/><stop offset=".5" stop-color="#4a474f"/><stop offset="1" stop-color="#34323a"/></linearGradient>
<linearGradient id="sock" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0b0e"/><stop offset="1" stop-color="#2a262c"/></linearGradient>
<filter id="leath" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="4" seed="3"/><feColorMatrix values="0 0 0 0 .1  0 0 0 0 .05  0 0 0 0 .03  0 0 0 1.4 -.55"/></filter>
<filter id="pit" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.5" numOctaves="2" seed="8"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .9 -.42"/></filter>
<filter id="lift" x="-40%" y="-40%" width="180%" height="200%"><feGaussianBlur in="SourceAlpha" stdDeviation="7"/><feOffset dx="8" dy="18"/><feComponentTransfer><feFuncA type="linear" slope=".5"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="lamp2" cx="42%" cy="38%" r="80%"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".26"/><stop offset=".5" stop-color="#ffb060" stop-opacity=".04"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient>
</defs>''')
# bench
add('<rect width="1600" height="1000" fill="#33211a"/>')
PL = ['#3a251c', '#2f1e17', '#38231b', '#2c1c16']
for i, yy in enumerate(range(-20, 1000, 172)):
    add(f'<rect x="-10" y="{yy}" width="1620" height="170" fill="{PL[i % 4]}"/>')
add('<rect width="1600" height="1000" filter="url(#woodg)" opacity=".9"/>')
for yy in range(-20, 1000, 172):
    add(f'<rect x="0" y="{yy + 169}" width="1600" height="3" fill="#150c09" opacity=".8"/><rect x="0" y="{yy + 172}" width="1600" height="1.5" fill="#6b4a36" opacity=".35"/>')

def T(x, y, t, size=18, w=400, fill=INK, anchor='start', op=1, font=FB, ex=''):
    add(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" opacity="{op}" {ex}>{t}</text>')

# ------------------------------------------------ leather mat
mx0, my0, mx1, my1 = 268, 44, 838, 956
add(f'<g transform="rotate(-.5 553 500)"><g filter="url(#drop)"><rect x="{mx0}" y="{my0}" width="{mx1 - mx0}" height="{my1 - my0}" rx="20" fill="#6a4630"/></g>'
    f'<clipPath id="mc"><rect x="{mx0}" y="{my0}" width="{mx1 - mx0}" height="{my1 - my0}" rx="20"/></clipPath><g clip-path="url(#mc)">'
    f'<rect x="{mx0}" y="{my0}" width="{mx1 - mx0}" height="{my1 - my0}" filter="url(#leath)" opacity=".8"/>'
    f'<rect x="{mx0}" y="{my0}" width="{mx1 - mx0}" height="{my1 - my0}" filter="url(#grain)" opacity=".5"/></g>'
    f'<rect x="{mx0 + 12}" y="{my0 + 12}" width="{mx1 - mx0 - 24}" height="{my1 - my0 - 24}" rx="12" fill="none" stroke="#d9b98a" stroke-width="2" stroke-dasharray="9 7" opacity=".55"/>'
    f'<rect x="{mx0 + 1}" y="{my0 + 1}" width="{mx1 - mx0 - 2}" height="{my1 - my0 - 2}" rx="20" fill="none" stroke="#2a170e" stroke-width="2.5"/>')
# scratches
for _ in range(16):
    x = R.uniform(mx0 + 30, mx1 - 60); y = R.uniform(my0 + 30, my1 - 30); L = R.uniform(14, 46); a = R.uniform(-.6, .6)
    add(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x + L * math.cos(a):.0f}" y2="{y + L * math.sin(a):.0f}" stroke="#2a170e" stroke-width="1" opacity=".25"/>')

EDGE = dict(blade='#8f9bb5', guard='#d0a548', grip='#9a6238', pommel='#d0a548', helm='#8f9bb5', chest='#8f9bb5')
def mold(ox, oy, pitch, cells, fill, pad=15, target=None):
    """cells: {(c,r): part}; fill: {(c,r): gemfile}"""
    # slab = union of padded rounded rects; outline pass then fill pass
    def rects(g, extra=''):
        return ''.join(f'<rect x="{ox + c * pitch - g}" y="{oy + r * pitch - g}" width="{pitch + 2 * g}" height="{pitch + 2 * g}" rx="{10 + g * .5}" {extra}/>' for (c, r) in cells)
    add(f'<g filter="url(#lift)"><g fill="#17141a">{rects(pad + 3)}</g></g>')
    add(f'<g fill="url(#iron)">{rects(pad)}</g>')
    mid = f'm{ox}_{oy}'
    add(f'<clipPath id="{mid}">{rects(pad)}</clipPath><g clip-path="url(#{mid})"><rect x="{ox - 60}" y="{oy - 60}" width="{pitch * 6 + 120}" height="{pitch * 12 + 120}" filter="url(#pit)" opacity=".55"/>')
    add(f'<g fill="none" stroke="#a9a6b0" stroke-width="2" opacity=".35" transform="translate(1.5,1.5)">{rects(pad - 2)}</g></g>')
    for (c, r), part in cells.items():
        x, y = ox + c * pitch, oy + r * pitch
        add(f'<rect x="{x + 3}" y="{y + 3}" width="{pitch - 6}" height="{pitch - 6}" rx="9" fill="{EDGE[part]}"/>'
            f'<rect x="{x + 3}" y="{y + 3}" width="{pitch - 6}" height="{(pitch - 6) / 2}" rx="9" fill="#fff" opacity=".18"/>'
            f'<rect x="{x + 7.5}" y="{y + 7.5}" width="{pitch - 15}" height="{pitch - 15}" rx="6" fill="url(#sock)" stroke="#0a080b" stroke-width="1.5"/>')
        g = fill.get((c, r))
        if g:
            add(f'<image href="{A}g_{g}.png" x="{x + 5.5}" y="{y + 5.5}" width="{pitch - 11}" height="{pitch - 11}"/>')
        elif (c, r) == target:
            add(f'<rect x="{x + 7.5}" y="{y + 7.5}" width="{pitch - 15}" height="{pitch - 15}" rx="6" fill="#ffcf6a" opacity=".2"/>'
                f'<rect x="{x + 1}" y="{y + 1}" width="{pitch - 2}" height="{pitch - 2}" rx="11" fill="none" stroke="#ffd98a" stroke-width="3" stroke-dasharray="8 6"/>')
        else:
            add(f'<path d="M{x + pitch / 2 - 7},{y + pitch / 2} h14 M{x + pitch / 2},{y + pitch / 2 - 7} v14" stroke="#6a6670" stroke-width="2.5" stroke-linecap="round" opacity=".7"/>')
P_ = 68
SW = {}
for r in range(5): SW[(1, r)] = 'blade'
for c in range(3): SW[(c, 5)] = 'guard'
for r in (6, 7, 8): SW[(1, r)] = 'grip'
SW[(1, 9)] = 'pommel'
SF = {(1, 0): 'ruby_rare', (1, 1): 'ruby_common', (1, 2): 'ruby_rare', (1, 3): 'ruby_common', (1, 4): 'amber_rare',
      (0, 5): 'amber_common', (1, 5): 'amber_rare', (2, 5): 'amber_common', (1, 6): 'emerald_common', (1, 9): 'amber_epic'}
sox, soy = 330, 150
mold(sox, soy, P_, SW, SF, target=(1, 7))
# rivets
for (x, y) in ((sox - 4, soy + 5 * P_ - 4), (sox + 3 * P_ + 4, soy + 5 * P_ - 4), (sox - 4, soy + 6 * P_ + 4), (sox + 3 * P_ + 4, soy + 6 * P_ + 4)):
    add(f'<circle cx="{x}" cy="{y}" r="4" fill="#8a8791" stroke="#17141a" stroke-width="1.2"/>')
# part labels on leather (stamped cream)
CR = '#ecd9b0'
def bracket(x, y0, y1, label, sub):
    add(f'<path d="M{x - 8},{y0} h8 v{y1 - y0} h-8" fill="none" stroke="{CR}" stroke-width="1.6" opacity=".7"/><line x1="{x}" y1="{(y0 + y1) / 2}" x2="{x + 14}" y2="{(y0 + y1) / 2}" stroke="{CR}" stroke-width="1.6" opacity=".7"/>')
    T(x + 22, (y0 + y1) / 2 - 2, label, 19, 700, CR)
    T(x + 22, (y0 + y1) / 2 + 19, sub, 14, 400, CR, op=.72)
bx_ = sox + 3 * P_ + 34
bracket(bx_, soy + 6, soy + 5 * P_ - 22, '날', '5칸')
bracket(bx_, soy + 5 * P_ + 8, soy + 6 * P_ - 8, '가드', '3칸')
bracket(bx_, soy + 6 * P_ + 22, soy + 9 * P_ - 8, '손잡이', '3칸')
bracket(bx_, soy + 9 * P_ + 8, soy + 10 * P_ - 8, '폼멜', '1칸')
# brass name plate
add(f'<g filter="url(#drop2)"><rect x="318" y="72" width="228" height="48" rx="5" fill="url(#brass)" stroke="#5e4416" stroke-width="1.8"/><rect x="322" y="76" width="220" height="40" rx="3" fill="none" stroke="#7a5a1e" stroke-width="1" opacity=".7"/>'
    f'<circle cx="331" cy="96" r="3" fill="#7a5a1e"/><circle cx="533" cy="96" r="3" fill="#7a5a1e"/></g>')
T(432, 104, '양손검', 24, 700, '#3a2609', 'middle', ex='letter-spacing="5"')
T(560, 92, '희귀 틀', 15, 400, CR, op=.8); T(560, 113, '10 / 12칸 채움', 15, 400, CR, op=.8)
# armor molds
ax0 = 640
T(ax0, 196, '투구', 19, 700, CR); T(ax0 + 44, 196, '2칸', 14, 400, CR, op=.72)
mold(ax0, 214, 64, {(0, 0): 'helm', (1, 0): 'helm'}, {(0, 0): 'diamond_rare', (1, 0): 'emerald_common'}, pad=12)
T(ax0, 356, '갑옷', 19, 700, CR); T(ax0 + 44, 356, '4칸', 14, 400, CR, op=.72)
mold(ax0, 374, 64, {(0, 0): 'chest', (1, 0): 'chest', (0, 1): 'chest', (1, 1): 'chest'}, {(0, 0): 'diamond_common', (1, 0): 'diamond_common', (0, 1): 'emerald_rare'}, pad=12)
# tweezers on mat
add('<g transform="translate(676,800) rotate(24)" filter="url(#drop2)"><path d="M0,0 L118,-9 L122,-5 L8,6 Z" fill="#b9b6c0" stroke="#17141a" stroke-width="2" stroke-linejoin="round"/><path d="M0,0 L118,9 L122,5 L8,-6 Z" fill="#8c8994" stroke="#17141a" stroke-width="2" stroke-linejoin="round"/><rect x="-8" y="-8" width="20" height="16" rx="4" fill="#5d5a64" stroke="#17141a" stroke-width="2"/></g>')
add('</g>')  # mat rotate

# held gem + tooltip strip
hx, hy = 468, 598
add(f'<g filter="url(#lift)"><image href="{A}g_ruby_rare.png" x="{hx}" y="{hy}" width="74" height="74" transform="rotate(-9 {hx + 37} {hy + 37})"/></g>')
add(f'<g transform="rotate(-2 640 610)" filter="url(#drop2)"><path d="M556,566 h250 l-3,6 l3,6 l-3,6 l3,6 l-3,6 l3,6 l-3,6 l3,6 l-3,6 l3,6 l-3,6 l3,6 l-3,6 h-250 Z" fill="#efe3c4"/>'
    f'<path d="M556,596 l-14,6 l14,6 Z" fill="#efe3c4"/></g>')
add(f'<g transform="rotate(-2 640 610)">')
T(570, 589, '희귀 루비', 17, 700, '#8f1f19'); T(570, 612, '손잡이에 끼우면 공격력 +5', 15, 400, INK); T(570, 631, '갑옷에 끼우면 가시 +4', 14, 400, INK, op=.65)
add('</g>')

# ------------------------------------------------ roster: hanging tags on the left
T(52, 74, '내 군대', 22, 700, '#ecdcb4'); T(214, 74, '3 / 6', 16, 400, '#ecdcb4', 'end', .75)
add('<line x1="44" y1="92" x2="222" y2="92" stroke="#c9a24b" stroke-width="1.5" opacity=".6"/>')
names = ['첫째', '둘째', '셋째']
for i in range(6):
    y = 112 + i * 138; sel = i == 0
    x = 62 if sel else 44
    if i < 3:
        add(f'<g filter="url(#drop2)" transform="rotate({(-1.2, 1, -.6)[i]} {x + 85} {y + 60})"><path d="M{x + 16},{y} h154 v120 h-154 l-16,-16 v-88 Z" fill="{"#f3e8c9" if sel else "#d9c8a0"}" stroke="#1f120d" stroke-width="2"/>'
            f'<circle cx="{x + 12}" cy="{y + 60}" r="5" fill="#33211a" stroke="#c9a24b" stroke-width="2"/>'
            f'<image href="{A}s{i + 1}.png" x="{x + 22}" y="{y + 4}" width="92" height="113"/>'
            f'<text x="{x + 162}" y="{y + 52}" text-anchor="end" font-family="{FB}" font-size="19" font-weight="700" fill="{INK}">{names[i]}</text>'
            f'<text x="{x + 162}" y="{y + 76}" text-anchor="end" font-family="{FB}" font-size="14" fill="{INK}" opacity=".7">{("양손검", "훈련용 검", "곡도")[i]}</text>'
            + (f'<path d="M{x + 16},{y} h154 v120 h-154 l-16,-16 v-88 Z" fill="none" stroke="#c9a24b" stroke-width="3.5"/>' if sel else '') + '</g>')
    else:
        add(f'<g opacity=".75"><path d="M{x + 16},{y} h154 v120 h-154 l-16,-16 v-88 Z" fill="#2a1a14" stroke="#8fb6c9" stroke-width="1.6" stroke-dasharray="6 5"/>'
            f'<path d="M{x + 68},{y + 28} l18,18 l-6,48 h-24 l-6,-48 Z" fill="#3c4a55" stroke="#8fb6c9" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<text x="{x + 162}" y="{y + 58}" text-anchor="end" font-family="{FB}" font-size="14" fill="#a9c7d6">아직 수정</text><text x="{x + 162}" y="{y + 78}" text-anchor="end" font-family="{FB}" font-size="14" fill="#a9c7d6">속에 있다</text></g>')

# ------------------------------------------------ soldier note (parchment)
nx0, ny0, nx1, ny1 = 878, 52, 1178, 640
pts = []
for i in range(30): pts.append((nx0 + (nx1 - nx0) * i / 30, ny0 + R.uniform(-1.2, 1.2)))
for i in range(50): pts.append((nx1 + R.uniform(-1.2, 1.2), ny0 + (ny1 - ny0) * i / 50))
for i in range(30): pts.append((nx1 - (nx1 - nx0) * i / 30, ny1 + R.uniform(-1.5, 1.5)))
for i in range(50): pts.append((nx0 + R.uniform(-1.2, 1.2), ny1 - (ny1 - ny0) * i / 50))
NP = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' Z'
add(f'<g transform="rotate(1.2 1028 346)"><path d="{NP}" fill="#eadbb6" filter="url(#drop)"/><clipPath id="nc"><path d="{NP}"/></clipPath><g clip-path="url(#nc)">'
    f'<rect x="{nx0}" y="{ny0}" width="300" height="590" filter="url(#blotch)" opacity=".4"/><rect x="{nx0}" y="{ny0}" width="300" height="590" filter="url(#grain)" opacity=".7"/></g>')
T(904, 98, '첫째', 34, 700, INK); T(1154, 96, '양손검 병사', 15, 400, INK, 'end', .75)
add(f'<g filter="url(#rough2)"><rect x="904" y="114" width="250" height="232" fill="#e2d1a8" stroke="{INK}" stroke-width="1.6"/></g>')
add(f'<ellipse cx="1030" cy="322" rx="62" ry="10" fill="#000" opacity=".16"/><image href="{A}s1.png" x="912" y="96" width="210" height="257"/>')
rows = [('공격력', '41', '46', True), ('체력', '212', None, False), ('방어력', '9', None, False), ('흡혈', '6%', None, False), ('화상', '3', None, False)]
for i, (k, v, nv, up) in enumerate(rows):
    y = 384 + i * 36
    T(904, y, k, 17, 400, INK, op=.75)
    if nv:
        T(1154, y, nv, 21, 700, '#2f6b3a', 'end'); T(1112, y, '→', 15, 400, INK, 'end', .5); T(1088, y, v, 17, 400, INK, 'end', .5)
    else:
        T(1154, y, v, 21, 700, INK, 'end')
    add(f'<line x1="904" y1="{y + 11}" x2="1154" y2="{y + 11}" stroke="{INK}" stroke-width="1" opacity=".25"/>')
add(f'<path d="M904,566 h250" stroke="{INK}" stroke-width="1" stroke-dasharray="2 5" opacity=".5"/>')
T(904, 592, '이 틀의 기술', 14, 400, INK, op=.7); T(904, 618, '크게 베기: 앞줄 모두를 벤다', 17, 700, INK)
add('</g>')
# brass tack
add('<g filter="url(#drop2)"><circle cx="1030" cy="60" r="9" fill="url(#brass)" stroke="#5e4416" stroke-width="1.2"/><circle cx="1027.5" cy="57" r="2.6" fill="#fff3c4" opacity=".8"/></g>')

# ------------------------------------------------ gem tray
tx0, ty0, tw, th = 1214, 48, 346, 636
add(f'<g filter="url(#drop)"><rect x="{tx0}" y="{ty0}" width="{tw}" height="{th}" rx="10" fill="#5a3a26" stroke="#1f120d" stroke-width="2.5"/></g>'
    f'<rect x="{tx0}" y="{ty0}" width="{tw}" height="{th}" rx="10" filter="url(#woodg)" opacity=".8"/>'
    f'<rect x="{tx0 + 3}" y="{ty0 + 3}" width="{tw - 6}" height="{th - 6}" rx="8" fill="none" stroke="#8a5f3e" stroke-width="2" opacity=".7"/>')
T(tx0 + 22, ty0 + 38, '보석함', 22, 700, '#ecdcb4'); T(tx0 + tw - 22, ty0 + 38, '끼우지 않은 것 23개', 14, 400, '#ecdcb4', 'end', .72)
gems = [('ruby', '루비', [('rare', 2), ('common', 4)]), ('diamond', '다이아몬드', [('rare', 1), ('common', 3)]),
        ('emerald', '에메랄드', [('common', 3)]), ('amber', '호박', [('epic', 1), ('common', 2)]),
        ('topaz', '토파즈', [('common', 4)]), ('amethyst', '자수정', [('common', 2)]),
        ('sapphire', '사파이어', [('common', 1)]), ('turquoise', '터키석', [])]
cw, ch = 150, 132
for i, (k, nm, st) in enumerate(gems):
    x = tx0 + 18 + (i % 2) * (cw + 10); y = ty0 + 56 + (i // 2) * (ch + 10)
    sel = i == 0
    add(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="7" fill="#22140e" stroke="{"#ffd98a" if sel else "#150c09"}" stroke-width="{3 if sel else 2}"/>'
        f'<rect x="{x + 2}" y="{y + 2}" width="{cw - 4}" height="12" rx="5" fill="#000" opacity=".45"/>'
        f'<rect x="{x + 3}" y="{y + 3}" width="{cw - 6}" height="{ch - 6}" rx="5" fill="#5b2f3a" opacity=".28"/>')
    if st:
        for j, (tier, n) in enumerate(st):
            gx = x + 12 + j * 66
            add(f'<image href="{A}g_{k}_{tier}.png" x="{gx}" y="{y + 16}" width="60" height="60"/>')
            add(f'<g><rect x="{gx + 36}" y="{y + 58}" width="30" height="22" rx="4" fill="#efe3c4" stroke="#1f120d" stroke-width="1.5"/><text x="{gx + 51}" y="{y + 75}" text-anchor="middle" font-family="{FB}" font-size="15" font-weight="700" fill="{INK}">{n}</text></g>')
        T(x + 12, y + ch - 14, nm, 15, 700, '#ecdcb4')
    else:
        add(f'<image href="{A}g_{k}_common.png" x="{x + 12}" y="{y + 16}" width="60" height="60" opacity=".22"/>')
        T(x + 12, y + ch - 14, nm, 15, 700, '#ecdcb4', op=.5); T(x + cw - 12, y + ch - 14, '없음', 13, 400, '#ecdcb4', 'end', .5)

# ------------------------------------------------ presets + buttons
T(1214, 728, '조합', 16, 700, '#ecdcb4', op=.85)
for i, (lab, on) in enumerate((('평소', True), ('골렘용', False), ('+', False))):
    x = 1270 + i * 100; w = 90 if lab != '+' else 46
    add(f'<rect x="{x}" y="704" width="{w}" height="38" rx="6" fill="{"#efe3c4" if on else "#2a1a14"}" stroke="#c9a24b" stroke-width="1.6" {"" if lab != "+" else "stroke-dasharray=&quot;5 4&quot;"}/>'.replace('&quot;', '"'))
    T(x + w / 2, 729, lab, 16, 700 if on else 400, INK if on else '#ecdcb4', 'middle')
def brassbtn(x, y, w, h, label, size=26):
    add(f'<g filter="url(#drop2)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="url(#brass)" stroke="#5e4416" stroke-width="2"/><rect x="{x + 5}" y="{y + 5}" width="{w - 10}" height="{h - 10}" rx="4" fill="none" stroke="#7a5a1e" stroke-width="1" opacity=".7"/>'
        f'<rect x="{x + 3}" y="{y + 3}" width="{w - 6}" height="14" rx="5" fill="#fff6cf" opacity=".28"/>'
        f'<text x="{x + w / 2}" y="{y + h / 2 + size * .36}" text-anchor="middle" font-family="{FD}" font-size="{size}" font-weight="700" fill="#3a2609" letter-spacing="3">{label}</text></g>')
def woodbtn(x, y, w, h, label):
    add(f'<g filter="url(#drop2)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="#2a1a14" stroke="#c9a24b" stroke-width="1.8"/>'
        f'<text x="{x + w / 2}" y="{y + h / 2 + 7}" text-anchor="middle" font-family="{FB}" font-size="18" font-weight="700" fill="#ecdcb4">{label}</text></g>')
brassbtn(1214, 772, 346, 66, '탑으로 돌아가기')
woodbtn(1214, 856, 166, 54, '모두 빼기'); woodbtn(1394, 856, 166, 54, '되돌리기')

# ------------------------------------------------ props: hammer + loupe + geode
add('<g transform="translate(884,912) rotate(-13)" filter="url(#drop)"><rect x="0" y="-9" width="210" height="18" rx="8" fill="#8a5a36" stroke="#1f120d" stroke-width="2.5"/><rect x="6" y="-5" width="150" height="4" rx="2" fill="#fff" opacity=".14"/>'
    '<rect x="186" y="-38" width="52" height="76" rx="8" fill="url(#iron)" stroke="#17141a" stroke-width="2.5"/><rect x="191" y="-33" width="42" height="10" rx="4" fill="#fff" opacity=".18"/></g>')
add('<g transform="translate(1046,772)" filter="url(#drop)"><rect x="52" y="-8" width="92" height="16" rx="7" fill="#3a251c" stroke="#1f120d" stroke-width="2.5" transform="rotate(-38)"/>'
    '<circle r="50" fill="#bfe3ee" opacity=".22"/><circle r="50" fill="none" stroke="url(#brass)" stroke-width="10"/><circle r="55" fill="none" stroke="#5e4416" stroke-width="2"/><circle r="45" fill="none" stroke="#5e4416" stroke-width="1.5"/>'
    '<path d="M-30,-18 q12,-18 34,-20" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".5"/></g>')
add(f'<g filter="url(#drop)" transform="translate(918,716)"><path d="M-34,10 L-28,-18 L-6,-32 L24,-26 L36,-4 L30,24 L2,32 L-24,26 Z" fill="#8a7c84" stroke="#1f120d" stroke-width="2.5" stroke-linejoin="round"/>'
    f'<path d="M-28,-18 L-8,-6 L-6,-32 M-8,-6 L24,-26 M-8,-6 L2,32 M-8,-6 L-34,10" fill="none" stroke="#1f120d" stroke-width="1.3" opacity=".5"/>'
    f'<path d="M4,-22 L8,-6 L0,4 L12,14 L8,28" fill="none" stroke="#ffcf6a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>')
T(964, 712, '안 깬 원석', 15, 700, '#ecdcb4'); T(964, 732, '2개', 14, 400, '#ecdcb4', op=.72)
add('<rect width="1600" height="1000" fill="url(#lamp2)" pointer-events="none"/>')
add('</svg>')
SVG = '\n'.join(o)
open('forge.svg', 'w').write(SVG)
open('forge.html', 'w').write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>body{{margin:0;background:#111}}</style></head><body>{SVG}</body></html>')
print(len(SVG) // 1024, 'KB')
