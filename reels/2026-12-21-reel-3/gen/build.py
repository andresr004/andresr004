import json,random,re
VD=59.27; D=59.8
random.seed(21)
FF='font-family="Space Grotesk" font-weight="700"'
def stars(cls,n,ymax=900,ymin=60):
    return "".join(f'<circle class="{cls}" cx="{random.randint(20,1060)}" cy="{random.randint(ymin,ymax)}" r="{random.choice([1.5,2.1,2.7])}" fill="#fff" opacity=".6"/>' for _ in range(n))
PB=('<path d="M-22 0 L-18 -110 Q0 -128 18 -110 L22 0Z M-30 -105 Q-40 -150 -2 -170 Q30 -165 28 -120Z" fill="#05030C"/><circle cx="0" cy="-190" r="24" fill="#05030C"/>')
def person(i,x,y,s,col="#F5D76E",op=1,rot=0):
    r=f' rotate({rot})' if rot else ''
    return (f'<g transform="translate({x} {y}){r} scale({s})"><g id="{i}" opacity="{op}">{PB}<path d="M-24 -190 A24 24 0 0 1 24 -190" fill="none" stroke="{col}" stroke-width="3" filter="url(#gl)"/></g></g>')
def crescent(r,fill="#FFF1B8",extra=""):
    a=.35*r;b=.937*r
    return f'<path d="M{a:.1f} {-b:.1f} A{r} {r} 0 1 0 {a:.1f} {b:.1f} A{1.3*r:.1f} {1.3*r:.1f} 0 0 1 {a:.1f} {-b:.1f}Z" fill="{fill}" {extra}/>'
def bedset(i,x,y,s,col="#F5D76E",lying=True):
    p=person(i+"p",443,-175,1.7,col,rot=-90 if lying else 0)
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{i}">'
      f'<rect x="20" y="-40" width="24" height="40" fill="#07050F"/><rect x="556" y="-40" width="24" height="40" fill="#07050F"/>'
      f'<rect x="-14" y="-300" width="40" height="262" rx="14" fill="#07050F" stroke="#9B8CFF" stroke-width="2.5"/>'
      f'<rect x="0" y="-82" width="600" height="44" rx="8" fill="#07050F" stroke="#9B8CFF" stroke-width="2"/>'
      f'<rect x="20" y="-128" width="572" height="50" rx="18" fill="#150C3A" stroke="#9B8CFF" stroke-width="2" opacity=".95"/>'
      f'<ellipse cx="120" cy="-142" rx="84" ry="27" fill="#2A1B63" stroke="#9B8CFF" stroke-width="2"/>'
      f'{p}<g id="{i}bl"><path d="M215 -128 Q212 -238 300 -234 Q400 -230 470 -224 Q566 -214 592 -150 V-66 H215Z" fill="#1B0E45" stroke="#9B8CFF" stroke-width="2.5"/><path d="M250 -200 Q380 -190 560 -150" fill="none" stroke="#9B8CFF" stroke-width="2" opacity=".4"/></g></g></g>')
def eye(i,x,y,s,col="#F5D76E"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{i}"><g id="{i}lid"><path d="M-120 0 Q0 -95 120 0 Q0 95 -120 0Z" fill="#0B0816" stroke="{col}" stroke-width="6" filter="url(#gl)"/>'
      f'<g id="{i}ir"><circle r="38" fill="{col}"/><circle r="17" fill="#07050F"/><circle cx="-12" cy="-12" r="6" fill="#FFF1B8"/></g></g></g></g>')
def clock(i,x,y,w,t1,t2,col="#F5D76E"):
    h=w*.5;fs=w*.36
    return (f'<g transform="translate({x} {y})"><g id="{i}"><rect x="{-w*.36:.0f}" y="{-h-10:.0f}" width="{w*.16:.0f}" height="14" rx="6" fill="#07050F" stroke="#9B8CFF" stroke-width="2"/>'
      f'<rect x="{-w/2:.0f}" y="{-h:.0f}" width="{w}" height="{h:.0f}" rx="{w*.09:.0f}" fill="#07050F" stroke="{col}" stroke-width="3" filter="url(#gl)"/>'
      f'<g id="{i}dg"><text id="{i}d1" x="0" y="{-h/2+fs*.36:.0f}" text-anchor="middle" font-size="{fs:.0f}" {FF} fill="{col}" filter="url(#gl)">{t1}</text>'
      f'<text id="{i}d2" x="0" y="{-h/2+fs*.36:.0f}" text-anchor="middle" font-size="{fs:.0f}" {FF} fill="{col}" filter="url(#gl)" opacity="0">{t2}</text></g></g></g>')
SCR='<path d="M-40 6 C-44 -50 40 -54 30 0 C20 46 -36 36 -14 -8 C0 -36 44 -8 8 18 C-18 32 -28 6 -4 -4 M-50 -20 C-20 -60 50 -40 44 20" fill="none" stroke-width="6" stroke-linecap="round"/>'
BG='<rect x="-100" y="-100" width="1280" height="2120" fill="url(#bgN)"/>'
def ground(y=1262,rim=True,fill="#0B0720"):
    r=f'<path d="M-400 {y} H1480" stroke="#9B8CFF" stroke-width="3" opacity=".5" filter="url(#gl)"/>' if rim else ''
    return f'<path d="M-400 {y} H1480 V2300 H-400Z" fill="{fill}"/>'+r
def zs(cls,pts,fill):
    return "".join(f'<text class="{cls}" x="{x}" y="{y}" font-size="{f}" {FF} fill="{fill}" filter="url(#gl)" opacity="0">Z</text>' for x,y,f in pts)
