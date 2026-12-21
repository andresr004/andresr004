import json,random,re
D=62.5
random.seed(7)
def stars(cls,n,ymax=900):
    return "".join(f'<circle class="{cls}" cx="{random.randint(20,1060)}" cy="{random.randint(60,ymax)}" r="{random.choice([1.5,2.1,2.7])}" fill="#fff" opacity=".6"/>' for _ in range(n))
def person(i,x,y,s,col="#F5D76E",op=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{i}" opacity="{op}"><path d="M-22 0 L-18 -110 Q0 -128 18 -110 L22 0Z M-30 -105 Q-40 -150 -2 -170 Q30 -165 28 -120Z" fill="#05030C"/>'
            f'<circle cx="0" cy="-190" r="24" fill="#05030C"/><path d="M-24 -190 A24 24 0 0 1 24 -190" fill="none" stroke="{col}" stroke-width="3" filter="url(#gl)"/></g></g>')
def bear(i,x,y,s,fill="#FFF8E1",op=1,glow=True):
    legs="".join(f'<rect class="{i}L" x="{lx}" y="10" width="{w}" height="72" rx="13" fill="{fill}"/>' for lx,w in [(-80,30),(-44,28),(28,28),(62,30)])
    f=' filter="url(#gl)"' if glow else ''
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{i}" opacity="{op}"{f}>{legs}'
      f'<circle cx="-92" cy="-6" r="10" fill="{fill}"/><ellipse cx="0" cy="0" rx="82" ry="42" fill="{fill}"/><circle cx="-50" cy="0" r="44" fill="{fill}"/><circle cx="44" cy="-8" r="42" fill="{fill}"/>'
      f'<ellipse cx="92" cy="-4" rx="40" ry="27" transform="rotate(18 92 -4)" fill="{fill}"/><circle cx="106" cy="-24" r="10" fill="{fill}"/><circle cx="118" cy="2" r="25" fill="{fill}"/>'
      f'<ellipse cx="143" cy="10" rx="20" ry="12" fill="{fill}"/><circle cx="159" cy="7" r="5" fill="#1B0E45"/><circle cx="126" cy="-3" r="3.2" fill="#1B0E45"/></g></g>')
def bell(i,x,y,s):
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{i}"><rect x="-6" y="-135" width="12" height="34" rx="5" fill="#0B0816" stroke="#F5D76E" stroke-width="2"/><circle cx="0" cy="-137" r="9" fill="#0B0816" stroke="#F5D76E" stroke-width="2"/>'
      f'<circle cx="0" cy="-6" r="9" fill="#F5D76E"/><path d="M-40 -25 Q-40 -95 0 -105 Q40 -95 40 -25Z" fill="#0B0816" stroke="#F5D76E" stroke-width="3" filter="url(#gl)"/><rect x="-48" y="-27" width="96" height="12" rx="6" fill="#0B0816" stroke="#F5D76E" stroke-width="3"/></g></g>')
BG='<rect x="-100" y="-100" width="1280" height="2120" fill="url(#bgN)"/>'
def ground(y=1262,rim=True):
    r=f'<path d="M-400 {y} H1480" stroke="#9B8CFF" stroke-width="3" opacity=".5" filter="url(#gl)"/>' if rim else ''
    return f'<path d="M-400 {y} H1480 V2300 H-400Z" fill="#0B0720"/>'+r
def rocks(i):
    return f'<g id="{i}" fill="#05030C"><path d="M-200 2000 V1640 Q-40 1560 90 1650 Q180 1610 250 1720 L330 2000Z"/><path d="M1280 2000 V1610 Q1100 1540 990 1660 Q900 1640 840 1760 L780 2000Z"/><path d="M60 1650 l10 -70 l12 70 M110 1640 l6 -90 l14 92 M960 1660 l8 -80 l12 78 M1010 1640 l4 -60 l12 62" /></g>'
