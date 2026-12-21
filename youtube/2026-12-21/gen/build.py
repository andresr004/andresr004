# Arma index.html del video 2026-12-21: escenas + capa de cine + subtítulos + audio.
# Uso (desde youtube/2026-12-21): python3 gen/build.py
import json, re, sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib2 import DEFS

def load_scenes():
    S = []
    for m in ("scenes_a", "scenes_b"):
        try: S += importlib.import_module(m).S
        except ModuleNotFoundError: pass
    return sorted(S, key=lambda s: s.a)

FIX = {"Wagner": "Wegner", "Wegener": "Wegner", "Siam": "Sian", "Baylock": "Beilock", "Braunfield": "Broomfield", "Ayes": "Hayes",
       "telabas": "te lavas", "comprisa": "con prisa", "vídeo": "video", "Sólo": "Solo"}
KEY = set("""oso blanco campana 1987 1994 2009 2003 2014 2015 Wegner deseas dinero pareja paz proyecto persigues escapa nombre lengua dormirme reloj
obstáculo examen ventas teléfono mente irónicos operador vigilante consciente automático irónico cansado celular rebote péndulo presión
India premio enorme peor expertos golfistas Beilock control insomnio despiertas paradójica esfuerzo dedos universo evidencia acción toalla
semilla agricultor soltar aceptación compromiso aceptar ansiedad entrevista metaanálisis Kross tercera nombre resultado SOLTAR persigas empujes pasar apretarlo""".split())

def captions(W):
    for i, w in enumerate(W):
        b = w["w"].strip(".,?¿:;!")
        if b in FIX: w["w"] = w["w"].replace(b, FIX[b])
        if w["w"] == "un" and i + 1 < len(W) and W[i + 1]["w"].startswith("actriz"): w["w"] = "una"
        if w["w"] == "a" and i + 1 < len(W) and W[i + 1]["w"].startswith("hogarse"): w["w"] = ""; W[i + 1]["w"] = "ahogarse" + W[i + 1]["w"][7:]
        if w["w"].lower().startswith("soltar") and i > len(W) - 6: w["w"] = "SOLTAR" + w["w"][6:]
    W = [w for w in W if w["w"]]
    chunks, cur = [], []
    for w in W:
        cur.append(w)
        if len(cur) >= 5 or (w["w"][-1] in ".,?:!…" and len(cur) >= 2): chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    caps, ct = [], []
    for i, c in enumerate(chunks):
        st = c[0]["s"]; en = chunks[i + 1][0]["s"] - .04 if i + 1 < len(chunks) else c[-1]["e"] + .5
        en = min(en, c[-1]["e"] + .7); used = False; parts = []
        for w in c:
            bare = re.sub(r"[^\wáéíóúñü]", "", w["w"], flags=re.I)
            if not used and (bare in KEY or bare.lower() in KEY): parts.append(f'<span class="k">{w["w"]}</span>'); used = True
            else: parts.append(w["w"])
        caps.append(f'<div id="k{i}" class="cap">{" ".join(parts)}</div>'); ct.append([round(st, 2), round(max(en, st + .3), 2)])
    return caps, ct

