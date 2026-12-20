# Elige la música y los efectos del siguiente video, rotando para no repetir.
# Uso: python3 sonido/elegir.py <nombre-del-video> [animo]      (animos: misteriosa, ambiental, electronica, cinematica, suspenso)
# Imprime un JSON con la pista (url, inicio recomendado) y un efecto por tipo, y lo anota en sonido/uso.json.
import json,sys,os
c=json.load(open('sonido/catalogo.json')); p='sonido/uso.json'
u=json.load(open(p)) if os.path.exists(p) else {'musica':[],'efectos':{},'videos':[]}
video=sys.argv[1]; animo=sys.argv[2] if len(sys.argv)>2 else None
cand=[m for m in c['musica'] if not animo or m['animo']==animo]
ult={mid:i for i,mid in enumerate(u['musica'])}          # posición del último uso
pista=min(cand,key=lambda m:ult.get(m['id'],-1))           # la que lleva más tiempo sin usarse
u['musica'].append(pista['id'])
fx={}
for t in sorted({e['tipo'] for e in c['efectos']}):
    ops=[e for e in c['efectos'] if e['tipo']==t]; n=u['efectos'].get(t,0)
    fx[t]=ops[n%len(ops)]['archivo']; u['efectos'][t]=n+1
u['videos'].append({'video':video,'musica':pista['id'],'nombre':pista['nombre']})
json.dump(u,open(p,'w'),ensure_ascii=False,indent=1)
print(json.dumps({'musica':{k:pista[k] for k in ('id','nombre','animo','url','inicio_recomendado','segundos')},'efectos':fx},ensure_ascii=False,indent=1))