S=[];J=[]
# ================= S1 gancho: dormitorio, despertador gigante
C1=0;C2=5.0;C3=12.85;C4=23.3;C5=29.7;C6=36.4;C7=40.15;C8=47.8;C9=51.7
S.append(("s1",C1,C2-C1,f'''{BG}<rect x="-100" y="300" width="1280" height="962" fill="#0C0726" opacity=".7"/>
<g id="s1win"><rect x="110" y="390" width="300" height="340" rx="10" fill="#1B0E45" stroke="#9B8CFF" stroke-width="4" filter="url(#gl)"/><path d="M260 390 V730 M110 560 H410" stroke="#9B8CFF" stroke-width="3" opacity=".7"/>
<circle class="st1" cx="160" cy="450" r="2.4" fill="#fff"/><circle class="st1" cx="330" cy="480" r="2" fill="#fff"/><circle class="st1" cx="200" cy="640" r="2.2" fill="#fff"/><circle class="st1" cx="350" cy="660" r="2.6" fill="#fff"/><circle class="st1" cx="300" cy="610" r="1.8" fill="#fff"/>
<path d="M90 380 Q150 560 96 740 H70 V380Z M430 380 Q370 560 424 740 H450 V380Z" fill="#07050F" stroke="#9B8CFF" stroke-width="2" opacity=".9"/></g>
{ground()}
<g id="s1halo"><circle cx="820" cy="965" r="420" fill="url(#haloG)"/><ellipse cx="400" cy="1262" rx="520" ry="50" fill="url(#haloG)" opacity=".7"/></g>
{bedset("s1b",40,1262,1.05)}
{zs("s1z",[(215,975,54),(270,905,70),(340,825,88)],"#C9BFFF")}
<g id="s1fg"><path d="M610 1075 H1040 V2000 H610Z" fill="#05030C"/><path d="M596 1060 H1054 V1092 H596Z" fill="#07050F" stroke="#9B8CFF" stroke-width="2.5"/><circle cx="825" cy="1210" r="13" fill="none" stroke="#9B8CFF" stroke-width="3" opacity=".7"/><path d="M640 1150 H1010 M640 1290 H1010" stroke="#9B8CFF" stroke-width="2" opacity=".35"/>
<rect x="690" y="1046" width="26" height="16" rx="5" fill="#07050F"/><rect x="930" y="1046" width="26" height="16" rx="5" fill="#07050F"/>
{clock("s1ck",822,1048,350,"3:07","3:08")}</g>''',""))
J.append(f'''
// S1 gancho
tw(".st1",0.1,5);
tl.fromTo("#s1halo",{{opacity:0}},{{opacity:1,duration:.5,ease:"power2.out"}},0.12);
tl.to("#s1halo",{{opacity:.75,duration:.8,yoyo:true,repeat:4,ease:"sine.inOut"}},0.7);
tl.fromTo("#s1ckdg",{{opacity:.15}},{{opacity:1,duration:.3}},0.12);
tl.fromTo("#s1fg",{{x:26}},{{x:-26,duration:5,ease:"none"}},0);
tl.fromTo("#s1win",{{x:-14}},{{x:14,duration:5,ease:"none"}},0);
tl.fromTo("#s1bbl",{{scaleY:1,transformOrigin:"50% 100%"}},{{scaleY:1.045,duration:.9,yoyo:true,repeat:4,ease:"sine.inOut"}},0.1);
A(".s1z").forEach((el,i)=>{{tl.fromTo(el,{{opacity:0,y:24}},{{opacity:.9,y:0,duration:.3,ease:"back.out(2)"}},0.74+i*.26);
 tl.to(el,{{opacity:0,scale:1.8,rotation:(i%2?30:-30),transformOrigin:"50% 50%",duration:.28,ease:"power2.out"}},1.88+i*.07);}});
tl.to("#s1bp",{{x:9,duration:.2,yoyo:true,repeat:3,ease:"sine.inOut"}},1.95);
tl.to("#s1ckd1",{{opacity:0,duration:.04}},2.5);tl.to("#s1ckd2",{{opacity:1,duration:.04}},2.5);
tl.to("#s1ck",{{y:-12,duration:.09,yoyo:true,repeat:1,ease:"power2.out"}},2.5);
tl.to("#s1bp",{{rotation:13,transformOrigin:"50% 100%",duration:.4,ease:"power2.out"}},2.9);
tl.to("#s1ckdg",{{rotation:180,transformOrigin:"50% 50%",duration:.55,ease:"back.out(1.6)"}},3.74);
tl.to("#s1ck",{{scale:1.12,transformOrigin:"50% 100%",duration:.22,yoyo:true,repeat:1,ease:"power2.out"}},3.76);
tl.to("#s1bp",{{rotation:0,duration:.5,ease:"sine.inOut"}},4.2);
''')
# ================= S2 Escocia: castillo-laboratorio, investigadores, la mitad, la instrucción
def castle(x,y):
    b="".join(f'<rect x="{k}" y="-222" width="22" height="24"/>' for k in range(-150,150,40))
    b+="".join(f'<rect x="{k}" y="-322" width="20" height="24"/>' for k in (-60,-26,8,40))
    w="".join(f'<path class="s2w" d="M{cx-8} {cy} V{cy-26} Q{cx} {cy-40} {cx+8} {cy-26} V{cy}Z" fill="#F5D76E" opacity=".75"/>' for cx,cy in ((-205,-230),(205,-280),(0,-225),(-110,-120),(110,-120)))
    return (f'<g transform="translate({x} {y})"><g fill="#07050F" stroke="#9B8CFF" stroke-width="2">'
      f'<rect x="-250" y="-330" width="90" height="330"/><path d="M-266 -330 L-205 -440 L-144 -330Z"/><rect x="160" y="-380" width="90" height="380"/><path d="M144 -380 L205 -500 L266 -380Z"/>'
      f'<rect x="-170" y="-200" width="340" height="200"/><rect x="-60" y="-300" width="120" height="300"/>{b}</g>'
      f'<path d="M0 -322 V-430" stroke="#9B8CFF" stroke-width="4"/><g transform="translate(0 -430)"><g id="s2flag"><path d="M0 0 L78 20 L0 40Z" fill="#9B8CFF" opacity=".85"/></g></g>{w}'
      f'<g id="s2door"><circle cx="0" cy="-50" r="230" fill="url(#haloG)"/><path d="M-38 0 V-82 Q0 -128 38 -82 V0Z" fill="#FFF1B8" filter="url(#gl)"/></g></g>')
paper=('<g transform="translate(245 720)"><g id="s2pap"><rect x="-125" y="-160" width="250" height="320" rx="12" fill="#0B0816" stroke="#F5D76E" stroke-width="4" filter="url(#gl)"/>'
  '<path d="M-85 -112 H85 M-85 -78 H40" stroke="#9B8CFF" stroke-width="7" stroke-linecap="round" opacity=".8"/>'
  '<g transform="translate(0 10)"><path d="M-78 0 Q0 -62 78 0 Q0 62 -78 0Z" fill="none" stroke="#F5D76E" stroke-width="6"/><circle r="24" fill="#F5D76E"/><circle r="10" fill="#0B0816"/></g>'
  '<path d="M-85 96 H85 M-85 128 H10" stroke="#9B8CFF" stroke-width="7" stroke-linecap="round" opacity=".8"/></g></g>')
cal=('<g transform="translate(200 560)"><g id="s2cal"><rect x="-80" y="-80" width="160" height="170" rx="12" fill="#0B0816" stroke="#9B8CFF" stroke-width="3" filter="url(#gl)"/>'
  +"".join(f'<g class="s2pg"><rect x="-80" y="-80" width="160" height="170" rx="12" fill="#150C3A" stroke="#9B8CFF" stroke-width="3"/><rect x="-80" y="-80" width="160" height="44" rx="12" fill="#9B8CFF" opacity=".8"/><g transform="translate(-6 30) rotate(-20)">{crescent(34,"#C9BFFF")}</g></g>' for _ in range(3))
  +'<path d="M-45 -96 V-64 M45 -96 V-64" stroke="#C9BFFF" stroke-width="7" stroke-linecap="round"/></g></g>')
