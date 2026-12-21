#!/usr/bin/env python3
# Genera index.html del Reel "El premio más grande" (Foco Dorado). Uso: python3 gen.py
import json, random, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open('palabras.json'))
DUR = 57.6
T = [0, 4.0, 8.2, 13.2, 24.4, 28.4, 36.6, 49.2, DUR]
CTA = 54.3
GOLD, VIO, INK = '#F5D76E', '#9B8CFF', '#05030C'

def person(x, y, s, pid, col=VIO):
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{pid}"><g id="{pid}i">'
            f'<path d="M-22 0 L-18 -110 Q0 -128 18 -110 L22 0Z M-30 -105 Q-40 -150 -2 -170 Q30 -165 28 -120Z" fill="{INK}"/>'
            f'<circle cx="0" cy="-190" r="24" fill="{INK}"/>'
            f'<path d="M-24 -190 A24 24 0 0 1 24 -190" fill="none" stroke="{col}" stroke-width="3" filter="url(#gl)"/></g></g></g>')

def stars(cls, n, seed, ymax=900):
    r = random.Random(seed)
    return ''.join(f'<circle class="{cls}" cx="{r.randint(20,1060)}" cy="{r.randint(60,ymax)}" r="{r.choice([1.5,2.1,2.7])}" fill="#fff" opacity=".6"/>' for _ in range(n))

BG = '<rect x="-200" y="-200" width="1480" height="2320" fill="url(#bgN)"/>'

def ground(y, lit_x=None, lit_rx=380, gid=''):
    s = f'<path d="M-200 {y} H1280 V2300 H-200Z" fill="url(#grG)"/>'
    if lit_x is not None:
        s += f'<ellipse {gid} cx="{lit_x}" cy="{y+14}" rx="{lit_rx}" ry="60" fill="url(#haloG)"/>'
    s += f'<path d="M-200 {y} H1280" stroke="{VIO}" stroke-width="3" opacity=".5" filter="url(#gl)"/>'
    return s

def fg(gid, crowd=False):
    s = f'<g id="{gid}">'
    if crowd:
        for x, r in [(90, 78), (330, 70), (560, 84), (800, 72), (1010, 80)]:
            s += f'<circle cx="{x}" cy="{1690-r//3}" r="{r}" fill="#0B0816"/><path d="M{x-150} 2300 V{1790} Q{x} {1700} {x+150} {1790} V2300Z" fill="#0B0816"/>'
    else:
        s += '<path d="M-200 1720 Q80 1610 240 1690 Q380 1750 520 1700 Q700 1630 860 1710 Q980 1760 1280 1650 V2300 H-200Z" fill="#05030C"/>'
        for x in (60, 310, 470, 760, 990):
            s += f'<path d="M{x} 1720 q-26 -70 -40 -120 M{x+8} 1720 q0 -80 6 -140 M{x+16} 1720 q28 -66 46 -108" stroke="#05030C" stroke-width="9" fill="none" stroke-linecap="round"/>'
    return s + '</g>'

def target(x, y, r, tid, leg):
    return (f'<g transform="translate({x} {y})"><path d="M0 0 L-{r*.7:.0f} {leg} M0 0 L{r*.7:.0f} {leg}" stroke="#07050F" stroke-width="14" stroke-linecap="round"/>'
            f'<g id="{tid}"><circle r="{r}" fill="#0B0816" stroke="{VIO}" stroke-width="5" filter="url(#gl)"/>'
            f'<circle r="{r*.66:.0f}" fill="#140D30" stroke="{VIO}" stroke-width="4" opacity=".8"/>'
            f'<circle r="{r*.34:.0f}" fill="#1B0E45" stroke="{GOLD}" stroke-width="4"/><circle r="8" fill="{GOLD}"/></g></g>')

def ball(bid, r=16):
    return f'<circle id="{bid}" cx="0" cy="0" r="{r}" fill="#FFF1B8" stroke="{GOLD}" stroke-width="3" opacity="0" filter="url(#gl)"/>'

def pile(cx, base, heights, cls, rx=30, ry=10, dy=15):
    out = []
    n = len(heights)
    for j in range(max(heights)):
        for i, h in enumerate(heights):
            if j < h:
                x = cx + (i - (n - 1) / 2) * rx * 1.9
                out.append(f'<ellipse class="{cls}" cx="{x:.0f}" cy="{base - ry - j*dy}" rx="{rx}" ry="{ry}" fill="url(#coinG)" stroke="#7A5A12" stroke-width="2"/>')
    return ''.join(out)

def slab(cx, y, w):
    return f'<path d="M{cx-w/2:.0f} {y} H{cx+w/2:.0f} L{cx+w/2-22:.0f} {y+34} H{cx-w/2+22:.0f}Z" fill="#0B0816" stroke="{VIO}" stroke-width="3"/>'

def xmark(x, y, cid):
    return f'<path class="{cid}" pathLength="1" stroke-dasharray="1" d="M{x-24} {y-24} L{x+24} {y+24} M{x+24} {y-24} L{x-24} {y+24}" stroke="{VIO}" stroke-width="10" fill="none" stroke-linecap="round" filter="url(#gl)"/>'

def rays(rid, n=12, r0=90, r1=520):
    import math
    s = f'<g id="{rid}">'
    for k in range(n):
        a = 2 * math.pi * k / n
        b = a + 0.09
        s += f'<path d="M{r0*math.cos(a):.0f} {r0*math.sin(a):.0f} L{r1*math.cos(a-.05):.0f} {r1*math.sin(a-.05):.0f} L{r1*math.cos(b):.0f} {r1*math.sin(b):.0f}Z" fill="{GOLD}" opacity=".16"/>'
    return s + '</g>'

def palm(x, y, s, pid):
    fr = ''.join(f'<path d="M0 0 Q{dx} {dy} {ex} {ey}" stroke="#05030C" stroke-width="12" fill="none" stroke-linecap="round"/>'
                 for dx, dy, ex, ey in [(-70, -60, -170, -10), (-60, -100, -150, -90), (60, -110, 150, -80), (80, -50, 180, 0), (0, -90, 10, -150)])
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{pid}"><path d="M0 0 Q-26 -200 14 -420" stroke="#05030C" stroke-width="20" fill="none" stroke-linecap="round"/>'
            f'<g transform="translate(14 -420)">{fr}</g></g></g>')

def hut(x, y, s, wid):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-85" y="-120" width="170" height="120" fill="#07050F"/>'
            f'<path d="M-125 -112 L0 -230 L125 -112Z" fill="#07050F" stroke="{VIO}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M-100 -130 L0 -222 L100 -130" fill="none" stroke="#1B0E45" stroke-width="4"/>'
            f'<rect x="-18" y="-70" width="36" height="70" fill="#120A2E"/><rect id="{wid}" x="38" y="-84" width="28" height="30" rx="3" fill="{GOLD}" filter="url(#gl)"/></g>')

