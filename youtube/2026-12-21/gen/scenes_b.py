# Escenas 21–41 del video 2026-12-21.
from lib2 import *
S = []
door, clock = F2.door, F2.clock

FLOOR = lambda y, c="#0A0620": f'<path d="M-400 {y} H2320 V1500 H-400Z" fill="{c}"/>'

def palm(x, y, s=1.0, c=INK):
    fr = "".join(f'<path d="M0 -300 Q{dx*.5} {-330+dy*.4} {dx} {-300+dy}" fill="none" stroke="{c}" stroke-width="14" stroke-linecap="round"/>'
                 for dx, dy in ((-150, 40), (-120, 90), (150, 40), (120, 90), (-40, -60), (60, -50)))
    return g(x, y, s, f'<path d="M-10 0 Q10 -150 -6 -300 L8 -300 Q26 -150 10 0Z" fill="{c}"/>' + fr)

def hut(x, y, w, h, seed=0):
    lit = seed % 2 == 0
    return (f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#140B30" stroke="{VIO}" stroke-width="2"/>'
            f'<path d="M{x-20} {y-h} L{x+w/2} {y-h-70} L{x+w+20} {y-h}Z" fill="#0E0926" stroke="{VIO}" stroke-width="2"/>'
            f'<rect x="{x+w/2-18}" y="{y-60}" width="36" height="60" fill="{GOLD if lit else "#1B0E45"}" opacity="{.8 if lit else 1}"/>')

def stack(x, y, n, s=1.0, c=GOLD):
    """Montón de billetes: n billetes apilados vistos de lado."""
    return g(x, y, s, "".join(f'<rect x="-90" y="{-i*10-10}" width="180" height="10" rx="2" fill="#0E1F12" stroke="{c}" stroke-width="2"/>' for i in range(n))
             + f'<text x="0" y="{-n*10-16}" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="34" fill="{c}">$</text>')

def target(x, y, s=1.0):
    return g(x, y, s, "".join(f'<circle r="{r}" fill="{"#1B0E45" if i%2 else INK}" stroke="{GOLD if i%2==0 else VIO}" stroke-width="4"/>' for i, r in enumerate((110, 80, 50, 22)))
             + f'<circle r="8" fill="{GOLD2}"/>' + line("M0 110 L-40 240 M0 110 L40 240", VIO, 6))

def bed(x, y, s=1.0):
    return g(x, y, s, rim("M-260 0 V-90 H260 V0Z", VIO, 2, "#120A2E") + rim("M-260 -90 V-200 H-230 V-90Z", VIO, 2, "#140C30")
             + rim("M-220 -90 Q-220 -122 -180 -122 H-120 Q-90 -122 -90 -90Z", "#C9BFFF", 2, "#2A1B55")
             + rim("M-120 -96 H250 V-70 H-120Z", VIO, 2, "#1B0E45") + line("M-250 0 V40 M250 0 V40", VIO, 6))

def window_moon(x, y, w=300, h=360):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#140C30" stroke="{VIO}" stroke-width="4"/>'
            + halo(x + w * .62, y + h * .34, 170) + f'<circle cx="{x+w*.62}" cy="{y+h*.34}" r="52" fill="{GOLD2}" filter="url(#glowB)"/>'
            + line(f"M{x+w/2} {y} V{y+h} M{x} {y+h/2} H{x+w}", INK, 10))

def armchair(x, y, s=1.0, c=VIO):
    return g(x, y, s, rim("M-110 0 V-150 Q-110 -190 -70 -190 H70 Q110 -190 110 -150 V0Z", c, 2, "#120A2E")
             + rim("M-140 0 V-90 H-100 V0Z M140 0 V-90 H100 V0Z", c, 2, "#140C30") + line("M-110 0 V30 M110 0 V30", c, 6))

def cloud_dark(cid, x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><g id="{cid}">' + rim(
        "M-120 20 C-160 20 -170 -30 -130 -45 C-130 -95 -60 -105 -40 -70 C-20 -120 60 -115 70 -65 C120 -80 150 -20 110 10 C110 30 80 40 60 30 H-90 C-110 40 -120 30 -120 20Z",
        VIO, 3, "#1A1030") + "".join(line(f"M{x2} 40 l-10 40", VIO, 3, .6) for x2 in (-60, -10, 40)) + "</g></g>"