pines="".join(f'<path d="M{x} 2000 V{y+160} L{x-70} {y+160} L{x-18} {y+80} L{x-52} {y+80} L{x} {y} L{x+52} {y+80} L{x+18} {y+80} L{x+70} {y+160} L{x} {y+160}Z"/>' for x,y in ((40,1330),(150,1420),(1000,1350),(1075,1440),(880,1460)))
S.append(("s2",C2,C3-C2,f'''{BG}{stars("st2",14,460)}
<g id="s2far"><path d="M-400 900 L-100 640 L120 800 L330 560 L520 780 L760 600 L980 820 L1180 660 L1480 900 V2300 H-400Z" fill="#120A33"/><path d="M-400 900 L-100 640 L120 800 L330 560 L520 780 L760 600 L980 820 L1180 660 L1480 900" fill="none" stroke="#9B8CFF" stroke-width="2.5" opacity=".5" filter="url(#gl)"/></g>
<g id="s2mid"><path d="M-400 1130 C100 1000 380 900 640 902 C900 904 1100 1010 1480 1100 V2300 H-400Z" fill="#0D0828"/>
{castle(640,905)}<path d="M602 905 H678 L800 1262 H440Z" fill="url(#spotG)" opacity=".55"/></g>
{ground()}<ellipse cx="620" cy="1262" rx="330" ry="44" fill="url(#haloG)"/>
{cal}
{person("s2r0",120,1262,1.35,"#9B8CFF")}{person("s2r1",300,1262,1.35,"#9B8CFF")}
{"".join(person(f"s2p{k}",530+k*128,1262,1.15) for k in range(4))}
{paper}
<g id="s2fg" fill="#05030C">{pines}</g>''','<div id="s2tag" class="tag">ESCOCIA · ESTUDIO DEL SUEÑO</div>'))
J.append(f'''
// S2 Escocia
tw(".st2",{C2}+.1,8);tw(".s2w",{C2}+.2,7);
tl.fromTo("#s2door",{{opacity:0}},{{opacity:1,duration:.7,ease:"power2.out"}},{C2}+.15);
tl.to("#s2door",{{opacity:.8,duration:.9,yoyo:true,repeat:6,ease:"sine.inOut"}},{C2}+.9);
tl.fromTo("#s2flag",{{scaleX:1,transformOrigin:"0% 50%"}},{{scaleX:.72,duration:.5,yoyo:true,repeat:14,ease:"sine.inOut"}},{C2});
tl.fromTo("#s2tag",{{opacity:0,scale:1.2}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},6.3);tl.to("#s2tag",{{opacity:0,duration:.4}},10.2);
tl.fromTo("#s2far",{{x:-20}},{{x:20,duration:{C3-C2},ease:"none"}},{C2});
tl.fromTo("#s2fg",{{x:40}},{{x:-40,duration:{C3-C2},ease:"none"}},{C2});
tl.fromTo("#s2r0",{{x:-260}},{{x:0,duration:2.2,ease:"power1.out"}},{C2}+.1);walk("#s2r0",{C2}+.1,5);
tl.fromTo("#s2r1",{{x:-330}},{{x:0,duration:2.3,ease:"power1.out"}},{C2}+.1);walk("#s2r1",{C2}+.2,5);
for(let k=0;k<4;k++){{tl.fromTo("#s2p"+k,{{opacity:0,y:-50}},{{opacity:1,y:0,duration:.35,ease:"bounce.out"}},7.6+k*.12);}}
tl.fromTo("#s2cal",{{opacity:0,scale:.3,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2.2)"}},8.25);
A(".s2pg").reverse().forEach((el,i)=>{{tl.to(el,{{rotation:(i%2?-28:28),y:230,x:(i%2?-70:70),opacity:0,transformOrigin:"50% 0%",duration:.55,ease:"power1.in"}},8.74+i*.28);}});
tl.to("#s2cal",{{opacity:0,y:-30,duration:.35}},9.95);
tl.to(["#s2p2","#s2p3"],{{opacity:.22,duration:.4}},10.45);
tl.to(["#s2p0","#s2p1"],{{y:-22,duration:.16,yoyo:true,repeat:1,ease:"power2.out",stagger:.1}},10.5);
lean("#s2r1",11.1,10,.3);
tl.fromTo("#s2pap",{{opacity:0,scale:.15,x:60,y:260,rotation:-30,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,x:0,y:0,rotation:-5,duration:.55,ease:"back.out(1.7)"}},11.3);
tl.to("#s2pap",{{rotation:6,duration:.16,yoyo:true,repeat:3,ease:"sine.inOut"}},12.05);
tl.to(["#s2p0","#s2p1"],{{rotation:-5,transformOrigin:"50% 100%",duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"}},12.1);
''')
# ================= S3 la noche del experimento
S.append(("s3",C3,C4-C3,f'''{BG}<rect x="-100" y="300" width="1280" height="962" fill="#0C0726" opacity=".72"/>
<clipPath id="s3clip"><rect x="700" y="380" width="270" height="380" rx="8"/></clipPath>
<g id="s3win"><rect x="700" y="380" width="270" height="380" rx="8" fill="#1B0E45" stroke="#9B8CFF" stroke-width="4" filter="url(#gl)"/>
<g clip-path="url(#s3clip)"><circle class="st3" cx="740" cy="430" r="2.2" fill="#fff"/><circle class="st3" cx="930" cy="470" r="2" fill="#fff"/><circle class="st3" cx="760" cy="640" r="2.4" fill="#fff"/><circle class="st3" cx="920" cy="700" r="2" fill="#fff"/>
<g transform="translate(838 560)"><g id="s3moon"><circle r="150" fill="url(#haloG)"/><g transform="rotate(-25)">{crescent(74,"#FFF1B8",'filter="url(#gl)"')}</g></g></g></g>
<path d="M835 380 V760 M700 570 H970" stroke="#9B8CFF" stroke-width="3" opacity=".6"/></g>
<g id="s3beam"><path d="M700 400 L970 740 L760 1262 L60 1262Z" fill="#F5D76E" opacity=".1"/><ellipse cx="400" cy="1262" rx="470" ry="46" fill="url(#haloG)"/></g>
{ground()}
{bedset("s3b",80,1262,1.0,lying=False)}
{eye("s3e",400,730,1.15)}
<text id="s3q" x="640" y="700" text-anchor="middle" font-size="230" {FF} fill="#F5D76E" filter="url(#gl)" opacity="0">?</text>
<g id="s3ph"><rect x="905" y="978" width="56" height="104" rx="9" fill="#07050F" stroke="#9B8CFF" stroke-width="2.5"/><rect id="s3scr" x="911" y="987" width="44" height="84" rx="4" fill="#C9BFFF" filter="url(#gl)"/></g>
<path d="M745 1082 H985 V1262 H745Z" fill="#07050F" stroke="#9B8CFF" stroke-width="2"/><path d="M733 1070 H997 V1094 H733Z" fill="#0B0816" stroke="#9B8CFF" stroke-width="2.5"/><circle cx="865" cy="1175" r="9" fill="none" stroke="#9B8CFF" stroke-width="3" opacity=".7"/>
{clock("s3ck",815,1068,130,"11:58","11:59","#C9BFFF")}
<g id="s3fg" fill="#05030C"><path d="M-160 2000 V1600 Q20 1540 200 1610 V2000Z"/><path d="M880 2000 V1620 Q1040 1560 1220 1630 V2000Z"/></g>''',""))
J.append(f'''
// S3 esta noche, acuéstate, ojos abiertos; sin pantallas, sin levantarte
tw(".st3",{C3}+.1,10);
tl.fromTo("#s3moon",{{y:330}},{{y:0,duration:1.1,ease:"power2.out"}},12.95);
tl.fromTo("#s3beam",{{opacity:0}},{{opacity:1,duration:1.0,ease:"power2.out"}},13.05);
tl.to("#s3beam",{{opacity:.7,duration:1.1,yoyo:true,repeat:7,ease:"sine.inOut"}},14.2);
tl.to("#s3moon",{{scale:1.06,transformOrigin:"50% 50%",duration:1.2,yoyo:true,repeat:6,ease:"sine.inOut"}},14.1);
tl.fromTo("#s3bp",{{y:103,rotation:0,transformOrigin:"50% 100%"}},{{y:0,rotation:-90,duration:.7,ease:"power2.inOut"}},13.44);
tl.fromTo("#s3bbl",{{scaleY:1,transformOrigin:"50% 100%"}},{{scaleY:1.1,duration:.18,yoyo:true,repeat:1,ease:"power2.out"}},14.02);
tl.to("#s3bbl",{{scaleY:1.04,duration:1.0,yoyo:true,repeat:7,ease:"sine.inOut"}},14.6);
tl.fromTo("#s3e",{{opacity:0}},{{opacity:1,duration:.25}},14.5);
tl.fromTo("#s3elid",{{scaleY:.06,transformOrigin:"50% 50%"}},{{scaleY:1,duration:.32,ease:"back.out(2.5)"}},14.86);
tl.to("#s3eir",{{x:-30,duration:.35,ease:"sine.inOut"}},15.9);tl.to("#s3eir",{{x:30,duration:.5,ease:"sine.inOut"}},16.35);tl.to("#s3eir",{{x:0,duration:.3,ease:"sine.inOut"}},16.95);
tl.to("#s3ckd1",{{opacity:0,duration:.04}},16.72);tl.to("#s3ckd2",{{opacity:1,duration:.04}},16.72);tl.to("#s3ck",{{y:-8,duration:.08,yoyo:true,repeat:1}},16.72);
tl.to("#s3 svg",{{scale:1.12,transformOrigin:"50% 60%",duration:.6,ease:"power3.inOut"}},17.65);
tl.to("#s3 svg",{{scale:1.17,duration:5.0,ease:"none"}},18.26);
tl.to("#s3ph",{{y:-16,duration:.15,ease:"power2.out"}},18.0);
tl.to("#s3scr",{{opacity:.04,duration:.12}},18.3);
tl.to("#s3ph",{{y:150,duration:.4,ease:"power2.in"}},18.45);
tl.to("#s3bp",{{rotation:-70,duration:.3,ease:"power2.out"}},19.0);tl.to("#s3bp",{{rotation:-90,duration:.4,ease:"bounce.out"}},19.5);
[20.0,20.85].forEach(t=>{{tl.to("#s3elid",{{scaleY:.3,duration:.5,ease:"sine.in"}},t);tl.to("#s3elid",{{scaleY:1,duration:.18,ease:"back.out(3)"}},t+.55);}});
tl.fromTo("#s3q",{{opacity:0,scale:.3,rotation:-25,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,rotation:8,duration:.4,ease:"back.out(2.4)"}},22.0);
tl.to("#s3q",{{rotation:-6,duration:.35,yoyo:true,repeat:1,ease:"sine.inOut"}},22.45);
tl.to("#s3eir",{{y:-10,x:26,duration:.3}},22.1);
tl.fromTo("#s3fg",{{y:60}},{{y:0,duration:{C4-C3},ease:"power1.out"}},{C3});
''')
# ================= S4 dos habitaciones
def room(i,y,col,moon):
    m=(f'<g id="{i}mo"><circle cx="900" cy="{y+135}" r="120" fill="url(#haloG)"/><g transform="translate(900 {y+135}) rotate(-25)">{crescent(44,"#FFF1B8",chr(102)+"ilter="+chr(34)+"url(#gl)"+chr(34))}</g></g>' if moon else
       f'<circle class="st4" cx="870" cy="{y+90}" r="2.2" fill="#fff"/><circle class="st4" cx="930" cy="{y+160}" r="2" fill="#fff"/><circle class="st4" cx="880" cy="{y+190}" r="1.8" fill="#fff"/>')
    return (f'<g id="{i}"><rect x="60" y="{y}" width="960" height="400" rx="10" fill="#0C0726" opacity=".8"/><rect id="{i}fr" x="60" y="{y}" width="960" height="400" rx="10" fill="none" stroke="{col}" stroke-width="3" opacity=".7" filter="url(#gl)"/>'
      f'<rect x="830" y="{y+45}" width="140" height="180" rx="6" fill="#1B0E45" stroke="#9B8CFF" stroke-width="3"/>{m}<path d="M900 {y+45} V{y+225} M830 {y+135} H970" stroke="#9B8CFF" stroke-width="2" opacity=".5"/>'
      f'{bedset(i+"b",110,y+400,.62,col)}{eye(i+"e",480,y+190,.5,col)}'
      f'<g transform="translate(680 {y+200})"><g id="{i}sc" stroke="{col}" filter="url(#gl)">{SCR}</g></g></g>')
