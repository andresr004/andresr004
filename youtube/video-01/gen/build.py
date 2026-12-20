# Arma index.html: escenas + subtítulos + audio. Uso: python3 gen/build.py (desde youtube/video-01)
import json, re, sys
sys.path.insert(0, "gen")
from lib import DEFS
from scenes import S

DUR = 249.1
FIX = {"Wiesemann": "Wiseman", "Wettingen": "Oettingen", "Golwitzer": "Gollwitzer", "hacerles": "hacerle"}
KEY = set("""gorila cerebro filtro filtra manifestar realidad importante descarta relevante selectiva vivo importa coche coches importantes
ilusión frecuencia predice predictivo espera esperas oportunidades personas ideas imaginación piano imaginara dedos prepara
afortunadas desafortunadas periódico 43 suerte mirar percibes haces ciencia evidencia dinero fantaseaban menos obstáculos actuar
combinar obstáculo plan acción visualizar buscas busque alcanzar 1999 1995 2005 Harvard Wiseman Oettingen Gollwitzer""".split())

W = json.load(open("palabras.json"))
for i, w in enumerate(W):
    w["w"] = FIX.get(w["w"].strip(".,"), None) and w["w"].replace(w["w"].strip(".,"), FIX[w["w"].strip(".,")]) or w["w"]
    if w["w"] == "entra" and W[i + 1]["w"] == "en": w["w"] = "entrena"; W[i + 1]["w"] = "al"
    if w["w"] == "que" and i + 1 < len(W) and W[i + 1]["w"] == "le" and W[i + 2]["w"] == "dices" and W[i - 1]["w"] == "decidir": w["w"] = "qué"
# trozos de hasta 5 palabras, cortando en puntuación
chunks, cur = [], []
for w in W:
    cur.append(w)
    if len(cur) >= 5 or w["w"][-1] in ".,?:!…" and len(cur) >= 2:
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
caps, ctimes = [], []
for i, c in enumerate(chunks):
    st = c[0]["s"]; en = chunks[i + 1][0]["s"] - .04 if i + 1 < len(chunks) else c[-1]["e"] + .4
    en = min(en, c[-1]["e"] + .6)
    used = False; parts = []
    for w in c:
        bare = re.sub(r"[^\wáéíóúñü]", "", w["w"], flags=re.I)
        if not used and (bare in KEY or bare.lower() in KEY): parts.append(f'<span class="k">{w["w"]}</span>'); used = True
        else: parts.append(w["w"])
    caps.append(f'<div id="k{i}" class="cap">{" ".join(parts)}</div>')
    ctimes.append([round(st, 2), round(max(en, st + .3), 2)])

css = """@font-face{font-family:"Space Grotesk";font-weight:500;src:url("assets/fonts/space-grotesk-latin-500-normal.woff2") format("woff2")}
@font-face{font-family:"Space Grotesk";font-weight:700;src:url("assets/fonts/space-grotesk-latin-700-normal.woff2") format("woff2")}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;overflow:hidden;background:#05040E}
#root{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:"Space Grotesk",sans-serif}
.scene{position:absolute;inset:0}
.scene svg{position:absolute;inset:0;width:1920px;height:1080px}
.brand{position:absolute;top:34px;left:0;width:100%;text-align:center;font-weight:500;font-size:28px;letter-spacing:8px;color:#DCD5FF;text-shadow:0 0 12px #000}
.cap{opacity:0;position:absolute;left:160px;right:160px;bottom:64px;text-align:center;font-weight:700;font-size:54px;line-height:1.15;color:#fff;text-shadow:0 3px 18px rgba(0,0,0,.95),0 0 4px #000}
.cap .k{color:#F5D76E;text-shadow:0 0 22px rgba(245,215,110,.75),0 3px 18px rgba(0,0,0,.9)}"""

