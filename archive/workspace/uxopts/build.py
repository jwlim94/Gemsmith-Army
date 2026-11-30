import base64, io, json, os, re, sys
from PIL import Image
from fontTools import subset
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
GD = '/home/claude/gemtest/final4/'   # 2026-11-26: 전설만 새 그림(gems_legend_v4). 일반·희귀·영웅은 final 과 같음
NAMES = ['루비', '토파즈', '자수정', '다이아몬드', '에메랄드', '호박', '사파이어', '터키석']
TK = ['1_일반', '2_희귀', '3_영웅', '4_전설']


def gems():
    out = {}
    for t in TK:
        for n in NAMES:
            im = Image.open(f'{GD}병사가 끼우는 보석 (네모 등급 4단계)__{t}_{n}.png').convert('RGBA')
            im = im.resize((200, 200), Image.LANCZOS)
            b = io.BytesIO(); im.save(b, 'WEBP', quality=88, method=6)
            out[f'{t}_{n}'] = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
    return out


def font_face(family, path, number, text, weight=400, style='normal'):
    opt = subset.Options(); opt.flavor = 'woff'; opt.font_number = number
    opt.layout_features = ['kern', 'liga', 'tnum']; opt.notdef_outline = True
    f = subset.load_font(path, opt)
    s = subset.Subsetter(opt); s.populate(text=text); s.subset(f)
    b = io.BytesIO(); subset.save_font(f, b, opt)
    d = base64.b64encode(b.getvalue()).decode()
    return f"@font-face{{font-family:'{family}';font-weight:{weight};font-style:{style};src:url(data:font/woff;base64,{d}) format('woff');font-display:block}}"


NS = '/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'
NSE = '/usr/share/fonts/opentype/noto/NotoSerifCJK-%s.ttc'
INT = '/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'

THEMES = {}

