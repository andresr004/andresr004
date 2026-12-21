# Bocetos detallados del storyboard (v2): objetos reconocibles dentro de su escenario, estilo Foco Dorado.
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
from scenes import tree, building, car

def rim(d, s=GOLD, w=3, fill=INK, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" filter="url(#glow)" {extra}/>'
def line(d, s=GOLD, w=2, op=1, extra=""):
    return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" opacity="{op}" {extra}/>'
def g(x, y, s, body, sx=None): return f'<g transform="translate({x} {y}) scale({sx if sx is not None else s} {s})">{body}</g>'
def bg(grad): return f'<rect x="-400" y="-300" width="2720" height="1680" fill="url(#{grad})"/>'
def cap(s):
    sp = "".join(f'<tspan fill="{GOLD if w.startswith("*") else "#fff"}">{w.strip("*")} </tspan>' for w in s.split())
    return f'<text x="960" y="1010" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="52" style="paint-order:stroke" stroke="#05040E" stroke-width="10">{sp}</text>'

# ---------- objetos detallados ----------
def brain(cx, cy, s, c=GOLD):
    out = ("M-180 20 C-200 -60 -150 -140 -60 -150 C-20 -175 40 -175 80 -150 C170 -140 210 -60 190 20 "
           "C185 70 140 100 90 100 C60 120 20 118 0 100 C-30 118 -80 118 -110 100 C-160 100 -185 70 -180 20Z")
    folds = ["M-150 -60 C-120 -95 -90 -50 -60 -85 C-35 -115 -15 -80 -5 -110", "M-170 0 C-140 -30 -110 10 -80 -25 C-55 -55 -30 -15 -8 -40",
             "M-150 55 C-120 30 -95 70 -65 40 C-40 15 -20 50 -5 25", "M15 -110 C35 -80 55 -120 80 -90 C110 -55 130 -100 160 -60",
             "M10 -40 C35 -10 60 -50 90 -20 C115 5 140 -30 175 0", "M10 30 C40 55 60 15 90 45 C115 70 140 35 170 55",
             "M-110 -130 C-100 -110 -80 -120 -70 -100", "M60 -140 C70 -120 95 -125 105 -110"]
    body = (rim("M20 100 C20 140 30 170 40 200 L75 200 C62 165 60 130 64 100Z", c, 3) +
            rim("M70 96 C90 150 170 140 180 85 C150 110 110 112 70 96Z", c, 3) + rim(out, c, 4) +
            line("M0 -168 C-14 -90 14 -10 0 100", c, 3) + "".join(line(f, c, 2.2, .8) for f in folds))
    return g(cx, cy, s, body)

def eye(cx, cy, s, c=GOLD):
    lashes = "".join(line(f"M{x} {-62+abs(x)*.25:.0f} L{x*1.15:.0f} {-92+abs(x)*.3:.0f}", c, 3) for x in range(-90, 100, 30))
    body = (rim("M-170 0 C-110 -80 -50 -95 0 -95 C50 -95 110 -80 170 0 C110 80 50 95 0 95 C-50 95 -110 80 -170 0Z", c, 4) +
            f'<circle r="62" fill="url(#haloG)"/><circle r="56" fill="none" stroke="{c}" stroke-width="3"/>' +
            "".join(line(f"M{20*math.cos(a):.1f} {20*math.sin(a):.1f} L{54*math.cos(a):.1f} {54*math.sin(a):.1f}", c, 1.5, .7) for a in [i * math.pi / 12 for i in range(24)]) +
            f'<circle r="22" fill="#05040E"/><circle cx="-14" cy="-16" r="8" fill="#FFF1B8"/>' + lashes)
    return g(cx, cy, s, body)

def mansion(cx, by, s):
    win = lambda x, y, w=34, h=56: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{GOLD}" opacity=".9" filter="url(#glow)"/><path d="M{x+w/2} {y} V{y+h} M{x} {y+h/2} H{x+w}" stroke="{INK}" stroke-width="3"/>'
    b = (rim("M-460 0 V-230 L-440 -250 H-230 L-210 -230 V0Z", GOLD, 3) + rim("M460 0 V-230 L440 -250 H230 L210 -230 V0Z", GOLD, 3)
         + rim("M-220 0 V-330 H220 V0Z", GOLD, 3) + rim("M-250 -330 L0 -450 L250 -330Z", GOLD, 3)
         + rim("M-480 -250 L-335 -320 L-190 -250Z M480 -250 L335 -320 L190 -250Z", GOLD, 3)
         + f'<circle cx="0" cy="-385" r="22" fill="{GOLD}" filter="url(#glow)"/>'
         + "".join(rim(f"M{x-12} 0 V-300 H{x+12} V0Z", GOLD, 2) + f'<rect x="{x-18}" y="-314" width="36" height="14" fill="{INK}" stroke="{GOLD}" stroke-width="2"/>' for x in (-170, -100, 100, 170))
         + "".join(win(x, y) for x in (-420, -350, -280, 246, 316, 386) for y in (-200, -100))
         + "".join(win(x, y, 30, 50) for x in (-60, 30) for y in (-290,))
         + f'<path d="M-50 0 V-120 A50 50 0 0 1 50 -120 V0Z" fill="{GOLD2}" filter="url(#glowB)"/>'
         + "".join(f'<rect x="{-120-i*25}" y="{i*14}" width="{240+i*50}" height="14" fill="{INK}" stroke="{GOLD}" stroke-width="1.5"/>' for i in range(4)))
    return g(cx, by, s, b)

def newspaper(cx, cy, s, msg=True):
    cols = "".join(line(f"M{x} {y} H{x+150}", VIO, 3, .55) for x in (-330, -160, 10, 180) for y in range(-60, 230, 22) if not (msg and -160 <= x <= 10 and y < 90))
    photos = "".join(f'<rect x="{x}" y="{y}" width="150" height="100" fill="#1B0E45" stroke="{VIO}" stroke-width="2"/>' + person("np", x + 75, y + 96, .35, VIO) for x, y in ((-330, -180), (180, -180)))
    b = (rim("M-360 -300 H360 V300 H-360Z", GOLD, 4, "#140C30") + f'<text x="0" y="-235" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="58" fill="#fff">EL DIARIO</text>'
         + line("M-340 -215 H340", "#fff", 2) + photos + cols)
    if msg: b += (f'<rect x="-165" y="-190" width="330" height="270" fill="#05040E" stroke="{GOLD}" stroke-width="3" filter="url(#glow)"/>'
                  f'<text x="0" y="-130" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="30" fill="{GOLD}">DEJA DE CONTAR:</text>'
                  f'<text x="0" y="-40" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="84" fill="{GOLD2}" filter="url(#glow)">43</text>'
                  f'<text x="0" y="20" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="26" fill="{GOLD}">FOTOGRAFÍAS EN</text>'
                  f'<text x="0" y="55" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="26" fill="{GOLD}">ESTE PERIÓDICO</text>')
    return g(cx, cy, s, b)

def hand(x, y, s, flip=1, c=GOLD):
    d = ("M-60 0 L-70 -120 C-90 -150 -110 -190 -95 -200 C-80 -210 -65 -185 -50 -160 L-48 -300 C-48 -322 -20 -322 -20 -300 L-18 -190 "
         "L-14 -330 C-14 -352 16 -352 16 -330 L16 -190 L22 -310 C24 -332 52 -330 50 -308 L46 -180 L56 -260 C60 -280 86 -276 82 -254 L72 -120 C70 -60 50 -20 40 0Z")
    return g(x, y, s, rim(d, c, 3.5), s * flip)

def piano(x, y, s, c=VIO, lid=True):
    keys = "".join(f'<rect x="{-250+i*22}" y="-150" width="20" height="40" fill="#E8E2FF" opacity=".85"/>' for i in range(14)) + \
           "".join(f'<rect x="{-236+i*22}" y="-150" width="12" height="24" fill="{INK}"/>' for i in range(13) if i % 7 not in (2, 6))
    b = (rim("M-260 -110 H330 C380 -110 400 -150 380 -190 C340 -260 200 -250 100 -200 L-260 -200Z", c, 3)
         + (rim("M-250 -200 L300 -420 L320 -400 L-200 -200Z", c, 2.5) if lid else "") + keys
         + rim("M-240 -110 V0 H-224 V-110Z M300 -110 V0 H316 V-110Z M60 -110 V0 H76 V-110Z", c, 2) + rim("M-320 -70 H-180 V-55 H-320Z M-310 -55 V0 M-190 -55 V0", c, 2))
    return g(x, y, s, b)

def dice(x, y, s, rot=0, c=GOLD):
    dots = [(0, 0), (-30, -30), (30, 30)]
    b = (rim("M-50 -40 L0 -70 L50 -40 L0 -10Z", c, 3, "#1B0E45") + rim("M-50 -40 L0 -10 V50 L-50 20Z", c, 3) + rim("M50 -40 L0 -10 V50 L50 20Z", c, 3, "#0E0926")
         + "".join(f'<ellipse cx="{dx*.5}" cy="{-40+dy*.25}" rx="6" ry="3.5" fill="{c}"/>' for dx, dy in dots)
         + "".join(f'<circle cx="{-25+dx*.35}" cy="{20+dy*.5}" r="5" fill="{c}"/>' for dx, dy in dots[:2]))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'

def bulb(x, y, s):
    b = (halo(0, -30, 120) + rim("M-45 -40 C-45 -100 45 -100 45 -40 C45 -10 25 5 20 25 H-20 C-25 5 -45 -10 -45 -40Z", GOLD, 3, "#1B0E45")
         + line("M-12 20 L-8 -30 L0 -15 L8 -30 L12 20", GOLD2, 3, 1, 'filter="url(#glow)"') + rim("M-22 25 H22 V50 H-22Z", GOLD, 2) + line("M-22 35 H22 M-22 43 H22", GOLD, 2))
    return g(x, y, s, b)

def door(x, y, s, open_=True):
    b = (rim("M-70 0 V-200 A70 70 0 0 1 70 -200 V0Z", GOLD, 4, INK) + (f'<path d="M-60 0 V-200 A60 60 0 0 1 60 -200 V0Z" fill="{GOLD2}" filter="url(#glowB)"/>' if open_ else "")
         + f'<path d="M-60 0 L-140 120 H140 L60 0Z" fill="{GOLD}" opacity=".25"/>')
    return g(x, y, s, b)

def clock(x, y, s):
    t = "".join(line(f"M{90*math.sin(a):.0f} {-90*math.cos(a):.0f} L{78*math.sin(a):.0f} {-78*math.cos(a):.0f}", GOLD, 4 if i % 3 == 0 else 2) for i, a in enumerate(i * math.pi / 6 for i in range(12)))
    return g(x, y, s, rim("M-100 0 A100 100 0 1 0 100 0 A100 100 0 1 0 -100 0Z", GOLD, 5, "#120A2E") + t + line("M0 0 V-60", GOLD2, 6) + line("M0 0 L45 20", GOLD2, 5) + f'<circle r="7" fill="{GOLD}"/>')

def bill(x, y, s, rot=0, c=GOLD):
    b = (rim("M-110 -55 H110 V55 H-110Z", c, 3, "#0E1F12") + f'<rect x="-96" y="-42" width="192" height="84" fill="none" stroke="{c}" stroke-width="1.5" opacity=".7"/>'
         + f'<circle r="28" fill="none" stroke="{c}" stroke-width="2"/><text y="14" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="40" fill="{c}">$</text>'
         + f'<text x="-80" y="-18" font-family="Georgia,serif" font-size="22" fill="{c}">100</text><text x="80" y="38" text-anchor="end" font-family="Georgia,serif" font-size="22" fill="{c}">100</text>')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'

def mountain(x, y, s):
    b = (rim("M-600 0 L-80 -560 L0 -600 L80 -560 L600 0Z", VIO, 3, "url(#hillF)") + rim("M-110 -530 L0 -600 L110 -530 L60 -500 L20 -530 L-30 -495Z", "#E8E2FF", 2, "#C9BFFF")
         + line("M-420 0 C-300 -120 -150 -150 -180 -260 C-200 -340 -60 -380 -40 -470 C-30 -520 0 -560 0 -600", "#3A1E78", 26, 1)
         + line("M0 -600 V-690", GOLD2, 5) + rim("M0 -690 L80 -665 L0 -640Z", GOLD, 2, GOLD))
    return g(x, y, s, b)

def rock(x, y, s, c=VIO):
    return g(x, y, s, rim("M-90 0 C-100 -40 -70 -80 -30 -90 C10 -110 60 -90 80 -60 C100 -30 100 -10 95 0Z", c, 3) + line("M-30 -90 C-20 -60 -40 -30 -10 0 M40 -95 C30 -60 50 -40 40 -10", c, 2, .6))

def paper_plan(x, y, s):
    b = (rim("M-260 -330 H260 V330 H-260Z", VIO, 3, "#140C30") + "".join(line(f"M-220 {yy} H220", VIO, 1.5, .35) for yy in range(-280, 320, 44))
         + f'<text x="-220" y="-170" font-family="Space Grotesk" font-weight="700" font-size="52" fill="#fff">Si pasa esto…</text>'
         + f'<text x="-220" y="-60" font-family="Space Grotesk" font-weight="700" font-size="52" fill="{GOLD}" filter="url(#glow)">…haré aquello.</text>'
         + line("M-220 30 H120 M-220 90 H60", "#C9BFFF", 3, .7) + rim("M200 200 L330 -40 L355 -26 L225 214 L195 226Z", GOLD, 3))
    return g(x, y, s, b)

def funnel_lens(x, y, s):
    b = (rim("M-120 -150 H120 L30 0 V120 L-30 150 V0Z", GOLD, 4, "#1B0E45") + f'<ellipse cx="0" cy="-150" rx="120" ry="26" fill="#0E0926" stroke="{GOLD}" stroke-width="3"/>'
         + "".join(f'<circle cx="{c[0]}" cy="{c[1]}" r="9" fill="{c[2]}"/>' for c in ((-60, -170, VIO), (20, -190, "#F59E5B"), (70, -165, "#B0478F"), (-10, -210, VIO))))
    return g(x, y, s, b)

def stadium(seed):
    stands = "".join(f'<path d="M-100 {380+i*50} Q960 {300+i*50} 2020 {380+i*50}" fill="none" stroke="{VIO}" stroke-width="3" stroke-dasharray="3 16" opacity="{.25+i*.08}"/>' for i in range(6))
    towers = "".join(rim(f"M{x-6} 700 V180 H{x+6} V700Z", VIO, 2) + f'<rect x="{x-50}" y="140" width="100" height="44" fill="#1B0E45" stroke="{VIO}" stroke-width="2"/>' for x in (200, 1720))
    return sky(seed, "bgD", 40, 260) + f'<path d="M-100 360 Q960 240 2020 360 V720 H-100Z" fill="#120A2E"/>' + stands + towers

def street_scene():
    vx, vy = 960, 520
    out = sky(10, "bgA", 30, 360) + f'<path d="M0 520 H1920 V1080 H0Z" fill="#0C0722"/>'
    for side in (-1, 1):
        for i in range(6):
            x0 = vx + side * (120 + i * 140) ; h = 120 + i * 70 ; w = 110 + i * 30
            x = x0 if side > 0 else x0 - w
            out += f'<rect x="{x}" y="{vy-h}" width="{w}" height="{h+30}" fill="#0E0926" stroke="#2A1660" stroke-width="2"/>'
            out += "".join(f'<rect x="{x+12+c*26}" y="{vy-h+16+r*30}" width="12" height="16" fill="{GOLD if (i+r+c)%4==0 else VIO}" opacity="{.8 if (i+r+c)%4==0 else .35}"/>' for c in range(int(w//26)-1) for r in range(int(h//30)-1))
    out += f'<path d="M0 1080 L900 540 H1020 L1920 1080Z" fill="#15103A"/>'
    out += "".join(f'<path d="M{vx-4-k*3} {vy+30+k*k*9} h{8+k*6} v{6+k*4} h-{8+k*6}z" fill="{GOLD}" opacity=".7"/>' for k in range(1, 9))
    for i, (x, y, s) in enumerate([(560, 760, .55), (1360, 760, .55), (420, 900, .8), (1500, 900, .8)]):
        out += f'<path d="M{x} {y} V{y-260*s}" stroke="{INK}" stroke-width="{10*s}"/>' + halo(x, y - 260 * s, 70 * s / .55 * .8)
    lanes = [(880, .28, 1, GOLD), (1050, .28, -1, GOLD), (800, .42, 1, GOLD), (1130, .42, -1, GOLD), (640, .7, 1, GOLD), (1250, .7, -1, GOLD), (380, 1.0, -1, GOLD), (1520, 1.0, 1, GOLD)]
    for x, s, f, c in lanes:
        y = {.28: 585, .42: 625, .7: 700}.get(s, 860)
        out += "".join(line(f"M{x - f*(170*s + k*40)} {y-40*s+k*10} h{-f*120*s}", GOLD, 3, .6 - k * .15) for k in range(3))
        out += car("c", x, y, s, c, f)
    out += halo(1060, 930, 260) + car("main", 1060, 1010, 1.6, GOLD2, 1) + person("p", 700, 1020, 1.5, GOLD)
    return out

# ---------- escenas ----------
F = []
F.append(stadium(1) + cone(960, -40, 160, 960, 760, 1100) + floor_glow(960, 760, 560, 90, .55)
         + "".join(person(f"a{i}", x, 780, 1.0, VIO, face=1 if x < 960 else -1) for i, x in enumerate([620, 800, 1120, 1300]))
         + f'<circle cx="960" cy="590" r="26" fill="{GOLD}" filter="url(#glowB)"/>' + line("M800 660 Q880 560 950 590", GOLD2, 3, .6, 'stroke-dasharray="8 10"')
         + crowd(11, 1080, 14, 1.6, INK, VIO) + cap("contar los pases de un *balón"))
F.append(stadium(2) + cone(960, -40, 140, 960, 900, 1200, op=.6) + floor_glow(960, 900, 620, 100, .5) + gorilla("g", 960, 900, 1.35)
         + person("p", 520, 900, 1.4, VIO) + person("q", 1400, 900, 1.4, VIO, face=-1) + f'<circle cx="1330" cy="700" r="14" fill="{GOLD}" filter="url(#glow)"/>'
         + ridge(5, 1010, 15, INK) + cap("una persona disfrazada de *gorila"))
F.append(bg("bgA") + halo(960, 400, 470) + brain(960, 400, 1.25) + crowd(9, 1080, 6, 2.4, INK, VIO) + cap("su *cerebro decidió que no era importante"))
F.append(bg("bgC") + halo(1550, 720, 520, "sunG") + ridge(41, 760, 35, "url(#hillF)", VIO)
         + "".join(f'<path d="M-20 {170+i*55} L700 {380+i*12}" stroke="{c}" stroke-width="4" opacity=".7" filter="url(#glow)"/>' for i, c in enumerate([VIO, "#F59E5B", "#B0478F", VIO, "#F59E5B", VIO, "#B0478F", VIO]))
         + brain(900, 430, .95) + f'<path d="M1090 440 L1940 500" stroke="{GOLD2}" stroke-width="14" filter="url(#glowB)"/>' + person("p", 900, 900, 1.3, GOLD) + ridge(42, 1000, 20, INK) + cap("tu cerebro *filtra la realidad"))
F.append(bg("bgA") + halo(1100, 420, 420) + funnel_lens(1100, 420, 1.5) + hand(840, 700, 1.1, 1) + person("p", 540, 900, 1.5, GOLD) + ridge(51, 1000, 20, INK) + cap("¿quién está *eligiendo el filtro?"))
F.append(bg("bgB") + halo(960, 500, 380) + ridge(61, 880, 20, "url(#hillM)", VIO)
         + "".join(f'<circle cx="960" cy="420" r="{r}" fill="none" stroke="{VIO}" stroke-width="3" opacity="{.6-r/900}"/>' for r in (160, 240, 320, 400))
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" filter="url(#glow)"/>' for x, y, r, c in ((420, 300, 14, "#F59E5B"), (1500, 260, 12, "#B0478F"), (1380, 520, 10, GOLD), (520, 560, 9, VIO), (700, 200, 8, GOLD)))
         + line("M300 700 q20 -20 40 0 t40 0 t40 0 t40 0", GOLD, 4) + line("M1460 680 l20 -20 l20 20 l20 -20 l20 20 l20 -20", "#F59E5B", 4)
         + person("p", 960, 880, 2.1, GOLD) + ridge(62, 1000, 20, INK) + cap("*sonidos, *colores, *texturas"))
F.append(bg("bgD") + "".join(f'<rect x="{200+(i%6)*260}" y="{90+(i//6)*150}" width="220" height="120" rx="6" fill="{GOLD if i==8 else VIO}" opacity="{.9 if i==8 else .12}" stroke="{VIO}" stroke-width="2" filter="url(#glow)"/>' for i in range(18))
         + halo(200 + 2 * 260 + 110, 90 + 150 + 60, 220) + f'<path d="M0 640 H1920 V1080 H0Z" fill="#0A0620"/>' + rim("M300 700 H1620 L1700 820 H220Z", VIO, 2, "#120A2E")
         + "".join(f'<circle cx="{400+i*90}" cy="760" r="8" fill="{GOLD if i%3==0 else VIO}"/>' for i in range(13)) + person("p", 960, 1060, 1.9, GOLD) + cap("*descarta casi todo"))
F.append(bg("bgC") + halo(1400, 720, 300, "sunG") + ridge(81, 720, 30, "url(#hillF)")
         + rim("M1250 700 C1290 640 1380 620 1470 640 C1530 650 1560 690 1580 720 L1250 720Z", VIO, 2) + eye(1410, 670, .32) + eye(1500, 670, .32)
         + person("p", 560, 900, 1.9, VIO) + line("M600 560 L660 900", INK, 7)
         + "".join(f'<path d="M{x} 1080 Q{x+8} {1080-h//2} {x+12} {1080-h}" stroke="{INK}" stroke-width="12" fill="none"/>' for x, h in [(i * 22, 180 + (i * 53) % 220) for i in range(90)]) + cap("es lo que te mantiene *vivo"))
F.append(sky(9, "bgA", 50, 400) + "".join(tree(x, 820, .9, "#1A0F3E") for x in range(60, 1920, 170)) + f'<path d="M830 600 L1900 430 L1900 820Z" fill="url(#coneH)"/>'
         + door(1560, 820, 1.2) + person("p", 720, 860, 1.5, GOLD) + rim("M770 590 H840 L860 575 V625 L840 610 H770Z", GOLD, 2)
         + "".join(tree(x, 1000, 1.6, INK) for x in (80, 340, 1820)) + f'<path d="M0 860 H1920 V1080 H0Z" fill="{INK}" opacity=".85"/>' + cap("lo que *tú le dices que importa"))
F.append(street_scene() + cap("te compras un *coche y lo ves en todas partes"))
F.append(bg("bgD") + cone(820, 400, 60, 820, 790, 600, op=.7) + halo(820, 400, 120) + line("M820 400 L760 300 L640 300", INK, 10)
         + rim("M1300 160 H1720 V700 H1300Z", VIO, 2, "#140C30") + "".join(f'<rect x="{1320+i*44}" y="{190+(i%3)*12}" width="34" height="{150-(i%3)*12}" fill="#1B0E45" stroke="{VIO}" stroke-width="1.5"/>' for i in range(9))
         + "".join(f'<rect x="{1320+i*44}" y="{420+(i%2)*10}" width="34" height="{150-(i%2)*10}" fill="#1B0E45" stroke="{VIO}" stroke-width="1.5"/>' for i in range(9))
         + rim("M560 760 C640 730 740 730 820 760 C900 730 1000 730 1080 760 V800 C1000 770 900 770 820 800 C740 770 640 770 560 800Z", GOLD, 3, "#1B0E45")
         + text(820, 250, "ilusión de frecuencia", 66, GOLD, 700, "filter='url(#glow)'") + text(820, 170, "2005", 40, VIO)
         + person("p", 1040, 940, 1.4, GOLD, pose="sit", face=-1) + rim("M420 800 H1180 V818 H420Z", INK, 1) + cap("los *lingüistas le pusieron nombre"))
F.append(bg("bgB") + halo(960, 380, 440) + brain(960, 360, .95) + dice(1430, 680, 1.4, 12) + dice(500, 700, 1.1, -18, VIO)
         + line("M1100 450 C1250 480 1350 560 1400 620", GOLD, 3, .7, 'stroke-dasharray="10 10"') + line("M820 460 C700 520 600 600 540 650", VIO, 3, .7, 'stroke-dasharray="10 10"')
         + ridge(121, 900, 20, "url(#hillM)", VIO) + person("p", 960, 920, 1.3, GOLD) + ridge(122, 1010, 20, INK) + cap("el cerebro *predice: hace apuestas"))
F.append(sky(13, "bgB", 40, 400) + "".join(building(x, 820, 190, 260 + (i * 71) % 260, 300 + i, .12) for i, x in enumerate(range(0, 1920, 210)))
         + f'<path d="M0 820 H1920 V1080 H0Z" fill="#0C0722"/>' + door(360, 820, .9) + person("o", 1000, 840, 1.3, GOLD, face=-1) + halo(1000, 640, 140)
         + bulb(1500, 560, 1.4) + person("p", 680, 860, 1.4, GOLD) + cap("*oportunidades, *personas, *ideas"))
F.append(bg("bgD") + f'<path d="M860 80 H1060 V420 H860Z" fill="{GOLD2}" opacity=".85" filter="url(#glow)"/>' + line("M958 80 V420 M860 250 H1060", INK, 8)
         + cone(960, 250, 200, 960, 960, 1200, op=.3) + f'<path d="M0 960 H1920 V1080 H0Z" fill="#0A0620"/>' + piano(560, 960, 1.0)
         + person("a", 820, 960, 1.3, VIO, pose="sit", face=-1) + person("b", 1360, 960, 1.3, GOLD, pose="sit")
         + f'<ellipse cx="1560" cy="520" rx="270" ry="150" fill="#1B0E45" stroke="{GOLD}" stroke-width="3" filter="url(#glow)"/>' + piano(1560, 600, .5, GOLD)
         + "".join(f'<circle cx="{1400+i*40}" cy="{720+(i%2)*30}" r="{6+i*2}" fill="none" stroke="{GOLD}" stroke-width="2"/>' for i in range(3)) + cap("otro que solo *imaginara que la practicaba"))
F.append(sky(15, "bgA", 40, 1080) + halo(960, 300, 320) + brain(960, 290, .7) + hand(650, 1080, 1.4, 1) + hand(1270, 1080, 1.4, -1)
         + line("M650 640 C700 500 780 420 860 380", GOLD, 4, .8, 'stroke-dasharray="10 10"') + line("M1270 640 C1220 500 1140 420 1060 380", GOLD, 4, .8, 'stroke-dasharray="10 10"')
         + f'<circle cx="900" cy="300" r="30" fill="{GOLD2}" opacity=".7" filter="url(#glowB)"/>' + cap("las zonas que controlan los *dedos"))
F.append(bg("bgD") + cone(960, 300, 90, 960, 930, 1100, op=.55) + halo(960, 290, 140) + line("M960 0 V270", INK, 6) + rim("M900 300 Q960 250 1020 300Z", GOLD, 2)
         + clock(1620, 250, 1.0) + person("a", 600, 930, 1.4, VIO, pose="sit") + person("b", 1320, 930, 1.4, GOLD, pose="sit", face=-1)
         + newspaper(740, 690, .22, False) + newspaper(1180, 690, .22, False) + rim("M540 790 H1380 V808 H540Z M580 808 V930 M1340 808 V930", INK, 2)
         + cap("contar cuántas fotos había en un *periódico"))
F.append(bg("bgD") + halo(960, 450, 650) + newspaper(960, 470, 1.35) + hand(330, 1000, .9, 1) + hand(1590, 1000, .9, -1) + cap("hay *43 fotografías en este periódico"))
F.append(bg("bgA") + halo(960, 360, 440) + eye(960, 360, 1.2) + ridge(181, 860, 20, "url(#hillM)", VIO) + person("a", 520, 880, 1.5, VIO) + person("b", 1400, 880, 1.5, GOLD, face=-1)
         + f'<path d="M1380 670 L1100 420 L1180 380Z" fill="url(#coneG)" opacity=".5"/>' + ridge(182, 1010, 20, INK) + cap("la suerte es una forma de *mirar"))
F.append(bg("bgB") + halo(1450, 700, 330) + ridge(191, 700, 35, "url(#hillF)", VIO) + gorilla("g", 1450, 900, .95) + rim("M1240 900 C1260 800 1300 780 1340 790 L1360 900Z", VIO, 2)
         + f'<path d="M660 640 L1720 520 L1720 900Z" fill="url(#coneH)"/>' + person("p", 600, 900, 1.5, GOLD) + ridge(192, 1010, 20, INK) + cap("cambia lo que *percibes"))
F.append(bg("bgD") + halo(1200, 380, 520) + f'<ellipse cx="1200" cy="380" rx="560" ry="300" fill="#140C30" stroke="{GOLD}" stroke-width="3" opacity=".9" filter="url(#glow)"/>'
         + tree(720, 560, .55, INK, VIO) + tree(1680, 560, .55, INK, VIO) + mansion(1200, 560, .85)
         + bill(1640, 160, .8, 18) + bill(780, 180, .7, -20, VIO) + bill(1560, 640, .6, -8)
         + "".join(f'<circle cx="{c[0]}" cy="{c[1]}" r="{c[2]}" fill="none" stroke="{GOLD}" stroke-width="3"/>' for c in ((660, 640, 14), (720, 610, 22)))
         + f'<path d="M0 900 H1920 V1080 H0Z" fill="#0A0620"/>' + rim("M300 900 V730 Q300 700 330 700 H780 Q810 700 810 730 V900Z", VIO, 3, "#120A2E")
         + person("p", 520, 860, 1.4, GOLD, pose="sit") + cap("imaginar *dinero, una *mansión…"))
F.append(sky(21, "bgC", 60, 500) + halo(1300, 150, 320) + mountain(1300, 1000, 1.25) + rock(1060, 860, .8) + rock(1260, 620, .6) + rock(1150, 740, .5)
         + person("b", 930, 940, 1.0, GOLD) + rim("M80 900 C160 860 380 860 460 900 V1080 H80Z", VIO, 2, "#1A0F3E") + halo(270, 620, 120) + person("a", 270, 880, 1.3, VIO, pose="sit")
         + cap("pensaban también en los *obstáculos"))
F.append(bg("bgB") + halo(1640, 520, 280) + mountain(1640, 760, .5) + ridge(221, 780, 25, "url(#hillF)", VIO) + rock(1200, 800, 1.6, VIO)
         + f'<path d="M0 900 H1920 V1080 H0Z" fill="#0C0722"/>' + person("p", 620, 900, 1.5, GOLD) + line("M700 700 L1150 740 M700 690 L1560 470", GOLD, 3, .6, 'stroke-dasharray="10 12"')
         + ridge(222, 1010, 20, INK) + cap("imaginar la *meta y el *obstáculo"))
F.append(bg("bgC") + halo(1610, 340, 380, "sunG") + rim("M1420 120 H1800 V560 H1420Z", INK, 1, GOLD, 'opacity=".8"') + line("M1610 120 V560 M1420 340 H1800", INK, 10)
         + f'<path d="M0 900 H1920 V1080 H0Z" fill="#0A0620"/>' + paper_plan(640, 470, .95) + person("p", 1360, 900, 1.5, GOLD, pose="sit", face=-1)
         + rim("M1120 790 H1560 V806 H1120Z M1160 806 V900 M1520 806 V900", INK, 2) + cap("escriben un *plan: si pasa esto, haré aquello"))
F.append(sky(24, "bgA", 80, 1080) + halo(1520, 170, 320) + door(1520, 260, .8)
         + "".join(f'<rect x="{480+i*125}" y="{960-i*92}" width="135" height="20" fill="{GOLD}" filter="url(#glow)"/><rect x="{480+i*125}" y="{980-i*92}" width="135" height="{100+i*92}" fill="{INK}" opacity=".7"/>' for i in range(9))
         + person("p", 920, 650, 1.0, GOLD) + dust(241, 24, 400, 1700, 120, 1000) + cap("el plan lo convierte en *acción"))
F.append(stadium(25) + cone(960, -40, 140, 900, 700, 1000, op=.6) + floor_glow(900, 700, 520, 70, .5) + gorilla("g", 1080, 730, .5)
         + "".join(person(f"q{i}", x, 720, .6, VIO, face=1) for i, x in enumerate([700, 880])) + crowd(26, 1080, 8, 2.0, INK, VIO)
         + g(1300, 1080, 3.2, f'<path d="M-70 0 C-70 -60 -40 -84 0 -84 C40 -84 70 -60 70 0Z" fill="{INK}" stroke="{GOLD}" stroke-width="1.5"/><circle cx="0" cy="-118" r="34" fill="{INK}" stroke="{GOLD}" stroke-width="1.5"/><path d="M10 -108 Q22 -100 30 -110" fill="none" stroke="{GOLD2}" stroke-width="2.5"/>')
         + cap("*ves lo que buscas"))

if __name__ == "__main__":
    OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
    font = os.path.abspath(os.path.join(os.path.dirname(__file__), "../assets/fonts"))
    defs = DEFS[DEFS.index("<defs>"):DEFS.index("</defs>") + 7]
    for i, body in enumerate(F, 1):
        open(f"{OUT}/f{i:02d}.html", "w").write(
            f'<html><head><style>@font-face{{font-family:"Space Grotesk";font-weight:700;src:url("file://{font}/space-grotesk-latin-700-normal.woff2")}}body{{margin:0}}</style></head>'
            f'<body><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">{defs}{body}</svg></body></html>')
    print(len(F))