CSS = """@font-face{font-family:"Space Grotesk";font-weight:500;src:url("assets/fonts/space-grotesk-latin-500-normal.woff2") format("woff2")}
@font-face{font-family:"Space Grotesk";font-weight:700;src:url("assets/fonts/space-grotesk-latin-700-normal.woff2") format("woff2")}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;overflow:hidden;background:#05040E}
#root{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:"Space Grotesk",sans-serif}
.scene{position:absolute;inset:0}
.scene svg{position:absolute;inset:0;width:1920px;height:1080px}
.cap{opacity:0;position:absolute;left:160px;right:160px;bottom:64px;text-align:center;font-weight:700;font-size:54px;line-height:1.15;color:#fff;text-shadow:0 3px 18px rgba(0,0,0,.95),0 0 4px #000}
.cap .k{color:#F5D76E;text-shadow:0 0 22px rgba(245,215,110,.75),0 3px 18px rgba(0,0,0,.9)}
.fx{position:absolute;inset:0;pointer-events:none}
#vig{background:radial-gradient(ellipse 75% 65% at 50% 50%,rgba(0,0,0,0) 50%,rgba(3,2,10,.5) 80%,rgba(2,1,6,.8) 100%)}
#grain{inset:-200px;opacity:.12;mix-blend-mode:overlay}
#bloom{opacity:0;mix-blend-mode:screen;background:radial-gradient(circle at 50% 42%,rgba(255,241,184,.22),rgba(245,215,110,.08) 30%,rgba(0,0,0,0) 60%)}
#leak{left:-3000px;right:-3000px;mix-blend-mode:screen;opacity:0;background:linear-gradient(100deg,rgba(0,0,0,0) 44%,rgba(176,71,143,.55) 47%,rgba(245,158,91,.85) 49%,rgba(255,241,184,.95) 50%,rgba(245,158,91,.75) 52%,rgba(0,0,0,0) 56%)}
#flash{background:rgba(255,241,184,.8);opacity:0;mix-blend-mode:screen}
#motes{mix-blend-mode:screen}
.mo{position:absolute;border-radius:50%;background:radial-gradient(circle,#FFF1B8 0,rgba(245,215,110,.5) 40%,rgba(0,0,0,0) 70%)}"""

HELPERS = """window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
const Q = s => document.querySelector(s);
function walk(id,t,d,st,amp){const n=Math.max(1,Math.round(d/st));const o={duration:st,yoyo:true,repeat:n-1,ease:'sine.inOut',immediateRender:false};
 [['_l1',1],['_l2',-1],['_a1',-.7],['_a2',.7]].forEach(([p,k])=>{if(Q('#'+id+p))tl.fromTo('#'+id+p,{rotation:-amp*k,transformOrigin:'50% 0%'},Object.assign({rotation:amp*k},o),t);});
 if(Q('#'+id+'_b'))tl.fromTo('#'+id+'_b',{y:0},Object.assign({},o,{y:-5,duration:st/2,repeat:n*2-1}),t);
 tl.to(['#'+id+'_l1','#'+id+'_l2'],{rotation:0,duration:.2},t+n*st);}
function bob(sel,t,d){tl.fromTo(sel,{y:0},{y:-10,duration:.35,ease:'sine.inOut',stagger:{each:.09,yoyo:true,repeat:Math.floor(d/.35)}},t);}
function drawIn(sel,t,d,each){tl.fromTo(sel,{attr:{'stroke-dashoffset':1}},{attr:{'stroke-dashoffset':0},duration:d,ease:'power2.inOut',stagger:each},t);}
function floaty(sel,t,d){tl.fromTo(sel,{y:20,opacity:0},{y:-160,opacity:1,duration:2,ease:'sine.out',stagger:{each:.25,repeat:Math.max(0,Math.floor(d/2.5)-1)}},t);}
function amb(sc,t,d){
 if(Q(sc+' .st'))tl.fromTo(sc+' .st',{opacity:.25},{opacity:1,duration:.9,ease:'sine.inOut',stagger:{each:.11,yoyo:true,repeat:Math.max(1,Math.floor(d/.9))}},t);
 if(Q(sc+' .du'))tl.fromTo(sc+' .du',{y:40,opacity:0},{y:-140,x:(i)=>i%2?30:-30,opacity:1,duration:Math.max(2,d-.5),ease:'sine.inOut',stagger:.08},t);
 if(Q(sc+' .rim'))tl.fromTo(sc+' .rim',{attr:{'stroke-dashoffset':1}},{attr:{'stroke-dashoffset':0},duration:1.6,ease:'power2.out'},t);
 tl.fromTo(sc,{opacity:0},{opacity:1,duration:.35},t);}
"""

def motes(n=26):
    import random; r = random.Random(77)
    return "".join(f'<div class="mo" style="left:{r.randint(0,1900)}px;top:{r.randint(0,1060)}px;width:{(s:=r.choice([6,8,10,14,22,34]))}px;height:{s}px;filter:blur({3 if s>12 else 0}px)"></div>' for _ in range(n))