# ------------------------------------------------------------------ A
THEMES['a'] = dict(
    title='pixbypix 화면 시안 A: 통통한 글씨',
    head='시안 A · 통통한 글씨',
    desc='굵은 외곽선, 원색, 튀어 오르는 움직임. 장난감 상자를 여는 느낌.',
    fonts=[('PA', NS % 'Black', 1, 900, 'normal'), ('PAb', NS % 'Bold', 1, 700, 'normal')],
    theme=dict(rockR=128, gemR=96, shake=16, burstN=70, shapes=['rect', 'rect', 'star', 'dot'], confetti=['#ffd23f', '#ff4d8d', '#2ee6a6', '#4cc9ff', '#ffffff'],
               ownCol=.35, grav=.42, fade=1, psize=1.25, dust='#e9e2ff', neutral='#ffffff', pOutline='#1b1035', twinkle='star',
               rock=dict(base='#9a86cf', dark='#5d478f', light='#d6c9ff', outline='#1b1035', ow=5, shadow='rgba(27,16,53,.35)', rim=None),
               rays=dict(n=12, per=2, len=.75, spin=.35, w=.5, a=.55, blend='source-over', own=False, alt='#ffd23f'),
               over=2.6, popMs=420, glintFrom=1, glintMs=1500, reflect=False, reflectFade='',
               flashDecay=.86, dimCol='27,16,53', dimA=.6, mult=False,
               snd=dict(base=392, scale=[0, 4, 7, 12, 16, 19], len=.28, gap=.07, wave='triangle'),
               anim=dict(tier='slam', tierD=.45, name='rise', nameD=.3, sub='stamp', subD=.3, gap=.28, subGap=.26, ease='cubic-bezier(.2,1.4,.4,1)')),
    css='''
body.a{--display:'PA','PAb',sans-serif;--body:'PAb',sans-serif;--num:'PA',sans-serif;--text:#fff;--ink:#1b1035;--bg:#5a35e0;
 --t1:#ffffff;--t2:#4cc9ff;--t3:#d59bff;--t4:#ffd23f;--pip:rgba(27,16,53,.45);--pipon:#ffd23f;--focus:#fff;
 --chip:rgba(27,16,53,.45);--chipb:0;--chipr:999px;--chipon:#ffd23f;--chipont:#1b1035}
.a #bg{background:repeating-conic-gradient(from 0deg at 50% 36%,#5a35e0 0 7.5deg,#6747ee 7.5deg 15deg);}
.a #bg::after{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 50% 36%,rgba(255,255,255,.14),rgba(27,16,53,.55) 85%)}
.a #head h1,.a #tier,.a #gname,.a #main b,.a button.big{paint-order:stroke fill;-webkit-text-stroke:7px var(--ink);text-shadow:0 5px 0 var(--ink)}
.a #head h1{font-size:24px;-webkit-text-stroke-width:6px}
.a #tier{font-family:var(--display);font-size:clamp(44px,8vw,84px);color:var(--tc);--rot:-5deg;-webkit-text-stroke-width:10px;text-shadow:0 8px 0 var(--ink);line-height:1}
.a #gname{font-family:var(--display);font-size:38px;line-height:1.1}
.a #main{font-size:22px}.a #main b{font-family:var(--display);font-size:30px;color:#ffd23f;margin-left:4px}
.a #main .st{background:var(--ink);padding:4px 12px;border-radius:999px}
.a #subs li{background:#fff;color:var(--ink);font-family:var(--display);font-size:16px;padding:6px 14px 6px 10px;border-radius:999px;border:3px solid var(--ink);box-shadow:0 4px 0 var(--ink)}
.a #subs li i{display:inline-block;width:14px;height:14px;border-radius:4px;border:2px solid var(--ink);margin-right:8px;vertical-align:-2px}
.a #subs li.new{background:#ffd23f}
.a #hint{font-family:var(--display);font-size:18px;paint-order:stroke fill;-webkit-text-stroke:5px var(--ink)}
.a button.big{font-size:22px;color:#fff;background:#ff4d8d;border:4px solid var(--ink);border-radius:18px;padding:10px 26px 12px;box-shadow:0 7px 0 var(--ink);-webkit-text-stroke-width:5px;text-shadow:0 3px 0 var(--ink)}
.a button.big:active{transform:translateY(5px);box-shadow:0 2px 0 var(--ink)}
.a #merge{background:#2ee6a6;font-size:17px;animation:pulseA .8s ease-in-out infinite}.a #merge:active{transform:translateY(5px)}
@keyframes pulseA{50%{transform:scale(1.06)}}
.a #slots{background:var(--ink);border-radius:20px}
.a .slot{background:#3a2470;border-radius:12px}
''')

