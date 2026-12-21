import json,wave,numpy as np
from faster_whisper import WhisperModel
w=wave.open("assets/voz.wav");sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
if w.getnchannels()==2:a=a.reshape(-1,2).mean(1)
if sr!=16000:
    n=int(len(a)*16000/sr);a=np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a).astype(np.float32)
m=WhisperModel('small',device='cpu',compute_type='int8')
seg,_=m.transcribe(a,language='es',word_timestamps=True)
W=[{"w":x.word.strip(),"s":round(x.start,2),"e":round(x.end,2)} for s in seg for x in s.words]
json.dump(W,open("palabras.json","w"),ensure_ascii=False)
print(" ".join(f'{x["w"]}@{x["s"]}' for x in W))
