import subprocess
E="/home/user/andresr004/sonido/efectos/"
ev=[("brillo-2350",0.3,.25),("whoosh-1489",2.45,.25),("pop-2358",3.5,.3),("whoosh-1489",4.05,.2),("impacto-1143",4.7,.3),
("transicion-166",5.4,.25),("impacto-1143",5.6,.2),("pasos-542",6.0,.3,2.4),("pop-2358",8.5,.2),("pop-2358",8.9,.2),("pop-2358",9.3,.2),("brillo-2350",10.9,.15),
("transicion-166",11.9,.2),("pop-2358",13.2,.2),("brillo-2350",14.0,.3),("brillo-2350",15.8,.2),("campana-933",18.1,.35),("whoosh-1489",18.9,.25),
("campana-933",20.3,.3),("campana-933",21.2,.3),("campana-933",22.0,.3),("campana-933",22.7,.3),
("transicion-166",23.1,.25),("subida-790",24.9,.25),("impacto-1143",27.5,.3),("pop-2358",28.1,.15),("pop-2358",28.4,.15),("pop-2358",28.7,.15),("pop-2358",29.0,.15),("pop-2358",29.3,.15),("pop-2358",29.6,.15),
("whoosh-1489",31.4,.25),("brillo-2350",31.7,.2),("brillo-2350",35.6,.25),("whoosh-1489",37.9,.15),("impacto-1143",39.3,.3),
("transicion-166",39.9,.2),("pop-2358",42.5,.25),("pop-2358",43.4,.25),("pop-2358",44.0,.25),("whoosh-1489",44.8,.2),("impacto-1143",45.6,.15),("impacto-1143",46.5,.2),("impacto-1143",47.4,.35),
("whoosh-1489",48.1,.2),("brillo-2350",48.4,.15),("transicion-166",53.7,.2),("brillo-2350",54.0,.2),("subida-790",57.2,.25),("impacto-1143",59.8,.35),("brillo-2350",59.85,.3),("pop-2358",60.4,.25)]
cmd=["ffmpeg","-y","-v","error"];fc=[];lab=[]
for i,e in enumerate(ev):
    cmd+=["-i",E+e[0]+".mp3"]
    tr=f"atrim=0:{e[3]},afade=t=out:st={e[3]-.4:.2f}:d=0.4," if len(e)>3 else ""
    ms=int(e[1]*1000)
    fc.append(f"[{i}:a]{tr}aresample=44100,aformat=channel_layouts=stereo,volume={e[2]},adelay={ms}|{ms}[a{i}]");lab.append(f"[a{i}]")
fc.append("".join(lab)+f"amix=inputs={len(ev)}:normalize=0,apad=whole_dur=62.5[o]")
cmd+=["-filter_complex",";".join(fc),"-map","[o]","-t","62.5","-ar","44100","-ac","2","assets/sfx.wav"]
r=subprocess.run(cmd,capture_output=True,text=True);print(r.returncode,r.stderr[:300])