S=[]
# ---------- S1 gancho
S.append(("s1",0,5.4,f'''{BG}{stars("st1",12)}
<g id="s1hill"><path d="M-400 1180 C150 1080 380 1170 600 1120 C820 1070 980 1150 1480 1100 V2300 H-400Z" fill="#120A33"/><path id="s1ridge" pathLength="1" stroke-dasharray="1" d="M-400 1180 C150 1080 380 1170 600 1120 C820 1070 980 1150 1480 1100" fill="none" stroke="#9B8CFF" stroke-width="3" opacity=".7" filter="url(#gl)"/></g>
<circle class="s1b" cx="556" cy="880" r="11" fill="#F5D76E" opacity=".8"/><circle class="s1b" cx="574" cy="832" r="17" fill="#F5D76E" opacity=".8"/>
<g transform="translate(540 650)"><g id="s1orb"><circle r="270" fill="url(#haloG)"/><circle r="92" fill="#F5D76E" filter="url(#gl)"/><circle r="66" fill="#FFF1B8"/><g id="s1scr"><path d="M-34 4 C-36 -44 34 -46 24 0 C14 40 -30 30 -12 -6 C0 -30 36 -6 6 14 C-14 26 -22 6 -2 -2" fill="none" stroke="#6B4A00" stroke-width="6" stroke-linecap="round"/></g></g></g>
{ground()}{person("s1p",540,1262,1.6)}{rocks("s1fg")}''',""))
# ---------- S2 sala 1987
chairs="".join(f'<path d="M{x-62} 1262 V{1262-255} Q{x} {1262-290} {x+62} {1262-255} V1262" fill="#0B0816" stroke="#9B8CFF" stroke-width="2" opacity=".9"/>' for x in (430,640,850))
S.append(("s2",5.4,6.5,f'''{BG}<rect x="-100" y="430" width="1280" height="832" fill="#0C0726" opacity=".75"/>
<g id="s2win"><rect x="80" y="520" width="250" height="330" rx="8" fill="#1B0E45" stroke="#9B8CFF" stroke-width="4" filter="url(#gl)"/><path d="M205 520 V850 M80 685 H330" stroke="#9B8CFF" stroke-width="3" opacity=".7"/><circle class="st2" cx="130" cy="580" r="2.4" fill="#fff"/><circle class="st2" cx="270" cy="620" r="2" fill="#fff"/><circle class="st2" cx="160" cy="760" r="2.2" fill="#fff"/><circle class="st2" cx="290" cy="790" r="2.6" fill="#fff"/></g>
<path d="M640 -20 V330" stroke="#05030C" stroke-width="6"/><path d="M585 330 H695 L728 396 H552Z" fill="#05030C" stroke="#F5D76E" stroke-width="2"/>
<g id="s2beam"><path d="M560 396 H720 L1040 1262 H260Z" fill="url(#spotG)" opacity=".8"/><ellipse cx="650" cy="1262" rx="430" ry="64" fill="url(#haloG)"/><circle cx="640" cy="392" r="20" fill="#FFF1B8" filter="url(#gl)"/></g>
{ground()}{chairs}{person("s2p0",430,1225,1.15,"#9B8CFF")}{person("s2p1",640,1225,1.15,"#9B8CFF")}{person("s2p2",850,1225,1.15,"#9B8CFF")}
<path d="M360 1225 H920 V1262 H360Z" fill="#0B0816"/>
<g fill="none" stroke="#F5D76E" stroke-width="4"><circle id="s2r1" cx="200" cy="960" r="30" opacity="0"/><circle id="s2r2" cx="200" cy="960" r="30" opacity="0"/><circle id="s2r3" cx="200" cy="960" r="30" opacity="0"/></g>
{person("s2w",-160,1262,1.55)}
<g id="s2fg" fill="#05030C"><path d="M-120 2000 V1560 Q60 1500 240 1560 V2000Z"/><path d="M840 2000 V1580 Q1020 1520 1200 1580 V2000Z"/></g>''',
'<div id="s2tag" class="tag">1987 · DANIEL WEGNER</div>'))
# ---------- S3 orden + campana
S.append(("s3",11.9,11.2,f'''{BG}<rect x="-100" y="430" width="1280" height="832" fill="#0C0726" opacity=".6"/>
<g transform="translate(215 600)"><circle r="98" fill="#0B0816" stroke="#9B8CFF" stroke-width="5" filter="url(#gl)"/><circle id="s3arc" r="78" fill="none" stroke="#F5D76E" stroke-width="8" pathLength="1" stroke-dasharray="1" transform="rotate(-90)" opacity=".85"/><g id="s3hand"><path d="M0 0 V-66" stroke="#9B8CFF" stroke-width="7" stroke-linecap="round"/></g><circle r="8" fill="#9B8CFF"/></g>
<g id="s3halo"><circle cx="640" cy="470" r="330" fill="url(#haloG)"/></g>
<circle class="s3b" cx="552" cy="712" r="10" fill="#F5D76E" opacity=".85"/><circle class="s3b" cx="574" cy="672" r="15" fill="#F5D76E" opacity=".85"/><circle class="s3b" cx="600" cy="620" r="21" fill="#F5D76E" opacity=".85"/>
{bear("s3bear",610,470,1.25)}
<g transform="translate(640 470)"><g id="s3no"><circle id="s3noc" r="172" fill="none" stroke="#9B8CFF" stroke-width="13" pathLength="1" stroke-dasharray="1" filter="url(#gl)"/><path id="s3nol" d="M-122 -122 L122 122" stroke="#9B8CFF" stroke-width="13" pathLength="1" stroke-dasharray="1" stroke-linecap="round"/></g></g>
{ground(1335)}{person("s3p",500,1180,2.0)}
<g fill="none" stroke="#F5D76E" stroke-width="4"><circle class="s3r" cx="800" cy="1070" r="40" opacity="0"/><circle class="s3r" cx="800" cy="1070" r="40" opacity="0"/><circle class="s3r" cx="800" cy="1070" r="40" opacity="0"/><circle class="s3r" cx="800" cy="1070" r="40" opacity="0"/><circle class="s3r" cx="800" cy="1070" r="40" opacity="0"/></g>
<path d="M130 1180 H950 V1214 H130Z M190 1214 V1340 M890 1214 V1340" fill="#0B0816" stroke="#0B0816" stroke-width="16"/><path d="M130 1180 H950" stroke="#9B8CFF" stroke-width="3" opacity=".6" filter="url(#gl)"/>
{bell("s3bell",800,1178,1.5)}{rocks("s3fg")}''',
'<div id="s3lab" class="lab" style="left:65px;width:300px;top:715px;font-size:44px;color:#C9BFFF">5 MIN</div>'))
# ---------- S4 rebote
bp=[(600,640,1.0),(300,500,.6),(900,480,.6),(270,790,.5),(940,800,.5),(470,360,.45),(800,330,.5)]
S.append(("s4",23.1,8.3,f'''{BG}{stars("st4",10,500)}<g id="s4halo"><circle cx="620" cy="640" r="560" fill="url(#haloG)"/></g>
{ground()}
{"".join(bear(f"s4b{k}",x,y,s) for k,(x,y,s) in enumerate(bp))}
<g transform="translate(620 640)"><g id="s4no"><circle r="132" fill="none" stroke="#9B8CFF" stroke-width="12" filter="url(#gl)"/><path d="M-93 -93 L93 93" stroke="#9B8CFF" stroke-width="12" stroke-linecap="round"/></g></g>
{person("s4p",620,1262,1.7)}{bear("s4t",122,965,.3)}{person("s4q",130,1262,1.1,"#9B8CFF")}{rocks("s4fg")}''',""))
# ---------- S5 el vigilante
S.append(("s5",31.4,8.5,f'''{BG}{stars("st5",10,560)}
<path id="s5dome" pathLength="1" stroke-dasharray="1" d="M50 1262 C50 250 1030 250 1030 1262" fill="none" stroke="#9B8CFF" stroke-width="4" opacity=".55" filter="url(#gl)"/>
<g id="s5halo"><circle cx="810" cy="1160" r="280" fill="url(#haloG)"/></g>
<g transform="translate(344 608)"><g id="s5beam"><path d="M0 0 L950 -115 L950 115Z" fill="url(#beamG)"/></g></g>
{ground()}
<path d="M205 1262 L228 650 H292 L315 1262Z" fill="#07050F" stroke="#9B8CFF" stroke-width="2"/><path d="M222 800 H298 M216 960 H304 M210 1110 H310" stroke="#9B8CFF" stroke-width="2" opacity=".5"/>
{person("s5w",245,634,.8)}
<rect x="170" y="632" width="180" height="20" rx="4" fill="#07050F" stroke="#9B8CFF" stroke-width="2"/><path d="M175 632 V590 M345 632 V590 M175 590 H300" stroke="#9B8CFF" stroke-width="3" opacity=".7"/>
<rect x="300" y="588" width="46" height="40" rx="6" fill="#07050F" stroke="#F5D76E" stroke-width="3" filter="url(#gl)"/>
{bear("s5bear",800,1172,1.1)}{rocks("s5fg")}''',""))
# ---------- S6 tú: tres pensamientos y la lucha
def tcirc(i,x,y,icon): return f'<g transform="translate({x} {y})"><g id="{i}"><circle r="92" fill="#0B0816" stroke="#F5D76E" stroke-width="5" filter="url(#gl)"/>{icon}</g></g>'
ic1='<path d="M-46 8 C-50 -46 44 -52 36 0 C28 48 -40 40 -18 -8 C-2 -40 50 -8 8 20 C-18 36 -30 8 -4 -4" fill="none" stroke="#F5D76E" stroke-width="7" stroke-linecap="round"/>'
ic2='<g transform="translate(0 62) scale(.52)"><path d="M-22 0 L-18 -110 Q0 -128 18 -110 L22 0Z M-30 -105 Q-40 -150 -2 -170 Q30 -165 28 -120Z" fill="#F5D76E"/><circle cx="0" cy="-190" r="24" fill="#F5D76E"/></g>'
ic3='<path d="M-36 -36 L36 36 M36 -36 L-36 36" stroke="#F5D76E" stroke-width="14" stroke-linecap="round"/>'
S.append(("s6",39.9,8.2,f'''{BG}{stars("st6",12,420)}
<g id="s6hill"><path d="M-400 1200 C100 1120 500 1190 800 1140 C1000 1110 1200 1160 1480 1130 V2300 H-400Z" fill="#120A33"/></g>
{ground()}
<g transform="translate(800 1040)"><g id="s6orb"><circle r="300" fill="url(#haloG)"/><circle r="130" fill="#F5D76E" filter="url(#gl)"/><circle r="96" fill="#FFF1B8"/></g></g>
{tcirc("s6t1",230,600,ic1)}{tcirc("s6t2",540,470,ic2)}{tcirc("s6t3",850,600,ic3)}
{person("s6p",300,1262,1.7)}{rocks("s6fg")}''',""))
# ---------- S7 soltar: nubes
def cloud(i,x,y,s,inner="",op=.9):
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{i}" opacity="{op}"><g fill="#3A2A7A" stroke="#9B8CFF" stroke-width="1.5"><circle cx="-95" cy="22" r="52"/><circle cx="95" cy="18" r="58"/><circle cx="-35" cy="-38" r="58"/><circle cx="45" cy="-30" r="52"/></g><path d="M-140 30 Q-140 -10 -95 -20 H95 Q150 -10 150 30 Q150 74 100 74 H-95 Q-140 74 -140 30Z" fill="#3A2A7A"/>{inner}</g></g>')
S.append(("s7",48.1,5.6,f'''{BG}<rect x="-100" y="760" width="1280" height="520" fill="url(#warmG)"/>{stars("st7",8,420)}
<g transform="translate(700 1150)"><g id="s7sun"><circle r="470" fill="url(#haloG)"/><circle r="250" fill="url(#haloG)"/><circle r="105" fill="#FFF1B8" filter="url(#gl)"/></g></g>
{cloud("s7c2",-260,400,1.0)}{cloud("s7c1",-360,610,1.7,bear("s7cb",-8,6,.62,"#FFF1B8",.95,False))}{cloud("s7c3",1250,820,.8)}
<g id="s7far"><path d="M-400 1190 C0 1100 300 1180 560 1140 C800 1100 1000 1170 1480 1120 V2300 H-400Z" fill="#160B3A"/><path d="M-400 1190 C0 1100 300 1180 560 1140 C800 1100 1000 1170 1480 1120" fill="none" stroke="#F59E5B" stroke-width="2" opacity=".6"/></g>
<path d="M-400 1330 C100 1180 400 1150 620 1230 C800 1290 950 1300 1480 1250 V2300 H-400Z" fill="#07050F"/><path id="s7rim" pathLength="1" stroke-dasharray="1" d="M-400 1330 C100 1180 400 1150 620 1230 C800 1290 950 1300 1480 1250" fill="none" stroke="#F5D76E" stroke-width="3" opacity=".7" filter="url(#gl)"/>
{person("s7p",330,1196,1.4)}
<g id="s7tree" fill="#05030C"><path d="M985 2000 L1000 1420 L1030 1420 L1050 2000Z"/><circle cx="1015" cy="1380" r="120"/><circle cx="930" cy="1440" r="80"/><circle cx="1090" cy="1450" r="90"/></g>''',""))
# ---------- S8 CTA
S.append(("s8",53.7,8.8,f'''<rect x="-100" y="-100" width="1280" height="2120" fill="#05040E"/><rect x="-100" y="-100" width="1280" height="2120" fill="url(#bgN)" opacity=".55"/>{stars("st8",12,520)}
<g id="s8halo"><circle cx="540" cy="730" r="600" fill="url(#haloG)"/></g>
<path id="s8line" pathLength="1" stroke-dasharray="1" d="M70 925 H1010" fill="none" stroke="#9B8CFF" stroke-width="3" opacity=".6" filter="url(#gl)"/>
{bear("s8bear",510,736,2.3)}{person("s8p",150,925,1.0)}''',
'<div id="s8big" class="big">OSO</div><div id="s8cmt" class="cmt">Coméntalo y te comparto el video completo</div>'))

