# Piezas reutilizables del estilo Foco Dorado (1920x1080). Cada escena compone las suyas.
import random, math
W, H = 1920, 1080
GOLD, GOLD2, VIO, INK, INK2 = "#F5D76E", "#FFF1B8", "#9B8CFF", "#07050F", "#0B0816"

DEFS = """<svg width="0" height="0" style="position:absolute"><defs>
<linearGradient id="bgA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040E"/><stop offset=".55" stop-color="#1B0E45"/><stop offset="1" stop-color="#3A1670"/></linearGradient>
<linearGradient id="bgB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040F"/><stop offset=".45" stop-color="#1A0F4A"/><stop offset=".78" stop-color="#4B1F86"/><stop offset="1" stop-color="#B0478F"/></linearGradient>
<linearGradient id="bgC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040E"/><stop offset=".5" stop-color="#140B38"/><stop offset=".8" stop-color="#3A1670"/><stop offset="1" stop-color="#F59E5B"/></linearGradient>
<linearGradient id="bgD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#030209"/><stop offset="1" stop-color="#1B0E45"/></linearGradient>
<radialGradient id="sunG"><stop offset="0" stop-color="#FFF4C2"/><stop offset=".16" stop-color="#F5D76E"/><stop offset=".42" stop-color="#F5A25B" stop-opacity=".55"/><stop offset="1" stop-color="#4B1F86" stop-opacity="0"/></radialGradient>
<radialGradient id="haloG"><stop offset="0" stop-color="#FFF1B8" stop-opacity=".9"/><stop offset=".35" stop-color="#F5D76E" stop-opacity=".45"/><stop offset="1" stop-color="#F5D76E" stop-opacity="0"/></radialGradient>
<radialGradient id="vioG"><stop offset="0" stop-color="#9B8CFF" stop-opacity=".55"/><stop offset="1" stop-color="#9B8CFF" stop-opacity="0"/></radialGradient>
<linearGradient id="coneG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF1B8" stop-opacity=".8"/><stop offset="1" stop-color="#F5D76E" stop-opacity=".04"/></linearGradient>
<linearGradient id="coneH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF1B8" stop-opacity=".75"/><stop offset="1" stop-color="#F5D76E" stop-opacity="0"/></linearGradient>
<linearGradient id="coneV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9B8CFF" stop-opacity=".35"/><stop offset="1" stop-color="#9B8CFF" stop-opacity="0"/></linearGradient>
<linearGradient id="hillF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A2A8E"/><stop offset="1" stop-color="#22104E"/></linearGradient>
<linearGradient id="hillM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#25124F"/><stop offset="1" stop-color="#0C0720"/></linearGradient>
<linearGradient id="paperG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1B55"/><stop offset="1" stop-color="#140C30"/></linearGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="glowB" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="blur" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="30"/></filter>
</defs></svg>"""

def rnd(seed): return random.Random(seed)

def sky(seed, grad="bgA", n=40, ymax=600):
    r = rnd(seed)
    st = "".join(f'<circle class="st" cx="{r.randint(0,W)}" cy="{r.randint(0,ymax)}" r="{r.choice([1.2,1.6,2,2.4])}"/>' for _ in range(n))
    return f'<rect x="-400" y="-300" width="{W+800}" height="{H+600}" fill="url(#{grad})"/><g fill="#fff" opacity=".85">{st}</g>'

def ridge(seed, y, amp, fill, rim=None, n=7, ybot=1300):
    r = rnd(seed); pts = [(i * W / n, y + r.uniform(-amp, amp)) for i in range(n + 1)]
    d = f"M{-40} {pts[0][1]:.0f} "
    for i in range(1, len(pts)):
        x0, y0 = pts[i - 1]; x1, y1 = pts[i]; cx = (x0 + x1) / 2
        d += f"C{cx:.0f} {y0:.0f} {cx:.0f} {y1:.0f} {x1 + (40 if i == n else 0):.0f} {y1:.0f} "
    out = f'<path d="{d}V{ybot} H-40Z" fill="{fill}"/>'
    if rim: out += f'<path class="rim" pathLength="1" stroke-dasharray="1" d="{d}" fill="none" stroke="{rim}" stroke-width="2.5" opacity=".75" filter="url(#glow)"/>'
    return out

def dust(seed, n, x0, x1, y0, y1, cls="du", col=GOLD):
    r = rnd(seed)
    return f'<g fill="{col}" filter="url(#glow)">' + "".join(
        f'<circle class="{cls}" cx="{r.randint(x0,x1)}" cy="{r.randint(y0,y1)}" r="{r.choice([2,2.5,3,3.5,4])}"/>' for _ in range(n)) + "</g>"

def halo(cx, cy, r, gid="haloG", op=1, extra=""):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{gid})" opacity="{op}" {extra}/>'

def cone(xt, yt, wt, xb, yb, wb, grad="coneG", op=.8):
    return f'<path d="M{xt-wt/2} {yt} L{xt+wt/2} {yt} L{xb+wb/2} {yb} L{xb-wb/2} {yb}Z" fill="url(#{grad})" opacity="{op}"/>'

