# Base común del video 2026-12-21. Reutiliza las piezas del video-01 y define:
# - person(): personaje IGUAL al del Reel 1 (silueta negra + UN arco de luz sobre la cabeza, nada más).
# - bear(): el oso blanco (pensamiento), Sc (escena con tiempos absolutos), cap() no se usa (subtítulos van aparte).
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, "../../video-01/gen"))
from lib import *                      # sky, ridge, dust, halo, cone, floor_glow, crowd, text, colores, DEFS
import frames2 as F2                   # piezas detalladas: brain, eye, mansion, newspaper, hand, piano, dice, bulb, door, clock, bill, mountain, rock, paper_plan, rim, line, g, bg
from scenes import tree, building, car

rim, line, g, bg = F2.rim, F2.line, F2.g, F2.bg
SIL = "#05030C"

def person(pid, x, y, s=1.0, arc=GOLD, pose="stand", face=1):
    """Silueta del Reel 1: cuerpo negro sin bordes y un solo arco de luz sobre la cabeza.
    Grupos animables (anima estos, nunca el <g> con translate): pid (todo), pid_b (cuerpo y cabeza), pid_h (cabeza),
    pid_l1/pid_l2 (piernas), pid_a1/pid_a2 (brazos). Origen en los pies. pose: stand | sit | lie (acostado, mirando arriba)."""
    f = f'fill="{SIL}"'
    arcp = f'<path d="M-24 -206 A24 24 0 0 1 24 -206" fill="none" stroke="{arc}" stroke-width="{3/s:.2f}" stroke-linecap="round" filter="url(#glow)"/>'
    if pose == "sit":
        body = (f'<g id="{pid}_l2"><path d="M-10 -92 L36 -88 L40 0 L26 0 L24 -74Z" {f}/></g>'
                f'<g id="{pid}_l1"><path d="M-14 -96 L42 -92 L46 -4 L32 -4 L30 -78 L-14 -78Z" {f}/></g>'
                f'<g id="{pid}_b"><path d="M-22 -92 L-18 -110 Q0 -128 18 -110 L22 -92Z M-30 -105 Q-40 -150 -2 -170 Q30 -165 28 -120Z" {f}/>'
                f'<g id="{pid}_a1"><path d="M10 -150 L52 -112 L44 -102 L4 -132Z" {f}/></g>'
                f'<g id="{pid}_h"><circle cx="0" cy="-190" r="24" {f}/>{arcp.replace("-206", "-190")}</g></g>')
    elif pose == "lie":
        body = (f'<g id="{pid}_b"><path d="M0 -10 L170 -16 Q186 0 170 14 L0 10Z" {f}/>'
                f'<g id="{pid}_h"><circle cx="-24" cy="0" r="24" {f}/><path d="M-24 -24 A24 24 0 0 1 0 0" fill="none" stroke="{arc}" stroke-width="{3/s:.2f}" stroke-linecap="round" filter="url(#glow)"/></g></g>')
    else:
        body = (f'<g id="{pid}_l2"><path d="M2 -100 L14 -100 L18 0 L4 0Z" {f}/></g>'
                f'<g id="{pid}_a2"><path d="M6 -160 L18 -160 L20 -96 L10 -96Z" {f}/></g>'
                f'<g id="{pid}_b"><path d="M-22 -96 L-18 -110 Q0 -128 18 -110 L22 -96Z M-30 -105 Q-40 -150 -2 -170 Q30 -165 28 -120Z" {f}/>'
                f'<g id="{pid}_h"><circle cx="0" cy="-190" r="24" {f}/>{arcp.replace("-206", "-190")}</g></g>'
                f'<g id="{pid}_l1"><path d="M-14 -100 L-2 -100 L-4 0 L-18 0Z" {f}/></g>'
                f'<g id="{pid}_a1"><path d="M-20 -160 L-8 -160 L-10 -96 L-22 -96Z" {f}/></g>')
    return f'<g transform="translate({x} {y}) scale({s*face} {s})"><g id="{pid}">{body}</g></g>'