# ------------------------------------------------------------------ B
THEMES['b'] = dict(
    title='pixbypix 화면 시안 B: 잭팟',
    head='시안 B · 잭팟',
    desc='숫자가 튀고 곱해지고 화면이 흔들림. 오락실 기계가 터지는 느낌.',
    fonts=[('PB', NS % 'Black', 1, 900, 'normal'), ('PBb', NS % 'Bold', 1, 700, 'normal'), ('PBn', INT % 'BlackItalic', 0, 900, 'italic')],
    theme=dict(rockR=124, gemR=92, shake=26, burstN=110, shapes=['sq', 'sq', 'coin', 'sq'], confetti=['#ffe14a', '#ff3d6e', '#35f0c0', '#ffffff'],
               ownCol=.5, grav=.6, fade=1.15, psize=.9, dust='#8f86b8', neutral='#ffe14a', pOutline=None, twinkle='sq',
               rock=dict(base='#40385c', dark='#221c38', light='#6f6496', outline='#000000', ow=4, shadow=None, rim=None),
               rays=dict(n=20, per=6, len=.6, spin=1.1, w=.28, a=.5, blend='lighter', own=True, alt=None),
               over=3.4, popMs=300, glintFrom=1, glintMs=900, reflect=False, reflectFade='',
               flashDecay=.8, dimCol='0,0,0', dimA=.75, mult=True,
               snd=dict(base=523, scale=[0, 7, 12, 16, 19, 24], len=.12, gap=.045, wave='square'),
               anim=dict(tier='slam', tierD=.28, name='stamp', nameD=.2, sub='stamp', subD=.18, gap=.18, subGap=.16, ease='cubic-bezier(.2,1.6,.3,1)')),
    css='''
body.b{--display:'PBn','PB',sans-serif;--body:'PBb',sans-serif;--num:'PBn','PB',sans-serif;--text:#f3efff;--bg:#120a1f;
 --t1:#cfc8e6;--t2:#35f0c0;--t3:#ff3d6e;--t4:#ffe14a;--pip:#2c2344;--pipon:#ffe14a;--focus:#ffe14a;
 --chip:#201735;--chipb:2px solid #3a2e5c;--chipr:0;--chipon:#ffe14a;--chipont:#120a1f}
.b #bg{background:radial-gradient(circle at 50% 36%,#2a1850 0,#120a1f 60%),#120a1f}
.b #bg::before{content:'';position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.07) 1.5px,transparent 1.6px);background-size:22px 22px;transform:translate(var(--sx,0),var(--sy,0))}
.b #bg::after{content:'';position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.22) 0 2px,transparent 2px 4px);pointer-events:none}
.b #head h1{font-family:'PB';font-size:20px}
.b #score{display:block;left:22px;top:86px;transform:none;text-align:left;font-family:var(--num);background:#000;border:3px solid #ffe14a;padding:6px 18px 8px;box-shadow:6px 6px 0 #ff3d6e}
.b #score .lab{display:block;font-family:'PBb';font-size:12px;color:#ffe14a}
.b #score b{font-size:34px;line-height:1;font-variant-numeric:tabular-nums;color:#fff;font-feature-settings:'tnum'}
.b #tier{font-family:'PB';font-size:clamp(40px,7.5vw,78px);line-height:1;color:#120a1f;background:var(--tc);display:block;width:max-content;margin:0 auto;left:50%;right:auto;translate:-50% 0;padding:2px 26px 8px;--rot:-3deg;box-shadow:8px 8px 0 #000}
.b #gname{font-family:'PB';font-size:34px;text-shadow:3px 3px 0 #ff3d6e,6px 6px 0 #000}
.b #main{font-size:20px}.b #main b{font-family:var(--num);font-size:38px;color:#ffe14a;text-shadow:3px 3px 0 #000;margin-left:6px}
.b #subs li{background:#000;border-left:6px solid #35f0c0;font-size:16px;padding:5px 14px;box-shadow:4px 4px 0 rgba(255,61,110,.7)}
.b #subs li i{display:inline-block;width:12px;height:12px;margin-right:8px}
.b #subs li.new{border-left-color:#ffe14a;color:#ffe14a}
.b #mult{font-family:var(--num);font-size:clamp(90px,20vw,220px);color:var(--tc);text-shadow:6px 6px 0 #000;z-index:2;mix-blend-mode:screen}
@keyframes multin{0%{opacity:0;transform:translate(-50%,-50%) scale(4) rotate(-12deg)}18%{opacity:.9;transform:translate(-50%,-50%) scale(1) rotate(-12deg)}30%{transform:translate(-50%,-50%) scale(1.15) rotate(-12deg)}100%{opacity:0;transform:translate(60%,-190%) scale(.5) rotate(8deg)}}
.b .pop{font-size:44px;color:var(--tc,#ffe14a);text-shadow:3px 3px 0 #000}
.b #hint{font-family:'PB';font-size:17px;color:#ffe14a}
.b button.big{font-family:'PB';font-size:20px;color:#120a1f;background:#ffe14a;border:3px solid #000;padding:9px 24px 11px;box-shadow:6px 6px 0 #ff3d6e}
.b button.big:active{box-shadow:1px 1px 0 #ff3d6e;translate:5px 5px}
.b #merge{background:#35f0c0;font-size:16px;animation:blinkB .5s steps(2) infinite}
@keyframes blinkB{50%{background:#ffe14a}}
.b #slots{background:#000;border:3px solid #3a2e5c}
.b .slot{background:#1b1330;outline:1px solid #2c2344}
''')