S.append(("s4",C4,C5-C4,f'''{BG}{stars("st4b",8,380)}
{room("s4u",420,"#F5D76E",True)}{zs("s4z",[(195,655,40),(245,590,52),(310,515,64)],"#F5D76E")}
{room("s4d",882,"#9B8CFF",False)}
{clock("s4ck",640,1277,104,"3:07","3:08","#C9BFFF")}
{ground(1282,False,"#07050F")}
<g id="s4fg" fill="#05030C"><path d="M-160 2000 V1640 Q20 1580 200 1650 V2000Z"/><path d="M880 2000 V1660 Q1040 1600 1220 1670 V2000Z"/></g>''',
'<div id="s4l1" class="lab" style="left:560px;width:440px;top:735px;font-size:30px;color:#F5D76E;text-align:right">INTENTAN NO DORMIR</div><div id="s4l2" class="lab" style="left:560px;width:440px;top:1197px;font-size:30px;color:#C9BFFF;text-align:right">INTENTAN DORMIR</div>'))
J.append(f'''
// S4 dos habitaciones
tw(".st4",{C4}+.1,7);tw(".st4b",{C4}+.2,7);
tl.fromTo(["#s4l1","#s4l2"],{{opacity:0,x:30}},{{opacity:1,x:0,duration:.4,stagger:.15}},{C4}+.25);
tl.set("#s4umo",{{opacity:.3}},{C4});
["#s4usc","#s4dsc"].forEach(id=>tl.fromTo(id,{{rotation:0,transformOrigin:"50% 50%"}},{{rotation:360,duration:{C5-C4},ease:"none"}},{C4}));
tl.fromTo("#s4dbp",{{x:0}},{{x:8,duration:.22,yoyo:true,repeat:25,ease:"sine.inOut"}},{C4}+.2);
tl.to("#s4deir",{{x:24,duration:.4,yoyo:true,repeat:13,ease:"sine.inOut"}},{C4}+.2);
tl.to("#s4usc",{{scale:.3,opacity:.35,duration:.9,ease:"power2.inOut"}},24.44);
tl.to("#s4dsc",{{scale:1.5,duration:2.2,ease:"sine.inOut"}},24.44);
tl.to("#s4ueir",{{y:14,duration:.5}},25.6);
tl.fromTo("#s4uelid",{{scaleY:1,transformOrigin:"50% 50%"}},{{scaleY:.07,duration:.55,ease:"sine.inOut"}},26.15);
tl.to("#s4usc",{{opacity:0,duration:.4}},26.3);
tl.to("#s4umo",{{opacity:1,duration:.5}},27.25);tl.to("#s4ufr",{{opacity:1,attr:{{"stroke-width":5}},duration:.4}},27.25);
A(".s4z").forEach((el,i)=>{{tl.fromTo(el,{{opacity:0,y:26}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},27.35+i*.3);tl.to(el,{{y:-12,duration:.6,yoyo:true,repeat:1,ease:"sine.inOut"}},27.7+i*.3);}});
tl.fromTo("#s4ubbl",{{scaleY:1,transformOrigin:"50% 100%"}},{{scaleY:1.06,duration:.8,yoyo:true,repeat:3,ease:"sine.inOut"}},26.4);
tl.to("#s4ckd1",{{opacity:0,duration:.04}},28.5);tl.to("#s4ckd2",{{opacity:1,duration:.04}},28.5);tl.to("#s4ck",{{y:-8,duration:.08,yoyo:true,repeat:1}},28.5);
tl.to("#s4dbp",{{rotation:14,transformOrigin:"50% 100%",duration:.3,ease:"power2.out"}},28.84);
tl.to("#s4 svg",{{scale:1.1,duration:.18,yoyo:true,repeat:1,ease:"power2.out",overwrite:false}},28.86);
''')
# ================= S5 fábrica de sueño + cerebro en alerta
bc=[(-90,-20,70),(-40,-70,70),(30,-80,72),(95,-40,66),(110,20,55),(50,30,70),(-30,30,70),(-100,30,50),(92,78,36)]
brain=('<g transform="translate(560 555) scale(1.25)"><g id="s5br"><g fill="#F5D76E" filter="url(#gl)">'+"".join(f'<circle cx="{x}" cy="{y}" r="{r+5}"/>' for x,y,r in bc)+'<rect x="22" y="70" width="46" height="92" rx="20" transform="rotate(-14 45 80)"/></g>'
  '<g fill="#0B0816">'+"".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in bc)+'<rect x="27" y="72" width="36" height="84" rx="16" transform="rotate(-14 45 80)"/></g>'
  '<g fill="none" stroke="#F5D76E" stroke-width="4" stroke-linecap="round" opacity=".75"><path d="M-120 -5 Q-80 -45 -45 -10 Q-15 20 30 -12"/><path d="M-30 -120 Q-5 -75 40 -85 Q85 -95 95 -50"/><path d="M-70 60 Q-25 30 20 62"/><path d="M45 -22 Q85 2 130 -18"/><path d="M-95 -60 Q-70 -80 -50 -60"/></g></g></g>')