S = []
# ---------- S1 gancho: lanza y falla ----------
S.append(f'''<svg viewBox="0 0 1080 1920">{BG}{stars("st1",12,1)}
<path d="M-200 1180 C120 1090 380 1160 600 1120 C800 1085 960 1140 1280 1100 V2300 H-200Z" fill="#0B0720"/>
<path d="M800 -20 V210" stroke="{INK}" stroke-width="6"/><path d="M735 210 H865 L895 268 H705Z" fill="{INK}" stroke="{GOLD}" stroke-width="2"/>
<g id="s1beam"><path d="M715 268 H885 L1120 1262 H480Z" fill="url(#spotG)" opacity=".8"/><ellipse cx="800" cy="1272" rx="340" ry="62" fill="url(#haloG)"/><circle cx="800" cy="980" r="330" fill="url(#haloG)"/></g>
{ground(1262)}
{target(800,980,95,"s1tg",282)}
{ball("s1b1")}{ball("s1b2")}{ball("s1b3")}
{person(250,1262,1.6,"s1man",GOLD)}
{fg("s1fg",True)}</svg>''')
# ---------- S2 aldea rural de la India ----------
S.append(f'''<svg viewBox="0 0 1080 1920">{BG}{stars("st2",10,2,700)}
<rect x="-200" y="900" width="1480" height="380" fill="url(#horG)"/>
<g id="s2sun"><circle cx="800" cy="1120" r="560" fill="url(#haloG)"/><circle cx="800" cy="1120" r="300" fill="url(#haloG)"/><circle cx="800" cy="1120" r="120" fill="url(#sunG)" filter="url(#gl)"/></g>
<g id="s2hills"><path d="M-200 1150 C60 1040 260 1120 460 1070 C660 1020 860 1110 1280 1040 V1400 H-200Z" fill="#150B38"/><path d="M-200 1150 C60 1040 260 1120 460 1070 C660 1020 860 1110 1280 1040" fill="none" stroke="{VIO}" stroke-width="2" opacity=".5"/></g>
{hut(400,1226,.55,"s2w0")}{palm(60,1250,.75,"s2p0")}
{ground(1262,800,520)}
{palm(1010,1268,1.05,"s2p1")}{hut(660,1264,1.0,"s2w1")}{hut(900,1264,.82,"s2w2")}
{person(770,1266,.9,"s2v1")}{person(545,1270,.95,"s2v2")}
{person(-90,1282,1.5,"s2ari",GOLD)}
{palm(1120,1420,1.5,"s2p2")}{fg("s2fg")}</svg>
<div id="s2tag" class="tag">DAN ARIELY · ECONOMISTA</div><div id="s2sub" class="sub">INDIA RURAL</div>''')
# ---------- S3 los juegos ----------
cards = ''
for r_ in range(2):
    for c_ in range(3):
        cx, cy = 200 + (c_ - 1) * 74, 760 + r_ * 96
        k = r_ * 3 + c_
        cards += (f'<g transform="translate({cx} {cy})"><g id="s3c{k}"><rect x="-31" y="-42" width="62" height="84" rx="8" fill="#140D30" stroke="{VIO}" stroke-width="3"/>'
                  f'<g id="s3cf{k}" opacity="0"><rect x="-31" y="-42" width="62" height="84" rx="8" fill="#1B0E45" stroke="{GOLD}" stroke-width="4" filter="url(#gl)"/><circle r="15" fill="{GOLD}"/></g></g></g>')
