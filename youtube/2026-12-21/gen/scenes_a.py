# Escenas 1–20 del video 2026-12-21.
from lib2 import *
S = []

# 1 · 0–9 El laboratorio de 1987: un estudiante frente a una campana; Wegner observa.
s = Sc(1, 0.0, 9.0); S.append(s)
s.add(bg("bgD"), f'<rect x="1360" y="120" width="360" height="300" rx="6" fill="#140C30" stroke="{VIO}" stroke-width="3"/>',
      line("M1540 120 V420 M1360 270 H1720", VIO, 4, .8),
      '<g id="s1_light">', cone(860, 330, 70, 860, 900, 900, op=.6), halo(860, 330, 150), "</g>",
      line("M860 0 V300", INK, 8), rim("M800 330 Q860 270 920 330Z", GOLD, 2),
      f'<path d="M-400 900 H2320 V1500 H-400Z" fill="#0A0620"/>', rim("M420 760 H1300 V782 H420Z M460 782 V900 M1260 782 V900", VIO, 2, "#120A2E"),
      bell(860, 760, 1.0, "s1bell"), person("s1p", 620, 900, 1.6, GOLD, "sit"), person("s1w", 1480, 900, 1.6, VIO, face=-1),
      rim("M1400 560 H1460 V640 H1400Z", VIO, 2, "#1B0E45"),
      '<g id="s1_near">', rim("M-400 1080 V980 C200 960 400 1000 700 990 L760 1080Z", VIO, 1, INK), rim("M1500 1080 L1540 940 H1700 L1760 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s1_light", .2, 1.4)
s.head("s1p", 2.0, 8, .5); s.head("s1w", 3.0, -6, .6)
s.arm("#s1w_a1", 4.0, -40, .5)
s.cam(1.0, 1.12, "860px", "700px")
s.ft("#s1_near", {"x": 0}, {"x": -60, "duration": 9, "ease": "none"}, 0)

# ---------------- piezas propias de las escenas 2–20 ----------------
def wide_bg(grad, x0=-400, w=3700):
    return f'<rect x="{x0}" y="-300" width="{w}" height="1680" fill="url(#{grad})"/>'

def lamp(x, y, gid, l=300):
    """Lámpara colgante con su cono de luz (grupo gid para encenderla)."""
    return (line(f"M{x} {y-l} V{y-30}", INK, 7) + f'<g id="{gid}">' + cone(x, y, 70, x, y + 560, 820, op=.55) + halo(x, y, 140) + "</g>"
            + rim(f"M{x-60} {y} Q{x} {y-60} {x+60} {y}Z", GOLD, 2))

def thought(x, y, s, gid, inner=""):
    """Nube de pensamiento con burbujas; inner va dentro (centrado en 0,0)."""
    b = (f'<circle cx="-70" cy="150" r="10" fill="#1B0E45" stroke="{VIO}" stroke-width="3"/><circle cx="-40" cy="110" r="16" fill="#1B0E45" stroke="{VIO}" stroke-width="3"/>'
         + rim("M-150 40 C-200 40 -200 -40 -150 -50 C-150 -110 -60 -120 -30 -80 C0 -130 100 -120 110 -60 C170 -60 180 30 120 40 C100 80 -120 80 -150 40Z", VIO, 3, "#140C30") + inner)
    return f'<g id="{gid}">' + F2.g(x, y, s, b) + "</g>"

def clock_anim(x, y, s, hid, mid):
    """Reloj de pared con manecillas animables (hid hora, mid minutos; girar con transformOrigin '50% 100%')."""
    t = "".join(line(f"M{90*math.sin(a):.0f} {-90*math.cos(a):.0f} L{76*math.sin(a):.0f} {-76*math.cos(a):.0f}", GOLD, 4 if i % 3 == 0 else 2) for i, a in enumerate(i * math.pi / 6 for i in range(12)))
    b = (rim("M-100 0 A100 100 0 1 0 100 0 A100 100 0 1 0 -100 0Z", GOLD, 5, "#120A2E") + t
         + f'<g id="{hid}"><path d="M0 0 V-50" stroke="{GOLD2}" stroke-width="7" stroke-linecap="round"/></g>'
         + f'<g id="{mid}"><path d="M0 0 V-78" stroke="{GOLD2}" stroke-width="4" stroke-linecap="round"/></g><circle r="7" fill="{GOLD}"/>')
    return F2.g(x, y, s, b)

def rings(x, y, cls, n=4, col=GOLD):
    return "".join(f'<circle class="{cls}" cx="{x}" cy="{y}" r="60" fill="none" stroke="{col}" stroke-width="4" opacity="0"/>' for _ in range(n))

HEAD = ("M-200 300 C-260 150 -280 -60 -200 -200 C-130 -320 60 -350 170 -260 C240 -200 260 -110 250 -40 L300 40 C310 55 300 65 280 66 "
        "L262 70 C268 100 262 120 250 130 C262 150 255 170 240 175 C250 210 230 240 190 240 L120 238 C110 270 110 300 120 330 L-200 330Z")

def head_profile(x, y, s, gid, cid, inner=""):
    """Gran perfil de cabeza mirando a la derecha, con interior recortado (clipPath cid)."""
    return (f'<defs><clipPath id="{cid}"><path d="{HEAD}" transform="translate({x} {y}) scale({s})"/></clipPath></defs>'
            f'<g id="{gid}">' + F2.g(x, y, s, f'<path d="{HEAD}" fill="#0E0926" stroke="{VIO}" stroke-width="{4/s:.2f}" filter="url(#glow)"/>')
            + f'<g clip-path="url(#{cid})">{inner}</g></g>')

def screen(x, y, w, h, gid, inner="", col=VIO):
    return (f'<g id="{gid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#140C30" stroke="{col}" stroke-width="4" filter="url(#glow)"/>'
            f'<rect x="{x+w/2-20}" y="{y+h}" width="40" height="40" fill="{INK}"/>{inner}</g>')

def flashlight_cone(x, y, gid, ang=0, ln=520):
    return (f'<g id="{gid}"><g transform="rotate({ang} {x} {y})"><path d="M{x} {y-14} L{x+ln} {y-140} L{x+ln} {y+140} L{x} {y+14}Z" fill="url(#coneH)"/>'
            + rim(f"M{x-60} {y-12} H{x} V{y+12} H{x-60}Z", GOLD, 2) + "</g></g>")

def sofa(x, y, w=520):
    return rim(f"M{x} {y} V{y-170} Q{x} {y-200} {x+30} {y-200} H{x+w-30} Q{x+w} {y-200} {x+w} {y-170} V{y}Z", VIO, 3, "#120A2E") + \
           rim(f"M{x-40} {y-110} H{x+40} V{y} H{x-40}Z M{x+w-40} {y-110} H{x+w+40} V{y} H{x+w-40}Z", VIO, 3, "#160D38")

def phone(x, y, s, gid):
    b = (rim("M-40 -75 H40 Q50 -75 50 -65 V65 Q50 75 40 75 H-40 Q-50 75 -50 65 V-65 Q-50 -75 -40 -75Z", GOLD, 3, INK)
         + f'<g id="{gid}"><rect x="-40" y="-62" width="80" height="120" rx="6" fill="{GOLD2}" filter="url(#glowB)"/>'
         + f'<rect x="-30" y="-40" width="60" height="16" rx="4" fill="{GOLD}"/></g>')
    return F2.g(x, y, s, b)

def heart(x, y, s): return F2.g(x, y, s, rim("M0 40 C-80 -10 -70 -80 -25 -80 C-5 -80 0 -60 0 -50 C0 -60 5 -80 25 -80 C70 -80 80 -10 0 40Z", GOLD, 3, "#1B0E45"))
def bolt(x, y, s): return F2.g(x, y, s, rim("M10 -90 L-40 10 H0 L-15 90 L45 -15 H5Z", GOLD, 3, "#1B0E45"))
def foot(x, y, s, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rim("M0 -40 C25 -40 28 -10 20 20 C15 40 -15 40 -18 20 C-26 -10 -24 -40 0 -40Z", GOLD, 3, "#1B0E45") + "".join(f'<circle cx="{-16+i*9}" cy="{-52-(i%2)*4}" r="5" fill="{GOLD}"/>' for i in range(5)) + "</g>"
def clover(x, y, s): return F2.g(x, y, s, "".join(rim(f"M0 0 C{-60*c} {-20*d} {-50*c} {-80*d} 0 {-40*d} C{50*c} {-80*d} {60*c} {-20*d} 0 0Z", GOLD, 3, "#1B0E45") for c, d in ((1, 1), (1, -1), (.0001, 1)) ) + line("M0 0 C10 40 20 70 40 90", GOLD, 4))
def laptop(x, y, s, gid):
    return F2.g(x, y, s, rim("M-110 -130 H110 V0 H-110Z", GOLD, 3, INK) + f'<g id="{gid}"><rect x="-96" y="-118" width="192" height="106" fill="#1B0E45"/>'
                + line("M-80 -40 L-40 -70 L0 -55 L40 -95 L80 -105", GOLD2, 4) + "</g>" + rim("M-140 0 H140 L120 20 H-120Z", GOLD, 3, INK))
def lotus(x, y, s):
    return F2.g(x, y, s, f'<ellipse cx="0" cy="20" rx="170" ry="26" fill="#1B0E45" stroke="{VIO}" stroke-width="2"/>'
                + "".join(rim(f"M0 0 C{-40*k-20} -30 {-30*k-10} -80 {-10*k} -100 C{10-10*k} -80 {20-10*k} -30 0 0Z", GOLD, 2.5, "#1B0E45") for k in (-2, -1, 0, 1, 2)))
def crate(x, y, w, h):
    return rim(f"M{x} {y} H{x+w} V{y-h} H{x}Z", GOLD, 3, "#2A1A0E") + line(f"M{x} {y-h/3} H{x+w} M{x} {y-2*h/3} H{x+w} M{x} {y} L{x+w} {y-h}", GOLD, 2, .5)

# 2 · 9–17 «di en voz alta… no pienses en un oso blanco»
s = Sc(2, 9.0, 17.0); S.append(s)
s.add(bg("bgD"), f'<rect x="1360" y="120" width="360" height="300" rx="6" fill="#140C30" stroke="{VIO}" stroke-width="3"/>', line("M1540 120 V420 M1360 270 H1720", VIO, 4, .8),
      lamp(860, 330, "s2_light"), f'<path d="M-400 900 H2320 V1500 H-400Z" fill="#0A0620"/>',
      rim("M420 760 H1300 V782 H420Z M460 782 V900 M1260 782 V900", VIO, 2, "#120A2E"), bell(860, 760, 1.0, "s2bell"),
      halo(620, 640, 220), person("s2p", 620, 900, 1.6, GOLD, "sit"),
      '<g id="s2bub" opacity="0">', thought(820, 250, 1.1, "s2th", '<g id="s2bearw" opacity="0">' + bear("s2bear", -40, 40, .45) + "</g>"), "</g>",
      '<g id="s2_near">', rim("M-400 1080 V980 C200 960 400 1000 700 990 L760 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s2_light", 0, .6)
s.fin("#s2bub", 3.0, .8); s.ft("#s2th", {"scale": .5, "transformOrigin": "20% 100%"}, {"scale": 1, "duration": .8, "ease": "back.out(1.7)"}, 3.0)
s.ft("#s2bearw", {"opacity": 0, "scale": .3, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .8, "ease": "back.out(2)"}, 6.7)
s.head("s2p", 1.0, -10, .5); s.head("s2p", 7.0, -18, .4)
s.cam(1.08, 1.2, "760px", "520px")
s.ft("#s2_near", {"x": 0}, {"x": -50, "duration": 8, "ease": "none"}, 0)

# 3 · 17–26 «si el oso aparece, toca la campana»
s = Sc(3, 17.0, 26.0); S.append(s)
s.add(bg("bgD"), '<g id="s3_light">', halo(960, 520, 520), cone(960, -60, 160, 960, 900, 1300, op=.45), "</g>",
      f'<path d="M-400 860 H2320 V1500 H-400Z" fill="#0A0620"/>', rim("M300 860 H1620 V880 H300Z", VIO, 2, "#120A2E"),
      '<g id="s3bw">', bell(960, 850, 3.2, "s3bell"), "</g>", rings(960, 600, "s3r", 4),
      '<g id="s3hand">', F2.hand(960, 220, .9, 1).replace('translate(960 220) scale(0.9 0.9)', 'translate(960 220) scale(0.9 -0.9)'), "</g>",
      '<g id="s3peek" opacity="0">', bear("s3bear", -60, 900, .9, .6), "</g>",
      '<g id="s3_near">', rim("M-400 1080 V1010 C300 990 600 1020 900 1010 L960 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s3_light", 0, 1)
s.ft("#s3hand", {"y": -380}, {"y": 0, "duration": .9, "ease": "power2.out"}, 1.0)
s.to("#s3hand", {"y": 40, "duration": .15, "yoyo": True, "repeat": 3}, 2.0)
s.ft("#s3bell", {"rotation": -6, "transformOrigin": "50% 100%"}, {"rotation": 6, "duration": .12, "yoyo": True, "repeat": 9, "ease": "sine.inOut"}, 2.0)
s.J(f"tl.fromTo('#s3 .s3r',{{attr:{{r:60}},opacity:.9}},{{attr:{{r:520}},opacity:0,duration:1.4,ease:'power1.out',stagger:.3}},{s.T(2.1)});")
s.fin("#s3peek", 5.5, 1.2, .7); s.ft("#s3peek", {"x": 0}, {"x": 260, "duration": 3, "ease": "power1.out"}, 5.5)
s.cam(1.0, 1.1, "960px", "640px")
s.ft("#s3_near", {"x": 0}, {"x": -60, "duration": 9, "ease": "none"}, 0)

# 4 · 26–38 «la campana sonó una y otra vez, más de una vez por minuto… nadie tenía un oso en la cabeza»
s = Sc(4, 26.0, 38.0); S.append(s)
s.add(bg("bgA"), lamp(760, 320, "s4_light"), f'<path d="M-400 880 H2320 V1500 H-400Z" fill="#0A0620"/>',
      clock_anim(1480, 280, 1.3, "s4h", "s4m"), rim("M420 760 H1100 V782 H420Z M460 782 V880 M1060 782 V880", VIO, 2, "#120A2E"),
      bell(760, 760, 1.3, "s4bell"), rings(760, 640, "s4r", 8), halo(560, 640, 200), person("s4p", 560, 880, 1.6, GOLD, "sit"),
      "".join(f'<g class="s4bears" opacity="0">' + bear(f"s4b{i}", x, y, .22, .7) + "</g>" for i, (x, y) in enumerate([(300, 300), (1150, 220), (980, 470), (420, 520), (1700, 560), (1250, 640)])),
      '<g id="s4_near">', rim("M1300 1080 L1360 960 H1900 L1960 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s4_light", 0, .6)
s.ft("#s4m", {"rotation": 0, "transformOrigin": "50% 100%"}, {"rotation": 1440, "duration": 11, "ease": "none"}, .5)
s.ft("#s4h", {"rotation": 0, "transformOrigin": "50% 100%"}, {"rotation": 120, "duration": 11, "ease": "none"}, .5)
for k in range(8):
    t = 1.0 + k * 1.1
    s.ft("#s4bell", {"rotation": -7, "transformOrigin": "50% 100%"}, {"rotation": 7, "duration": .1, "yoyo": True, "repeat": 3, "ease": "sine.inOut", "immediateRender": False}, t)
s.J(f"tl.fromTo('#s4 .s4r',{{attr:{{r:40}},opacity:.9}},{{attr:{{r:340}},opacity:0,duration:1.2,ease:'power1.out',stagger:1.1}},{s.T(1.0)});")
s.J(f"tl.fromTo('#s4 .s4bears',{{opacity:0,y:30}},{{opacity:1,y:-20,duration:1,stagger:.6,ease:'power2.out'}},{s.T(6.0)});")
s.arm("#s4p_a1", 1.0, -20, .25, 15)
s.cam(1.0, 1.12, "900px", "560px")
s.ft("#s4_near", {"x": 0}, {"x": -70, "duration": 12, "ease": "none"}, 0)

# 5 · 38–43 «dinero, una pareja, paz, ese proyecto»
s = Sc(5, 38.0, 43.0); S.append(s)
s.add(bg("bgB"), ridge(51, 820, 30, "url(#hillF)", VIO), '<g id="s5_light">', halo(960, 540, 380), "</g>",
      person("s5p", 960, 880, 1.8, GOLD),
      '<g id="s5o1" opacity="0">', F2.bill(420, 330, 1.0, -12), F2.bill(520, 430, .8, 10), "</g>",
      '<g id="s5o2" opacity="0">', halo(1460, 420, 150), person("s5c1", 1420, 520, .8, VIO), person("s5c2", 1500, 520, .8, VIO, face=-1), "</g>",
      '<g id="s5o3" opacity="0">', lotus(430, 720, 1.0), "</g>",
      '<g id="s5o4" opacity="0">', laptop(1480, 760, 1.2, "s5scr"), "</g>",
      '<g id="s5_near">', ridge(52, 1000, 20, INK), "</g>")
s.lighton("#s5_light", 0, .8)
for i, t in enumerate((1.9, 2.4, 3.0, 3.8)): s.ft(f"#s5o{i+1}", {"opacity": 0, "scale": .6, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .6, "ease": "back.out(1.8)"}, t)
s.head("s5p", 1.9, -12, .4); s.head("s5p", 2.6, 12, .4); s.head("s5p", 3.6, 0, .4)
s.cam(1.06, 1.0, "960px", "560px")
s.ft("#s5_near", {"x": 0}, {"x": -40, "duration": 5, "ease": "none"}, 0)

# 6 · 43–58 «cuanto más lo persigues, más se te escapa… quédate hasta el final»
s = Sc(6, 43.0, 58.0); S.append(s)
s.add(bg("bgC"), sky(61, "bgC", 50, 420).split("</g>")[0].split('<rect')[0], halo(960, 470, 380, "sunG", .6),
      ridge(62, 520, 25, "url(#hillF)", VIO), f'<path d="M-400 520 H2320 V1500 H-400Z" fill="#1A0F3E" opacity=".6"/>',
      f'<path d="M940 520 L980 520 L1500 1080 L420 1080Z" fill="#2A1660"/>', line("M960 540 L960 1080", GOLD, 6, .5, 'stroke-dasharray="40 50"'),
      '<g id="s6door" opacity=".2">', F2.door(960, 520, .35), "</g>",
      '<g id="s6orbw">', f'<g id="s6orb"><circle cx="960" cy="720" r="34" fill="{GOLD2}" filter="url(#glowB)"/>' + halo(960, 720, 110) + "</g>", "</g>",
      '<g id="s6pw">', person("s6p", 960, 1060, 1.5, GOLD), "</g>",
      '<g id="s6_near">', "".join(tree(x, 1100, 1.5, INK) for x in (-120, 120, 1800, 2040)), "</g>")
s.walk("s6p", 0, 10, .24, 30)
s.ft("#s6orb", {"y": 0, "scale": 1, "transformOrigin": "50% 50%"}, {"y": -160, "scale": .45, "duration": 5, "ease": "power1.in"}, 2.5)
s.to("#s6orb", {"y": -190, "scale": .3, "transformOrigin": "50% 50%", "duration": 4, "ease": "sine.inOut"}, 7.5)
s.ft("#s6pw", {"y": 0, "scale": 1, "transformOrigin": "50% 100%"}, {"y": -60, "scale": .85, "duration": 12, "ease": "none"}, 0)
s.to("#s6door", {"opacity": 1, "duration": 1.2}, 10.0)
s.ft("#s6_near", {"x": 0, "scale": 1, "transformOrigin": "50% 100%"}, {"scale": 1.25, "duration": 15, "ease": "none"}, 0)
s.cam(1.0, 1.08, "960px", "560px")

# 7 · 58–71 «el nombre en la punta de la lengua… lavándote los dientes, aparece solo»
s = Sc(7, 58.0, 71.0); S.append(s)
s.add(wide_bg("bgD"), f'<path d="M-400 880 H3300 V1500 H-400Z" fill="#0A0620"/>',
      # café (izquierda)
      f'<rect x="200" y="120" width="560" height="380" fill="#140C30" stroke="{VIO}" stroke-width="3"/>',
      "".join(building(220 + i * 90, 500, 70, 120 + (i * 53) % 200, 700 + i, .3) for i in range(6)), line("M480 120 V500 M200 310 H760", VIO, 5, .7),
      '<g id="s7_l1">', cone(760, 380, 60, 760, 880, 760, op=.45), halo(760, 380, 120), "</g>", line("M760 0 V350", INK, 6), rim("M700 380 Q760 330 820 380Z", GOLD, 2),
      halo(560, 650, 200), person("s7a", 560, 880, 1.5, GOLD), person("s7b", 980, 880, 1.5, VIO, face=-1),
      rim("M640 760 H900 V776 H640Z M770 776 V880", VIO, 2, "#120A2E"), rim("M700 740 h30 v20 h-30z M820 740 h30 v20 h-30z", GOLD, 2, INK),
      '<g id="s7q" opacity="0">', thought(360, 330, .9, "s7qb", f'<text x="0" y="22" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="80" fill="{VIO}">?</text>'), "</g>",
      # baño (derecha)
      f'<rect x="2150" y="200" width="420" height="320" rx="10" fill="#1B0E45" stroke="{GOLD}" stroke-width="4" filter="url(#glow)"/>',
      '<g id="s7_l2">', halo(2360, 360, 260), "</g>", rim("M2100 760 H2640 V790 H2100Z M2160 790 V880 H2580 V790", VIO, 2, "#120A2E"),
      rim("M2300 740 C2300 700 2420 700 2420 740Z", VIO, 2, "#140C30"), person("s7c", 2360, 880, 1.5, GOLD),
      f'<g id="s7brush"><rect x="2385" y="640" width="70" height="10" rx="4" fill="{GOLD}" filter="url(#glow)"/></g>',
      '<g id="s7star" opacity="0">', thought(2140, 300, .9, "s7sb", rim("M0 -45 L13 -14 L46 -14 L20 6 L30 40 L0 20 L-30 40 L-20 6 L-46 -14 L-13 -14Z", GOLD, 3, GOLD2)), "</g>")
s.lighton("#s7_l1", 0, .8)
s.head("s7a", 2.6, -14, .4); s.ft("#s7a_a1", {"rotation": 0, "transformOrigin": "50% 0%"}, {"rotation": -150, "duration": .5}, 5.0)
s.fin("#s7q", 4.8, .6); s.ft("#s7qb", {"scale": 1}, {"scale": 1.08, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 7}, 5.6)
s.ft("#s7_cam", {"x": 0}, {"x": -1500, "duration": 1.6, "ease": "power2.inOut", "immediateRender": False}, 8.6)
s.to("#s7brush", {"x": 14, "duration": .15, "yoyo": True, "repeat": 13}, 9.4)
s.lighton("#s7_l2", 9.4, .6)
s.ft("#s7star", {"opacity": 0, "scale": .5, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .7, "ease": "back.out(2)"}, 11.6)
s.ft("#s7c_h", {"rotation": 0, "transformOrigin": "50% 100%"}, {"rotation": -12, "duration": .4}, 11.8)

# 8 · 71–83 «tengo que dormirme ya… medianoche, la una»
s = Sc(8, 71.0, 83.0); S.append(s)
s.add(bg("bgD"), f'<rect x="1260" y="120" width="420" height="360" rx="8" fill="#140C30" stroke="{VIO}" stroke-width="3"/>',
      '<g id="s8_light">', f'<circle cx="1520" cy="230" r="54" fill="{GOLD2}" filter="url(#glowB)"/>', halo(1520, 230, 200),
      f'<path d="M1270 470 L1680 470 L1300 900 L560 900Z" fill="{GOLD}" opacity=".12"/>', "</g>",
      line("M1470 120 V480 M1260 300 H1680", INK, 8), f'<path d="M-400 900 H2320 V1500 H-400Z" fill="#0A0620"/>',
      rim("M380 900 V700 H440 V780 H1180 V900Z", VIO, 3, "#120A2E"), rim("M440 780 H1180 V830 H440Z", VIO, 2, "#1B0E45"),
      rim("M450 740 C450 710 560 710 560 740 V780 H450Z", VIO, 2, "#2A1660"),
      '<g id="s8pw">', person("s8p", 520, 770, 1.6, GOLD, "lie"), "</g>",
      rim("M1240 900 V760 H1420 V900Z", VIO, 2, "#120A2E"),
      rim("M1260 760 V680 H1400 V760Z", GOLD, 3, INK),
      f'<g id="s8t1"><text x="1330" y="738" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="44" fill="{GOLD2}" filter="url(#glow)">12:00</text></g>',
      f'<g id="s8t2" opacity="0"><text x="1330" y="738" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="44" fill="{GOLD2}" filter="url(#glow)">1:00</text></g>',
      '<g id="s8_near">', rim("M-400 1080 V1000 H300 L360 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s8_light", 0, 1.2)
s.ft("#s8pw", {"y": 0}, {"y": -6, "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, 3.0)
s.ft("#s8p_h", {"rotation": 0, "transformOrigin": "50% 50%"}, {"rotation": -25, "duration": .6}, 6.4)
s.ft("#s8t1", {"scale": 1}, {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 1}, 7.4)
s.to("#s8t1", {"opacity": 0, "duration": .2}, 8.8); s.to("#s8t2", {"opacity": 1, "duration": .2}, 8.8)
s.ft("#s8pw", {"y": 0}, {"y": -6, "duration": .4, "yoyo": True, "repeat": 5, "ease": "sine.inOut", "immediateRender": False}, 9.4)
s.cam(1.0, 1.12, "900px", "720px")
s.ft("#s8_near", {"x": 0}, {"x": -40, "duration": 12, "ease": "none"}, 0)

# 9 · 83–91 «el esfuerzo se convierte en el obstáculo»
s = Sc(9, 83.0, 91.0); S.append(s)
s.add(bg("bgC"), halo(1500, 620, 380, "sunG", .8), ridge(91, 720, 30, "url(#hillF)", VIO),
      f'<path d="M-400 1500 V900 L2320 760 V1500Z" fill="#1A0F3E"/>',
      '<g id="s9rock">', F2.rock(1120, 900, 3.0, GOLD), "</g>",
      '<g id="s9pw">', halo(760, 720, 220), person("s9p", 800, 930, 1.6, GOLD), "</g>",
      '<g id="s9_near">', ridge(92, 1010, 25, INK), "</g>")
s.J("tl.set('#s9p',{rotation:22,transformOrigin:'50% 100%'}," + str(s.a) + ");")
s.J("tl.set(['#s9p_a1','#s9p_a2'],{rotation:-80,transformOrigin:'50% 0%'}," + str(s.a) + ");")
s.walk("s9p", 0, 8, .5, 12)
s.ft("#s9pw", {"x": 0}, {"x": 20, "duration": 8, "ease": "none"}, 0)
s.ft("#s9rock", {"scale": 1, "transformOrigin": "0% 100%"}, {"scale": 1.45, "duration": 4, "ease": "power1.in"}, 2.0)
s.ft("#s9rock", {"x": 0}, {"x": 8, "duration": .1, "yoyo": True, "repeat": 19, "immediateRender": False}, 4.0)
s.cam(1.0, 1.1, "960px", "780px")
s.ft("#s9_near", {"x": 0}, {"x": -50, "duration": 8, "ease": "none"}, 0)

# 10 · 91–96 «buscas pareja con desesperación… cada cita, un examen»
s = Sc(10, 91.0, 96.0); S.append(s)
s.add(bg("bgD"), f'<rect x="300" y="100" width="1320" height="420" fill="#140C30" stroke="{VIO}" stroke-width="3"/>',
      "".join(building(320 + i * 130, 520, 110, 140 + (i * 61) % 220, 1000 + i, .35) for i in range(10)), line("M960 100 V520", VIO, 6, .7),
      f'<path d="M-400 880 H2320 V1500 H-400Z" fill="#0A0620"/>', rim("M640 760 H1280 V780 H640Z M940 780 V880 H980 V780", VIO, 2, "#120A2E"),
      '<g id="s10_light">', halo(960, 700, 260), f'<path d="M950 740 V710 H970 V740Z" fill="#E8E2FF"/>', f'<ellipse cx="960" cy="700" rx="10" ry="18" fill="{GOLD2}" filter="url(#glowB)"/>', "</g>",
      person("s10a", 600, 880, 1.5, GOLD, "sit"), person("s10b", 1320, 880, 1.5, VIO, "sit", face=-1),
      '<g id="s10exam" opacity="0">', rim("M820 752 L1100 752 L1120 690 L840 690Z", GOLD, 2, "#E8E2FF"),
      "".join(f'<rect x="{860+i*60}" y="705" width="18" height="18" fill="none" stroke="#3A1670" stroke-width="3"/>' for i in range(4)),
      line("M868 714 l6 6 l10 -12 M928 714 l6 6 l10 -12", "#B0478F", 3), "</g>")
s.lighton("#s10_light", 0, .6)
s.ft("#s10exam", {"opacity": 0, "y": -30}, {"opacity": 1, "y": 0, "duration": .6, "ease": "back.out(2)"}, 3.0)
s.head("s10a", 1.0, 16, .4); s.ft("#s10a_b", {"x": -2}, {"x": 2, "duration": .08, "yoyo": True, "repeat": 25}, 1.5)
s.head("s10b", 3.4, -8, .4)
s.cam(1.0, 1.08, "960px", "700px")

# 11 · 96–103 «revisas tus ventas cada hora… miras el teléfono cada dos minutos»
s = Sc(11, 96.0, 103.0); S.append(s)
s.add(bg("bgD"), '<g id="s11_light">', halo(900, 380, 360), "</g>",
      screen(600, 160, 600, 360, "s11scr", line("M640 460 L720 420 L800 440 L880 360 L960 390 L1040 300 L1120 330 L1170 250", GOLD2, 6, 1, 'class="drw" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" filter="url(#glow)"')
             + "".join(f'<rect x="{650+i*90}" y="{470-(30+i*18)%120}" width="40" height="{(30+i*18)%120}" fill="{VIO}" opacity=".35"/>' for i in range(6))),
      clock_anim(1560, 240, .8, "s11h", "s11m"), f'<path d="M-400 860 H2320 V1500 H-400Z" fill="#0A0620"/>',
      rim("M420 740 H1500 V760 H420Z M460 760 V860 M1460 760 V860", VIO, 2, "#120A2E"),
      person("s11p", 900, 860, 1.5, GOLD, "sit", face=-1), '<g id="s11ph">', phone(1240, 700, .5, "s11glow"), "</g>",
      '<g id="s11_near">', rim("M-400 1080 V990 H500 L560 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s11_light", 0, .8)
s.J(f"drawIn('#s11 .drw',{s.T(.5)},2.2,0);")
s.ft("#s11m", {"rotation": 0, "transformOrigin": "50% 100%"}, {"rotation": 720, "duration": 7, "ease": "none"}, 0)
s.ft("#s11glow", {"opacity": 0}, {"opacity": 1, "duration": .15, "yoyo": True, "repeat": 9}, 3.4)
s.ft("#s11ph", {"y": 0, "rotation": 0}, {"y": -90, "rotation": -20, "transformOrigin": "50% 50%", "duration": .4, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, 4.0)
s.ft("#s11p_h", {"rotation": 0, "transformOrigin": "50% 100%"}, {"rotation": -20, "duration": .4, "yoyo": True, "repeat": 3}, 4.0)
s.cam(1.0, 1.1, "900px", "560px")

# 12 · 103–113 «no es mala suerte… es la forma en que tu mente está construida… volver al oso blanco»
s = Sc(12, 103.0, 113.0); S.append(s)
rooms = "".join(f'<rect class="s12room" x="{700+c*110}" y="{240+r*110}" width="80" height="70" rx="6" fill="{GOLD if (r+c)%3==0 else VIO}" opacity="0"/>' for r in range(5) for c in range(6))
s.add(bg("bgA"), '<g id="s12luck">', halo(960, 480, 260), clover(820, 480, 1.4), F2.dice(1100, 520, 1.2, 15), "</g>",
      '<g id="s12head" opacity="0">', head_profile(980, 480, 1.25, "s12hd", "s12clip", rooms + halo(960, 500, 400, "haloG", .4)), "</g>",
      '<g id="s12bw" opacity="0">', bear("s12bear", 1500, 930, .55, .7), "</g>",
      '<g id="s12_near">', ridge(121, 1020, 20, INK), "</g>")
s.lighton("#s12luck", 0, .6)
s.ft("#s12luck", {"opacity": 1}, {"opacity": 0, "scale": .8, "transformOrigin": "50% 50%", "duration": .8, "immediateRender": False}, 2.6)
s.fin("#s12head", 3.2, 1.0)
s.J(f"tl.fromTo('#s12 .s12room',{{opacity:0}},{{opacity:.8,duration:.3,stagger:.06}},{s.T(3.8)});")
s.fin("#s12bw", 7.0, .6); s.ft("#s12bw", {"x": 0}, {"x": -1400, "duration": 3.2, "ease": "none"}, 7.0)
s.J(f"walk('s12bear',{s.T(7.0)},3,.4,6);")
s.cam(1.0, 1.08, "960px", "520px")
s.ft("#s12_near", {"x": 0}, {"x": -60, "duration": 10, "ease": "none"}, 0)

# 13 · 113–121 «en 1994 Wegner publicó una explicación: la teoría de los procesos irónicos»
s = Sc(13, 113.0, 121.0); S.append(s)
s.add(bg("bgD"), lamp(1300, 300, "s13_light"), f'<path d="M-400 860 H2320 V1500 H-400Z" fill="#0A0620"/>',
      rim("M300 860 V600 H560 V860Z", VIO, 2, "#140C30"), "".join(f'<rect x="{320+i*40}" y="{620+(i%2)*14}" width="30" height="{110-(i%2)*14}" fill="#1B0E45" stroke="{VIO}" stroke-width="1.5"/>' for i in range(6)),
      rim("M700 760 H1700 V780 H700Z M740 780 V860 M1660 780 V860", VIO, 2, "#120A2E"),
      '<g id="s13mag">', rim("M820 750 L1180 730 L1200 520 L840 540Z", GOLD, 3, "#E8E2FF"), rim("M1200 520 L1560 540 L1580 750 L1220 730Z", GOLD, 3, "#E8E2FF"),
      f'<text x="1010" y="590" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="30" fill="#1B0E45" transform="rotate(-3 1010 590)">Psychological Review</text>',
      "".join(line(f"M{870} {620+i*22} L{1170} {604+i*22}", "#3A1670", 3, .6) for i in range(5)),
      "".join(line(f"M{1240} {580+i*22} L{1540} {596+i*22}", "#3A1670", 3, .6) for i in range(7)), "</g>",
      f'<g id="s13y" opacity="0"><text x="640" y="470" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="110" fill="{GOLD}" filter="url(#glow)">1994</text></g>',
      f'<g id="s13t" opacity="0"><text x="1390" y="470" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-size="38" fill="{GOLD2}" filter="url(#glow)">Ironic processes of mental control</text></g>',
      halo(1760, 700, 180), person("s13p", 1760, 860, 1.4, VIO, "sit", face=-1),
      '<g id="s13_near">', rim("M-400 1080 V1000 H400 L460 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s13_light", 0, .8)
s.ft("#s13mag", {"y": 40, "opacity": 0}, {"y": 0, "opacity": 1, "duration": .8, "ease": "power2.out"}, .4)
s.ft("#s13y", {"opacity": 0, "scale": .7, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .6, "ease": "back.out(2)"}, 2.0)
s.ft("#s13t", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0, "duration": .7}, 6.0)
s.arm("#s13p_a1", 1.0, -10, .2, 15)
s.cam(1.0, 1.1, "1200px", "600px")
s.ft("#s13_near", {"x": 0}, {"x": -50, "duration": 8, "ease": "none"}, 0)

# 14–16 · dentro de la cabeza: el operador y el vigilante
def mind(n, a, b):
    s = Sc(n, a, b)
    sc = f"s{n}"
    inner = (f'<rect x="200" y="-100" width="1600" height="1300" fill="#120A2E"/>' + "".join(f'<circle class="st" cx="{300+(i*137)%1400}" cy="{(i*89)%900}" r="2" fill="#fff"/>' for i in range(30))
             + f'<path d="M400 800 H1600" stroke="{VIO}" stroke-width="3" opacity=".5"/>')
    s.add(bg("bgA"), head_profile(960, 520, 1.55, f"{sc}hd", f"{sc}clip", inner))
    return s, sc

# 14 · 121–141 «dos procesos: el operador… el vigilante»
s, sc = mind(14, 121.0, 141.0); S.append(s)
s.add(f'<g id="s14opw" opacity="0">', halo(700, 640, 200), person("s14op", 700, 800, 1.1, GOLD), flashlight_cone(760, 620, "s14fl", -12, 460), "</g>",
      '<g id="s14i1" opacity="0">', thought(1110, 380, .55, "s14c1"), "</g>",
      '<g id="s14i2" opacity="0">', F2.g(1220, 470, .9, rim("M0 -45 L13 -14 L46 -14 L20 6 L30 40 L0 20 L-30 40 L-20 6 L-46 -14 L-13 -14Z", GOLD, 3, GOLD2)), "</g>",
      '<g id="s14i3" opacity="0">', f'<path d="M1080 600 A50 50 0 1 0 1150 560 A38 38 0 1 1 1080 600Z" fill="{GOLD2}" filter="url(#glow)"/>', "</g>",
      '<g id="s14vw" opacity="0">', screen(1080, 630, 230, 140, "s14scr", f'<rect x="1095" y="645" width="200" height="110" fill="{VIO}" opacity=".25"/>'), person("s14v", 1340, 800, 1.0, VIO, "sit", face=-1), "</g>")
s.fin("#s14opw", 6.0, .8)
s.ft("#s14fl", {"rotation": -10, "transformOrigin": "0% 50%"}, {"rotation": 10, "duration": 1.6, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, 7.0)
for i, t in enumerate((10.0, 11.4, 12.4)): s.ft(f"#s14i{i+1}", {"opacity": 0, "scale": .5, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .5, "ease": "back.out(2)"}, t)
s.to(["#s14i1", "#s14i2", "#s14i3"], {"opacity": .25, "duration": .6}, 13.4)
s.fin("#s14vw", 13.6, .8)
s.ft("#s14scr", {"opacity": .6}, {"opacity": 1, "duration": .3, "yoyo": True, "repeat": 11}, 14.5)
s.head("s14v", 15.5, 10, .4); s.head("s14v", 17.0, -6, .4)
s.cam(1.0, 1.1, "960px", "560px")

# 15 · 141–148 «para vigilar el oso blanco, el vigilante tiene que buscar osos blancos»
s, sc = mind(15, 141.0, 148.0); S.append(s)
s.add(person("s15op", 620, 800, 1.0, GOLD), screen(860, 380, 620, 380, "s15scr"), '<g id="s15bw" opacity="0">', bear("s15bear", 1030, 720, .7, .9), "</g>",
      halo(1560, 640, 200), person("s15v", 1580, 800, 1.1, VIO, "sit", face=-1))
s.ft("#s15bw", {"opacity": 0, "scale": .3, "transformOrigin": "50% 100%"}, {"opacity": 1, "scale": 1, "duration": 1, "ease": "back.out(1.6)"}, 2.0)
s.to("#s15bw", {"scale": 1.3, "transformOrigin": "50% 100%", "duration": 3, "ease": "power1.in"}, 3.2)
s.head("s15v", 1.6, -14, .3); s.ft("#s15v_b", {"x": -2}, {"x": 2, "duration": .08, "yoyo": True, "repeat": 20}, 3.0)
s.cam(1.0, 1.15, "1180px", "560px")

# 16 · 148–161 «tranquilo gana el operador; cansado… se debilita, el vigilante se queda solo»
s, sc = mind(16, 148.0, 161.0); S.append(s)
s.add('<g id="s16stand">', halo(700, 640, 200), person("s16op", 700, 800, 1.1, GOLD), flashlight_cone(760, 620, "s16fl", -8, 420), "</g>",
      '<g id="s16sit" opacity="0">', person("s16op2", 680, 800, 1.1, "#7A6A3A", "sit"), "</g>",
      screen(1100, 560, 260, 160, "s16scr"), person("s16v", 1400, 800, 1.0, VIO, "sit", face=-1),
      '<g id="s16bw" opacity="0">', bear("s16bear", 860, 820, 1.7, .55), "</g>")
s.ft("#s16fl", {"opacity": 1}, {"opacity": 1, "duration": .1}, 0)
s.to("#s16fl", {"opacity": .2, "duration": .12, "yoyo": True, "repeat": 5}, 3.5)
s.to("#s16stand", {"opacity": 0, "duration": .6}, 5.6); s.to("#s16sit", {"opacity": 1, "duration": .6}, 5.6)
s.ft("#s16bw", {"opacity": 0, "scale": .6, "transformOrigin": "50% 100%"}, {"opacity": .9, "scale": 1, "duration": 3, "ease": "power2.out"}, 8.0)
s.ft("#s16scr", {"opacity": .5}, {"opacity": 1, "duration": .3, "yoyo": True, "repeat": 15}, 7.0)
s.cam(1.0, 1.08, "960px", "560px")

# 17 · 161–171 «no mirar el celular mientras esperas un mensaje»
s = Sc(17, 161.0, 171.0); S.append(s)
s.add(bg("bgD"), f'<rect x="1300" y="140" width="380" height="320" rx="8" fill="#140C30" stroke="{VIO}" stroke-width="3"/>',
      '<g id="s17_light">', halo(1100, 300, 160), cone(1100, 300, 60, 1100, 860, 700, op=.4), "</g>", line("M1100 0 V280", INK, 6), rim("M1050 300 Q1100 255 1150 300Z", GOLD, 2),
      f'<path d="M-400 860 H2320 V1500 H-400Z" fill="#0A0620"/>', sofa(420, 860, 560), halo(700, 640, 200),
      person("s17p", 700, 860, 1.5, GOLD, "sit"), rim("M1080 780 H1380 V796 H1080Z M1100 796 V860 M1360 796 V860", VIO, 2, "#120A2E"),
      '<g id="s17ph">', F2.g(1230, 772, .55, rim("M-80 -10 H80 V10 H-80Z", GOLD, 3, INK) + f'<g id="s17glow" opacity="0"><ellipse cx="0" cy="-10" rx="120" ry="22" fill="{GOLD2}" filter="url(#glowB)"/></g>'), "</g>",
      '<g id="s17_near">', rim("M1500 1080 L1540 950 H1900 L1940 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s17_light", 0, .6)
for t in (2.8, 5.0, 7.4): s.ft("#s17glow", {"opacity": 0}, {"opacity": 1, "duration": .15, "yoyo": True, "repeat": 3, "immediateRender": False}, t)
for t in (3.0, 5.2, 7.6): s.ft("#s17p_h", {"rotation": 0, "transformOrigin": "50% 100%"}, {"rotation": 22, "duration": .3, "yoyo": True, "repeat": 1, "immediateRender": False}, t)
s.ft("#s17p_a1", {"rotation": 0, "transformOrigin": "50% 0%"}, {"rotation": -40, "duration": .5}, 8.0)
s.cam(1.0, 1.1, "1000px", "720px")
s.ft("#s17_near", {"x": 0}, {"x": -50, "duration": 10, "ease": "none"}, 0)

# 18 · 171–178 «pensamientos, emociones, dolor y movimiento»
s = Sc(18, 171.0, 178.0); S.append(s)
xs = [420, 800, 1180, 1560]
s.add(bg("bgD"), f'<path d="M-400 820 H2320 V1500 H-400Z" fill="#0A0620"/>',
      "".join(rim(f"M{x-90} 820 V700 H{x+90} V820Z", VIO, 2, "#140C30") for x in xs),
      f'<g id="s18spot">' + cone(420, -40, 120, 420, 700, 380, op=.55) + halo(420, 560, 180) + "</g>",
      '<g id="s18o1" opacity=".15">', thought(420, 560, .6, "s18c"), "</g>",
      '<g id="s18o2" opacity=".15">', heart(800, 590, 1.1), "</g>",
      '<g id="s18o3" opacity=".15">', bolt(1180, 580, 1.1), "</g>",
      '<g id="s18o4" opacity=".15">', foot(1520, 600, 1.0, -15), foot(1600, 560, 1.0, 15), "</g>",
      '<g id="s18_near">', crowd(181, 1080, 8, 1.6, INK, VIO, "s18hd"), "</g>")
for i, t in enumerate((2.8, 3.9, 5.0, 5.9)):
    s.to("#s18spot", {"x": xs[i] - 420, "duration": .4, "ease": "power2.inOut"}, t - .4)
    s.ft(f"#s18o{i+1}", {"opacity": .15, "scale": .8, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": .4, "ease": "back.out(2)"}, t)
s.J(f"bob('#s18 .s18hd',{s.a},7);")
s.cam(1.0, 1.06, "960px", "640px")

# 19 · 178–196 «efecto rebote: lo reprimido vuelve con más fuerza»
s = Sc(19, 178.0, 196.0); S.append(s)
s.add(bg("bgB"), '<g id="s19_light">', cone(1000, -60, 140, 1000, 900, 1000, op=.5), floor_glow(1000, 900, 560, 80, .5), "</g>",
      f'<path d="M-400 900 H2320 V1500 H-400Z" fill="#0C0722"/>',
      '<g id="s19bw">', bear("s19bear", 1000, 900, .6, .9), "</g>",
      '<g id="s19spring" opacity="0">', line("M1100 900 l-30 -20 l60 -20 l-60 -20 l60 -20 l-60 -20 l30 -20", GOLD, 5), "</g>",
      '<g id="s19box">', crate(1000, 900, 260, 200), "</g>", '<g id="s19lid">', rim("M990 700 H1270 V680 H990Z", GOLD, 3, "#2A1A0E"), "</g>",
      halo(700, 700, 220), person("s19p", 700, 900, 1.6, GOLD),
      '<g id="s19_near">', ridge(191, 1020, 20, INK), "</g>")
s.J("tl.set('#s19lid',{rotation:-70,transformOrigin:'0% 100%'}," + str(s.a) + ");")
s.lighton("#s19_light", 0, .8)
s.ft("#s19p_a1", {"rotation": 0, "transformOrigin": "50% 0%"}, {"rotation": -85, "duration": .6}, 3.6)
s.to("#s19bw", {"x": 130, "y": 0, "scale": .45, "transformOrigin": "50% 100%", "duration": 2.4, "ease": "power2.in"}, 4.0)
s.to("#s19lid", {"rotation": 0, "transformOrigin": "0% 100%", "duration": .4, "ease": "bounce.out"}, 6.6)
s.to("#s19bw", {"opacity": 0, "duration": .1}, 6.6)
s.ft("#s19box", {"x": -5}, {"x": 5, "duration": .07, "yoyo": True, "repeat": 40}, 10.5)
s.to("#s19lid", {"rotation": -120, "y": -200, "transformOrigin": "0% 100%", "duration": .5, "ease": "power3.out"}, 13.8)
s.to("#s19spring", {"opacity": 1, "duration": .1}, 13.9)
s.ft("#s19bw", {"opacity": 1, "x": 130, "y": 0, "scale": .45, "transformOrigin": "50% 100%"}, {"opacity": 1, "x": -40, "y": -260, "scale": 1.35, "duration": .8, "ease": "back.out(2.2)", "immediateRender": False}, 13.9)
s.head("s19p", 14.0, -20, .3)
s.cam(1.0, 1.1, "1000px", "700px")
s.ft("#s19_near", {"x": 0}, {"x": -70, "duration": 18, "ease": "none"}, 0)

# 20 · 196–204 «un péndulo: no moverlo en cierta dirección… justo ahí se movía más»
s = Sc(20, 196.0, 204.0); S.append(s)
s.add(bg("bgD"), '<g id="s20_light">', halo(960, 760, 420), "</g>",
      f'<ellipse cx="960" cy="860" rx="520" ry="120" fill="#140C30" stroke="{VIO}" stroke-width="3"/>',
      line("M440 860 H1480 M960 740 V980", VIO, 2, .6), f'<g id="s20x" opacity=".4">' + line("M1380 830 l60 60 M1440 830 l-60 60", GOLD, 8, 1, 'filter="url(#glow)"') + "</g>",
      F2.hand(960, 160, .7, 1).replace('translate(960 160) scale(0.7 0.7)', 'translate(960 160) scale(0.7 -0.7)'),
      '<g id="s20pend">', line("M960 210 V760", "#E8E2FF", 3), f'<circle cx="960" cy="790" r="34" fill="{GOLD}" filter="url(#glowB)"/>', "</g>",
      '<g id="s20_near">', rim("M-400 1080 V1010 C300 990 600 1020 900 1010 L960 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s20_light", 0, .6)
s.ft("#s20pend", {"rotation": -4, "transformOrigin": "50% 0%"}, {"rotation": 4, "duration": .7, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, .3)
s.to("#s20pend", {"rotation": -28, "transformOrigin": "50% 0%", "duration": .75, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, 3.2)
s.to("#s20x", {"opacity": 1, "duration": .4}, 4.6)
s.ft("#s20x", {"scale": 1}, {"scale": 1.2, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 5, "immediateRender": False}, 6.0)
s.cam(1.0, 1.1, "960px", "640px")
