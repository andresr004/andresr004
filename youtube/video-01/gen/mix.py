# Mezcla música (Mixkit) y efectos (Mixkit) en pistas únicas, normalizadas.
import subprocess, numpy as np, soundfile as sf
SR=48000; DUR=249.1; N=int(SR*DUR)
def load(f):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,dtype=np.float32)
    return a.reshape(-1,2)
# --- música por secciones: (archivo, desde seg. de la pista, inicio, fin)
MUS=[('m613',0,0,39.5),('m615',0,38.5,130.5),('m678',0,129.5,177.5),('m283',0,176.5,204.5),('m520',38,203.5,DUR)]
mus=np.zeros((N,2),np.float32); XF=1.5
for f,off,a,b in MUS:
    x=load(f'sfx/{f}.mp3')[int(off*SR):]; n=int((b-a)*SR); x=x[:n]
    if len(x)<n: x=np.concatenate([x,np.zeros((n-len(x),2),np.float32)])
    env=np.ones(n); k=int(XF*SR); env[:k]=np.linspace(0,1,k); env[-k:]=np.linspace(1,0,k)
    x=x/ (np.sqrt(np.mean(x**2))+1e-9)  # igualar volumen entre pistas
    i=int(a*SR); mus[i:i+n]+=x*env[:,None]
fin=int(3*SR); mus[-fin:]*=np.linspace(1,0,fin)[:,None]
sf.write('work-voz/musica-raw.wav',mus,SR)
# --- efectos
SF={}
def put(name,at,g,dur=None):
    if name not in SF:
        x=load(f'sfx/{name}.mp3'); SF[name]=x/(np.max(np.abs(x))+1e-9)
    x=SF[name]
    if dur: x=x[:int(dur*SR)].copy(); f=min(len(x),int(.4*SR)); x[-f:]*=np.linspace(1,0,f)[:,None]
    i=int(at*SR); j=min(N,i+len(x)); sfx[i:j]+=x[:j-i]*g
sfx=np.zeros((N,2),np.float32)
cuts=[9.0,15.0,22.9,30.5,38.7,51.8,58.0,62.8,69.4,79.0,84.8,101.1,109.7,120.3,129.0,147.4,154.5,166.1,176.5,186.4,203.2,211.0,220.0,227.4]
W=['s1489','s1492','s1491']
for k,c in enumerate(cuts): put(W[k%3],c-.35,.28)
put('s610',0,.10,9.0); put('s610',227.4,.09,15); put('s2350',.3,.35)
for k in range(10): put('s2358',1.45+k*.72,.08)
put('s532',9.1,.3,5.8); put('s1143',12.2,.4); put('s2350',18.7,.3)
put('s871',24.5,.3); put('s1143',26.5,.25); put('s2590',30.6,.25,4); put('s2358',36.1,.15)
put('s3022',39.0,.12,12.6); put('s493',47.4,.35,4.3)
for k in range(6): put('s2586',52.4+k*.7,.12,.6)
put('s2350',56.2,.3); put('s497',58.4,.35,4); put('s1143',59.0,.25)
put('s2589',62.9,.25,1.5); put('s871',66.0,.25)
put('s532',69.4,.25,2.7); put('s1561',73.6,.3,4); put('s1561',76.0,.22,3)
put('s2385',79.6,.3); put('s1687',93.8,.3); put('s2024',95.0,.3)
put('s532',101.1,.2,8.5)
for t in [102.3,104.2,106.1]: put('s2358',t,.15)
for t in [103.5,106.1]: put('s2354',t,.15)
put('s2350',109.8,.3); put('s2024',115.5,.3); put('s871',120.7,.25); put('s2590',122.9,.22,4)
put('s2589',129.0,.25,1.5); put('s2996',138.6,.3); put('s497',142.2,.3,3.5); put('s1143',145.4,.3)
put('s2996',147.4,.35); put('s1143',149.0,.4); put('s2350',149.0,.3)
put('s871',158.8,.25); put('s2590',162.7,.22,3.5)
put('s1687',168.3,.3); put('s1143',169.3,.35); put('s2350',169.4,.3)
put('s2024',177.0,.3); put('s1492',182.9,.25); put('s2586',183.1,.15,1)
put('s532',190.6,.2,10.4); put('s1143',198.0,.2)
put('s2350',205.6,.3); put('s1143',208.6,.3)
put('s2589',211.0,.2,1.5); put('s2385',215.8,.3); put('s2385',217.3,.3)
put('s1687',219.0,.25)
for k in range(8): put('s2358',220.8+k*.3,.1)
put('s2350',237.4,.3); put('s1486',242.6,.45); put('s2350',242.8,.3)
sf.write('work-voz/sfx-raw.wav',sfx,SR)
print('ok')