helpers = """window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
const Q = s => document.querySelector(s);
function walk(id,t,d,st,amp){const n=Math.max(1,Math.round(d/st));const o={duration:st,yoyo:true,repeat:n-1,ease:'sine.inOut',immediateRender:false};
 [['_l1',1],['_l2',-1],['_a1',-.7],['_a2',.7]].forEach(([p,k])=>{if(Q('#'+id+p))tl.fromTo('#'+id+p,{rotation:-amp*k,transformOrigin:'50% 0%'},Object.assign({rotation:amp*k},o),t);});
 if(Q('#'+id+'_b'))tl.fromTo('#'+id+'_b',{y:0},Object.assign({},o,{y:-5,duration:st/2,repeat:n*2-1}),t);
 tl.to(['#'+id+'_l1','#'+id+'_l2'],{rotation:0,duration:.2},t+n*st);}
function bob(sel,t,d){tl.fromTo(sel,{y:0},{y:-10,duration:.35,ease:'sine.inOut',stagger:{each:.09,yoyo:true,repeat:Math.floor(d/.35)}},t);}
function drawIn(sel,t,d,each){tl.fromTo(sel,{attr:{'stroke-dashoffset':1}},{attr:{'stroke-dashoffset':0},duration:d,ease:'power2.inOut',stagger:each},t);}
function floaty(sel,t,d){tl.fromTo(sel,{y:20,opacity:0},{y:-160,opacity:1,duration:2,ease:'sine.out',stagger:{each:.25,repeat:Math.max(0,Math.floor(d/2.5)-1)}},t);}
function cen(el){const b=el.getBBox();return [b.x+b.width/2,b.y+b.height/2];}
function gather(sel,t,cx,cy,d1,d){tl.fromTo(sel,{x:0,y:0,opacity:0},{x:(i,el)=>cx-cen(el)[0],y:(i,el)=>cy-cen(el)[1],opacity:1,duration:2.2,ease:'power2.in',stagger:d1/60},t);
 tl.to(sel,{opacity:0,duration:.15,stagger:d1/60},t+2.1);}
function amb(sc,t,d){
 if(Q(sc+' .st'))tl.fromTo(sc+' .st',{opacity:.25},{opacity:1,duration:.9,ease:'sine.inOut',stagger:{each:.11,yoyo:true,repeat:Math.max(1,Math.floor(d/.9))}},t);
 if(Q(sc+' .du'))tl.fromTo(sc+' .du',{y:40,opacity:0},{y:-140,x:(i)=>i%2?30:-30,opacity:1,duration:Math.max(2,d-.5),ease:'sine.inOut',stagger:.08},t);
 if(Q(sc+' .rim'))tl.fromTo(sc+' .rim',{attr:{'stroke-dashoffset':1}},{attr:{'stroke-dashoffset':0},duration:1.6,ease:'power2.out'},t);
 tl.fromTo(sc,{opacity:0},{opacity:1,duration:.35},t);}
"""

out = ['<!doctype html><html lang="es"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>',
       '<script src="assets/gsap.min.js"></script><style>', css, '</style></head><body>',
       f'<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1920" data-height="1080">', DEFS]
out += [s.html() for s in S]
out.append(f'<div id="brand" class="scene clip" data-start="0" data-duration="{DUR}" data-track-index="1" style="pointer-events:none"><div class="brand">MENTE CUÁNTICA</div></div>')
out.append(f'<div id="caps" class="scene clip" data-start="0" data-duration="{DUR}" data-track-index="2" style="pointer-events:none">' + "".join(caps) + "</div>")
out.append(f'<audio id="voz" class="clip" src="assets/voz.wav" data-start="0" data-duration="{DUR}" data-track-index="3"></audio>')
out.append(f'<audio id="musica" class="clip" src="assets/musica.wav" data-start="0" data-duration="{DUR}" data-track-index="4"></audio>')
out.append(f'<audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{DUR}" data-track-index="5"></audio>')
out.append("</div><script>" + helpers)
for s in S: out += s.js
out.append(f"const CT={json.dumps(ctimes)};")
out.append("CT.forEach(([a,b],i)=>{tl.fromTo('#k'+i,{opacity:0,y:18},{opacity:1,y:0,duration:.18,ease:'power2.out'},a);tl.to('#k'+i,{opacity:0,duration:.1},b);});")
out.append("tl.to('#brand',{opacity:0,duration:.5},242.6);tl.set('#caps',{opacity:0},245.4);")
out.append('window.__timelines["main"] = tl;\ntl.seek(0);\n</script></body></html>')
open("index.html", "w").write("\n".join(out))
print("ok", len(S), "escenas", len(caps), "subtitulos")
