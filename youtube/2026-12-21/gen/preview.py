# Vista previa rápida de escenas sin HyperFrames: python3 gen/preview.py scenes_a [frac ...]
# Toma un fotograma de cada escena (por defecto al 30 % y al 75 %) y arma una hoja de contactos.
import sys, os, json, subprocess, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import make_html
mod = sys.argv[1]; fracs = [float(x) for x in sys.argv[2:]] or [.3, .75]
S = sorted(importlib.import_module(mod).S, key=lambda s: s.a)
out = f"work-prev-{mod}"; os.makedirs(out, exist_ok=True)
dur = max(s.b for s in S)
html = make_html(S, round(dur, 2), audio=False).replace('src="assets/', 'src="../assets/').replace('url("assets/', 'url("../assets/')
open(f"{out}/index.html", "w").write(html)
shots = [(s.n, round(s.a + (s.b - s.a) * f, 2)) for s in S for f in fracs]
js = f"""
const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1920,height:1080}}}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://{os.path.abspath(out)}/index.html');await p.waitForTimeout(600);
for(const [n,t] of {json.dumps(shots)}){{
 await p.evaluate(([n,t])=>{{document.querySelectorAll('.scene').forEach(e=>e.style.display=(e.id==='s'+n)?'block':'none');window.__timelines.main.seek(t);}},[n,t]);
 await p.waitForTimeout(60);await p.screenshot({{path:'{out}/s'+String(n).padStart(2,'0')+'-'+t+'.png'}});}}
await b.close();}})()"""
subprocess.run(["node", "-e", js], check=True)
subprocess.run(f"cd {out} && for f in s*.png; do ffmpeg -v error -y -i $f -vf scale=640:-1 -q:v 4 ${{f%.png}}.jpg && rm $f; done && "
               f"ffmpeg -v error -y -pattern_type glob -i 's*.jpg' -filter_complex tile={len(fracs)*2}x{-(-len(shots)//(len(fracs)*2))} hoja.jpg", shell=True, check=True)
print(os.path.abspath(f"{out}/hoja.jpg"))
