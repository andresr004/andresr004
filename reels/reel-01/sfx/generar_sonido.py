# Genera música ambiental y efectos sutiles (estilo Foco Dorado) por código. Sin descargas.
import numpy as np, soundfile as sf
SR=48000; DUR=10.0; N=int(SR*DUR)
rng=np.random.default_rng(7)
t=np.arange(N)/SR
def env(n,a,d):  # ataque-caída exponencial
    x=np.arange(n)/SR; return (1-np.exp(-x/max(a,1e-4)))*np.exp(-x/d)
def lowpass(x,c):
    y=np.zeros_like(x); k=np.exp(-2*np.pi*c/SR); s=0.0
    for i,v in enumerate(x): s=(1-k)*v+k*s; y[i]=s
    return y
def whoosh(dur=0.9,up=True):
    n=int(SR*dur); x=rng.standard_normal(n)
    cut=np.linspace(300,4000,n) if up else np.linspace(4000,300,n)
    y=np.zeros(n); s=0.0
    for i in range(n):
        k=np.exp(-2*np.pi*cut[i]/SR); s=(1-k)*x[i]+k*s; y[i]=s
    w=np.sin(np.linspace(0,np.pi,n))**2; return y*w*1.6
def pop(f=900,dur=0.09):
    n=int(SR*dur); x=np.arange(n)/SR; fr=f*np.exp(-x*18)
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-x*45)
def shimmer(dur=1.6):
    n=int(SR*dur); x=np.arange(n)/SR; y=np.zeros(n)
    for f in [1760,2217,2637,3520]:
        y+=np.sin(2*np.pi*f*x+rng.uniform(0,6))*np.exp(-x*2.2)*(0.5+0.5*np.sin(2*np.pi*6*x+f))
    return y*(1-np.exp(-x/0.15))*0.25
def thump(dur=1.2):
    n=int(SR*dur); x=np.arange(n)/SR; f=70*np.exp(-x*3)+38
    body=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*3.5)
    air=lowpass(rng.standard_normal(n),900)*np.exp(-x*6)*0.8
    return body+air
def step(dur=0.12):
    n=int(SR*dur); x=np.arange(n)/SR
    return lowpass(rng.standard_normal(n),500)*np.exp(-x*40)*1.2
def riser(dur=1.0):
    n=int(SR*dur); x=np.arange(n)/SR
    return lowpass(rng.standard_normal(n),3000)*(x/dur)**2*0.6+np.sin(2*np.pi*np.cumsum(np.linspace(200,900,n))/SR)*(x/dur)**2*0.15
sfx=np.zeros(N)
def put(sig,at,g):
    i=int(at*SR); j=min(N,i+len(sig)); sfx[i:j]+=sig[:j-i]*g
put(whoosh(0.8),0.0,0.35)
put(shimmer(1.8),0.45,0.5)
for k in range(6): put(step(),0.25+k*0.42,0.18)
for at in [0.1,2.6,4.6,6.35]: put(pop(1100,0.07),at,0.12)
put(riser(0.9),3.55,0.35)
put(whoosh(0.7,False),4.3,0.4)
put(thump(1.4),4.55,0.55)
put(shimmer(1.2),4.9,0.35)
for at in [6.3,7.1,7.9,8.7]: put(pop(620,0.1),at,0.22); put(pop(380,0.12),at+0.68,0.18)
# música: pad ambiental oscuro + zumbido grave
mus=np.zeros(N)
chords=[(110,130.8,164.8,220),(98,123.5,146.8,196)]
for ci,ch in enumerate(chords):
    a=ci*5.0; m=(t>=a)&(t<a+5.6)
    for f in ch:
        for det in (-0.6,0.6):
            mus+=np.sin(2*np.pi*(f+det)*t)*m*0.06
mus=lowpass(mus,1800)
mus+=np.sin(2*np.pi*55*t)*0.05*(0.6+0.4*np.sin(2*np.pi*0.2*t))
mus*=np.clip(t/1.2,0,1)*np.clip((DUR-t)/1.0,0,1)
# la música sube un poco al encender el reflector
mus*=1+0.35*np.exp(-((t-5.0)/1.2)**2)
for name,sig,peak in [('assets/sfx.wav',sfx,0.5),('assets/musica.wav',mus,0.22)]:
    s=sig/np.max(np.abs(sig))*peak
    sf.write(name,np.stack([s,s],1).astype(np.float32),SR)
print('ok')