blocks = ''.join(f'<g transform="translate({880+dx} {876-k*46})"><g id="s3k{k}"><rect x="-38" y="-44" width="76" height="44" rx="5" fill="#0B0816" stroke="{GOLD if k==3 else VIO}" stroke-width="3"/></g></g>' for k, dx in enumerate([0, 5, -4, 3]))
table = lambda x: f'<path d="M{x-130} 880 H{x+130} V898 H{x-130}Z M{x-100} 898 V1030 M{x+100} 898 V1030" fill="#07050F" stroke="#07050F" stroke-width="12"/><path d="M{x-130} 878 H{x+130}" stroke="{VIO}" stroke-width="3" opacity=".7"/>'
S.append(f'''<svg viewBox="0 0 1080 1920">{BG}{stars("st3",8,3,560)}
<path d="M540 -20 V250" stroke="{INK}" stroke-width="6"/><path d="M490 250 H590 L625 330 H455Z" fill="{INK}" stroke="{GOLD}" stroke-width="2"/><circle id="s3bulb" cx="540" cy="338" r="22" fill="#FFF1B8" filter="url(#gl)"/>
<g id="s3beam"><path d="M455 330 H625 L1130 1262 H-50Z" fill="url(#spotG)" opacity=".6"/><ellipse cx="540" cy="1272" rx="560" ry="66" fill="url(#haloG)"/><circle cx="540" cy="420" r="260" fill="url(#haloG)"/></g>
{ground(1262)}
<g id="s3g1">{table(200)}{cards}</g>
<g id="s3g2">{target(540,790,88,"s3tg",240)}</g>
<g id="s3g3">{table(880)}{blocks}</g>
{ball("s3ball",13)}
{person(110,1262,1.05,"s3a")}{person(292,1262,1.05,"s3b")}{person(440,1262,1.05,"s3c")}{person(640,1262,1.05,"s3d")}{person(790,1262,1.05,"s3e")}{person(972,1262,1.05,"s3f")}
{person(540,1330,1.3,"s3ari",GOLD)}
{fg("s3fg",True)}</svg>
<div id="s3l1" class="lab" style="left:20px;width:360px">MEMORIA</div><div id="s3l2" class="lab" style="left:360px;width:360px">PUNTERÍA</div><div id="s3l3" class="lab" style="left:700px;width:360px">CONCENTRACIÓN</div>''')
# ---------- S4 tres premios ----------
HUGE = [8, 12, 16, 19, 16, 12, 8]
spark = ''.join(f'<path class="s4sp" transform="translate({x} {y})" d="M0 -22 L6 -6 L22 0 L6 6 L0 22 L-6 6 L-22 0 L-6 -6Z" fill="#FFF1B8" filter="url(#gl)"/>' for x, y in [(650, 800), (790, 660), (930, 790), (720, 720), (880, 700), (1000, 900), (590, 910)])
S.append(f'''<svg viewBox="0 0 1080 1920">{BG}{stars("st4",10,4,640)}
<path d="M-200 1210 C120 1130 380 1190 600 1150 C800 1115 960 1170 1280 1130 V2300 H-200Z" fill="#0B0720"/>
<g id="s4halo"><circle cx="790" cy="830" r="620" fill="url(#haloG)"/><circle cx="790" cy="830" r="380" fill="url(#haloG)"/></g>
<g id="s4h1"><circle cx="150" cy="950" r="120" fill="url(#haloG)"/></g><g id="s4h2"><circle cx="420" cy="930" r="190" fill="url(#haloG)"/></g>
{ground(1300,790,330,'id="s4lit"')}
<g id="s4sl1">{slab(150,980,170)}</g><g id="s4sl2">{slab(420,980,250)}</g><g id="s4sl3">{slab(790,980,480)}</g>
{pile(150,980,[3],"cnA")}{pile(420,980,[4,6,4],"cnB")}{pile(790,980,HUGE,"cnC")}
{spark}
{person(105,1300,.85,"s4a1")}{person(195,1300,.85,"s4a2")}{person(370,1300,.85,"s4b1")}{person(470,1300,.85,"s4b2")}
{person(690,1300,.85,"s4c1",GOLD)}{person(790,1300,.85,"s4c2",GOLD)}{person(890,1300,.85,"s4c3",GOLD)}
{fg("s4fg")}</svg>
<div id="s4l1" class="lab" style="left:50px;width:200px;top:1030px">PEQUEÑO</div><div id="s4l2" class="lab" style="left:270px;width:300px;top:1030px">MEDIANO</div><div id="s4l3" class="lab" style="left:650px;width:280px;top:1024px;font-size:44px;color:{GOLD}">ENORME</div>
<div id="s4t" class="top2"><span class="n5">5 MESES</span><br/>DE SALARIO</div><div id="s4q" class="q">?</div>''')
# ---------- S5 los del premio enorme fallan ----------
S.append(f'''<svg viewBox="0 0 1080 1920">{BG}{stars("st5",8,5,420)}
<path d="M-200 1170 C120 1090 380 1150 600 1110 C800 1075 960 1130 1280 1090 V2300 H-200Z" fill="#0B0720"/>
<g id="s5halo"><circle cx="540" cy="560" r="640" fill="url(#haloG)"/><circle cx="540" cy="560" r="340" fill="url(#haloG)"/></g>
<g id="s5pile">{slab(540,660,430)}{pile(540,660,[6,9,12,14,12,9,6],"cnD",27,9,14)}</g>
{ground(1262,520,520)}
{person(985,1262,.9,"s5o1")}{person(70,1262,.9,"s5o2")}
{target(800,1010,82,"s5tg",252)}
{xmark(690,830,"s5x1")}{xmark(800,830,"s5x2")}{xmark(910,830,"s5x3")}
{ball("s5b1")}{ball("s5b2")}{ball("s5b3")}
{person(250,1262,1.7,"s5man",GOLD)}
{fg("s5fg")}</svg>''')
# ---------- S6 la mente deja de fluir, vigila, presión ----------
flow = ''.join(f'<path class="s6fl" d="M-300 {y} Q-165 {y-70} -30 {y} T240 {y} T510 {y} T780 {y} T1050 {y} T1320 {y}" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-dasharray="90 50" filter="url(#gl)"/>' for y in (500, 590, 680))
eyes = ''.join(f'<g transform="translate({x} {y}) scale({s})"><g class="s6eye"><path d="M-80 0 Q0 -58 80 0 Q0 58 -80 0Z" fill="#0B0816" stroke="{VIO}" stroke-width="4" filter="url(#gl)"/><g class="s6ir"><circle r="23" fill="{VIO}"/><circle r="10" fill="{INK}"/></g></g></g>'
               for x, y, s in [(190, 470, 1.1), (890, 470, 1.1), (150, 800, .9), (930, 800, .9), (540, 340, 1.3), (330, 300, .7), (760, 290, .7)])
S.append(f'''<svg viewBox="0 0 1080 1920">{BG}{stars("st6",8,6,420)}
<path d="M-200 1190 C120 1110 380 1170 600 1130 C800 1095 960 1150 1280 1110 V2300 H-200Z" fill="#0B0720"/>
<g id="s6halo"><circle cx="540" cy="700" r="560" fill="url(#haloG)"/><circle cx="540" cy="640" r="250" fill="url(#haloG)"/></g>
<g id="s6flow">{flow}</g>
<g transform="translate(540 610)"><g id="s6orb"><circle r="54" fill="url(#sunG)" filter="url(#gl)"/></g></g>
{eyes}
{ground(1262,540,400,'id="s6lit"')}
{person(540,1262,2.0,"s6man",GOLD)}
<g id="s6wl"><rect x="-520" y="250" width="520" height="1060" fill="#07050F" stroke="{VIO}" stroke-width="5" filter="url(#gl)"/><path d="M-60 330 V1230 M-130 330 V1230" stroke="#150B38" stroke-width="6"/></g>
<g id="s6wr"><rect x="1080" y="250" width="520" height="1060" fill="#07050F" stroke="{VIO}" stroke-width="5" filter="url(#gl)"/><path d="M1140 330 V1230 M1210 330 V1230" stroke="#150B38" stroke-width="6"/></g>
{fg("s6fg")}</svg>''')
# ---------- S7 la mano aprieta y luego se abre ----------
fingers = ''.join(f'<g transform="translate({x} -120)"><g id="s7f{k}"><rect x="-37" y="-{h}" width="74" height="{h}" rx="37" fill="#07050F" stroke="{GOLD}" stroke-width="4"/></g></g>' for k, (x, h) in enumerate([(-126, 290), (-42, 340), (42, 320), (126, 250)]))
S.append(f'''<svg viewBox="0 0 1080 1920">{BG}{stars("st7",12,7,520)}
<path d="M-200 1230 C120 1150 380 1210 600 1170 C800 1135 960 1190 1280 1150 V2300 H-200Z" fill="#0B0720"/>
<g transform="translate(540 930) scale(.95)">
<g transform="translate(0 -150)"><g id="s7orbg"><g id="s7halo"><circle r="560" fill="url(#haloG)"/><circle r="330" fill="url(#haloG)"/></g>{rays("s7rays")}<circle id="s7orb" r="72" fill="url(#sunG)" filter="url(#gl)"/></g></g>
<g id="s7hand"><rect x="-105" y="120" width="210" height="1100" fill="#07050F" stroke="{GOLD}" stroke-width="4"/>
<rect x="-172" y="-150" width="344" height="330" rx="70" fill="#07050F" stroke="{GOLD}" stroke-width="4"/>
{fingers}
<g transform="translate(-150 50)"><g id="s7th"><rect x="-38" y="-225" width="76" height="245" rx="38" fill="#07050F" stroke="{GOLD}" stroke-width="4"/></g></g></g></g>
{ground(1300,540,420,'id="s7lit"')}
{person(905,1300,1.2,"s7man",GOLD)}
<rect id="s7dark" x="-600" y="-500" width="2280" height="2800" fill="url(#closeG)" opacity="0"/>
{fg("s7fg")}</svg>''')
# ---------- S8 en calma acierta + CTA ----------
S.append(f'''<svg viewBox="0 0 1080 1920">{BG}{stars("st8",12,8,700)}
<g transform="translate(540 400)"><g id="s8sun"><circle r="640" fill="url(#haloG)"/><circle r="330" fill="url(#haloG)"/>{rays("s8rays",12,100,600)}<circle r="80" fill="url(#sunG)" filter="url(#gl)"/></g></g>
<path d="M-200 1000 C120 920 380 980 600 940 C800 905 960 960 1280 920 V2300 H-200Z" fill="#0B0720"/>
{ground(1080,540,520)}
{target(810,840,84,"s8tg",240)}
<g fill="none" stroke="{GOLD}" stroke-width="5"><circle id="s8r1" cx="810" cy="840" r="20" opacity="0"/><circle id="s8r2" cx="810" cy="840" r="20" opacity="0"/><circle id="s8r3" cx="810" cy="840" r="20" opacity="0"/></g>
{ball("s8b1")}{ball("s8b2")}{ball("s8b3")}
{person(250,1080,1.5,"s8man",GOLD)}
{fg("s8fg")}</svg>
<div id="s8big" class="big">PRESIÓN</div><div id="s8cmt" class="cmt">Coméntalo y te comparto el video completo</div>''')