def gear(i,x,y,r):
    return f'<g transform="translate({x} {y})"><g id="{i}"><circle r="{r}" fill="none" stroke="#9B8CFF" stroke-width="{r*.36:.0f}" stroke-dasharray="{r*.33:.1f} {r*.2:.1f}" opacity=".9"/><circle r="{r*.74:.0f}" fill="#07050F" stroke="#9B8CFF" stroke-width="3"/><path d="M{-r*.5:.0f} 0 H{r*.5:.0f} M0 {-r*.5:.0f} V{r*.5:.0f}" stroke="#9B8CFF" stroke-width="5"/></g></g>'
moons="".join(f'<g transform="translate(700 1118)"><g class="s5m" opacity="0"><g transform="rotate(-25)">{crescent(38,"#8E84C9")}</g><path d="M-30 -8 L-12 4 L-24 16" fill="none" stroke="#05030C" stroke-width="4"/></g></g>' for _ in range(3))
S.append(("s5",C5,C6-C5,f'''{BG}{stars("st5",10,420)}
<g id="s5halo"><circle cx="560" cy="555" r="430" fill="url(#haloG)"/></g>
<g fill="none" stroke="#F5D76E" stroke-width="5">{"".join('<circle class="s5r" cx="560" cy="555" r="200" opacity="0"/>' for _ in range(5))}</g>
<g id="s5bo" fill="#FFF1B8" filter="url(#gl)"><path d="M250 470 l40 -70 l-8 46 l34 -6 l-44 76 l8 -48Z"/><path d="M850 440 l-34 -66 l8 44 l-32 -4 l40 70 l-6 -44Z"/><path d="M300 720 l-56 14 l30 8 l-18 24 l58 -22 l-30 -6Z"/></g>
{brain}
{ground()}
<g id="s5sm" fill="#3A2A7A" stroke="#9B8CFF" stroke-width="1.5">{"".join(f'<circle class="s5p" cx="655" cy="815" r="{16+k*3}" opacity="0"/>' for k in range(5))}</g>
<g id="s5mach"><path d="M630 840 H682 V930 H630Z" fill="#07050F" stroke="#9B8CFF" stroke-width="2.5"/><path d="M310 930 H700 V1262 H310Z" fill="#07050F" stroke="#9B8CFF" stroke-width="3"/>
<path d="M350 930 L380 850 H500 L530 930Z" fill="#0B0816" stroke="#9B8CFF" stroke-width="2.5"/>
{gear("s5g1",430,1060,70)}{gear("s5g2",560,1130,46)}
<rect x="610" y="975" width="60" height="50" rx="8" fill="#F5D76E" opacity=".8" id="s5fur" filter="url(#gl)"/>
<path d="M330 1215 H680" stroke="#9B8CFF" stroke-width="2" opacity=".4"/></g>
<path d="M700 1150 H1000 a22 22 0 0 1 0 44 H700Z" fill="#0B0816" stroke="#9B8CFF" stroke-width="2.5"/><path id="s5belt" d="M712 1172 H1000" stroke="#9B8CFF" stroke-width="5" stroke-dasharray="14 16" opacity=".8"/><path d="M760 1194 V1262 M960 1194 V1262" stroke="#0B0816" stroke-width="16"/>
{moons}
<g transform="translate(318 1120)"><g id="s5lev"><path d="M0 0 L-92 -96" stroke="#9B8CFF" stroke-width="12" stroke-linecap="round"/><circle cx="-92" cy="-96" r="17" fill="#0B0816" stroke="#9B8CFF" stroke-width="4"/></g></g><circle cx="318" cy="1120" r="14" fill="#9B8CFF"/>
{person("s5p1",165,1262,1.6)}
<g id="s5fg" fill="#05030C"><path d="M-160 2000 V1620 Q20 1560 200 1630 V2000Z"/><path d="M880 2000 V1640 Q1040 1580 1220 1650 V2000Z"/></g>''',""))
J.append(f'''
// S5 fabricar el sueño a la fuerza -> cerebro en alerta
tw(".st5",{C5}+.1,8);
tl.set("#s5br",{{opacity:.2}},{C5});tl.set(["#s5halo","#s5bo"],{{opacity:0}},{C5});
tl.fromTo("#s5g1",{{rotation:0,transformOrigin:"50% 50%"}},{{rotation:300,duration:2.8,ease:"none"}},{C5});tl.to("#s5g1",{{rotation:1300,duration:3.9,ease:"power1.in"}},{C5}+2.8);
tl.fromTo("#s5g2",{{rotation:0,transformOrigin:"50% 50%"}},{{rotation:-460,duration:2.8,ease:"none"}},{C5});tl.to("#s5g2",{{rotation:-1990,duration:3.9,ease:"power1.in"}},{C5}+2.8);
tl.fromTo("#s5belt",{{attr:{{"stroke-dashoffset":0}}}},{{attr:{{"stroke-dashoffset":-600}},duration:{C6-C5},ease:"none"}},{C5});
tl.to("#s5fur",{{opacity:.35,duration:.3,yoyo:true,repeat:21,ease:"sine.inOut"}},{C5});
const pump=(t,d)=>{{tl.to("#s5p1",{{rotation:13,transformOrigin:"50% 100%",duration:d,ease:"power2.out"}},t);tl.to("#s5p1",{{rotation:2,duration:d,ease:"sine.inOut"}},t+d);
 tl.to("#s5lev",{{rotation:24,transformOrigin:"100% 100%",duration:d,ease:"power2.out"}},t);tl.to("#s5lev",{{rotation:0,duration:d,ease:"sine.inOut"}},t+d);
 tl.to("#s5mach",{{x:5,duration:.05,yoyo:true,repeat:3}},t+d*.8);}};
[29.85,30.45,31.05,31.65].forEach(t=>pump(t,.26));
for(let t=32.4;t<36.2;t+=.36)pump(t,.17);
A(".s5m").forEach((el,i)=>{{const t=30.4+i*.6;tl.fromTo(el,{{opacity:0,x:-30,y:0,rotation:0}},{{opacity:1,x:40,duration:.15}},t);tl.to(el,{{x:310,duration:.6,ease:"none"}},t+.15);
 tl.to(el,{{x:370,y:150,rotation:140,opacity:0,transformOrigin:"50% 50%",duration:.42,ease:"power1.in"}},t+.75);}});
A(".s5p").forEach((el,i)=>{{tl.fromTo(el,{{opacity:0,y:0,x:0}},{{opacity:.7,y:-45,x:40,duration:.4,ease:"sine.out"}},30.0+i*1.25);tl.to(el,{{opacity:0,y:-110,x:150,duration:.8,ease:"sine.out"}},30.4+i*1.25);}});
tl.to("#s5br",{{opacity:.5,duration:1.8,ease:"sine.in"}},32.5);
tl.to("#s5br",{{opacity:1,duration:.2}},34.44);tl.to("#s5halo",{{opacity:1,duration:.25}},34.44);
tl.fromTo("#s5br",{{scale:1.25,transformOrigin:"50% 50%"}},{{scale:1,duration:.45,ease:"elastic.out(1.2,.4)",immediateRender:false}},34.46);
tl.to("#s5br",{{rotation:3.5,duration:.07,yoyo:true,repeat:21,ease:"sine.inOut"}},34.9);
A(".s5r").forEach((el,i)=>tl.fromTo(el,{{attr:{{r:200}},opacity:.85}},{{attr:{{r:520}},opacity:0,duration:.8,ease:"sine.out",immediateRender:false}},34.46+i*.38));
tl.to("#s5bo",{{opacity:1,duration:.06,yoyo:true,repeat:9,repeatDelay:.12}},34.5);
tl.to("#s5halo",{{scale:1.15,transformOrigin:"50% 50%",duration:.3,yoyo:true,repeat:5,ease:"sine.inOut"}},34.6);
tl.fromTo("#s5fg",{{x:-30}},{{x:30,duration:{C6-C5},ease:"none"}},{C5});
''')
# ================= S6 dejas de perseguir, el sueño llega solo
S.append(("s6",C6,C7-C6,f'''{BG}{stars("st6",14,620)}
<g id="s6far"><path d="M-400 1080 C0 960 300 1040 560 990 C800 950 1000 1030 1480 980 V2300 H-400Z" fill="#150B3A"/><path d="M-400 1080 C0 960 300 1040 560 990 C800 950 1000 1030 1480 980" fill="none" stroke="#9B8CFF" stroke-width="2" opacity=".5"/></g>
<path d="M-400 1230 C100 1180 500 1215 800 1195 C1000 1185 1200 1215 1480 1195 V2300 H-400Z" fill="#0B0720"/><path id="s6rim" pathLength="1" stroke-dasharray="1" d="M-400 1230 C100 1180 500 1215 800 1195 C1000 1185 1200 1215 1480 1195" fill="none" stroke="#9B8CFF" stroke-width="3" opacity=".6" filter="url(#gl)"/>
<g fill="none" stroke="#F5D76E" stroke-width="4">{"".join('<ellipse class="s6w" cx="330" cy="860" rx="120" ry="40" opacity="0"/>' for _ in range(4))}</g>
<g transform="translate(760 660)"><g id="s6moon"><circle r="300" fill="url(#haloG)"/><circle r="150" fill="url(#haloG)"/><g transform="rotate(-25)">{crescent(84,"#FFF1B8",'filter="url(#gl)"')}</g></g></g>
<g id="s6gl"><ellipse cx="300" cy="1205" rx="420" ry="50" fill="url(#haloG)"/></g>
{person("s6p",440,1204,1.5)}{zs("s6z",[(150,1040,48),(205,975,62)],"#F5D76E")}
<g id="s6fg" fill="#05030C"><path d="M-200 2000 V1560 Q-40 1480 90 1570 Q180 1530 250 1640 L330 2000Z"/><path d="M1280 2000 V1530 Q1100 1460 990 1580 Q900 1560 840 1680 L780 2000Z"/><path d="M60 1570 l10 -70 l12 70 M110 1560 l6 -90 l14 92 M960 1580 l8 -80 l12 78 M1010 1560 l4 -60 l12 62"/></g>''',""))
J.append(f'''
// S6 perseguir -> soltar -> el sueño llega solo
tw(".st6",{C6}+.1,5);
tl.fromTo("#s6rim",{{attr:{{"stroke-dashoffset":1}}}},{{attr:{{"stroke-dashoffset":0}},duration:1.2}},{C6}+.1);
tl.set("#s6gl",{{opacity:0}},{C6});
tl.fromTo("#s6p",{{x:-250}},{{x:0,duration:.95,ease:"power1.out"}},{C6});walk("#s6p",{C6},3);
tl.fromTo("#s6p",{{rotation:10,transformOrigin:"50% 100%"}},{{rotation:0,duration:.3}},{C6}+.85);
tl.fromTo("#s6moon",{{x:-60,y:40}},{{x:170,y:-130,duration:1.0,ease:"power2.out"}},{C6});
tl.to("#s6p",{{scaleY:.93,duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"}},37.4);
tl.to("#s6moon",{{y:-150,duration:.5,yoyo:true,repeat:1,ease:"sine.inOut"}},37.5);
tl.to("#s6moon",{{x:-420,y:120,duration:1.15,ease:"sine.inOut"}},38.6);
tl.to("#s6moon",{{scale:1.12,transformOrigin:"50% 50%",duration:.4,yoyo:true,repeat:1,ease:"sine.inOut"}},39.3);
A(".s6w").forEach((el,i)=>tl.fromTo(el,{{attr:{{rx:90,ry:26,cy:880}},opacity:.8}},{{attr:{{rx:420,ry:90,cy:1150}},opacity:0,duration:.9,ease:"sine.out",immediateRender:false}},38.95+i*.26));
tl.to("#s6gl",{{opacity:1,duration:.6}},39.0);
tl.to("#s6p",{{rotation:-90,y:-22,duration:.55,ease:"power2.inOut"}},39.05);
A(".s6z").forEach((el,i)=>tl.fromTo(el,{{opacity:0,y:20}},{{opacity:1,y:0,duration:.25,ease:"back.out(2)"}},39.6+i*.2));
tl.fromTo("#s6far",{{x:-25}},{{x:25,duration:{C7-C6},ease:"none"}},{C6});
tl.fromTo("#s6fg",{{x:35}},{{x:-35,duration:{C7-C6},ease:"none"}},{C6});
''')
# ================= S7 lago: la calma, una idea, la confianza; no llegan cuando las fuerzas
reeds="".join(f'<path d="M{x} 2000 Q{x+dx} {1500} {x+dx*2} {y}" stroke="#05030C" stroke-width="9" fill="none" stroke-linecap="round"/><ellipse cx="{x+dx*2}" cy="{y+40}" rx="9" ry="42" fill="#05030C"/>' for x,dx,y in ((880,10,1320),(940,-6,1280),(1010,8,1360),(60,-8,1380),(1050,-4,1300)))
S.append(("s7",C7,C8-C7,f'''{BG}{stars("st7",14,520)}
<g id="s7far"><path d="M-400 930 L-60 720 L160 860 L420 690 L600 830 L800 560 L1000 800 L1200 700 L1480 930Z" fill="#120A33"/><path d="M-400 930 L-60 720 L160 860 L420 690 L600 830 L800 560 L1000 800 L1200 700 L1480 930" fill="none" stroke="#9B8CFF" stroke-width="2.5" opacity=".5" filter="url(#gl)"/>
<g transform="translate(800 560)"><g id="s7flag"><circle cx="20" cy="-70" r="120" fill="url(#haloG)"/><path d="M0 4 V-120" stroke="#F5D76E" stroke-width="6" stroke-linecap="round"/><g transform="translate(0 -120)"><g id="s7fl2"><path d="M0 0 L84 24 L0 48Z" fill="#F5D76E" filter="url(#gl)"/></g></g></g></g></g>
<rect x="-400" y="925" width="1880" height="300" fill="#160B3A"/><path d="M-400 927 H1480" stroke="#9B8CFF" stroke-width="2" opacity=".5"/>
<g stroke="#9B8CFF" stroke-width="3" opacity=".45" stroke-linecap="round"><path class="s7rp" d="M120 990 H300"/><path class="s7rp" d="M760 975 H980"/><path class="s7rp" d="M380 1130 H560"/><path class="s7rp" d="M840 1110 H1000"/><path class="s7rp" d="M60 1090 H200"/></g>
<g transform="translate(650 1030)"><g id="s7boat"><ellipse cx="0" cy="30" rx="210" ry="26" fill="url(#haloG)"/><path d="M-120 0 H120 L84 44 H-84Z" fill="#07050F" stroke="#F5D76E" stroke-width="3" filter="url(#gl)"/><path d="M-10 0 V-150 L80 -24 H-10" fill="#0B0816" stroke="#F5D76E" stroke-width="3"/><circle cx="-70" cy="-22" r="13" fill="#FFF1B8" filter="url(#gl)"/>
<path class="s7bw" d="M-190 52 H-130 M130 52 H200 M-150 72 H150" stroke="#F5D76E" stroke-width="3" opacity=".6" stroke-linecap="round"/></g></g>
<g transform="translate(470 590)"><g id="s7bulb"><circle id="s7bh" r="250" fill="url(#haloG)"/><circle r="66" fill="#F5D76E" filter="url(#gl)"/><circle r="48" fill="#FFF1B8"/><path d="M-16 4 L-6 -18 L6 4 L16 -18" fill="none" stroke="#B8860B" stroke-width="4"/><rect x="-26" y="58" width="52" height="40" rx="8" fill="#07050F" stroke="#F5D76E" stroke-width="3"/><path d="M-26 74 H26 M-26 86 H26" stroke="#F5D76E" stroke-width="2" opacity=".7"/></g></g>
<path d="M-400 1262 C-100 1215 300 1240 520 1262 V2300 H-400Z M520 1262 C800 1235 1100 1250 1480 1225 V2300 H520Z" fill="#0B0720"/><path d="M-400 1262 C-100 1215 300 1240 520 1262 C800 1235 1100 1250 1480 1225" fill="none" stroke="#9B8CFF" stroke-width="3" opacity=".5" filter="url(#gl)"/>
{person("s7p",210,1240,1.5)}
<g id="s7fg">{reeds}<path d="M-200 2000 V1600 Q-20 1530 130 1620 L210 2000Z" fill="#05030C"/></g>''',""))
J.append(f'''
// S7 la calma, una idea, la confianza: no llegan cuando las fuerzas
tw(".st7",{C7}+.1,8);
tl.set(["#s7boat","#s7bulb","#s7flag"],{{opacity:.14}},{C7});
tl.fromTo("#s7p",{{x:-190}},{{x:0,duration:1.5,ease:"power1.out"}},{C7}+.05);walk("#s7p",{C7}+.05,4);
A(".s7rp").forEach((el,i)=>tl.fromTo(el,{{x:-30}},{{x:30,duration:1.6+i*.2,yoyo:true,repeat:3,ease:"sine.inOut"}},{C7}));
tl.fromTo("#s7fl2",{{scaleX:1,transformOrigin:"0% 50%"}},{{scaleX:.7,duration:.45,yoyo:true,repeat:15,ease:"sine.inOut"}},{C7});
tl.to("#s7boat",{{y:-7,rotation:2,transformOrigin:"50% 100%",duration:1.1,yoyo:true,repeat:5,ease:"sine.inOut"}},{C7});
tl.to("#s7bulb",{{y:-16,duration:1.2,yoyo:true,repeat:4,ease:"sine.inOut"}},{C7});
const on=(id,t)=>{{tl.to(id,{{opacity:1,duration:.25}},t);tl.fromTo(id,{{scale:1.3,transformOrigin:"50% 50%"}},{{scale:1,duration:.45,ease:"back.out(2)",immediateRender:false}},t);}};
on("#s7boat",43.25);on("#s7bulb",43.92);on("#s7flag",44.92);
tl.to("#s7p",{{rotation:-5,transformOrigin:"50% 100%",duration:.5,yoyo:true,repeat:1,ease:"sine.inOut"}},44.9);
tl.to("#s7p",{{x:175,duration:.75,ease:"power1.in"}},46.05);walk("#s7p",46.05,2);
tl.to("#s7p",{{rotation:14,duration:.25}},46.3);
tl.to("#s7p",{{y:-95,duration:.24,yoyo:true,repeat:1,ease:"power2.out",overwrite:false}},46.62);
tl.to("#s7bulb",{{y:-900,duration:.75,ease:"power2.in"}},46.45);
tl.to("#s7boat",{{x:620,opacity:.2,duration:1.3,ease:"power1.in"}},46.3);
tl.to("#s7flag",{{opacity:.12,duration:.5}},46.7);
tl.to("#s7p",{{rotation:0,duration:.25}},47.1);tl.to("#s7p",{{scaleY:.9,transformOrigin:"50% 100%",duration:.3,ease:"sine.inOut"}},47.3);
tl.fromTo("#s7far",{{x:-20}},{{x:20,duration:{C8-C7},ease:"none"}},{C7});
tl.fromTo("#s7fg",{{x:35}},{{x:-35,duration:{C8-C7},ease:"none"}},{C7});
''')
# ================= S8 mano abierta: la luz se posa sola
HS='fill="none" stroke="#F5D76E" stroke-width="9" filter="url(#gl)"'
FG=[(-17,205),(-7,238),(3,228),(13,186)]
fr=lambda extra:"".join(f'<rect x="78" y="0" width="{L}" height="50" rx="25" transform="rotate({a} 95 25)" {extra}/>' for a,L in FG)
base=lambda extra:(f'<g {extra}><path d="M-470 130 L-120 -2 L-100 86 L-450 230Z" stroke-linejoin="round"/><rect x="-140" y="-14" width="265" height="110" rx="50"/><rect x="-74" y="-98" width="60" height="120" rx="28" transform="rotate(-30 -45 0)"/></g>')
hand=(f'<g transform="translate(450 1060) scale(1.35)"><g id="s8hand">{base(HS)}<g id="s8fing">{fr(HS)}{fr('fill="#07050F"')}</g>{base('fill="#07050F"')}'
  f'<path d="M-60 30 Q0 60 70 34" fill="none" stroke="#F5D76E" stroke-width="3" opacity=".45"/></g></g>')