# ---------- captions
W=json.load(open("palabras.json"))
fix={"Wegener":"Wegner","orden.":"orden:","así,":"así:"}
for k,w in enumerate(W):
    if w["w"] in fix: w["w"]=fix[w["w"]]
    if w["w"]=="El" and W[k+1]["w"].startswith("resultado"): w["w"]="¿El"; W[k+1]["w"]="resultado?"
    if w["w"]=="el" and abs(w["s"]-28.54)<.05: w["w"]="él"
    if w["w"]=="olvidar." and w["s"]>40: w["w"]="olvidar:"
KEY={"olvidar","peor","1987","wegner","orden","oso","blanco","campana","minuto","extraño","vigilar","vigilarlo","vivo","preocupación","persona","error","fuerza","soltar","pasar","soltarlo","después"}
CUT=59.8
W=[w for w in W if w["s"]<CUT-.05]
chunks=[];cur=[]
for w in W:
    cur.append(w)
    if len(cur)==4 or re.search(r"[.,?:]$",w["w"]): chunks.append(cur);cur=[]
if cur: chunks.append(cur)
# merge single trailing word chunks into previous if room
caps="";capjs=""
for k,c in enumerate(chunks):
    html=" ".join(f'<span class="k">{w["w"]}</span>' if re.sub(r"[^\wáéíóúñ]","",w["w"].lower()) in KEY else w["w"] for w in c)
    a=c[0]["s"]; b=chunks[k+1][0]["s"]-.06 if k+1<len(chunks) else CUT-.04
    b=min(b,c[-1]["e"]+.9); a=max(a-.02,0)
    caps+=f'<div id="k{k}" class="cap">{html}</div>\n'; capjs+=f'cap("#k{k}",{a:.2f},{b:.2f});\n'
dust="".join(f'<circle class="du" cx="{random.randint(40,1040)}" cy="{random.randint(300,1500)}" r="{random.choice([2,3,4])}" fill="#F5D76E" opacity="0"/>' for _ in range(16))
scenes="".join(f'<div id="{i}" class="scene clip" data-start="{a}" data-duration="{round(d,2)}" data-track-index="0" data-track-kind="graphics">\n<svg viewBox="0 0 1080 1920">{svg}</svg>\n{extra}\n</div>\n' for i,a,d,svg,extra in S)
cuts=[s[1] for s in S]
html=open("gen/tpl.html").read().replace("__D__",str(D)).replace("__SCENES__",scenes).replace("__CAPS__",caps).replace("__CAPJS__",capjs).replace("__DUST__",dust).replace("__CUTS__",json.dumps(cuts)).replace("__DURS__",json.dumps([s[2] for s in S]))
open("index.html","w").write(html)
print(len(chunks),"caps");print([ " ".join(w["w"] for w in c) for c in chunks])