scenes_html = ''
for i, body in enumerate(S):
    scenes_html += f'<div id="s{i+1}" class="scene clip" data-start="{T[i]}" data-duration="{round(T[i+1]-T[i],2)}" data-track-index="0" data-track-kind="graphics"><div id="cam{i+1}" class="cam">{body}</div></div>\n'

# ---------- subtítulos ----------
KEY = {'deseas', 'talento', 'ariely', 'india', 'experimento', 'memoria', 'puntería', 'concentración', 'pequeño', 'mediano', 'enorme',
       'salario', 'mejor', 'peor', 'fluir', 'vigilar', 'presión', 'cierra', 'apretar', 'sueltas', 'soltar', 'cinco', 'meses'}
FIX = {'vídeo': 'video'}
words = [dict(w, w=FIX.get(w['w'], w['w'])) for w in W if w['s'] < CTA - 0.1]
chunks, clause = [], []
def flush(cl):
    if not cl: return
    k = -(-len(cl) // 4)
    if k == 2:
        best = max((p for p in range(max(1, len(cl) - 4), min(4, len(cl) - 1) + 1)), key=lambda p: (min(cl[p-1]['e'] - cl[0]['s'], cl[-1]['e'] - cl[p]['s']), -abs(2*p - len(cl))))
        chunks.append(cl[:best]); chunks.append(cl[best:]); return
    base, extra, p = len(cl) // k, len(cl) % k, 0
    for i in range(k):
        n = base + (1 if i < extra else 0)
        chunks.append(cl[p:p + n]); p += n
for w in words:
    clause.append(w)
    if re.search(r'[.,?:;!]$', w['w']):
        flush(clause); clause = []
flush(clause)
caps_html, caps_js = '', ''
for i, c in enumerate(chunks):
    txt = ' '.join(f'<span class="k">{w["w"]}</span>' if re.sub(r'[^\wáéíóúñ]', '', w['w'].lower()) in KEY else w['w'] for w in c)
    a = c[0]['s']
    b = chunks[i + 1][0]['s'] - 0.08 if i + 1 < len(chunks) else CTA - 0.05
    b = min(b, c[-1]['e'] + 0.6)
    caps_html += f'<div id="k{i}" class="cap">{txt}</div>\n'
    caps_js += f'cap("#k{i}",{a:.2f},{b:.2f});\n'

r = random.Random(77)
motes = ''.join(f'<div class="mo" style="left:{r.randint(20,1040)}px;top:{r.randint(300,1500)}px;width:{s}px;height:{s}px"></div>' for s in [r.choice([6, 8, 10, 14, 18, 24]) for _ in range(22)])

JS = r'''
const tl=gsap.timeline({paused:true});
const T=__T__, DUR=__DUR__, CTA=__CTA__;
const cap=(id,a,b)=>{tl.fromTo(id,{opacity:0,y:30,scale:.94},{opacity:1,y:0,scale:1,duration:.18,ease:"back.out(2)"},a);tl.to(id,{opacity:0,duration:.1},b);};
const walk=(id,t,n)=>{for(let k=0;k<n;k++)tl.to(id,{y:"-=9",duration:.19,yoyo:true,repeat:1,ease:"sine.out"},t+k*.4);};
const tw=(sel,t,n)=>gsap.utils.toArray(sel).forEach((el,i)=>tl.fromTo(el,{opacity:.15},{opacity:1,duration:.45,yoyo:true,repeat:n,ease:"sine.inOut"},t+i*.17));
const tremble=(id,t,d,amp)=>{let n=Math.round(d/.06);if(n%2==0)n++;tl.to(id,{x:amp,duration:.06,yoyo:true,repeat:n,ease:"none"},t);};
const sway=(id,t,deg,d,n)=>tl.to(id,{rotation:deg,transformOrigin:"50% 100%",duration:d,yoyo:true,repeat:n,ease:"sine.inOut"},t);
const hop=(id,t,h,n)=>tl.to(id,{y:-h,duration:.2,yoyo:true,repeat:n,ease:"power2.out"},t);
const pop=(id,t)=>tl.fromTo(id,{opacity:0,scale:.5},{opacity:1,scale:1,duration:.4,ease:"back.out(2.2)"},t);
const thr=(id,t,x0,y0,x1,y1,pk,d,keep)=>{tl.set(id,{x:x0,y:y0,opacity:1},t);tl.to(id,{x:x1,duration:d,ease:"none"},t);tl.to(id,{y:pk,duration:d*.45,ease:"power1.out"},t);tl.to(id,{y:y1,duration:d*.55,ease:"power1.in"},t+d*.45);if(!keep)tl.to(id,{opacity:0,duration:.25},t+d);};
const lean=(id,t)=>{tl.to(id,{rotation:9,transformOrigin:"50% 100%",duration:.16,ease:"power2.out"},t-.12);tl.to(id,{rotation:0,duration:.4,ease:"sine.inOut"},t+.08);};
const draw=(sel,t,d)=>tl.fromTo(sel,{attr:{"stroke-dashoffset":1}},{attr:{"stroke-dashoffset":0},duration:d||.3,ease:"power2.out"},t);
const fgIn=(id,i)=>tl.fromTo(id,{y:70},{y:0,duration:T[i+1]-T[i],ease:"power1.out"},T[i]);

// ===== S1 gancho: lanza tres veces y falla =====
tw(".st1",0.1,3);
tl.fromTo("#s1beam",{opacity:.08},{opacity:1,duration:.7,ease:"power2.out"},0.15);
tl.to("#s1beam",{opacity:.82,duration:.75,yoyo:true,repeat:3,ease:"sine.inOut"},0.9);
tremble("#s1mani",0.2,3.7,3);
lean("#s1man",0.55);thr("#s1b1",0.55,310,960,1180,640,560,.8);
lean("#s1man",1.75);thr("#s1b2",1.75,310,960,610,1246,860,.7,true);tl.to("#s1b2",{y:1200,duration:.14,yoyo:true,repeat:1,ease:"power1.out"},2.45);tl.to("#s1b2",{x:660,opacity:0,duration:.5},2.5);
lean("#s1man",2.85);thr("#s1b3",2.85,310,960,1180,1150,900,.75);
tl.to("#s1tg",{rotation:3,transformOrigin:"50% 50%",duration:.47,yoyo:true,repeat:7,ease:"sine.inOut"},0.1);
fgIn("#s1fg",0);
// ===== S2 Dan Ariely llega a la aldea =====
tw(".st2",4.0,5);
tl.fromTo("#s2sun",{y:90,opacity:.25},{y:0,opacity:1,duration:1.6,ease:"power2.out"},4.0);
tl.to("#s2sun",{scale:1.04,transformOrigin:"50% 50%",duration:1.2,yoyo:true,repeat:1,ease:"sine.inOut"},5.7);
tl.fromTo("#s2hills",{x:-30},{x:30,duration:4.2,ease:"none"},4.0);
["#s2p0","#s2p1","#s2p2"].forEach((id,i)=>sway(id,4.0+i*.2,i%2?-4:4,1.0,3));
["#s2w0","#s2w1","#s2w2"].forEach((id,i)=>tl.fromTo(id,{opacity:.35},{opacity:1,duration:.35,yoyo:true,repeat:9,ease:"sine.inOut"},4.1+i*.23));
tl.fromTo("#s2ari",{x:0},{x:300,duration:2.6,ease:"power1.out"},4.1);walk("#s2ari",4.1,6);
sway("#s2ari",6.9,4,.6,1);
hop("#s2v1",6.3,14,3);hop("#s2v2",6.7,14,3);sway("#s2v1",5.0,-5,.6,1);
pop("#s2tag",4.5);pop("#s2sub",6.5);
fgIn("#s2fg",1);
// ===== S3 juegos de memoria, puntería y concentración =====
tw(".st3",8.2,5);
tl.fromTo("#s3beam",{opacity:.1},{opacity:1,duration:.6,ease:"power2.out"},8.3);
tl.fromTo("#s3bulb",{opacity:.3},{opacity:1,duration:.6},8.3);
tl.to("#s3beam",{opacity:.85,duration:.8,yoyo:true,repeat:3,ease:"sine.inOut"},9.2);
[["#s3a",-260],["#s3b",-260],["#s3c",-240],["#s3d",240],["#s3e",260],["#s3f",260]].forEach(([id,dx],i)=>{tl.fromTo(id,{x:dx},{x:0,duration:1.3,ease:"power2.out"},8.25+i*.06);walk(id,8.25+i*.06,3);});
sway("#s3ari",8.6,5,.5,3);
["#s3g1","#s3g2","#s3g3"].forEach((id,i)=>{const t=[10.6,11.3,12.05][i];tl.fromTo(id,{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"back.out(1.8)"},t);});
pop("#s3l1",10.74);pop("#s3l2",11.44);pop("#s3l3",12.18);
const flip=(k,t)=>{tl.to("#s3c"+k,{scaleX:0,transformOrigin:"50% 50%",duration:.13,ease:"sine.in"},t);tl.set("#s3cf"+k,{opacity:1},t+.13);tl.to("#s3c"+k,{scaleX:1,duration:.16,ease:"back.out(2)"},t+.13);};
flip(1,10.95);flip(5,11.2);flip(3,12.0);flip(2,12.5);
hop("#s3a",11.3,16,1);
thr("#s3ball",11.6,455,1060,540,790,720,.4,true);tl.to("#s3tg",{scale:1.15,transformOrigin:"50% 50%",duration:.14,yoyo:true,repeat:1},12.0);
hop("#s3c",12.0,18,1);
[0,1,2,3].forEach(k=>tl.fromTo("#s3k"+k,{y:-260,opacity:0},{y:0,opacity:1,duration:.22,ease:"power2.in"},12.2+k*.22));
tl.to(["#s3k2","#s3k3"],{x:6,duration:.12,yoyo:true,repeat:1,ease:"sine.inOut"},13.0);
fgIn("#s3fg",2);
// ===== S4 tres premios =====
tw(".st4",13.2,12);
tl.set(["#s4halo","#s4h1","#s4h2","#s4lit"],{opacity:0},0);
["#s4sl1","#s4sl2","#s4sl3"].forEach((id,i)=>tl.fromTo(id,{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power2.out"},13.25+i*.12));
const coins=(cls,t,span)=>{const a=gsap.utils.toArray("."+cls);a.forEach((el,i)=>tl.fromTo(el,{y:-420,opacity:0},{y:0,opacity:1,duration:.3,ease:"power2.in"},t+i*span/a.length));};
coins("cnA",14.35,.35);tl.to("#s4h1",{opacity:.8,duration:.5},14.5);pop("#s4l1",14.7);hop("#s4a1",14.9,14,1);hop("#s4a2",15.05,14,1);
sway("#s4a1",15.5,5,.5,1);
coins("cnB",17.0,.6);tl.to("#s4h2",{opacity:.9,duration:.5},17.2);pop("#s4l2",17.2);hop("#s4b1",17.5,18,1);hop("#s4b2",17.65,18,1);
["#s4c1","#s4c2","#s4c3"].forEach((id,i)=>sway(id,18.0+i*.1,i%2?-5:5,.45,1));
coins("cnC",19.15,1.5);
tl.to("#s4halo",{opacity:1,duration:1.2,ease:"power2.out"},19.2);tl.to("#s4lit",{opacity:1,duration:1.2},19.2);
tl.to("#s4halo",{scale:1.07,transformOrigin:"50% 50%",duration:.95,yoyo:true,repeat:3,ease:"sine.inOut"},20.4);
pop("#s4l3",19.6);
gsap.utils.toArray(".s4sp").forEach((el,i)=>{tl.fromTo(el,{opacity:0,scale:.2,rotation:0,transformOrigin:"50% 50%"},{opacity:1,scale:1,rotation:90,duration:.45,yoyo:true,repeat:7,ease:"sine.inOut"},20.0+i*.19);tl.to(el,{opacity:0,duration:.2},24.1);});
["#s4c1","#s4c2","#s4c3"].forEach((id,i)=>hop(id,19.9+i*.12,26,5));
tl.fromTo("#s4t",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.45,ease:"back.out(2)"},20.35);
tl.to("#s4t",{opacity:0,y:-30,duration:.3},22.45);
tl.fromTo("#s4q",{opacity:0,scale:.3,rotation:-25},{opacity:1,scale:1,rotation:0,duration:.5,ease:"back.out(2.4)"},22.76);
tl.to("#s4q",{scale:1.1,duration:.4,yoyo:true,repeat:1,ease:"sine.inOut"},23.4);
["#s4a1","#s4a2","#s4b1","#s4b2","#s4c1i","#s4c2i","#s4c3i"].forEach((id,i)=>sway(id,22.8+i*.07,i%2?-6:6,.4,3));
fgIn("#s4fg",3);
// ===== S5 los del premio enorme tiemblan y fallan =====
tw(".st5",24.4,4);
tl.fromTo("#s5halo",{opacity:.15},{opacity:1,duration:.6,ease:"power2.out"},24.45);
tl.to("#s5halo",{scale:1.06,transformOrigin:"50% 50%",duration:.7,yoyo:true,repeat:3,ease:"sine.inOut"},25.1);
tl.fromTo("#s5pile",{y:-12},{y:10,duration:1.0,yoyo:true,repeat:3,ease:"sine.inOut"},24.4);
tremble("#s5mani",24.4,3.9,5);
lean("#s5man",24.75);thr("#s5b1",24.75,315,950,1180,620,520,.75);draw(".s5x1",25.45);
lean("#s5man",25.85);thr("#s5b2",25.85,315,950,600,1246,850,.65,true);tl.to("#s5b2",{y:1205,x:640,duration:.14,yoyo:true,repeat:1},26.5);tl.to("#s5b2",{opacity:0,duration:.4},26.7);draw(".s5x2",26.5);
lean("#s5man",26.9);thr("#s5b3",26.9,315,950,1180,1180,880,.7);draw(".s5x3",27.55);
tl.to("#s5tg",{rotation:-3,transformOrigin:"50% 50%",duration:.45,yoyo:true,repeat:7,ease:"sine.inOut"},24.5);
sway("#s5o1",25.5,-6,.5,3);sway("#s5o2",26.2,6,.5,3);
tl.to("#s5man",{scaleY:.94,transformOrigin:"50% 100%",duration:.4,ease:"power2.out"},27.7);
fgIn("#s5fg",4);
// ===== S6 la mente deja de fluir, vigila, y la presión aprieta =====
tw(".st6",28.4,8);
tl.set([".s6eye"],{scaleY:0,transformOrigin:"50% 50%"},0);
tl.fromTo("#s6halo",{opacity:.2},{opacity:1,duration:.6,ease:"power2.out"},28.45);
tl.fromTo(".s6fl",{strokeDashoffset:0},{strokeDashoffset:-700,duration:2.2,ease:"none"},28.4);
tl.to(".s6fl",{strokeDashoffset:-760,duration:.7,ease:"power2.out"},30.6);
tl.to("#s6flow",{opacity:.12,duration:.7},30.6);
tl.fromTo("#s6orb",{scale:1,transformOrigin:"50% 50%"},{scale:1.18,duration:.55,yoyo:true,repeat:3,ease:"sine.inOut"},28.4);
tl.to("#s6orb",{scale:.7,opacity:.6,duration:.6},30.6);tl.to("#s6halo",{opacity:.6,duration:.6},30.6);
sway("#s6man",28.6,3,1.0,1);
gsap.utils.toArray(".s6eye").forEach((el,i)=>tl.to(el,{scaleY:1,duration:.3,ease:"back.out(2.5)"},31.15+i*.17));
gsap.utils.toArray(".s6eye").forEach((el,i)=>tl.to(el,{scaleY:.1,duration:.08,yoyo:true,repeat:1},32.9+(i%3)*.12));
[[31.9,-30],[32.5,30],[33.1,-18],[33.7,0]].forEach(([t,x])=>{tl.to("#s6man",{x:x,duration:.4,ease:"sine.inOut"},t);tl.to(".s6ir",{x:x*.5,duration:.4,ease:"sine.inOut"},t+.08);});
tl.fromTo("#s6wl",{x:-80},{x:330,duration:.7,ease:"power3.in"},33.45);tl.fromTo("#s6wr",{x:80},{x:-330,duration:.7,ease:"power3.in"},33.45);
tl.to("#cam6",{x:10,duration:.05,yoyo:true,repeat:5},34.15);
tl.to("#s6wl",{x:430,duration:1.6,ease:"power1.inOut"},34.3);tl.to("#s6wr",{x:-430,duration:1.6,ease:"power1.inOut"},34.3);
tl.to("#s6man",{scaleX:.8,scaleY:.93,transformOrigin:"50% 100%",duration:1.6,ease:"power1.inOut"},34.3);
tremble("#s6mani",34.2,2.3,3);
tl.to("#s6orb",{scale:.3,opacity:.25,duration:1.5},34.3);tl.to(["#s6halo","#s6lit"],{opacity:.25,duration:1.5},34.3);
tl.to("#cam6",{x:12,duration:.05,yoyo:true,repeat:5},35.9);
fgIn("#s6fg",5);
// ===== S7 la mano aprieta demasiado... y luego suelta =====
tw(".st7",36.6,14);
tl.set(["#s7f0","#s7f1","#s7f2","#s7f3"],{scaleY:.3,transformOrigin:"50% 100%"},0);
tl.set("#s7th",{rotation:78,transformOrigin:"50% 92%"},0);
tl.fromTo("#s7halo",{opacity:.2,scale:.8,transformOrigin:"50% 50%"},{opacity:.9,scale:.8,duration:.6,ease:"power2.out"},36.65);
tl.fromTo("#s7rays",{rotation:0,opacity:.7,transformOrigin:"50% 50%"},{rotation:150,duration:12.6,ease:"none"},36.6);
tl.to("#s7hand",{scale:1.03,transformOrigin:"50% 30%",duration:.5,yoyo:true,repeat:1,ease:"sine.inOut"},36.9);
tl.to("#s7hand",{scale:.93,duration:1.6,ease:"power1.in"},38.1);
tl.to("#s7halo",{opacity:.55,scale:.6,duration:1.8},38.1);tl.to("#s7rays",{opacity:.35,duration:1.8},38.1);
tremble("#s7hand",39.7,5.3,5);
tl.to("#s7dark",{opacity:.9,duration:1.2,ease:"power2.inOut"},40.4);
tl.fromTo("#s7dark",{scale:1.7,transformOrigin:"50% 50%"},{scale:1,duration:1.2,ease:"power2.inOut"},40.4);
tl.to("#s7halo",{opacity:.3,scale:.42,duration:1.2},40.4);
tl.to("#s7hand",{scale:.88,duration:1.0,ease:"power2.in"},43.4);
tl.to("#s7halo",{opacity:.14,duration:.15,yoyo:true,repeat:7},43.5);
tremble("#s7mani",39.8,5.2,3);
tl.to("#s7man",{scaleY:.93,transformOrigin:"50% 100%",duration:1.2},43.3);
// se relaja
tl.to("#s7dark",{opacity:.35,duration:1.2,ease:"sine.inOut"},45.2);
tl.to("#s7hand",{scale:1,duration:1.2,ease:"sine.inOut"},45.2);
tl.to("#s7halo",{opacity:.7,scale:.8,duration:1.2},45.2);
tl.to("#s7man",{scaleY:1,duration:1.0},45.2);
// suelta
["#s7f0","#s7f1","#s7f2","#s7f3"].forEach((id,i)=>tl.to(id,{scaleY:1,duration:.55,ease:"back.out(1.6)"},46.6+i*.06));
tl.to("#s7th",{rotation:-32,duration:.6,ease:"back.out(1.6)"},46.6);
tl.to("#s7dark",{opacity:0,duration:.6},46.6);
tl.to("#s7orbg",{y:-440,duration:1.5,ease:"power2.out"},46.85);
tl.to("#s7halo",{opacity:1,scale:1.15,duration:1.3,ease:"power2.out"},46.85);tl.to("#s7rays",{opacity:1,duration:1.0},46.85);
tl.fromTo("#s7orb",{scale:1,transformOrigin:"50% 50%"},{scale:1.25,duration:.5,yoyo:true,repeat:3,ease:"sine.inOut"},47.0);
hop("#s7man",47.2,30,3);
tl.to("#s7hand",{y:26,duration:1.6,ease:"sine.inOut"},47.4);
fgIn("#s7fg",6);
// ===== S8 en calma, acierta + CTA =====
tw(".st8",49.2,10);
tl.fromTo("#s8sun",{opacity:.3,scale:.85,transformOrigin:"50% 50%"},{opacity:1,scale:1,duration:.8,ease:"power2.out"},49.25);
tl.fromTo("#s8rays",{rotation:0,transformOrigin:"50% 50%"},{rotation:110,duration:8.4,ease:"none"},49.2);
tl.to("#s8sun",{scale:1.06,duration:1.2,yoyo:true,repeat:5,ease:"sine.inOut"},50.1);
tl.fromTo("#s8mani",{scaleY:1,transformOrigin:"50% 100%"},{scaleY:1.03,duration:1.2,yoyo:true,repeat:5,ease:"sine.inOut"},49.3);
const hit=(b,r,t,dx,dy)=>{lean("#s8man",t);thr(b,t,300,800,810+dx,840+dy,640,.7,true);tl.to(b,{scale:.5,transformOrigin:"50% 50%",duration:.2},t+.7);
 tl.fromTo(r,{attr:{r:20},opacity:1},{attr:{r:230},opacity:0,duration:.9,ease:"power2.out"},t+.7);
 tl.to("#s8tg",{scale:1.14,transformOrigin:"50% 50%",duration:.15,yoyo:true,repeat:1,ease:"power2.out"},t+.7);};
hit("#s8b1","#s8r1",50.2,-13,-9);hit("#s8b2","#s8r2",51.9,13,-7);hit("#s8b3","#s8r3",53.3,0,14);
hop("#s8man",51.0,22,1);hop("#s8man",52.7,22,1);
tl.set("#caps",{opacity:0},CTA-.03);
tl.fromTo("#s8big",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.6,ease:"back.out(2.2)"},CTA);
tl.to("#s8big",{scale:1.06,duration:.5,yoyo:true,repeat:3,ease:"sine.inOut"},CTA+.6);
tl.fromTo("#s8cmt",{opacity:0,y:30},{opacity:1,y:0,duration:.5},CTA+.7);
hop("#s8man",CTA+.2,26,3);
fgIn("#s8fg",7);
// ===== CAPA CINE =====
tl.to("#bloom",{opacity:.7,duration:1.2,ease:"power2.out"},0.2);
tl.to("#bloom",{opacity:.4,scale:1.08,duration:2.4,ease:"sine.inOut",yoyo:true,repeat:22},1.4);
gsap.utils.toArray("#motes .mo").forEach((el,i)=>{tl.fromTo(el,{opacity:0,y:80,x:0},{opacity:.3+(i%4)*.15,y:-520-(i%5)*90,x:(i%2?1:-1)*(40+i%3*40),duration:DUR,ease:"none"},0);tl.to(el,{scale:.5,duration:1.3,yoyo:true,repeat:41,ease:"sine.inOut"},0.2+i*.11);});
for(let f=0;f<DUR*30;f++){tl.set("#grain",{x:((f*137)%200)-100,y:((f*251)%200)-100},f/30);}
T.slice(1,-1).forEach((t,i)=>{
 tl.fromTo("#leak",{opacity:0,x:-1300},{opacity:1,x:0,duration:.3,ease:"power2.in",immediateRender:false},t-.3);
 tl.to("#leak",{opacity:0,x:1300,duration:.45,ease:"power2.out"},t);
 tl.fromTo("#flash",{opacity:0},{opacity:.4,duration:.1,ease:"power2.in",immediateRender:false},t-.08);
 tl.to("#flash",{opacity:0,duration:.35,ease:"power2.out"},t+.02);
});
// golpe de corte dentro de S7 (cuando suelta)
tl.fromTo("#flash",{opacity:0},{opacity:.35,duration:.1,immediateRender:false},46.55);tl.to("#flash",{opacity:0,duration:.4},46.67);
// cámara: golpe al entrar y zoom lento
for(let i=0;i<8;i++){const id="#cam"+(i+1),d=T[i+1]-T[i];
 if(i==3){tl.fromTo(id,{scale:1.62,x:465,y:-120},{scale:1.5,x:465,y:-120,duration:.7,ease:"power3.out",transformOrigin:"540px 1000px",immediateRender:false},T[i]);
  tl.to(id,{x:180,duration:1.0,ease:"power2.inOut"},16.1);tl.to(id,{scale:1,x:0,y:0,duration:1.3,ease:"power2.inOut"},18.0);tl.to(id,{scale:1.05,duration:T[i+1]-19.3,ease:"none"},19.3);continue;}
 if(i==0){tl.fromTo(id,{scale:1},{scale:1.06,duration:d,ease:"none",transformOrigin:"540px 1000px"},0);}
 else{tl.fromTo(id,{scale:1.1},{scale:1,duration:.7,ease:"power3.out",transformOrigin:"540px 1000px",immediateRender:false},T[i]);tl.to(id,{scale:1.05,duration:d-.7,ease:"none"},T[i]+.7);}}
// subtítulos
__CAPS__
window.__timelines=window.__timelines||{};window.__timelines["main"]=tl;tl.seek(0);
'''
JS = JS.replace('__T__', json.dumps(T)).replace('__DUR__', str(DUR)).replace('__CTA__', str(CTA)).replace('__CAPS__', caps_js)

HTML = f'''<!doctype html>
<html lang="es"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:"Space Grotesk";font-weight:500;src:url("assets/fonts/space-grotesk-latin-500-normal.woff2") format("woff2")}}
@font-face{{font-family:"Space Grotesk";font-weight:700;src:url("assets/fonts/space-grotesk-latin-700-normal.woff2") format("woff2")}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#05040E}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Space Grotesk",sans-serif}}
.scene{{position:absolute;inset:0;overflow:hidden}}.cam{{position:absolute;inset:0}}.scene svg{{position:absolute;inset:0;width:1080px;height:1920px;overflow:visible}}
.cap{{opacity:0;position:absolute;left:70px;right:70px;top:1400px;text-align:center;font-weight:700;font-size:74px;line-height:1.12;color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.9),0 0 40px rgba(5,4,14,.9)}}
.cap .k{{color:#F5D76E;text-shadow:0 0 24px rgba(245,215,110,.7)}}
.tag{{opacity:0;position:absolute;top:380px;width:100%;text-align:center;font-weight:700;font-size:38px;letter-spacing:5px;color:#F5D76E;text-shadow:0 0 20px rgba(245,215,110,.6)}}
.sub{{opacity:0;position:absolute;top:446px;width:100%;text-align:center;font-weight:500;font-size:32px;letter-spacing:8px;color:#fff;text-shadow:0 0 14px #000}}
.lab{{opacity:0;position:absolute;top:600px;text-align:center;font-weight:700;font-size:32px;letter-spacing:2px;color:#C9BFFF;text-shadow:0 0 18px rgba(0,0,0,.9)}}
.top2{{opacity:0;position:absolute;top:360px;width:100%;text-align:center;font-weight:700;font-size:52px;letter-spacing:4px;line-height:1.1;color:#fff;text-shadow:0 0 24px rgba(0,0,0,.9)}}
.top2 .n5{{font-size:104px;color:#F5D76E;text-shadow:0 0 34px rgba(245,215,110,.75)}}
.q{{opacity:0;position:absolute;top:300px;width:100%;text-align:center;font-weight:700;font-size:300px;line-height:1;color:#F5D76E;text-shadow:0 0 50px rgba(245,215,110,.8)}}
.big{{opacity:0;position:absolute;top:1150px;left:90px;right:90px;text-align:center;font-weight:700;font-size:150px;letter-spacing:6px;color:#F5D76E;text-shadow:0 0 40px rgba(245,215,110,.8)}}
.cmt{{opacity:0;position:absolute;top:1345px;left:90px;right:90px;text-align:center;font-weight:500;font-size:42px;color:#fff}}
.fx{{position:absolute;inset:0;pointer-events:none}}
#vig{{background:radial-gradient(ellipse 75% 60% at 50% 52%,rgba(0,0,0,0) 45%,rgba(3,2,10,.5) 78%,rgba(2,1,6,.8) 100%)}}
#grain{{inset:-200px;opacity:.12;mix-blend-mode:overlay}}
#bloom{{opacity:0;mix-blend-mode:screen;background:radial-gradient(circle at 50% 45%,rgba(255,241,184,.24),rgba(245,215,110,.09) 30%,rgba(0,0,0,0) 60%)}}
#leak{{left:-3000px;right:-3000px;mix-blend-mode:screen;opacity:0;background:linear-gradient(100deg,rgba(0,0,0,0) 44%,rgba(176,71,143,.6) 47%,rgba(245,158,91,.9) 49%,rgba(255,241,184,1) 50%,rgba(245,158,91,.8) 52%,rgba(0,0,0,0) 56%)}}
#flash{{background:rgba(255,241,184,.8);opacity:0;mix-blend-mode:screen}}
.mo{{position:absolute;border-radius:50%;opacity:0;background:radial-gradient(circle,#FFF1B8 0,rgba(245,215,110,.5) 40%,rgba(0,0,0,0) 70%)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
<svg width="0" height="0" style="position:absolute"><defs>
<linearGradient id="bgN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040E"/><stop offset=".55" stop-color="#1B0E45"/><stop offset="1" stop-color="#3A1670"/></linearGradient>
<linearGradient id="grG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#150B38"/><stop offset=".25" stop-color="#0B0720"/><stop offset="1" stop-color="#05030C"/></linearGradient>
<linearGradient id="horG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B0478F" stop-opacity="0"/><stop offset=".7" stop-color="#B0478F" stop-opacity=".45"/><stop offset="1" stop-color="#F59E5B" stop-opacity=".7"/></linearGradient>
<linearGradient id="spotG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF1B8" stop-opacity=".75"/><stop offset="1" stop-color="#F5D76E" stop-opacity=".05"/></linearGradient>
<linearGradient id="coinG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF1B8"/><stop offset=".5" stop-color="#F5D76E"/><stop offset="1" stop-color="#C9962C"/></linearGradient>
<radialGradient id="haloG"><stop offset="0" stop-color="#F5D76E" stop-opacity=".5"/><stop offset="1" stop-color="#F5D76E" stop-opacity="0"/></radialGradient>
<radialGradient id="sunG"><stop offset="0" stop-color="#FFFBEA"/><stop offset=".55" stop-color="#FFF1B8"/><stop offset="1" stop-color="#F5D76E"/></radialGradient>
<radialGradient id="closeG" cx=".5" cy=".42" r=".5"><stop offset="0" stop-color="#05040E" stop-opacity="0"/><stop offset=".12" stop-color="#05040E" stop-opacity="0"/><stop offset=".3" stop-color="#05040E" stop-opacity=".9"/><stop offset="1" stop-color="#05040E" stop-opacity="1"/></radialGradient>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs></svg>
{scenes_html}
<div id="caps" class="scene clip" data-start="0" data-duration="{DUR}" data-track-index="1" data-track-kind="captions" style="pointer-events:none">
{caps_html}</div>
<div id="fxlayer" class="clip" data-start="0" data-duration="{DUR}" data-track-index="5" data-track-kind="graphics" style="position:absolute;inset:0;pointer-events:none" data-layout-allow-overlap data-layout-allow-overflow>
<div id="bloom" class="fx" data-layout-allow-overlap data-layout-allow-occlusion></div><div id="motes" class="fx" data-layout-allow-overlap data-layout-allow-occlusion>{motes}</div><div id="leak" class="fx" data-layout-allow-overlap data-layout-allow-occlusion></div><div id="flash" class="fx" data-layout-allow-overlap data-layout-allow-occlusion></div><div id="vig" class="fx" data-layout-allow-overlap data-layout-allow-occlusion></div>
<svg id="grain" class="fx" data-layout-allow-overlap data-layout-allow-occlusion width="1480" height="2320"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>
</div>
<audio id="voz" class="clip" src="assets/voz.wav" data-start="0" data-duration="57.09" data-track-index="2"></audio>
<audio id="musica" class="clip" src="assets/musica.wav" data-start="0" data-duration="{DUR}" data-track-index="3"></audio>
<audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{DUR}" data-track-index="4"></audio>
</div>
<script>{JS}</script></body></html>'''
open('index.html', 'w').write(HTML)
print('ok', len(HTML), 'chunks', len(chunks))
for i, c in enumerate(chunks): print(i, c[0]['s'], ' '.join(w['w'] for w in c))
