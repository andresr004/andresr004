# Bocetos fijos del storyboard: cada escena muestra el objeto que dice la voz, integrado en la escena.
import sys, re, glob, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
from scenes import tree, building
ICO = os.environ.get("ICO")
G = {os.path.basename(f)[:-4]: re.search(r'<g[^>]*>(.*)</g>', open(f).read()).group(1) for f in glob.glob(ICO + "/*.svg")}

def obj(name, x, y, s, rim=GOLD, sw=2.2):
    """Objeto en silueta: relleno oscuro, borde de luz, brillo. Geometría base 64x64 centrada."""
    g = G[name].replace('fill="#F5D76E"', f'fill="{rim}"')
    return (f'<g transform="translate({x} {y}) scale({s}) translate(-32 -32)" filter="url(#glow)">'
            f'<g fill="{INK}" stroke="{rim}" stroke-width="{sw*3/s:.2f}" stroke-linejoin="round" stroke-linecap="round">{g}</g></g>')

def shadow(x, y, w): return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.12}" fill="#000" opacity=".55"/>'

def cap(words):  # [("texto", dorado?)]
    sp = "".join(f'<tspan fill="{GOLD if k else "#fff"}">{w} </tspan>' for w, k in words)
    return f'<text x="960" y="1010" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="54" style="paint-order:stroke" stroke="#05040E" stroke-width="10">{sp}</text>'

def base(seed, grad, lx, ly, lr, gy, rimc=VIO):
    return (sky(seed, grad, 50, int(gy * .8)) + halo(lx, ly, lr, "sunG" if grad == "bgC" else "haloG")
            + ridge(seed + 1, gy - 60, 30, "url(#hillF)", rimc) + ridge(seed + 2, gy, 18, "url(#hillM)"))

def near(seed, kind="ridge"):
    return ridge(seed + 3, 1000, 20, INK) if kind == "ridge" else crowd(seed + 3, 1080, 12, 1.6, INK, VIO)

C = lambda s: [(w.strip("*"), w.startswith("*")) for w in s.split()]
F = []
def add(svg): F.append(svg)

# 1 estadio, balón
add(sky(1,"bgD",40,300)+cone(960,-40,160,960,760,1100)+floor_glow(960,760,560,90,.55)+obj("balon",960,560,2.2)
    +"".join(person(f"a{i}",x,780,1.0,VIO,face=1 if x<960 else -1) for i,x in enumerate([620,800,1120,1300]))+near(1,"crowd")+cap(C("contar los pases de un *balón")))
# 2 gorila
add(sky(2,"bgA",40,400)+cone(960,-40,140,960,900,1200,op=.6)+floor_glow(960,900,620,100,.5)+gorilla("g",960,900,1.35)
    +person("p",520,900,1.4,VIO)+person("q",1400,900,1.4,VIO,face=-1)+ridge(5,1010,15,INK)+cap(C("una persona disfrazada de *gorila")))
# 3 cerebro decide
add(base(3,"bgA",960,430,420,860)+obj("cerebro",960,430,6.5)+obj("ojo",560,520,2.2,VIO)+obj("ojo",1360,520,2.2,VIO)
    +crowd(9,1080,6,2.4,INK,VIO)+cap(C("su *cerebro decidió que no era importante")))
# 4 filtro
add(base(4,"bgC",1500,700,500,800)+"".join(f'<path d="M-20 {250+i*50} L820 {420+i*12}" stroke="{VIO}" stroke-width="3" opacity=".6" filter="url(#glow)"/>' for i in range(8))
    +obj("cerebro",900,470,5.0)+f'<path d="M1080 470 L1940 520" stroke="{GOLD2}" stroke-width="12" filter="url(#glowB)"/>'+person("p",960,900,1.3,GOLD)+near(4)+cap(C("tu cerebro *filtra la realidad")))
# 5 quien elige
add(base(5,"bgA",1100,440,420,860)+obj("filtro",1100,430,5.5)+obj("mano",760,560,4.0,GOLD)+person("p",520,900,1.5,GOLD)+near(5)+cap(C("¿quién está *eligiendo el filtro?")))
# 6 sentidos
add(base(6,"bgB",960,520,380,880)+person("p",960,880,2.1,GOLD)+obj("oido",520,380,3.2,VIO)+obj("ojo",960,170,3.0,VIO)+obj("mano",1400,380,3.0,VIO)
    +dust(6,30,200,1720,120,800)+near(6)+cap(C("*sonidos, *colores, *texturas")))