S.append(("s8",C8,C9-C8,f'''{BG}{stars("st8",14,700)}
<g id="s8far"><path d="M-400 1180 C0 1090 300 1160 560 1120 C800 1080 1000 1150 1480 1100 V2300 H-400Z" fill="#120A33"/><path d="M-400 1180 C0 1090 300 1160 560 1120 C800 1080 1000 1150 1480 1100" fill="none" stroke="#9B8CFF" stroke-width="2" opacity=".45"/></g>
<g fill="#FFF1B8" filter="url(#gl)">{"".join(f'<circle class="s8sp" cx="{x}" cy="{y}" r="{r}" opacity="0"/>' for x,y,r in ((250,640,9),(840,700,11),(330,420,7),(760,470,9),(180,860,7),(900,930,8),(560,330,8)))}</g>
<g transform="translate(545 935)"><g id="s8orb"><circle r="430" fill="url(#haloG)"/><circle r="230" fill="url(#haloG)"/><circle r="78" fill="#F5D76E" filter="url(#gl)"/><circle r="56" fill="#FFF1B8"/></g></g>
{hand}
<g id="s8fg" fill="#05030C"><path d="M1280 2000 V1560 Q1100 1490 990 1610 Q900 1590 840 1710 L780 2000Z"/><path d="M960 1610 l8 -80 l12 78 M1010 1590 l4 -60 l12 62"/></g>''',""))
J.append(f'''
// S8 la mano se abre y la luz llega sola
tw(".st8",{C8}+.1,6);
tl.fromTo("#s8hand",{{y:120,x:-60}},{{y:0,x:0,duration:.6,ease:"power2.out"}},{C8});
tl.fromTo("#s8fing",{{rotation:-105,svgOrigin:"95 25"}},{{rotation:-105,duration:.01}},{C8});
tl.to("#s8fing",{{rotation:0,duration:.6,ease:"back.out(1.5)"}},48.46);
tl.fromTo("#s8orb",{{y:-1150,x:160,scale:.55,transformOrigin:"50% 50%"}},{{y:-420,x:-70,duration:1.0,ease:"sine.inOut"}},48.3);
tl.to("#s8orb",{{y:0,x:0,scale:1,duration:.95,ease:"sine.inOut"}},49.3);
tl.to("#s8hand",{{y:16,duration:.18,yoyo:true,repeat:1,ease:"sine.inOut"}},50.2);
tl.to("#s8orb",{{scale:1.12,duration:.5,yoyo:true,repeat:1,ease:"sine.inOut"}},50.3);
A(".s8sp").forEach((el,i)=>{{tl.fromTo(el,{{opacity:0,scale:.2,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:.25,ease:"back.out(3)"}},50.75+i*.1);tl.to(el,{{opacity:.4,duration:.3,yoyo:true,repeat:1}},51.1+i*.1);}});
tl.fromTo("#s8far",{{x:-20}},{{x:20,duration:{C9-C8},ease:"none"}},{C8});
tl.fromTo("#s8fg",{{x:30}},{{x:-30,duration:{C9-C8},ease:"none"}},{C8});
''')
# ================= S9 CTA: soltar la cuerda
S.append(("s9",C9,D-C9,f'''<rect x="-100" y="-100" width="1280" height="2120" fill="#05040E"/><rect x="-100" y="-100" width="1280" height="2120" fill="url(#bgN)" opacity=".55"/>{stars("st9",14,560)}
<path id="s9line" pathLength="1" stroke-dasharray="1" d="M70 925 H1010" fill="none" stroke="#9B8CFF" stroke-width="3" opacity=".6" filter="url(#gl)"/>
<line id="s9rope" x1="330" y1="745" x2="800" y2="400" stroke="#C9BFFF" stroke-width="5" stroke-linecap="round"/>
<g transform="translate(800 400)"><g id="s9orb"><circle id="s9halo" r="330" fill="url(#haloG)"/><circle r="64" fill="#F5D76E" filter="url(#gl)"/><circle r="46" fill="#FFF1B8"/></g></g>
{person("s9p",300,925,1.5)}''',
'<div id="s9big" class="big">SOLTAR</div><div id="s9cmt" class="cmt">Coméntalo y te comparto el video completo</div>'))
J.append(f'''
// S9 CTA
tw(".st9",{C9}+.1,8);
tl.fromTo("#s9line",{{attr:{{"stroke-dashoffset":1}}}},{{attr:{{"stroke-dashoffset":0}},duration:1.0,ease:"power2.out"}},{C9}+.1);
tl.fromTo("#s9orb",{{opacity:0}},{{opacity:1,duration:.5}},{C9}+.1);
tl.fromTo("#s9rope",{{opacity:0}},{{opacity:1,duration:.3}},{C9}+.3);
tl.to("#s9halo",{{scale:1.1,transformOrigin:"50% 50%",duration:1.0,yoyo:true,repeat:6,ease:"sine.inOut"}},{C9}+.2);
[52.3,52.95,53.6,54.25,54.9].forEach(t=>{{
 tl.to("#s9p",{{rotation:-13,transformOrigin:"50% 100%",duration:.2,ease:"power2.out"}},t);tl.to("#s9p",{{rotation:-3,duration:.3,ease:"sine.inOut"}},t+.22);
 tl.to("#s9orb",{{x:-24,y:18,duration:.2,ease:"power2.out"}},t);tl.to("#s9orb",{{x:0,y:0,duration:.3,ease:"elastic.out(1.3,.4)"}},t+.22);
 tl.to("#s9rope",{{attr:{{x1:290,x2:776,y2:418}},duration:.2,ease:"power2.out"}},t);tl.to("#s9rope",{{attr:{{x1:330,x2:800,y2:400}},duration:.3,ease:"elastic.out(1.3,.4)"}},t+.22);}});
tl.to("#s9rope",{{attr:{{x2:420,y2:925,x1:360,y1:925}},opacity:0,duration:.5,ease:"power2.in"}},55.84);
tl.to("#s9p",{{rotation:0,duration:.4,ease:"back.out(2)"}},55.84);
tl.to("#s9p",{{x:160,duration:.9,ease:"sine.inOut"}},55.9);
tl.to("#s9orb",{{x:-260,y:10,duration:1.0,ease:"sine.inOut"}},55.9);
tl.set("#caps",{{opacity:0}},56.84);
tl.fromTo("#s9big",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.55,ease:"back.out(2.2)"}},56.86);
tl.to("#s9big",{{scale:1.06,duration:.5,yoyo:true,repeat:3,ease:"sine.inOut"}},57.45);
tl.to("#s9orb",{{scale:1.25,transformOrigin:"50% 50%",duration:.25,yoyo:true,repeat:1,ease:"power2.out"}},56.86);
tl.fromTo("#s9cmt",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5}},57.4);
tl.to("#s9p",{{scaleY:1.03,transformOrigin:"50% 100%",duration:.9,yoyo:true,repeat:1,ease:"sine.inOut"}},57.6);
''')