# ------------------------------------------------------------------ C
THEMES['c'] = dict(
    title='pixbypix 화면 시안 C: 보석 가게',
    head='시안 C · 보석 가게',
    desc='어두운 진열장에 보석만 빛남. 천천히, 조용하게, 비싸 보이게.',
    fonts=[('PC', NSE % 'SemiBold', 1, 600, 'normal'), ('PCl', NSE % 'Light', 1, 300, 'normal'), ('PCb', NS % 'DemiLight', 1, 400, 'normal')],
    theme=dict(rockR=122, gemR=104, shake=7, burstN=46, shapes=['dot', 'dot', 'glint'], confetti=['#ffffff', '#f5e3b3', '#d9b56a'],
               ownCol=.55, grav=.05, fade=.55, psize=.9, dust='#6b6470', neutral='#f5e3b3', pOutline=None, twinkle='glint',
               rock=dict(base='#2b2731', dark='#141217', light='#4d4756', outline='#000', ow=0, shadow='rgba(0,0,0,.6)', rim='rgba(217,181,106,.45)'),
               rays=dict(n=9, per=2, len=.8, spin=.06, w=.12, a=.17, blend='lighter', own=True, alt=None),
               over=.6, popMs=900, glintFrom=0, glintMs=2600, reflect=True, reflectFade='rgba(8,6,10,1)',
               flashDecay=.93, dimCol='0,0,0', dimA=.6, mult=False,
               snd=dict(base=659, scale=[0, 7, 12, 14, 19, 24], len=1.4, gap=.16, wave='sine'),
               anim=dict(tier='fadein', tierD=.9, name='softin', nameD=.7, sub='softin', subD=.6, gap=.5, subGap=.4, ease='cubic-bezier(.2,.7,.2,1)')),
    css='''
body.c{--display:'PC',serif;--body:'PCb',sans-serif;--num:'PC',serif;--text:#efe9dc;--gold:#d9b56a;--bg:#08060a;
 --t1:#bdb6a6;--t2:#9fd4ff;--t3:#d9a8ff;--t4:#f3d488;--pip:#2a2530;--pipon:#d9b56a;--focus:#d9b56a;
 --chip:transparent;--chipb:1px solid rgba(217,181,106,.35);--chipr:2px;--chipon:#d9b56a;--chipont:#08060a}
.c #bg{background:radial-gradient(ellipse 60% 55% at 50% 30%,#241c2b 0,#0d0a11 55%,#08060a 100%)}
.c #bg::before{content:'';position:absolute;left:50%;top:0;width:min(70vw,640px);height:70%;transform:translateX(-50%);background:linear-gradient(180deg,rgba(255,236,190,.10),rgba(255,236,190,0) 85%);clip-path:polygon(38% 0,62% 0,100% 100%,0 100%)}
.c #bg::after{content:'';position:absolute;left:0;right:0;top:calc(36% + min(18vh,132px));height:1px;background:linear-gradient(90deg,transparent,rgba(217,181,106,.5) 30%,rgba(217,181,106,.5) 70%,transparent)}
.c #head h1{font-size:20px;font-weight:600;color:var(--gold)}.c #head p{font-family:'PCl';font-size:14px}
.c #tier{font-family:'PCl';font-size:20px;color:var(--tc);letter-spacing:.12em;bottom:calc(min(21vh,150px) + 8px)}
.c #tier::after{content:'';display:block;width:56px;height:1px;background:var(--tc);margin:12px auto 0;opacity:.7}
.c #gname{font-family:var(--display);font-size:46px;line-height:1.15;top:min(20vh,146px);background:linear-gradient(180deg,#fff,var(--tc));-webkit-background-clip:text;background-clip:text;color:transparent}
.c #main{font-family:'PCl';font-size:19px;top:calc(min(20vh,146px) + 62px)}.c #main b{font-family:var(--display);font-size:24px;color:var(--gold);margin-left:6px}
.c #subs{top:calc(min(20vh,146px) + 100px)}
.c #subs li{font-family:'PCl';font-size:15px;padding:3px 0;border-bottom:1px solid rgba(217,181,106,.25)}
.c #subs li i{display:inline-block;width:8px;height:8px;transform:rotate(45deg);margin-right:10px;vertical-align:1px}
.c #subs li.new{color:var(--gold)}
.c #hint{font-family:'PCl';font-size:15px;color:#bdb6a6;}
.c #pips i{width:8px;height:8px;transform:rotate(45deg);border-radius:0}.c #pips i.on{transform:rotate(45deg) scale(1.3)}
.c button.big{font-family:'PC';font-size:17px;color:var(--gold);background:rgba(8,6,10,.6);border:1px solid var(--gold);padding:10px 30px;transition:background .3s,color .3s}
.c button.big:hover{background:var(--gold);color:#08060a}
.c #merge{font-size:15px;box-shadow:0 0 24px rgba(217,181,106,.35)}
.c #slots{border-top:1px solid rgba(217,181,106,.35);border-bottom:1px solid rgba(217,181,106,.35);padding:10px 4px}
.c .slot{background:radial-gradient(circle,rgba(255,255,255,.05),transparent 70%)}
.c .slot.match{animation:glowC 1.6s ease-in-out infinite}
@keyframes glowC{50%{filter:drop-shadow(0 0 10px #f3d488) brightness(1.3)}}
''')