# 7 descarta: pantallas dentro del cerebro
add(f'<rect x="-400" y="-300" width="2720" height="1680" fill="url(#bgD)"/>'+halo(960,470,460)+obj("cerebro",960,470,10.0,VIO,2.4)
    +"".join(f'<rect x="{760+(i%3)*140}" y="{360+(i//3)*100}" width="110" height="70" rx="6" fill="{GOLD if i==4 else VIO}" opacity="{1 if i==4 else .15}" filter="url(#glow)"/>' for i in range(6))
    +person("p",960,1060,1.8,GOLD)+cap(C("*descarta casi todo")))
# 8 ojos en la hierba
add(base(8,"bgC",1400,700,260,760)+obj("ojo",1400,640,3.5)+person("p",560,900,1.9,VIO)
    +"".join(f'<path d="M{x} 1080 Q{x+8} {1080-h//2} {x+12} {1080-h}" stroke="{INK}" stroke-width="12" fill="none"/>' for x,h in [(i*22,180+(i*53)%220) for i in range(90)])+cap(C("es lo que te mantiene *vivo")))
# 9 linterna
add(sky(9,"bgA",50,400)+"".join(tree(x,820,.9,"#1A0F3E") for x in range(60,1920,170))+f'<path d="M820 600 L1900 430 L1900 820Z" fill="url(#coneH)"/>'
    +obj("linterna",800,600,2.2)+person("p",700,860,1.5,GOLD)+obj("puerta",1560,640,3.6)+f'<path d="M0 860 H1920 V1080 H0Z" fill="{INK}" opacity=".85"/>'+cap(C("lo que *tú le dices que importa")))
# 10 coche
add(sky(10,"bgA",30,300)+"".join(building(x,760,150,240+(i*97)%300,100+i) for i,x in enumerate(range(-20,1940,170)))+f'<path d="M0 760 H1920 V1080 H0Z" fill="#0C0722"/>'
    +halo(960,820,260)+obj("coche",960,800,7.0)+obj("coche",360,850,2.6,VIO)+obj("coche",1560,850,2.6,VIO)+obj("coche",1240,770,1.8,GOLD)+obj("coche",620,770,1.8,GOLD)+cap(C("te compras un *coche")))
# 11 libro
add(f'<rect x="-400" y="-300" width="2720" height="1680" fill="url(#bgD)"/>'+cone(960,200,60,960,800,700,op=.6)+halo(960,200,120)+obj("libro",960,560,6.0)
    +text(960,340,"ilusión de frecuencia",64,GOLD,700,"filter='url(#glow)'")+text(960,260,"2005",40,VIO)+cap(C("los *lingüistas le pusieron nombre")))
# 12 predice
add(base(12,"bgB",960,420,420,860)+obj("cerebro",960,400,5.5)+obj("dados",1420,640,2.8)+obj("dados",500,660,2.2,VIO)+person("p",960,900,1.3,GOLD)+near(12)+cap(C("el cerebro *predice la realidad")))
# 13 oportunidades
add(sky(13,"bgB",40,400)+"".join(building(x,820,190,260+(i*71)%260,300+i,.12) for i,x in enumerate(range(0,1920,210)))+f'<path d="M0 820 H1920 V1080 H0Z" fill="#0C0722"/>'
    +obj("puerta",420,700,4.0)+person("o",960,840,1.3,GOLD,face=-1)+obj("idea",1480,520,3.0)+person("p",700,860,1.4,GOLD)+cap(C("*oportunidades, *personas, *ideas")))
# 14 piano
add(f'<rect x="-400" y="-300" width="2720" height="1680" fill="url(#bgD)"/>'+f'<path d="M860 80 H1060 V420 H860Z" fill="{GOLD2}" opacity=".85" filter="url(#glow)"/>'+cone(960,250,200,960,960,1200,op=.3)
    +obj("piano",560,800,7.0)+person("a",820,960,1.3,VIO,pose="sit",face=-1)+person("b",1340,960,1.3,GOLD,pose="sit")
    +f'<ellipse cx="1520" cy="560" rx="200" ry="110" fill="#1B0E45" stroke="{GOLD}" stroke-width="3" filter="url(#glow)"/>'+obj("piano",1520,560,3.5,GOLD)+cap(C("otro que solo *imaginara")))
# 15 dedos y cerebro
add(sky(15,"bgA",40,1080)+halo(960,330,330)+obj("cerebro",960,320,5.0)+obj("mano",640,820,6.5)+f'<g transform="translate(1280 820) scale(-1 1)">'+obj("mano",0,0,6.5)+'</g>'
    +f'<path d="M640 650 Q760 480 900 380 M1280 650 Q1160 480 1020 380" stroke="{GOLD}" stroke-width="4" fill="none" filter="url(#glow)" stroke-dasharray="10 10"/>'+cap(C("controlan los *dedos")))