def orb(oid, x, y, r=40):
    return f'<g id="{oid}">' + halo(x, y, r * 3.5) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GOLD2}" filter="url(#glowB)"/></g>'

# 21 · 204–217 La prensa aprieta la esfera; luego caen billetes (dinero de verdad).
s = Sc(21, 204.0, 217.0); S.append(s)
s.add(bg("bgD"), '<g id="s21_light">', halo(960, 470, 380), "</g>", FLOOR(860),
      rim("M640 860 V160 H700 V860Z M1220 860 V160 H1280 V860Z M620 120 H1300 V180 H620Z", VIO, 3, "#120A2E"),
      rim("M930 20 H990 V120 H930Z", VIO, 2, "#1B0E45"), line("M860 40 H1060", VIO, 8),
      '<g id="s21top">', rim("M700 230 H1220 V290 H700Z", GOLD, 3, "#1B0E45"), line("M960 120 V230", GOLD, 14), "</g>",
      rim("M700 760 H1220 V820 H700Z", GOLD, 3, "#1B0E45"),
      f'<g id="s21orbw"><g id="s21orb"><circle cx="960" cy="640" r="110" fill="{GOLD2}" filter="url(#glowB)"/><circle cx="960" cy="640" r="70" fill="#FFF8DE"/></g></g>',
      person("s21p", 1480, 860, 1.5, GOLD, face=-1),
      '<g id="s21bills">', *[f'<g class="s21b">{F2.bill(x, -120, .7, r)}</g>' for x, r in ((300, 20), (560, -15), (820, 10), (1100, -25), (1380, 15), (1640, -8))], "</g>",
      '<g id="s21_near">', rim("M-400 1080 V990 C100 960 400 1000 760 990 L800 1080Z", VIO, 1, INK), rim("M1300 1080 L1360 970 H1900 V1080Z", VIO, 1, INK), "</g>")
s.lighton("#s21_light", 0, 1)
s.ft("#s21top", {"y": 0}, {"y": 240, "duration": 5, "ease": "power1.in"}, .5)
s.ft("#s21orb", {"scaleY": 1, "scaleX": 1}, {"scaleY": .55, "scaleX": 1.25, "transformOrigin": "50% 100%", "duration": 5, "ease": "power1.in"}, .5)
s.ft("#s21orb", {"x": -4}, {"x": 4, "duration": .06, "yoyo": True, "repeat": 40}, 4.5)
s.head("s21p", 1, 12, .5); s.arm("#s21p_a1", 3.5, -30, .4)
s.ft("#s21 .s21b", {"y": 0, "rotation": 0}, {"y": 1300, "rotation": 60, "transformOrigin": "50% 50%", "duration": 3.2, "ease": "power1.in", "stagger": .25}, 8.8)
s.cam(1.0, 1.1, "960px", "560px")
s.ft("#s21_near", {"x": 0}, {"x": -80, "duration": 13, "ease": "none"}, 0)

# 22 · 217–228 Un pueblo de la India al atardecer; llegan los investigadores.
s = Sc(22, 217.0, 228.0); S.append(s)
s.add(sky(221, "bgC", 40, 500), '<g id="s22_light">', halo(1300, 640, 480, "sunG"), "</g>",
      rim("M1180 640 V460 H1210 V400 H1240 V320 L1270 250 L1300 320 V400 H1330 V460 H1360 V640Z", "#B0478F", 2, "#2A1550"),
      ridge(222, 650, 20, "url(#hillF)", VIO),
      *[hut(x, 760, w, h, i) for i, (x, w, h) in enumerate(((120, 200, 150), (380, 170, 130), (1500, 220, 160), (1760, 180, 120)))],
      FLOOR(760, "#1A0F3E"),
      rim("M720 620 L1040 590 L1060 640 L700 660Z", GOLD, 2, "#3A1E78"), line("M730 650 V780 M1040 630 V780", VIO, 6),
      rim("M760 780 H1010 V800 H760Z", VIO, 2, "#140C30"), target(900, 700, .35),
      person("s22a", 1900, 800, 1.35, GOLD, face=-1), person("s22v1", 640, 790, 1.2, VIO), person("s22v2", 1120, 790, 1.2, VIO, face=-1),
      '<g id="s22_near">', palm(150, 1080, 1.6), palm(1780, 1080, 1.4), rim("M-400 1080 V1010 C300 990 900 1020 1400 1000 C1800 990 2100 1010 2320 1000 V1080Z", "#B0478F", 1, INK), "</g>")
s.lighton("#s22_light", 0, 1.5)
s.ft("#s22a", {"x": 0}, {"x": 520 / 1.35, "duration": 4.5, "ease": "power1.out"}, .5)
s.walk("s22a", .5, 4.5)
s.head("s22v1", 2.5, 10, .5); s.head("s22v2", 3.0, -8, .5)
s.arm("#s22v1_a1", 6.5, -60, .4, 3)
s.cam(1.0, 1.12, "960px", "700px", 0, -40)
s.ft("#s22_near", {"x": 0}, {"x": -120, "duration": 11, "ease": "none"}, 0)

# 23 · 228–236 Los juegos: diana y pelotas, números, rompecabezas, reloj de arena.
s = Sc(23, 228.0, 236.0); S.append(s)
cards = "".join(f'<g class="s23c">{rim(f"M{x} 600 h90 v120 h-90z", VIO, 2, "#140C30")}<text x="{x+45}" y="680" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="56" fill="{GOLD}">{n}</text></g>'
                for x, n in ((620, 7), (730, 3), (840, 9), (950, 4)))
pieces = "".join(f'<g class="s23z">{rim(f"M{x} {y} h60 v20 a14 14 0 1 0 0 24 v20 h-60 v-20 a14 14 0 1 1 0 -24z", GOLD if k%2 else VIO, 2, "#1B0E45")}</g>'
                 for k, (x, y) in enumerate(((1180, 640), (1270, 610), (1210, 700), (1300, 690))))
s.add(bg("bgD"), '<g id="s23_light">', cone(960, 160, 80, 960, 820, 1300, op=.5), halo(960, 170, 140), "</g>", line("M960 0 V150", INK, 6),
      rim("M900 170 Q960 120 1020 170Z", GOLD, 2), FLOOR(860), rim("M300 780 H1620 V810 H300Z M340 810 V900 M1580 810 V900", VIO, 2, "#120A2E"),
      target(420, 560, .9), cards, pieces,
      g(1500, 700, 1.0, rim("M-50 -90 H50 L8 -10 L50 70 H-50 L-8 -10Z", GOLD, 3, "#1B0E45") + rim("M-60 -100 H60 V-88 H-60Z M-60 70 H60 V82 H-60Z", GOLD, 2)),
      '<g id="s23sand">', f'<path d="M-30 30 H30 L46 66 H-46Z" transform="translate(1500 700)" fill="{GOLD}" opacity=".85"/>', "</g>",
      f'<g id="s23ball"><circle cx="1000" cy="760" r="20" fill="{GOLD}" filter="url(#glow)"/></g>',
      person("s23p", 1120, 900, 1.5, GOLD, face=-1),
      '<g id="s23_near">', rim("M-400 1080 V1000 H500 L540 1080Z", VIO, 1, INK), rim("M1500 1080 L1540 990 H2320 V1080Z", VIO, 1, INK), "</g>")
s.lighton("#s23_light", 0, .8)
s.arm("#s23p_a2", .6, -120, .3)
s.ft("#s23ball", {"x": 0, "y": 0}, {"x": -580, "y": -200, "duration": .8, "ease": "power1.out"}, 1.0)
s.ft("#s23 .s23c", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": .4, "stagger": .2}, 3.2)
s.ft("#s23 .s23z", {"opacity": 0, "rotation": -40}, {"opacity": 1, "rotation": 0, "transformOrigin": "50% 50%", "duration": .4, "stagger": .2}, 4.4)
s.ft("#s23sand", {"scaleY": .2}, {"scaleY": 1, "transformOrigin": "50% 100%", "duration": 8, "ease": "none"}, 0)
s.cam(1.08, 1.0, "960px", "700px")
s.ft("#s23_near", {"x": 0}, {"x": 60, "duration": 8, "ease": "none"}, 0)

# 24 · 236–251 Tres premios: pequeño, mediano y enorme (cinco meses).
s = Sc(24, 236.0, 251.0); S.append(s)
s.add(bg("bgA"), FLOOR(840, "#0C0722"),
      *[rim(f"M{x-170} 760 H{x+170} V780 H{x-170}Z M{x-140} 780 V840 M{x+140} 780 V840", VIO, 2, "#120A2E") for x in (420, 960, 1500)],
      '<g id="s24a">', stack(420, 760, 2, .8, VIO), "</g>",
      '<g id="s24b">', stack(960, 760, 6, .9, "#C9BFFF"), "</g>",
      '<g id="s24c">', halo(1500, 560, 380), stack(1500, 760, 26, 1.0, GOLD),
      *[f'<g class="s24f">{F2.bill(x, y, .55, r)}</g>' for x, y, r in ((1340, 430, -20), (1660, 400, 18), (1500, 330, 5))], "</g>",
      person("s24p1", 420, 980, 1.2, VIO), person("s24p2", 960, 980, 1.2, VIO), person("s24p3", 1500, 980, 1.3, GOLD),
      '<g id="s24_near">', rim("M-400 1080 V1040 H2320 V1080Z", VIO, 1, INK), "</g>")
s.lighton("#s24a", 1.4, .6); s.lighton("#s24b", 3.9, .6); s.lighton("#s24c", 6.8, 1.0)
s.ft("#s24 .s24f", {"y": 20}, {"y": -20, "duration": 1.2, "yoyo": True, "repeat": 5, "ease": "sine.inOut", "stagger": .3}, 7.5)
s.head("s24p3", 7.2, -15, .5); s.arm("#s24p3_a2", 9.5, -60, .5)
s.cam(1.0, 1.1, "1500px", "600px")

# 25 · 251–264 El del premio enorme juega peor: tensión, sudor, pelotas fuera.
s = Sc(25, 251.0, 264.0); S.append(s)
s.add(bg("bgD"), '<g id="s25_light">', halo(1400, 480, 360), "</g>", FLOOR(860),
      target(1400, 500, 1.1),
      *[f'<circle class="s25m" cx="{x}" cy="{y}" r="16" fill="{GOLD}" opacity=".85"/>' for x, y in ((1180, 820), (1640, 300), (1660, 790), (1150, 330))],
      f'<g id="s25ball"><circle cx="640" cy="560" r="18" fill="{GOLD}" filter="url(#glow)"/></g>',
      person("s25p", 520, 860, 1.7, GOLD),
      *[f'<path class="s25sw" d="M{x} 470 q-8 14 0 22 q8 -8 0 -22z" fill="#C9BFFF" opacity="0"/>' for x in (470, 560)],
      *[line(f"M{x} {y} l{dx} {dy}", VIO, 3, .7, f'class="s25t"') for x, y, dx, dy in ((420, 430, -40, -20), (600, 420, 40, -24), (430, 520, -50, 0), (610, 510, 50, 0))],
      '<g id="s25bill" opacity="0">', F2.bill(980, 420, 1.1, -8), "</g>",
      '<g id="s25_near">', rim("M-400 1080 V990 C200 970 600 1000 900 990 L940 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s25_light", 0, .8)
for k, t in enumerate((1.0, 4.0, 7.0)):
    s.arm("#s25p_a2", t, -130, .2, 1)
    s.ft("#s25ball", {"x": 0, "y": 0, "opacity": 1}, {"x": 560 + k * 40, "y": (-320, 300, -260)[k], "duration": .7, "ease": "power1.out"}, t + .2)
s.ft("#s25 .s25sw", {"opacity": 0, "y": 0}, {"opacity": 1, "y": 60, "duration": .9, "repeat": 6, "stagger": .4}, 2.5)
s.ft("#s25 .s25t", {"opacity": 0}, {"opacity": .8, "duration": .15, "yoyo": True, "repeat": 20}, 2.0)
s.ft("#s25p_b", {"x": -2}, {"x": 2, "duration": .05, "yoyo": True, "repeat": 80}, 3.0)
s.fin("#s25bill", 10.6, .6)
s.cam(1.0, 1.1, "900px", "560px")

# 26 · 264–280 Beilock y los golfistas expertos: el green de noche.
s = Sc(26, 264.0, 280.0); S.append(s)
s.add(sky(261, "bgA", 60, 520), ridge(262, 620, 25, "url(#hillF)", VIO), *[tree(x, 640, .6, "#1A0F3E") for x in (120, 300, 1620, 1820)],
      '<g id="s26_light">', halo(1360, 640, 360), "</g>",
      f'<ellipse cx="1060" cy="800" rx="760" ry="150" fill="#2A1660" stroke="{VIO}" stroke-width="3"/>',
      f'<ellipse cx="1360" cy="790" rx="26" ry="9" fill="#05030C"/>', line("M1360 790 V560", "#E8E2FF", 4),
      rim("M1360 560 L1450 585 L1360 610Z", GOLD, 2, GOLD),
      person("s26p", 760, 820, 1.4, GOLD), f'<g id="s26club">{line("M770 650 L840 810", "#C9BFFF", 6)}</g>',
      f'<g id="s26ball"><circle cx="860" cy="805" r="10" fill="#FFFFFF" filter="url(#glow)"/></g>',
      person("s26b", 300, 830, 1.2, VIO), rim("M330 640 h46 v60 h-46z", VIO, 2, "#1B0E45"),
      '<g id="s26_near">', rim("M-400 1080 V960 C300 920 800 990 1200 960 C1600 940 2000 980 2320 950 V1080Z", VIO, 1, INK), "</g>")
s.lighton("#s26_light", 0, 1.2)
s.ft("#s26club", {"rotation": 0}, {"rotation": -18, "transformOrigin": "0% 0%", "duration": .6, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, 9.0)
s.ft("#s26ball", {"x": 0}, {"x": 500, "duration": 2.2, "ease": "power2.out"}, 10.2)
s.head("s26b", 3, 8, .5)
s.cam(1.0, 1.12, "1000px", "760px", 0, -60)
s.ft("#s26_near", {"x": 0}, {"x": -140, "duration": 16, "ease": "none"}, 0)

# 27 · 280–300 Primer plano: arcos de medición (vigila cada paso) → falla; sin vigilar → entra.
s = Sc(27, 280.0, 300.0); S.append(s)
s.add(bg("bgD"), f'<ellipse cx="960" cy="900" rx="1400" ry="320" fill="#2A1660" stroke="{VIO}" stroke-width="3"/>',
      '<g id="s27_light">', halo(1500, 760, 260), "</g>",
      f'<ellipse cx="1500" cy="790" rx="70" ry="22" fill="#05030C"/>',
      f'<g id="s27club">{rim("M520 -100 L600 700 L640 700 L560 -100Z", "#C9BFFF", 2, "#1B0E45")}{rim("M560 690 H760 V770 H560Z", GOLD, 3, "#1B0E45")}</g>',
      f'<g id="s27ball"><circle cx="840" cy="760" r="30" fill="#FFFFFF" filter="url(#glow)"/></g>',
      '<g id="s27arcs">', line("M600 520 A240 240 0 0 1 840 760", GOLD, 3, .9, 'stroke-dasharray="10 10"'), line("M760 660 L1000 660", GOLD, 3, .9, 'stroke-dasharray="8 8"'),
      line("M760 640 v40 M1000 640 v40", GOLD, 3), text(880, 640, "12°", 34, GOLD), line("M430 300 A170 170 0 0 1 600 470", GOLD, 3, .8, 'stroke-dasharray="10 10"'), "</g>",
      '<g id="s27think" opacity="0">', cloud_dark("s27cl", 1500, 280, .9), f'<circle cx="1500" cy="270" r="26" fill="{GOLD2}" filter="url(#glowB)"/>', "</g>",
      '<g id="s27_near">', rim("M-400 1080 V1030 H2320 V1080Z", VIO, 1, INK), "</g>")
s.lighton("#s27_light", 0, .8)
s.ft("#s27arcs", {"opacity": 0}, {"opacity": 1, "duration": 1.2}, 2.5)
s.ft("#s27club", {"rotation": 0}, {"rotation": -8, "transformOrigin": "50% 0%", "duration": .5, "yoyo": True, "repeat": 1}, 9.5)
s.ft("#s27ball", {"x": 0, "y": 0}, {"x": 600, "y": -140, "duration": 1.6, "ease": "power2.out"}, 10.4)
s.to("#s27arcs", {"opacity": 0, "duration": .6}, 13.0)
s.fin("#s27think", 13.2, .8)
s.to("#s27ball", {"x": 0, "y": 0, "duration": .01}, 15.0)
s.to("#s27club", {"rotation": -8, "transformOrigin": "50% 0%", "duration": .5, "yoyo": True, "repeat": 1}, 15.2)
s.to("#s27ball", {"x": 660, "y": 30, "duration": 1.5, "ease": "power2.out"}, 16.1)
s.to("#s27ball", {"scale": 0, "transformOrigin": "50% 50%", "duration": .3}, 17.6)
s.cam(1.0, 1.08, "900px", "700px")

# 28 · 300–313 El discurso: escenario, atril, foco; se congela.
s = Sc(28, 300.0, 313.0); S.append(s)
s.add(bg("bgD"), f'<path d="M-400 0 H200 V900 H-400Z M1720 0 H2320 V900 H1720Z" fill="#2A1046"/>',
      *[line(f"M{x} 0 V900", "#3A1670", 6, .7) for x in (-100, 40, 160, 1760, 1880, 2020)],
      '<g id="s28_light">', cone(960, -40, 120, 960, 800, 760, op=.65), floor_glow(960, 800, 420, 60, .55), "</g>",
      rim("M200 800 H1720 V840 H200Z", VIO, 2, "#140C30"),
      rim("M1060 800 L1080 620 H1200 L1220 800Z", VIO, 2, "#140C30"), line("M1120 620 L1060 520", "#C9BFFF", 4), f'<circle cx="1056" cy="512" r="10" fill="{GOLD}"/>',
      person("s28p", 940, 800, 1.6, GOLD),
      f'<g id="s28paper">{rim("M860 560 H920 V640 H860Z", "#E8E2FF", 2, "#2A1B55")}</g>',
      '<g id="s28_near">', crowd(281, 1080, 14, 1.5, INK, VIO, "hd"), "</g>")
s.lighton("#s28_light", 0, .8)
s.J(f"bob('#s28 .hd',{s.a},13);")
s.ft("#s28paper", {"rotation": -4}, {"rotation": 4, "transformOrigin": "50% 0%", "duration": .08, "yoyo": True, "repeat": 60}, 3.5)
s.head("s28p", 2.0, -6, .3)
s.ft("#s28_light", {"opacity": 1}, {"opacity": .55, "duration": .12, "yoyo": True, "repeat": 5}, 5.8)
s.cam(1.0, 1.15, "960px", "520px")

# 29 · 313–332 Insomnio: dormitorio con luna; acostarse intentando quedarse despierto.
s = Sc(29, 313.0, 332.0); S.append(s)
s.add(bg("bgD"), '<g id="s29_light">', window_moon(1320, 140), "</g>", FLOOR(860),
      f'<path d="M1320 500 L1620 500 L1300 900 L760 900Z" fill="{GOLD}" opacity=".08"/>',
      bed(860, 860, 1.4), person("s29p", 740, 718, 1.15, GOLD, pose="lie"),
      f'<circle id="s29eye" cx="712" cy="708" r="5" fill="{GOLD2}"/>',
      g(360, 300, .9, F2.clock(0, 0, 1.0).replace('<g transform="translate(0 0) scale(1.0 1.0)">', '<g>')),
      '<g id="s29doc" opacity="0">', door(260, 860, 1.4), person("s29r1", 220, 860, 1.2, VIO), person("s29r2", 330, 860, 1.2, VIO, face=-1), "</g>",
      rim("M1080 760 h90 v100 h-90z", VIO, 2, "#140C30"),
      '<g id="s29_near">', rim("M1600 1080 L1640 940 H2320 V1080Z", VIO, 1, INK), rim("M-400 1080 V1000 H300 L340 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s29_light", 0, 1.2)
s.fin("#s29doc", 4.6, 1.0); s.to("#s29doc", {"opacity": 0, "duration": .8}, 11.5)
s.ft("#s29eye", {"opacity": 1}, {"opacity": .2, "duration": .12, "yoyo": True, "repeat": 3}, 8.0)
s.cam(1.0, 1.12, "860px", "700px", 0, -40)
s.ft("#s29_near", {"x": 0}, {"x": -100, "duration": 19, "ease": "none"}, 0)

# 30 · 332–350 Intención paradójica: el vigilante apaga su pantalla y se va; llega el sueño.
s = Sc(30, 332.0, 350.0); S.append(s)
s.add(sky(301, "bgA", 70, 520).replace('fill="url(#bgA)"', 'fill="url(#bgD)"'), '<g id="s30_light">', halo(1500, 260, 260), f'<circle cx="1500" cy="260" r="70" fill="{GOLD2}" filter="url(#glowB)"/>', "</g>",
      FLOOR(820, "#0C0722"), bed(760, 820, 1.2), person("s30p", 660, 698, 1.0, GOLD, pose="lie"),
      f'<g id="s30eye"><circle cx="636" cy="690" r="5" fill="{GOLD2}"/></g>', f'<g id="s30closed" opacity="0">{line("M628 690 q8 6 16 0", GOLD2, 3)}</g>',
      '<g id="s30mon">', rim("M1120 640 H1320 V760 H1120Z", VIO, 3, "#140C30"), f'<g id="s30scr"><rect x="1132" y="652" width="176" height="96" fill="{VIO}" opacity=".7" filter="url(#glow)"/></g>', line("M1220 760 V820", VIO, 6), "</g>",
      person("s30v", 1380, 820, .9, VIO, face=-1),
      *[f'<text class="s30z" x="{720+i*40}" y="{600-i*50}" font-family="Space Grotesk" font-weight="700" font-size="{40+i*10}" fill="#C9BFFF" opacity="0">z</text>' for i in range(3)],
      '<g id="s30_near">', rim("M-400 1080 V980 C300 960 900 990 1300 980 C1700 970 2000 990 2320 980 V1080Z", VIO, 1, INK), "</g>")
s.lighton("#s30_light", 0, 1)
s.to("#s30scr", {"opacity": 0, "duration": .6}, 8.8)
s.head("s30v", 9.0, 15, .4)
s.ft("#s30v", {"x": 0}, {"x": 700, "duration": 4, "ease": "power1.in"}, 9.6)
s.walk("s30v", 9.6, 4)
s.to("#s30eye", {"opacity": 0, "duration": .4}, 11.5); s.fin("#s30closed", 11.5, .4)
s.ft("#s30 .s30z", {"opacity": 0, "y": 20}, {"opacity": .9, "y": -30, "duration": 1.2, "stagger": .4, "repeat": 2}, 12.5)
s.cam(1.08, 1.0, "800px", "650px")

# 31 · 350–358 Se escurre entre los dedos: puño que aprieta arena dorada.
s = Sc(31, 350.0, 358.0); S.append(s)
s.add(sky(311, "bgC", 40, 500), ridge(312, 760, 40, "url(#hillF)", "#F59E5B"), ridge(313, 880, 25, "url(#hillM)"),
      '<g id="s31_light">', halo(960, 360, 380), "</g>",
      '<g id="s31fist">', rim("M820 160 C820 120 860 100 900 110 C930 90 980 90 1000 112 C1030 96 1080 104 1090 140 C1120 140 1140 170 1130 210 L1120 330 C1110 380 1060 400 1000 400 H880 C840 400 820 370 820 330Z", GOLD, 4),
      line("M900 112 V200 M1000 112 V210 M1090 140 V220", GOLD, 2, .7), rim("M880 400 H1060 V560 H880Z", GOLD, 3), "</g>",
      *[f'<circle class="s31g" cx="{900+(i*37)%160}" cy="420" r="{3+(i%3)}" fill="{GOLD2}"/>' for i in range(40)],
      f'<g id="s31pile"><path d="M760 900 Q960 780 1160 900Z" fill="{GOLD}" opacity=".85" filter="url(#glow)"/></g>',
      '<g id="s31_near">', rim("M-400 1080 V990 C300 970 900 1000 1400 985 C1800 975 2100 990 2320 980 V1080Z", "#B0478F", 1, INK), "</g>")
s.lighton("#s31_light", 0, .6)
s.ft("#s31fist", {"scale": 1}, {"scale": .94, "transformOrigin": "50% 50%", "duration": .5, "yoyo": True, "repeat": 7}, .5)
s.ft("#s31 .s31g", {"y": 0, "opacity": 1}, {"y": 470, "opacity": .3, "duration": 1.3, "ease": "power2.in", "stagger": {"each": .08, "repeat": 2}}, .6)
s.ft("#s31pile", {"scaleY": .2}, {"scaleY": 1, "transformOrigin": "50% 100%", "duration": 7, "ease": "none"}, .6)
s.cam(1.0, 1.1, "960px", "420px")

# 32 · 358–371 Esperar sentado a que «el universo te lo traiga»: la puerta no se abre.
s = Sc(32, 358.0, 371.0); S.append(s)
s.add(bg("bgD"), FLOOR(860),
      rim("M1240 860 V420 H1520 V860Z", VIO, 4, "#140C30"), f'<circle cx="1490" cy="650" r="9" fill="{VIO}"/>',
      '<g id="s32_light">', f'<path d="M1250 858 H1510 V866 H1250Z" fill="{GOLD2}" filter="url(#glowB)"/>', f'<path d="M1250 866 L1180 1000 H1580 L1510 866Z" fill="{GOLD}" opacity=".25"/>', halo(1380, 870, 220), "</g>",
      line("M-40 -20 L220 200 M100 -20 L-40 120 M40 40 L200 40 M0 100 L140 160", "#C9BFFF", 1.5, .45), line("M1960 -20 L1700 220 M1840 -20 L1960 120 M1880 40 L1720 40", "#C9BFFF", 1.5, .45),
      g(860, 300, .8, F2.clock(0, 0, 1.0).replace('<g transform="translate(0 0) scale(1.0 1.0)">', '<g>')),
      f'<g id="s32hand">{line("M860 300 V240", GOLD2, 6)}</g>',
      rim("M360 860 V700 Q360 660 400 660 H860 Q900 660 900 700 V860Z", VIO, 3, "#120A2E"), rim("M330 860 V760 H380 V860Z M880 860 V760 H930 V860Z", VIO, 2, "#140C30"),
      person("s32p", 600, 820, 1.4, GOLD, pose="sit"),
      '<g id="s32_near">', rim("M-400 1080 V1010 H560 L600 1080Z", VIO, 1, INK), rim("M1600 1080 L1640 1000 H2320 V1080Z", VIO, 1, INK), "</g>")
s.lighton("#s32_light", 0, 1)
s.ft("#s32hand", {"rotation": 0}, {"rotation": 1080, "svgOrigin": "860 300", "duration": 13, "ease": "none"}, 0)
s.head("s32p", 2, 18, .6); s.head("s32p", 6, 4, .6); s.head("s32p", 9.2, 22, .6)
s.to("#s32_light", {"opacity": .25, "duration": 1.5}, 9.0)
s.cam(1.0, 1.08, "900px", "700px")

# 33 · 371–385 Tres escenarios: siguen actuando (golf, cama, diana); cambia la presión, no la acción.
s = Sc(33, 371.0, 385.0); S.append(s)
s.add(bg("bgA"), FLOOR(800, "#0C0722"),
      *[rim(f"M{x-260} 800 V300 H{x+260} V800Z", VIO, 3, "#120A2E") for x in (360, 960, 1560)],
      '<g id="s33l1">', halo(360, 560, 230), f'<ellipse cx="360" cy="760" rx="220" ry="40" fill="#2A1660"/>', person("s33a", 280, 760, .9, GOLD),
      f'<g id="s33club">{line("M290 640 L340 750", "#C9BFFF", 5)}</g>', f'<g id="s33b"><circle cx="350" cy="752" r="7" fill="#fff"/></g>', line("M520 760 V640", "#E8E2FF", 3), rim("M520 640 L570 655 L520 670Z", GOLD, 2, GOLD), "</g>",
      '<g id="s33l2">', halo(960, 520, 230), bed(960, 760, .7), person("s33c", 880, 690, .55, GOLD, pose="lie"), f'<circle cx="1110" cy="420" r="34" fill="{GOLD2}" filter="url(#glowB)"/>', "</g>",
      '<g id="s33l3">', halo(1560, 520, 230), target(1680, 520, .5), person("s33d", 1450, 760, .9, GOLD), f'<g id="s33ball"><circle cx="1480" cy="600" r="10" fill="{GOLD}"/></g>', "</g>",
      '<g id="s33_near">', rim("M-400 1080 V960 C300 940 900 970 1300 955 C1700 945 2000 965 2320 955 V1080Z", VIO, 1, INK), "</g>")
s.lighton("#s33l1", 2.6, .6); s.lighton("#s33l2", 5.8, .6); s.lighton("#s33l3", 8.0, .6)
s.ft("#s33club", {"rotation": 0}, {"rotation": -20, "transformOrigin": "0% 0%", "duration": .4, "yoyo": True, "repeat": 3}, 3.2)
s.ft("#s33b", {"x": 0}, {"x": 160, "duration": 1.4, "ease": "power2.out"}, 4.0)
s.arm("#s33d_a2", 8.4, -120, .25, 3)
s.ft("#s33ball", {"x": 0, "y": 0}, {"x": 200, "y": -80, "duration": .6, "repeat": 2, "repeatDelay": .4}, 8.6)
s.cam(1.0, 1.06, "960px", "560px")

# 34 · 385–401 Soltar no es tirar la toalla: el agricultor riega y la semilla brota.
s = Sc(34, 385.0, 401.0); S.append(s)
s.add(sky(341, "bgC", 30, 400), '<g id="s34_light">', halo(1560, 700, 460, "sunG"), "</g>", ridge(342, 700, 25, "url(#hillF)", "#F59E5B"),
      FLOOR(800, "#2A1550"), *[line(f"M{-200+i*60} 1080 L{860+i*12} 800", "#3A1E78", 6, .8) for i in range(40)],
      f'<g id="s34towel" opacity="0">{rim("M300 860 Q360 820 420 880 Q380 920 300 900Z", VIO, 2, "#2A1B55")}</g>',
      person("s34p", 760, 860, 1.6, GOLD),
      g(860, 640, 1.0, rim("M0 0 H90 V70 Q90 90 70 90 H20 Q0 90 0 70Z", GOLD, 3, "#1B0E45") + rim("M90 20 L170 -30 L178 -20 L100 40Z", GOLD, 2) + line("M10 10 C-30 -40 60 -60 60 0", GOLD, 3)),
      *[f'<path class="s34d" d="M1030 {600+i*5} q-6 12 0 18 q6 -6 0 -18z" fill="#C9BFFF" opacity="0"/>' for i in range(6)],
      f'<g id="s34sprout"><path d="M1060 860 V760" stroke="#F5D76E" stroke-width="8"/><path d="M1060 790 C1020 760 1000 770 990 790 C1020 800 1040 800 1060 790Z M1060 770 C1100 740 1120 750 1130 770 C1100 780 1080 780 1060 770Z" fill="#F5D76E" filter="url(#glow)"/></g>',
      f'<ellipse cx="1060" cy="862" rx="60" ry="10" fill="#1A0F3E"/>',
      '<g id="s34_near">', rim("M-400 1080 V1000 C300 980 900 1010 1400 990 C1800 980 2100 1000 2320 990 V1080Z", "#B0478F", 1, INK), "</g>")
s.lighton("#s34_light", 0, 1.5)
s.ft("#s34towel", {"opacity": 0, "y": -200}, {"opacity": 1, "y": 0, "duration": .6, "ease": "power2.in"}, .8)
s.to("#s34towel", {"opacity": 0, "duration": .6}, 3.5)
s.ft("#s34 .s34d", {"opacity": 0, "y": 0}, {"opacity": 1, "y": 220, "duration": .8, "stagger": {"each": .15, "repeat": 8}, "ease": "power1.in"}, 8.8)
s.ft("#s34sprout", {"scaleY": 0}, {"scaleY": 1, "transformOrigin": "50% 100%", "duration": 5, "ease": "power1.out"}, 9.5)
s.head("s34p", 9, 15, .5)
s.cam(1.0, 1.1, "1000px", "760px")

# 35 · 401–417 Terapia de aceptación y compromiso: aceptar (mano abierta) y comprometerse (un paso).
s = Sc(35, 401.0, 417.0); S.append(s)
s.add(bg("bgD"), '<g id="s35_light">', f'<rect x="820" y="120" width="300" height="400" fill="{GOLD2}" opacity=".85" filter="url(#glow)"/>', cone(970, 320, 300, 970, 900, 1200, op=.25), "</g>",
      line("M970 120 V520 M820 320 H1120", INK, 10), FLOOR(860),
      rim("M1500 860 V520 H1640 V860Z", VIO, 2, "#140C30"), *[rim(f"M1510 {560+i*70} H1630 V{600+i*70} H1510Z", VIO, 1, "#1B0E45") for i in range(4)],
      armchair(560, 860, 1.0), armchair(1360, 860, 1.0),
      person("s35t", 1360, 800, 1.3, VIO, pose="sit", face=-1),
      '<g id="s35sit">', person("s35p", 560, 800, 1.3, GOLD, pose="sit"), "</g>",
      '<g id="s35stand" opacity="0">', person("s35q", 660, 860, 1.4, GOLD), "</g>",
      '<g id="s35orb" opacity="0">', halo(700, 640, 90), f'<circle cx="700" cy="640" r="22" fill="{GOLD2}" filter="url(#glowB)"/>', "</g>",
      '<g id="s35_near">', rim("M-400 1080 V1010 H400 L440 1080Z", VIO, 1, INK), rim("M1700 1080 L1740 990 H2320 V1080Z", VIO, 1, INK), "</g>")
s.lighton("#s35_light", 0, 1)
s.head("s35t", 2.5, -8, .5)
s.fin("#s35orb", 12.0, .6)
s.to("#s35sit", {"opacity": 0, "duration": .3}, 14.0); s.to("#s35stand", {"opacity": 1, "duration": .3}, 14.0)
s.ft("#s35q", {"x": 0}, {"x": 120, "duration": 1.6, "ease": "power1.out"}, 14.2); s.walk("s35q", 14.2, 1.6)
s.to("#s35orb", {"y": -60, "opacity": .4, "duration": 1.6}, 14.2)
s.cam(1.0, 1.08, "960px", "640px")

# 36 · 417–434 Antes de la entrevista: la ansiedad va con él, entra igual; el oso pasa de largo.
s = Sc(36, 417.0, 434.0); S.append(s)
hall = "".join(rim(f"M{x} {y} V{y-h} H{x+w} V{y}Z", VIO, 2, "#140C30") for x, y, w, h in ((260, 900, 150, 330), (480, 820, 110, 250), (1310, 820, 110, 250), (1500, 900, 150, 330)))
s.add(bg("bgD"), f'<path d="M-400 1500 L760 640 H1160 L2320 1500Z" fill="#120A2E"/>', f'<path d="M-400 -300 L760 380 H1160 L2320 -300Z" fill="#0A0620"/>',
      line("M-400 1500 L760 640 M2320 1500 L1160 640 M-400 -300 L760 380 M2320 -300 L1160 380", VIO, 2, .5), hall,
      f'<rect x="760" y="380" width="400" height="260" fill="#0E0926"/>', '<g id="s36_light">', door(960, 640, .9), halo(960, 500, 260), "</g>",
      f'<rect x="880" y="320" width="160" height="40" rx="6" fill="#140C30" stroke="{GOLD}" stroke-width="2"/>', text(960, 350, "ENTREVISTA", 24, GOLD),
      '<g id="s36bearw">', bear("s36bear", 1700, 760, .55, .7), "</g>",
      person("s36p", 700, 1000, 1.6, GOLD), cloud_dark("s36cl", 520, 560, .8),
      '<g id="s36_near">', rim("M-400 1080 V1040 H2320 V1080Z", VIO, 1, INK), "</g>")
s.lighton("#s36_light", 0, 1)
s.ft("#s36cl", {"y": -10}, {"y": 10, "duration": 1, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, 0)
s.head("s36p", 3.5, -10, .5); s.head("s36p", 5.5, 0, .5)
s.ft("#s36bear", {"x": 0}, {"x": -4000, "duration": 7, "ease": "none"}, 7.5)
s.ft("#s36p", {"x": 0, "scale": 1}, {"x": 160, "scale": .55, "transformOrigin": "50% 100%", "duration": 4.5, "ease": "power1.in"}, 12.0)
s.walk("s36p", 12.0, 4.5)
s.ft("#s36cl", {"x": 0, "opacity": 1}, {"x": 220, "opacity": .3, "duration": 4.5}, 12.0)
s.cam(1.0, 1.1, "960px", "540px")

# 37 · 434–443 Un metaanálisis: decenas de estudios que se encienden.
s = Sc(37, 434.0, 443.0); S.append(s)
files = "".join(f'<g class="s37f">{rim(f"M{x} {y} h120 v-26 h-120z", GOLD if (i+j)%3==0 else VIO, 2, "#1B0E45")}</g>'
                for i, x in enumerate(range(360, 1600, 170)) for j, y in enumerate(range(860, 860 - 26 * (3 + (i * 5) % 6), -26)))
s.add(bg("bgA"), '<g id="s37_light">', halo(960, 600, 520), "</g>", FLOOR(860), files,
      person("s37r", 1700, 860, 1.3, VIO, face=-1), g(1620, 640, 1.0, rim("M0 0 a40 40 0 1 0 1 0z", GOLD, 4, "#1B0E45") + line("M28 28 L80 80", GOLD, 8)),
      text(960, 220, "2015", 70, GOLD, 700, "filter='url(#glow)'"),
      '<g id="s37_near">', rim("M-400 1080 V1000 H2320 V1080Z", VIO, 1, INK), "</g>")
s.lighton("#s37_light", 0, 1)
s.ft("#s37 .s37f", {"opacity": 0, "y": -20}, {"opacity": 1, "y": 0, "duration": .25, "stagger": .05}, .5)
s.head("s37r", 4, 10, .5)
s.cam(1.0, 1.1, "960px", "620px")

# 38 · 443–462 Kross: hablarte en tercera persona frente al espejo.
s = Sc(38, 443.0, 462.0); S.append(s)
s.add(bg("bgD"), FLOOR(880), '<g id="s38_light">', halo(1120, 460, 360), "</g>",
      rim("M900 140 Q900 90 950 90 H1290 Q1340 90 1340 140 V820 H900Z", GOLD, 5, "#1B0E45"),
      f'<g opacity=".55">{person("s38r", 1180, 820, 1.4, GOLD, face=-1)}</g>',
      person("s38p", 640, 880, 1.6, GOLD),
      '<g id="s38bub" opacity="0">', rim("M1380 180 H1880 Q1910 180 1910 210 V380 Q1910 410 1880 410 H1480 L1420 460 L1440 410 H1380 Q1350 410 1350 380 V210 Q1350 180 1380 180Z", GOLD, 3, "#140C30"),
      f'<text x="1630" y="260" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="40" fill="{GOLD}">«Ana, hoy vas a dar</text>',
      f'<text x="1630" y="320" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="40" fill="#fff">tu mejor paso»</text>', "</g>",
      '<g id="s38_near">', rim("M-400 1080 V1010 H500 L540 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s38_light", 0, 1)
s.head("s38p", 4, -5, .5); s.head("s38r", 4, -5, .5)
s.fin("#s38bub", 15.4, .6)
s.ft("#s38bub", {"scale": .8}, {"scale": 1, "transformOrigin": "0% 100%", "duration": .5, "ease": "back.out(2)"}, 15.4)
s.cam(1.0, 1.08, "1100px", "500px")

# 39 · 462–476 Soltar el resultado: la mano se abre, la esfera sube y camina por el sendero.
s = Sc(39, 462.0, 476.0); S.append(s)
s.add(sky(391, "bgB", 70, 700), '<g id="s39_light">', halo(1400, 640, 360), "</g>", ridge(392, 700, 30, "url(#hillF)", VIO),
      f'<path d="M500 1080 C700 900 1000 820 1300 720 L1340 724 C1060 830 800 920 640 1080Z" fill="{GOLD}" opacity=".35" filter="url(#glow)"/>',
      person("s39p", 600, 980, 1.5, GOLD),
      orb("s39orb", 640, 700, 26),
      '<g id="s39v">', person("s39w", 1500, 720, .5, VIO), "</g>",
      '<g id="s39_near">', ridge(393, 1020, 25, INK), "</g>")
s.lighton("#s39_light", 0, 1)
s.arm("#s39p_a1", 1.5, -70, .5)
s.ft("#s39orb", {"y": 0, "x": 0}, {"y": -560, "x": 200, "duration": 6, "ease": "sine.inOut"}, 2.5)
s.ft("#s39p", {"x": 0, "y": 0}, {"x": 500, "y": -180, "scale": .75, "transformOrigin": "50% 100%", "duration": 8, "ease": "none"}, 5.5)
s.walk("s39p", 5.5, 8)
s.to("#s39v", {"opacity": 0, "duration": 1.5}, 10.5)
s.cam(1.0, 1.08, "900px", "700px")
s.ft("#s39_near", {"x": 0}, {"x": -100, "duration": 14, "ease": "none"}, 0)

# 40 · 476–495 Vuelve el laboratorio: el oso pasa y esta vez lo deja pasar.
s = Sc(40, 476.0, 495.0); S.append(s)
s.add(bg("bgD"), f'<rect x="1360" y="120" width="360" height="300" rx="6" fill="#140C30" stroke="{VIO}" stroke-width="3"/>', line("M1540 120 V420 M1360 270 H1720", VIO, 4, .8),
      '<g id="s40_light">', cone(820, 330, 70, 820, 900, 900, op=.6), halo(820, 330, 170), "</g>", line("M820 0 V300", INK, 8), rim("M760 330 Q820 270 880 330Z", GOLD, 2),
      FLOOR(900), rim("M380 760 H1260 V782 H380Z M420 782 V900 M1220 782 V900", VIO, 2, "#120A2E"),
      bell(860, 760, 1.0, "s40bell"),
      '<g id="s40bw">', bear("s40bear", 2200, 900, .8, .75), "</g>",
      person("s40p", 580, 900, 1.6, GOLD, "sit"),
      '<g id="s40_near">', rim("M-400 1080 V980 C200 960 400 1000 700 990 L760 1080Z", VIO, 1, INK), "</g>")
s.lighton("#s40_light", 0, 1.2)
s.ft("#s40bell", {"rotation": -12}, {"rotation": 12, "transformOrigin": "50% 0%", "duration": .1, "yoyo": True, "repeat": 9}, 1.3)
s.to("#s40bell", {"rotation": 0, "duration": .2}, 2.4)
s.ft("#s40bear", {"x": 0}, {"x": -3000, "duration": 13, "ease": "none"}, 5.0)
s.head("s40p", 8.0, -14, .8); s.head("s40p", 12.5, 10, 1.0)
s.ft("#s40_light", {"opacity": .8}, {"opacity": 1, "duration": 1, "yoyo": True, "repeat": 3}, 13.5)
s.cam(1.1, 1.0, "820px", "700px")

# 41 · 495–504 Comenta SOLTAR: la esfera sube al cielo.
s = Sc(41, 495.0, 504.0); S.append(s)
s.add(sky(411, "bgA", 90, 1080), ridge(412, 860, 25, "url(#hillF)", VIO), orb("s41orb", 960, 760, 34),
      person("s41p", 820, 900, 1.3, GOLD),
      '<g id="s41word" opacity="0">', text(960, 430, "SOLTAR", 180, GOLD, 700, "filter='url(#glowB)' letter-spacing='18'"), "</g>",
      '<g id="s41_near">', ridge(413, 1010, 20, INK), "</g>")
s.ft("#s41orb", {"y": 0}, {"y": -380, "duration": 3.5, "ease": "sine.out"}, .3)
s.fin("#s41word", 3.4, .8)
s.ft("#s41word", {"scale": .85}, {"scale": 1, "transformOrigin": "50% 50%", "duration": .9, "ease": "back.out(1.8)"}, 3.4)
s.head("s41p", 1.0, -12, .8)
s.cam(1.0, 1.06, "960px", "500px")