# ---------- captions
W=json.load(open("palabras.json"))
out=[]
for w in W:
    if w["w"]=="hacerlo":
        m=round(w["s"]+(w["e"]-w["s"])*.7,2);out+=[{"w":"hacer","s":w["s"],"e":m},{"w":"lo","s":m,"e":w["e"]}];continue
    out.append(w)
W=out
fix={"Esta":"esta","La":"la","rara.":"rara:","noche":"noche,","Sólo":"Solo","mismo.":"mismo:","vídeo":"video"}
for k,w in enumerate(W):
    if w["w"] in fix: w["w"]=fix[w["w"]]
    if w["w"]=="menos" and W[k+1]["w"]=="y": w["w"]="menos…"
    if w["w"]=="llega" and W[k+1]["w"]=="y": w["w"]="llega,"
KEY={"duermes","contrario","escocia","insomnio","instrucción","rara","abiertos","despierto","pantallas","levantarte","absurdo","menos","rápido","sueño","fuerza","alerta","cerebro","solo","calma","idea","confianza","fuerzas","sueltas","espacio","soltar","forzando","dormirte"}
CUT=56.86
W=[w for w in W if w["s"]<CUT-.05]
chunks=[];cur=[]
for w in W:
    cur.append(w)
    if len(cur)==4 or re.search(r"[.,?:…]$",w["w"]): chunks.append(cur);cur=[]