import copy
def variant(key, title, head, desc, th, css_extra, imp):
    a = THEMES['a']; t = copy.deepcopy(a['theme'])
    for k, v in th.items():
        if isinstance(v, dict): t[k].update(v)
        else: t[k] = v
    css = re.sub(r'\.a(?=[ {])', '.' + key, a['css']) + css_extra.replace('.K', '.' + key)
    THEMES[key] = dict(title=title, head=head, desc=desc, fonts=a['fonts'], theme=t, css=css, imp=imp)

OUT4 = 'filter:drop-shadow(3px 0 0 #fff) drop-shadow(-3px 0 0 #fff) drop-shadow(0 3px 0 #fff) drop-shadow(0 -3px 0 #fff) drop-shadow(0 9px 0 rgba(27,16,53,.55))'

variant('a2', 'pixbypix 화면 시안 A2: 젤리 글씨', '시안 A2 · 젤리 글씨', '둥글고 통통한 글씨에 윤기, 이중 외곽선, 무지개 빛살. 글자가 하나씩 통통 튐.',
        dict(letters=True, shock=True, cannons=True, burstN=110, shake=18,
             confetti=['#ffd23f', '#ff4d8d', '#2ee6a6', '#4cc9ff', '#ffffff', '#b37bff', '#ff8a1f'],
             rays=dict(n=14, per=2, a=.6, cols=['#ff4d8d', '#ffd23f', '#2ee6a6', '#4cc9ff', '#b37bff', '#ff8a1f', '#ffffff'], colsFrom=2, spin=.5),
             anim=dict(tier='softin', tierD=.01)),
        '''
body.K{--display:'Bagel Fat One','PA',sans-serif;--num:'Bagel Fat One','PA',sans-serif;--bg:#7a2ff0}
.K #bg{background:repeating-conic-gradient(from 0deg at 50% 36%,rgba(255,255,255,.10) 0 6deg,rgba(255,255,255,0) 6deg 12deg),linear-gradient(160deg,#ff4d9d 0%,#8a3df5 45%,#2b6bff 100%)}
.K #bg::before{content:'';position:absolute;inset:0;background-image:radial-gradient(circle,rgba(255,255,255,.35) 0 3px,transparent 4px),radial-gradient(circle,rgba(255,210,63,.5) 0 5px,transparent 6px),radial-gradient(circle,rgba(46,230,166,.45) 0 4px,transparent 5px);background-size:190px 170px,260px 230px,310px 270px;background-position:20px 30px,120px 90px,60px 160px;animation:driftK 14s linear infinite}
@keyframes driftK{to{background-position:20px -140px,120px -140px,60px -110px}}
.K #tier{font-size:clamp(48px,8.5vw,92px);bottom:min(15.5vh,112px);white-space:nowrap;--rot:-4deg;-webkit-text-stroke:0;text-shadow:none;transform:rotate(-4deg);OUT4}
.K #tier span{display:inline-block;position:relative;color:var(--ink);-webkit-text-stroke:12px var(--ink);paint-order:stroke fill;animation:popK .5s cubic-bezier(.2,1.7,.4,1) both,hopK 1.1s ease-in-out infinite;animation-delay:calc(var(--i)*.07s + .1s),calc(var(--i)*.09s + .7s)}
.K #tier span.sp{width:.3em;-webkit-text-stroke:0}
.K #tier.long{font-size:clamp(34px,5.6vw,62px)}
.K #tier span::after,.K #gname::after,.K #main b::after{content:attr(data-t);position:absolute;left:0;top:0;-webkit-text-stroke:0;text-shadow:none;background:linear-gradient(180deg,#fff 0 24%,color-mix(in srgb,var(--tc,#ffd23f) 60%,#fff) 24% 52%,var(--tc,#ffd23f) 52% 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
@keyframes popK{0%{transform:scale(0) translateY(40px);opacity:0}100%{transform:scale(1);opacity:1}}
@keyframes hopK{0%,60%,100%{translate:0 0}30%{translate:0 -14px}}
.K #gname{font-size:46px;width:max-content;left:50%;right:auto;translate:-50% 0;color:var(--ink);-webkit-text-stroke:10px var(--ink);text-shadow:none;--tc:#fff;filter:drop-shadow(0 6px 0 rgba(27,16,53,.6))}
.K #gname::after{background:linear-gradient(180deg,#fff 0 55%,#ffe9a8 55% 100%);-webkit-background-clip:text;background-clip:text}
.K #main{font-size:22px;top:calc(min(17vh,124px) + 54px)}
.K #main b{position:relative;display:inline-block;font-size:36px;color:var(--ink);-webkit-text-stroke:8px var(--ink);text-shadow:none;--tc:#ffb800;filter:drop-shadow(0 4px 0 rgba(27,16,53,.6))}
.K #subs{top:calc(min(17vh,124px) + 102px)}
.K #subs li{font-size:16px;margin:3px auto;padding:4px 14px 4px 10px;border-width:4px;box-shadow:0 4px 0 var(--ink),0 0 0 3px rgba(255,255,255,.35)}
.K #subs li:nth-child(2){rotate:1.5deg}.K #subs li:nth-child(odd){rotate:-1.5deg}
.K button.big{font-size:24px;background:linear-gradient(180deg,#ff7fb0 0 48%,#ff3d86 48% 100%);border-radius:22px}
.K #merge{background:linear-gradient(180deg,#7ff5cf 0 48%,#17d89a 48% 100%);font-size:18px}
.K #head h1{font-size:26px}.K #hint{font-size:20px}
'''.replace('OUT4', OUT4),
        "@import url('https://fonts.googleapis.com/css2?family=Bagel+Fat+One&display=block');")

