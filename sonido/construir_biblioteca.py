# Construye la biblioteca de sonido de Mente Cuántica desde Mixkit (gratis, uso comercial sin atribución).
# Uso: python3 sonido/construir_biblioteca.py   (desde la raíz del repositorio)
import json,re,subprocess,os,sys
import numpy as np, soundfile as sf
BASE='https://mixkit.co'
def items(path):
    h=subprocess.run(['curl','-s','-L',BASE+path],capture_output=True,text=True).stdout
    out=[]
    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>',h,re.S):
        try: d=json.loads(m.group(1))
        except Exception: continue
        for g in (d.get('@graph') or [d]):
            if g.get('@type')=='ItemList':
                for it in g.get('itemListElement',[]):
                    u=it.get('url') or it.get('contentUrl')
                    if u and u.endswith('.mp3'): out.append({'nombre':it.get('name'),'genero':it.get('genre'),'artista':it.get('byArtist') or (it.get('creator') or {}).get('name') if isinstance(it.get('creator'),dict) else it.get('byArtist'),'duracion':it.get('duration'),'url':u})
    if not out:  # respaldo: solo URLs
        for u in dict.fromkeys(re.findall(r'https://assets\.mixkit\.co/[^"]+\.mp3',h)): out.append({'nombre':None,'url':u})
    return out
MUS=[('misteriosa','/free-stock-music/mood/mysterious/'),('ambiental','/free-stock-music/tag/ambient/'),('electronica','/free-stock-music/tag/electronica/'),('cinematica','/free-stock-music/tag/cinematic/'),('suspenso','/free-stock-music/mood/suspenseful/'),('inspiradora','/free-stock-music/mood/inspiring/')]
SFX=[('whoosh','/free-sound-effects/whoosh/'),('pop','/free-sound-effects/pop/'),('brillo','/free-sound-effects/magic/'),('impacto','/free-sound-effects/impact/'),('pasos','/free-sound-effects/footsteps/'),('click','/free-sound-effects/click/'),('transicion','/free-sound-effects/transition/'),('campana','/free-sound-effects/bell/'),('reloj','/free-sound-effects/clock/'),('papel','/free-sound-effects/paper/'),('viento','/free-sound-effects/wind/'),('latido','/free-sound-effects/heartbeat/'),('notificacion','/free-sound-effects/notification/'),('subida','/free-sound-effects/riser/'),('agua','/free-sound-effects/water/'),('aplausos','/free-sound-effects/applause/')]
cat={'fuente':'mixkit.co (Mixkit Free License: uso comercial sin atribución)','musica':[],'efectos':[]}
seen=set()
for mood,path in MUS:
    n=0
    for it in items(path):
        if it['url'] in seen or n>=5: continue
        seen.add(it['url']); n+=1
        tmp='/tmp/_m.mp3'; subprocess.run(['curl','-s','-o',tmp,it['url']])
        subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-ac','1','-ar','8000','/tmp/_m.wav'])
        try:
            x,sr=sf.read('/tmp/_m.wav'); sec=np.array([np.sqrt(np.mean(x[i*sr:(i+1)*sr]**2)+1e-12) for i in range(len(x)//sr)])
            W=min(70,len(sec)); win=np.convolve(sec,np.ones(W)/W,'valid'); st=int(np.argmax(win))
            it.update({'id':it['url'].split('/')[-1][:-4],'animo':mood,'segundos':len(sec),'inicio_recomendado':st,'nivel_db':round(float(20*np.log10(win[st])),1)})
            cat['musica'].append(it)
        except Exception as e: print('fallo',it['url'],e)
os.makedirs('sonido/efectos',exist_ok=True)
for tipo,path in SFX:
    n=0
    for it in items(path):
        if it['url'] in seen or n>=4: continue
        seen.add(it['url'])
        fid=re.sub(r'-preview$','',it['url'].split('/')[-1][:-4]); dest=f'sonido/efectos/{tipo}-{fid}.mp3'
        subprocess.run(['curl','-s','-o',dest,it['url']])
        if not os.path.exists(dest) or os.path.getsize(dest)<2000 or os.path.getsize(dest)>900000:
            if os.path.exists(dest): os.remove(dest)
            continue
        d=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',dest],capture_output=True,text=True).stdout.strip()
        cat['efectos'].append({'tipo':tipo,'id':fid,'nombre':it.get('nombre'),'archivo':dest,'segundos':round(float(d or 0),2),'url':it['url']}); n+=1
json.dump(cat,open('sonido/catalogo.json','w'),ensure_ascii=False,indent=1)
print('musica',len(cat['musica']),'efectos',len(cat['efectos']))