def bear(bid, x, y, s=1.0, op=.85):
    """Oso blanco (el pensamiento): silueta blanca-lila translúcida con brillo. Origen en las patas. Grupo animable: bid."""
    d = ("M-150 0 L-140 -60 C-170 -90 -170 -150 -120 -170 C-60 -200 40 -200 90 -170 L120 -190 C130 -230 190 -230 200 -190 "
         "C215 -170 205 -140 180 -130 L170 -100 C175 -60 160 -30 150 0 L110 0 L105 -50 L40 -60 L30 0 L-10 0 L-20 -50 L-90 -55 L-100 0Z")
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{bid}" opacity="{op}" filter="url(#glow)">'
            f'<path d="{d}" fill="#E8E2FF" fill-opacity=".85" stroke="#FFFFFF" stroke-width="{3/s:.2f}"/>'
            f'<circle cx="168" cy="-182" r="5" fill="#1B0E45"/><path d="M128 -206 a10 10 0 0 1 18 -6" fill="none" stroke="#FFFFFF" stroke-width="{3/s:.2f}"/></g></g>')

def bell(x, y, s=1.0, bid="bell"):
    """Campana dorada de mesa con su base. Grupo animable bid (gira con transformOrigin '50% 0%')."""
    b = (rim("M-60 0 H60 V14 H-60Z", GOLD, 2) +
         f'<g id="{bid}">' + rim("M-48 -6 C-48 -60 -30 -96 0 -96 C30 -96 48 -60 48 -6Z", GOLD, 3, "#1B0E45") +
         f'<circle cx="0" cy="-104" r="8" fill="{GOLD}"/><circle cx="0" cy="-4" r="7" fill="{GOLD2}"/></g>')
    return F2.g(x, y, s, b)

def js(o): return json.dumps(o)

class Sc:
    """Escena con tiempos ABSOLUTOS (a, b en segundos del video). Métodos reciben tiempos LOCALES (desde el inicio de la escena)."""
    def __init__(s, n, a, b): s.n, s.a, s.b, s.svg, s.js = n, a, b, [], []
    def T(s, x): return round(s.a + x, 2)
    def add(s, *x): s.svg += x
    def J(s, x): s.js.append(x)
    def ft(s, sel, f, t, at): s.J(f"tl.fromTo({js(sel)},{js(f)},{js(t)},{s.T(at)});")
    def to(s, sel, t, at): s.J(f"tl.to({js(sel)},{js(t)},{s.T(at)});")
    def walk(s, pid, at, d, st=.34, amp=22): s.J(f"walk('{pid}',{s.T(at)},{d},{st},{amp});")
    def fin(s, sel, at, d=.8, op=1): s.ft(sel, {"opacity": 0}, {"opacity": op, "duration": d}, at)
    def fout(s, sel, at, d=.6): s.to(sel, {"opacity": 0, "duration": d}, at)
    def lighton(s, sel, at, d=1.2): s.ft(sel, {"opacity": 0, "scale": .7, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "duration": d, "ease": "power2.out"}, at)
    def head(s, pid, at, ang, d=.4): s.to(f"#{pid}_h", {"rotation": ang, "transformOrigin": "50% 100%", "duration": d}, at)
    def arm(s, sel, at, ang, d=.4, rep=0): s.to(sel, {"rotation": ang, "transformOrigin": "50% 0%", "duration": d, "yoyo": rep > 0, "repeat": rep, "ease": "sine.inOut"}, at)
    def cam(s, s0=1.0, s1=1.1, ox="960px", oy="540px", x0=0, x1=0):
        s.ft(f"#s{s.n}_cam", {"scale": s0, "x": x0, "transformOrigin": f"{ox} {oy}"}, {"scale": s1, "x": x1, "duration": round(s.b - s.a, 2), "ease": "none"}, 0)
    def html(s):
        d = round(s.b - s.a, 2)
        s.J(f"amb('#s{s.n}',{s.a},{d});")
        return (f'<div id="s{s.n}" class="scene clip" data-start="{s.a}" data-duration="{d}" data-track-index="0">'
                f'<svg viewBox="0 0 1920 1080"><g id="s{s.n}_cam">{"".join(s.svg)}</g></svg></div>')