EXTR = ','.join(f'{i}px {i}px 0 var(--ink)' for i in range(1, 11))
variant('a3', 'pixbypix 화면 시안 A3: 만화 효과음', '시안 A3 · 만화 효과음', '기울어진 굵은 글씨에 입체 그림자, 뒤에 터지는 톱니 딱지, 망점 배경. 만화책 효과음 느낌.',
        dict(shock=True, cannons=True, burstN=120, shake=22, shapes=['rect', 'star', 'star', 'dot'],
             confetti=['#ffe600', '#ff2e88', '#19e3ff', '#ffffff'], pOutline='#0b0f3a', dust='#cfe4ff', over=3.2, popMs=340,
             rock=dict(base='#7f93d8', dark='#3f4f9a', light='#c8d6ff', outline='#0b0f3a', shadow='rgba(11,15,58,.4)'),
             rays=dict(n=16, per=4, a=.7, w=.42, alt='#ffe600', spin=.8),
             anim=dict(tier='slam', tierD=.32, name='stamp', nameD=.22, sub='stamp', subD=.2, gap=.2, subGap=.17)),
        '''
body.K{--display:'Black Han Sans','PA',sans-serif;--num:'Black Han Sans','PA',sans-serif;--ink:#0b0f3a;--bg:#1746ff;--t1:#ffffff;--t2:#19e3ff;--t3:#ff7ad1;--t4:#ffe600;--pipon:#ffe600;--chipon:#ffe600;--chipont:#0b0f3a}
.K #bg{background:radial-gradient(circle,rgba(255,255,255,.16) 0 3.2px,transparent 3.6px) 0 0/18px 18px,radial-gradient(ellipse at 50% 36%,#3f7bff 0,#1746ff 40%,#0a1a8a 100%)}
.K #bg::after{background:repeating-linear-gradient(115deg,rgba(255,255,255,.07) 0 3px,transparent 3px 46px),radial-gradient(ellipse at 50% 36%,transparent 30%,rgba(5,8,40,.6) 100%)}
.K #tier{font-size:clamp(50px,9vw,96px);bottom:min(16vh,116px);white-space:nowrap;--rot:-6deg;color:var(--tc);-webkit-text-stroke:10px var(--ink);letter-spacing:.02em;text-shadow:EXTR,16px 16px 0 #ff2e88;width:max-content;left:50%;right:auto;translate:-50% 0;padding:0 .35em}
.K #tier::before{content:'';position:absolute;inset:-34% -8%;z-index:-1;background:#ff2e88;clip-path:polygon(50% 0,58% 14%,71% 3%,74% 18%,90% 10%,87% 27%,100% 30%,91% 43%,100% 57%,89% 64%,95% 82%,80% 80%,77% 97%,64% 86%,54% 100%,45% 87%,31% 98%,28% 82%,11% 88%,15% 70%,0 66%,10% 52%,0 38%,13% 31%,7% 13%,24% 19%,30% 3%,42% 14%);filter:drop-shadow(0 0 0 var(--ink))}
.K #tier.long{font-size:clamp(34px,5.6vw,60px)}
.K #tier.t4::before{background:#ff2e88}.K #tier.t3::before{background:#6b2bff}.K #tier.t2::before{background:#0b0f3a}.K #tier.t1::before{background:#0b0f3a}
.K #gname{font-size:50px;transform:skewX(-8deg);-webkit-text-stroke:9px var(--ink);text-shadow:5px 5px 0 var(--ink),9px 9px 0 #19e3ff}
.K #main{font-size:22px;top:calc(min(17vh,124px) + 56px)}
.K #main .st{border-radius:0;transform:skewX(-10deg);display:inline-block;background:var(--ink)}
.K #main b{font-size:40px;color:#ffe600;-webkit-text-stroke:8px var(--ink);text-shadow:4px 4px 0 var(--ink),7px 7px 0 #ff2e88;display:inline-block;transform:skewX(-8deg)}
.K #subs{top:calc(min(17vh,124px) + 106px)}
.K #subs li{border-radius:0;background:#ffe600;transform:skewX(-10deg);font-size:16px;margin:5px auto;padding:3px 14px 3px 10px;border-width:4px;box-shadow:5px 5px 0 var(--ink);position:relative;left:-12px}
.K #subs li:nth-child(even){background:#fff;left:12px}
.K #subs li.new{background:#19e3ff}
.K button.big{font-size:24px;border-radius:0;background:#ff2e88;transform:skewX(-8deg);box-shadow:7px 7px 0 var(--ink);padding:8px 28px 10px}
.K button.big:active{transform:skewX(-8deg) translate(5px,5px);box-shadow:2px 2px 0 var(--ink)}
.K #merge{background:#ffe600;color:var(--ink);-webkit-text-stroke:0;text-shadow:none;font-size:18px}
.K #slots{border-radius:0;transform:skewX(-4deg);box-shadow:8px 8px 0 #ff2e88}.K .slot{border-radius:0;background:#16207a}
.K #head h1{font-size:26px;transform:skewX(-8deg);transform-origin:left}.K #hint{font-size:21px}
'''.replace('EXTR', EXTR),
        "@import url('https://fonts.googleapis.com/css2?family=Black+Han+Sans&display=block');")