if cur: chunks.append(cur)
caps="";capjs=""
for k,c in enumerate(chunks):
    html=" ".join(f'<span class="k">{w["w"]}</span>' if re.sub(r"[^\wáéíóúñ]","",w["w"].lower()) in KEY else w["w"] for w in c)
    a=c[0]["s"]; b=chunks[k+1][0]["s"]-.06 if k+1<len(chunks) else CUT-.04
    b=min(b,c[-1]["e"]+.9); a=max(a-.02,0)
    caps+=f'<div id="k{k}" class="cap">{html}</div>\n'; capjs+=f'cap("#k{k}",{a:.2f},{b:.2f});\n'
dust="".join(f'<circle class="du" cx="{random.randint(40,1040)}" cy="{random.randint(300,1500)}" r="{random.choice([2,3,4])}" fill="#F5D76E" opacity="0"/>' for _ in range(16))
scenes="".join(f'<div id="{i}" class="scene clip" data-start="{a}" data-duration="{round(d,2)}" data-track-index="0" data-track-kind="graphics">\n<svg viewBox="0 0 1080 1920">{svg}</svg>\n{extra}\n</div>\n' for i,a,d,svg,extra in S)
html=(open("gen/tpl.html").read().replace("__D__",str(D)).replace("__VD__",str(VD)).replace("__SCENES__",scenes).replace("__CAPS__",caps).replace("__CAPJS__",capjs)
  .replace("__DUST__",dust).replace("__CUTS__",json.dumps([s[1] for s in S])).replace("__DURS__",json.dumps([round(s[2],2) for s in S])).replace("__JS__","".join(J)))
open("index.html","w").write(html)
print(len(chunks),"caps");print([" ".join(w["w"] for w in c) for c in chunks])