def floor_glow(cx, cy, rx, ry, op=.6, col=GOLD):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{op}" filter="url(#blur)"/>'

def person(pid, x, y, s=1.0, rim=GOLD, pose="stand", face=1, sw=2.6):
    """Silueta con borde de luz. Grupos internos animables: pid (todo), pid_b (cuerpo), pid_h (cabeza),
    pid_l1/pid_l2 (piernas), pid_a1/pid_a2 (brazos). Origen en los pies."""
    st = f'stroke="{rim}" stroke-width="{sw/s:.2f}" stroke-linejoin="round"'
    f = f'fill="{INK}"'
    if pose == "sit":
        body = (f'<g id="{pid}_l1"><path d="M-14 -96 L40 -92 L44 -4 L30 -4 L28 -78 L-14 -78Z" {f} {st}/></g>'
                f'<g id="{pid}_l2"><path d="M-10 -90 L34 -86 L38 0 L24 0 L22 -72Z" {f} {st} opacity=".9"/></g>'
                f'<g id="{pid}_b"><path d="M-26 -92 L-20 -186 Q0 -202 20 -186 L22 -92Z" {f} {st}/>'
                f'<g id="{pid}_a2"><path d="M14 -180 L50 -130 L44 -122 L8 -160Z" {f} {st}/></g>'
                f'<g id="{pid}_h"><circle cx="2" cy="-214" r="21" {f} {st}/></g>'
                f'<g id="{pid}_a1"><path d="M-14 -180 L30 -128 L24 -120 L-20 -160Z" {f} {st}/></g></g>')
    else:
        body = (f'<g id="{pid}_l2"><path d="M2 -100 L14 -100 L18 0 L4 0Z" {f} {st}/></g>'
                f'<g id="{pid}_a2"><path d="M4 -176 L16 -176 L18 -100 L8 -100Z" {f} {st}/></g>'
                f'<g id="{pid}_b"><path d="M-22 -96 L-18 -180 Q0 -196 18 -180 L22 -96Z" {f} {st}/>'
                f'<g id="{pid}_h"><circle cx="0" cy="-206" r="21" {f} {st}/><path d="M6 -208 l18 4 l-16 6z" {f}/></g></g>'
                f'<g id="{pid}_l1"><path d="M-14 -100 L-2 -100 L-4 0 L-18 0Z" {f} {st}/></g>'
                f'<g id="{pid}_a1"><path d="M-16 -176 L-4 -176 L-8 -100 L-18 -100Z" {f} {st}/></g>')
    return (f'<g transform="translate({x} {y}) scale({s*face} {s})"><g id="{pid}" filter="url(#glow)">{body}</g></g>')

def gorilla(gid, x, y, s=1.0, rim=GOLD, face=1):
    st = f'stroke="{rim}" stroke-width="{4/s:.2f}"'
    return (f'<g transform="translate({x} {y}) scale({s*face} {s})"><g id="{gid}"><g id="{gid}_b" filter="url(#glow)">'
            f'<g id="{gid}_l1"><path d="M-70 -120 L-30 -120 L-34 0 L-80 0Z" fill="{INK}" {st}/></g>'
            f'<g id="{gid}_l2"><path d="M30 -120 L70 -120 L80 0 L34 0Z" fill="{INK}" {st}/></g>'
            f'<path d="M-110 -110 C-130 -170 -120 -240 -80 -280 C-60 -300 -40 -306 -30 -308 C-28 -350 28 -350 30 -308 C60 -300 100 -280 120 -230 C135 -180 125 -130 110 -110Z" fill="{INK}" {st}/>'
            f'<circle cx="-12" cy="-322" r="4" fill="{GOLD}"/><circle cx="12" cy="-322" r="4" fill="{GOLD}"/>'
            f'<g id="{gid}_a1"><path d="M-100 -250 C-150 -200 -150 -110 -130 -40 L-104 -40 C-110 -110 -100 -180 -70 -220Z" fill="{INK}" {st}/></g>'
            f'<g id="{gid}_a2"><path d="M100 -250 C150 -200 150 -110 130 -40 L104 -40 C110 -110 100 -180 70 -220Z" fill="{INK}" {st}/></g>'
            f'</g></g></g>')

def crowd(seed, y, n, s=1.0, col=INK2, rim=None, cls="hd", x0=-60, x1=W + 60):
    r = rnd(seed); out = []
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1) + r.uniform(-14, 14); k = s * r.uniform(.85, 1.15)
        rr = f' stroke="{rim}" stroke-width="2" ' if rim else ""
        out.append(f'<g transform="translate({x:.0f} {y + r.uniform(-8, 8):.0f}) scale({k:.2f})"><g class="{cls}">'
                   f'<circle cx="0" cy="-92" r="26" fill="{col}"{rr}/><path d="M-48 0 C-48 -50 -30 -64 0 -64 C30 -64 48 -50 48 0Z" fill="{col}"{rr}/></g></g>')
    return "".join(out) + f'<rect x="-60" y="{y-2}" width="{W+120}" height="400" fill="{col}"/>'

def text(x, y, s, size=46, col="#fff", w=700, extra="", anchor="middle"):
    return f'<text x="{x}" y="{y}" font-family="Space Grotesk" font-weight="{w}" font-size="{size}" fill="{col}" text-anchor="{anchor}" {extra}>{s}</text>'