THEMES['a2-chest'] = copy.deepcopy(THEMES['a2'])
THEMES['a2-chest'].update(title='pixbypix 화면 시안 A2: 상자 열기', head='시안 A2 · 상자 열기', desc='등급별 상자(녹색, 파랑, 보라, 황금)를 열면 보석이 여러 개 튀어나오고, 가장 좋은 것이 마지막에 크게 나옴.')
THEMES['a2-chest']['theme']['chest'] = True
THEMES['a2-chest']['css'] = THEMES['a2-chest']['css'].replace('.a2', '.a2c')
THEMES['a2-chest']['cls'] = 'a2c'
THEMES['a2-legend'] = copy.deepcopy(THEMES['a2-chest'])
THEMES['a2-legend'].update(title='pixbypix 화면 시안 A2: 전설 상자', head='시안 A2 · 전설 상자', desc='Leonardo로 그린 황금·보라 상자에 코드로 등장, 빛살, 후광을 얹음. 파랑·녹색은 아직 임시 그림.')
THEMES['a2-legend']['theme']['chestImg'] = True
THEMES['a2-legend']['css'] += '.a2c #hint{top:calc(36% + min(30vh,216px))}'
def chest_uri():
    out = {}
    for tier, name in ((3, 'gold'), (2, 'purple'), (1, 'blue'), (0, 'green')):
        if not os.path.exists(f'/home/claude/chest/final/{name}.json'): continue
        d = json.load(open(f'/home/claude/chest/final/{name}.json'))
        for k in ('closed', 'open'):
            im = Image.open(f'/home/claude/chest/final/{name}_{k}.png').convert('RGBA'); im = im.resize((720, int(720 * im.size[1] / im.size[0])), Image.LANCZOS)
            b = io.BytesIO(); im.save(b, 'WEBP', quality=88, method=6); d[k] = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
        out[str(tier)] = d
    return out

def build():
    tpl = open(os.path.join(HERE, 'tpl.html'), encoding='utf-8').read()
    G = json.dumps(gems(), ensure_ascii=False)
    for key, t in THEMES.items():
        html = (tpl.replace('__TITLE__', t['title']).replace('__HEAD__', t['head']).replace('__DESC__', t['desc'])
                .replace('__KEY__', t.get('cls', key)).replace('__CSS__', t['css']).replace('__THEME__', json.dumps(t['theme'], ensure_ascii=False)))
        text = re.sub(r'data:[^"\']+', '', html)
        chars = ''.join(sorted(set(text + '0123456789+-×%.,·?!:()/ ' + ''.join(NAMES) + 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz')))
        faces = '\n'.join(font_face(f, p, n, chars, w, s) for f, p, n, w, s in t['fonts'])
        html = html.replace('__FONTS__', faces).replace('__GEMS__', G).replace('__IMPORT__', t.get('imp', '')).replace('__CHEST__', json.dumps(chest_uri() if t['theme'].get('chestImg') else {}))
        out = f'/home/claude/uxopts/pixbypix-ui-{key}.html'
        open(out, 'w', encoding='utf-8').write(html)
        print(out, len(html) // 1024, 'KB')


if __name__ == '__main__':
    build()
