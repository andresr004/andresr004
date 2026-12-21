# Mezcla del video 2026-12-21: música (2 pistas Mixkit de sonido/, cruces de 4 s), ducking con la voz y efectos de sonido/efectos/.
import subprocess, numpy as np, soundfile as sf, json
SR = 48000; DUR = json.load(open("work-voz/bloques.json"))["dur"]; N = int(SR * DUR)
def load(f):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, dtype=np.float32)
    return a.reshape(-1, 2)
A, B = load("work-voz/mus/a.mp3"), load("work-voz/mus/b.mp3")
rms = lambda x: np.sqrt(np.mean(x ** 2)) + 1e-9
A, B = A / rms(A), B / rms(B)
XF = 4.0
# (pista, segundo de la pista, inicio en el video, fin en el video)
SEG = [(A, 0, 0, 217 + XF / 2), (B, 0, 217 - XF / 2, 373 + XF / 2), (B, 20, 373 - XF / 2, DUR)]
mus = np.zeros((N, 2), np.float32)
for trk, off, a, b in SEG:
    n = int((b - a) * SR); x = trk[int(off * SR):int(off * SR) + n]
    if len(x) < n: x = np.concatenate([x, np.zeros((n - len(x), 2), np.float32)])
    env = np.ones(n); k = int(XF * SR)
    if a > 0: env[:k] = np.sin(np.linspace(0, np.pi / 2, k)) ** 2
    if b < DUR: env[-k:] = np.cos(np.linspace(0, np.pi / 2, k)) ** 2
    i = int(a * SR); mus[i:i + n] += x * env[:, None]
mus[:int(1.5 * SR)] *= np.linspace(0, 1, int(1.5 * SR))[:, None]; mus[-int(4 * SR):] *= np.linspace(1, 0, int(4 * SR))[:, None]
sf.write("work-voz/musica-raw.wav", mus, SR)
# efectos
sfx = np.zeros((N, 2), np.float32); C = {}
def put(f, at, g, dur=None):
    if f not in C: x = load(f"../../sonido/efectos/{f}.mp3"); C[f] = x / (np.max(np.abs(x)) + 1e-9)
    x = C[f]
    if dur: x = x[:int(dur * SR)].copy(); fd = min(len(x), int(.4 * SR)); x[-fd:] *= np.linspace(1, 0, fd)[:, None]
    i = int(at * SR); j = min(N, i + len(x)); sfx[i:j] += x[:j - i] * g
cuts = [9, 17, 26, 38, 43, 58, 71, 83, 91, 96, 103, 113, 121, 141, 148, 161, 171, 178, 196, 204, 217, 228, 236, 251, 264, 280, 300, 313, 332, 350, 358, 371, 385, 401, 417, 434, 443, 462, 476, 495]
W = ["whoosh-1714", "whoosh-1489", "transicion-2290", "transicion-166"]
for k, c in enumerate(cuts): put(W[k % 4], c - .35, .22)
put("brillo-2344", .4, .25); put("brillo-2350", 10.5, .3)
for t in (19.0, 27.2, 28.0, 28.9, 29.8, 31.0, 32.3, 34.0, 36.0): put("campana-3109" if t < 20 else "campana-933", t, .3 if t < 20 else .18)
for t in (38.6, 40.0, 41.0, 42.0): put("pop-3005", t, .14)
put("pasos-543", 44, .18, 8); put("brillo-2350", 68.5, .3)
put("reloj-1061", 75, .22, 8); put("impacto-1143", 85.5, .25); put("papel-2380", 92, .2)
for t in (97, 99, 101): put("notificacion-951", t, .16)
put("papel-1530", 114, .22); put("brillo-2344", 126.5, .25); put("subida-645", 139.5, .22); put("impacto-2182", 143.5, .28)
put("latido-497", 151, .25, 6)
for t in (163, 166, 169): put("notificacion-2870", t, .14)
for t in (172, 173.5, 175, 176.5): put("pop-2358", t, .12)
put("impacto-1143", 188, .32); put("reloj-1059", 197, .18, 6); put("subida-790", 211, .2)
put("viento-1471", 218, .15, 6); put("pop-3005", 230, .12); put("pop-3005", 232, .12)
put("subida-645", 247, .2); put("impacto-2182", 252.5, .3); put("latido-488", 256, .22, 6)
put("viento-2608", 265, .12, 6); put("click-900", 288, .2); put("click-1133", 296, .2)
put("latido-497", 302, .25, 5); put("reloj-1061", 316, .15, 8); put("brillo-2350", 343, .25)
put("viento-1471", 351, .2, 6); put("reloj-1059", 362, .15, 8); put("impacto-1143", 366.5, .2)
put("agua-3179", 392, .22, 4); put("brillo-2344", 396, .25); put("brillo-2350", 414, .22)
put("pasos-542", 426, .18, 5); put("papel-2380", 435, .2); put("papel-1530", 437, .18)
put("brillo-2344", 457, .25); put("subida-790", 463, .2); put("brillo-2350", 465, .3); put("pasos-543", 467, .16, 7)
put("campana-933", 477.5, .15); put("brillo-2344", 491, .3); put("impacto-2182", 496, .3); put("brillo-2350", 496.3, .3)
sf.write("work-voz/sfx-raw.wav", sfx, SR)
print("ok")