def cine_js(S, dur):
    cuts = [s.a for s in S[1:]]
    out = [f'tl.to("#bloom",{{opacity:.8,duration:1.8,ease:"power2.out"}},0.3);',
           f'tl.to("#bloom",{{opacity:.45,scale:1.08,duration:2.4,ease:"sine.inOut",yoyo:true,repeat:{int(dur/2.4)-2}}},2.1);',
           f'gsap.utils.toArray("#motes .mo").forEach((el,i)=>{{tl.fromTo(el,{{opacity:0,y:60,x:0}},{{opacity:.3+(i%4)*.15,y:-600-(i%5)*90,x:(i%2?1:-1)*(40+i%3*40),duration:{dur},ease:"none"}},0);tl.to(el,{{scale:.5,duration:1.3,yoyo:true,repeat:{int(dur/1.3)-2},ease:"sine.inOut"}},0.2+i*.11);}});',
           f'for(let f=0;f<{int(dur*15)};f++){{tl.set("#grain",{{x:((f*137)%200)-100,y:((f*251)%200)-100}},f/15);}}',
           f'{json.dumps(cuts)}.forEach(t=>{{tl.fromTo("#leak",{{opacity:0,x:-1300}},{{opacity:1,x:0,duration:.3,ease:"power2.in",immediateRender:false}},t-.3);tl.to("#leak",{{opacity:0,x:1300,duration:.45,ease:"power2.out"}},t);'
           f'tl.fromTo("#flash",{{opacity:0}},{{opacity:.35,duration:.1,ease:"power2.in",immediateRender:false}},t-.08);tl.to("#flash",{{opacity:0,duration:.35,ease:"power2.out"}},t+.02);}});']
    out += [f'tl.fromTo("#s{s.n}",{{scale:1.1}},{{scale:1,duration:.7,ease:"power3.out",transformOrigin:"50% 50%",immediateRender:false}},{s.a});' for s in S[1:]]
    return out

def make_html(S, dur, caps=(), ct=(), audio=True):
    out = ['<!doctype html><html lang="es"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>',
           '<script src="assets/gsap.min.js"></script><style>', CSS, '</style></head><body>',
           f'<div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1920" data-height="1080">', DEFS]
    out += [s.html() for s in S]
    out.append(f'<div id="fxlayer" data-layout-allow-occlusion class="clip" data-start="0" data-duration="{dur}" data-track-index="1" style="position:absolute;inset:0;pointer-events:none">'
               f'<div id="bloom" class="fx"></div><div id="motes" class="fx">{motes()}</div><div id="leak" class="fx"></div><div id="flash" class="fx"></div><div id="vig" class="fx"></div>'
               '<svg id="grain" class="fx" width="2320" height="1480"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg></div>')
    out.append(f'<div id="caps" class="scene clip" data-start="0" data-duration="{dur}" data-track-index="2" style="pointer-events:none">' + "".join(caps) + "</div>")
    if audio:
        for i, (n, f) in enumerate((("voz", "voz.wav"), ("musica", "musica.wav"), ("sfx", "sfx.wav"))):
            out.append(f'<audio id="{n}" class="clip" src="assets/{f}" data-start="0" data-duration="{dur}" data-track-index="{3+i}"></audio>')
    out.append("</div><script>" + HELPERS)
    for s in S: out += s.js
    out += cine_js(S, dur)
    out.append(f"const CT={json.dumps(list(ct))};")
    out.append("CT.forEach(([a,b],i)=>{tl.fromTo('#k'+i,{opacity:0,y:18},{opacity:1,y:0,duration:.18,ease:'power2.out'},a);tl.to('#k'+i,{opacity:0,duration:.1},b);});")
    out.append('window.__timelines["main"] = tl;\ntl.seek(0);\n</script></body></html>')
    return "\n".join(out)

if __name__ == "__main__":
    S = load_scenes()
    dur = round(json.load(open("work-voz/bloques.json"))["dur"], 2)
    caps, ct = captions(json.load(open("palabras.json")))
    open("index.html", "w").write(make_html(S, dur, caps, ct))
    print("ok", len(S), "escenas", len(caps), "subtítulos", dur, "s")