# 16 suerte: periódicos y reloj
add(f'<rect x="-400" y="-300" width="2720" height="1680" fill="url(#bgD)"/>'+cone(960,300,90,960,930,1100,op=.55)+halo(960,290,140)+obj("reloj",960,180,3.0)
    +person("a",620,930,1.4,VIO,pose="sit")+person("b",1300,930,1.4,GOLD,pose="sit",face=-1)+obj("periodico",740,700,2.6,VIO)+obj("periodico",1180,700,2.6)
    +f'<path d="M560 790 H1360 V805 H560Z" fill="{INK}"/>'+cap(C("contar cuántas fotos había en un *periódico")))
# 17 periódico 43
add(f'<rect x="-400" y="-300" width="2720" height="1680" fill="#05040E"/>'+halo(960,450,650)+obj("periodico",960,470,12.5,GOLD,1.6)+cap(C("hay *43 fotografías")))
# 18 forma de mirar
add(base(18,"bgA",960,380,420,860)+obj("ojo",960,380,7.0)+person("a",560,880,1.5,VIO)+person("b",1360,880,1.5,GOLD,face=-1)+near(18)+cap(C("una forma de *mirar")))
# 19 gorila vuelve
add(base(19,"bgB",1450,700,330,900)+gorilla("g",1450,900,.95)+f'<path d="M640 640 L1720 520 L1720 900Z" fill="url(#coneH)"/>'+person("p",600,900,1.5,GOLD)+near(19)+cap(C("cambia lo que *percibes")))
# 20 mansión y dinero
add(f'<rect x="-400" y="-300" width="2720" height="1680" fill="url(#bgD)"/>'+halo(1180,330,320)+obj("casa",1180,320,5.0)+obj("billete",1500,560,2.4)+obj("billete",1620,700,1.8,VIO)
    +f'<path d="M420 900 V720 Q420 690 450 690 H900 Q930 690 930 720 V900Z" fill="#120A2E" stroke="{VIO}" stroke-width="3"/>'+person("p",640,860,1.4,GOLD,pose="sit")+cap(C("imaginar *dinero")))
# 21 meta y obstáculos
add(sky(21,"bgC",60,500)+halo(1500,240,300)+obj("meta",1450,600,12.0,VIO,1.6)+obj("roca",1100,860,2.6)+obj("roca",1300,640,2.0)+person("b",900,960,1.0,GOLD)
    +person("a",300,900,1.3,VIO,pose="sit")+cap(C("pensaban en los *obstáculos")))
# 22 meta + obstáculo
add(base(22,"bgB",1640,560,260,900)+obj("meta",1640,560,3.5)+obj("roca",1220,780,4.0,VIO)+person("p",640,900,1.5,GOLD)+near(22)+cap(C("la *meta y el *obstáculo")))
# 23 plan
add(f'<rect x="-400" y="-300" width="2720" height="1680" fill="url(#bgC)"/>'+halo(1610,340,380)+obj("plan",420,460,7.0)
    +text(700,400,"Si pasa esto…",72,"#fff",700,"","start")+text(700,500,"…haré aquello.",72,GOLD,700,"filter='url(#glow)'","start")+person("p",1500,900,1.5,GOLD,pose="sit",face=-1)+cap(C("escriben un *plan")))
# 24 escalera
add(sky(24,"bgA",80,1080)+halo(1500,200,300)+obj("puerta",1500,200,3.0)+obj("escalera",1000,600,11.0,GOLD,1.6)+person("p",820,660,.9,GOLD)+cap(C("lo convierte en *acción")))
# 25 ves lo que buscas
add(sky(25,"bgD",40,300)+cone(960,-40,140,900,700,1000,op=.6)+floor_glow(900,700,520,70,.5)+gorilla("g",1060,730,.5)+obj("ojo",960,250,3.0)
    +crowd(26,1080,9,2.0,INK,VIO)+cap(C("*ves lo que buscas")))

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
font = os.path.abspath(os.path.join(os.path.dirname(__file__), "../assets/fonts"))
for i, body in enumerate(F, 1):
    defs = DEFS[DEFS.index("<defs>"):DEFS.index("</defs>") + 7]
    open(f"{OUT}/f{i:02d}.html", "w").write(
        f'<html><head><style>@font-face{{font-family:"Space Grotesk";font-weight:700;src:url("file://{font}/space-grotesk-latin-700-normal.woff2")}}'
        f'@font-face{{font-family:"Space Grotesk";font-weight:500;src:url("file://{font}/space-grotesk-latin-500-normal.woff2")}}body{{margin:0}}</style></head>'
        f'<body><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">{defs}{body}</svg></body></html>')
print(len(F))
