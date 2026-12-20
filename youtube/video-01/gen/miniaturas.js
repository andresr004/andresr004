const {chromium}=require('playwright');const fs=require('fs');
const FONT='file:///home/user/andresr004/youtube/video-01/assets/fonts/space-grotesk-latin-700-normal.woff2';
const OUT='/home/user/andresr004/youtube/video-01/';
const person=`<path d="M-10,600 C-10,420 50,335 150,318 C250,335 310,420 310,600 Z"/><path d="M118,330 L118,270 L182,270 L182,330 Z"/><ellipse cx="150" cy="190" rx="78" ry="96"/>`;
const gorilla=`<path d="M-150,620 C-150,400 -70,250 40,225 L220,225 C330,250 410,400 410,620 Z"/><path d="M60,120 C50,60 95,30 130,26 C165,30 210,60 200,120 C245,140 258,205 240,245 C228,285 190,305 130,306 C70,305 32,285 20,245 C2,205 15,140 60,120 Z"/><ellipse cx="22" cy="175" rx="14" ry="20"/><ellipse cx="238" cy="175" rx="14" ry="20"/>`;
const face=`<path d="M62,150 Q130,118 198,150" fill="none" stroke="#9B8CFF" stroke-width="6" stroke-linecap="round" filter="url(#g2)"/><g filter="url(#g2)"><ellipse cx="100" cy="172" rx="12" ry="8" fill="#FFF1B8"/><ellipse cx="160" cy="172" rx="12" ry="8" fill="#FFF1B8"/></g>`;
// mano abierta: palma + 5 dedos
const fing=(a,l,x)=>`<rect x="${x-15}" y="${-l}" width="30" height="${l+30}" rx="15" transform="rotate(${a} ${x} 10)"/>`;
const hand=`<rect x="-55" y="0" width="110" height="115" rx="38"/>${fing(-24,95,-40)}${fing(-8,118,-14)}${fing(6,122,14)}${fing(20,104,40)}<rect x="-15" y="-70" width="32" height="100" rx="16" transform="rotate(62 50 70) translate(60 60)"/>`;
function rim(shape,color,tx,ty,s,extra='',flip=1){return `<g transform="translate(${tx},${ty}) scale(${s*flip},${s})">
<g fill="${color}" stroke="${color}" stroke-width="18" filter="url(#g1)" opacity=".85">${shape}</g><g fill="${color}" stroke="${color}" stroke-width="8">${shape}</g>
<g fill="#07050F">${shape}</g>${extra}</g>`}
function page(v){const A=v==='a';const txt=A?'¡NO VES ESTO!':'¿VISTE ESTO?';
return `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:SG;src:url(${FONT})}
html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:#05040E}
svg{position:absolute;inset:0}
.ban{position:absolute;left:22px;top:18px;width:1010px;height:128px;border-radius:22px;background:linear-gradient(180deg,#FFF1B8,#F5D76E 55%,#E0B94A);box-shadow:0 0 34px rgba(245,215,110,.75),0 8px 22px rgba(0,0,0,.7);display:flex;align-items:center;gap:22px;padding-left:26px;box-sizing:border-box;z-index:5;transform:rotate(-1.2deg)}
.ban span{font-family:SG;font-weight:700;font-size:108px;letter-spacing:-3px;color:#07050F;line-height:1;white-space:nowrap}
.mc{position:absolute;left:24px;bottom:18px;font-family:SG;font-weight:700;font-size:24px;color:#9B8CFF;border:2px solid #9B8CFF;border-radius:50%;width:50px;height:50px;line-height:50px;text-align:center;z-index:4;opacity:.9}
</style></head><body><svg width="1280" height="720" viewBox="0 0 1280 720">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040E"/><stop offset=".6" stop-color="#1B0E45"/><stop offset="1" stop-color="#3A1670"/></linearGradient>
<radialGradient id="halo" cx="600" cy="400" r="430" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFF1B8" stop-opacity=".95"/><stop offset=".3" stop-color="#F5D76E" stop-opacity=".5"/><stop offset=".65" stop-color="#F5D76E" stop-opacity=".1"/><stop offset="1" stop-color="#F5D76E" stop-opacity="0"/></radialGradient>
<radialGradient id="ball" cx=".38" cy=".35" r=".7"><stop offset="0" stop-color="#FFFBE6"/><stop offset=".45" stop-color="#F5D76E"/><stop offset="1" stop-color="#B8862B"/></radialGradient>
<radialGradient id="bh" cx="175" cy="420" r="210" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#F5D76E" stop-opacity=".7"/><stop offset="1" stop-color="#F5D76E" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx="640" cy="360" r="800" gradientUnits="userSpaceOnUse"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient>
<linearGradient id="dark" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#05040E" stop-opacity="0"/><stop offset="1" stop-color="#05040E" stop-opacity=".9"/></linearGradient>
<filter id="g1" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="g2" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="g3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="1280" height="720" fill="url(#bg)"/>
${Array.from({length:70},(_,i)=>{const x=(i*197)%1280,y=(i*89)%720;return `<circle cx="${x}" cy="${y}" r="${i%3?1:1.8}" fill="#fff" opacity="${.2+(i%5)*.1}"/>`}).join('')}
<rect width="1280" height="720" fill="url(#halo)"/>
<rect x="880" y="0" width="400" height="720" fill="url(#dark)"/>
<!-- izquierda: la pelota que SÍ ves -->
<rect width="1280" height="720" fill="url(#bh)"/>
<g stroke="#F5D76E" stroke-width="7" stroke-linecap="round" opacity=".7"><path d="M40,330 L95,355"/><path d="M22,405 L82,412"/><path d="M40,485 L92,468"/></g>
<circle cx="185" cy="420" r="92" fill="url(#ball)" filter="url(#g3)"/>
<path d="M118,372 Q185,420 135,490 M250,372 Q185,420 235,490" fill="none" stroke="#8A6420" stroke-width="5" opacity=".7"/>
<!-- derecha: el gorila oculto -->
${rim(gorilla,'#9B8CFF',A?945:900,A?300:250,A?1.15:1.35,face)}
<!-- centro: silueta con manos abiertas -->
${rim(person,'#F5D76E',440,150,1.05)}
${rim(hand,'#F5D76E',395,520,1.15,'',1)}
${rim(hand,'#F5D76E',805,520,1.15,'',-1)}
<!-- flecha dorada hacia el gorila -->
<g filter="url(#g3)"><path d="M1040,96 C1180,70 1250,150 1215,270" fill="none" stroke="#F5D76E" stroke-width="26" stroke-linecap="round"/><path d="M1150,262 L1205,345 L1268,268 Z" fill="#F5D76E" stroke="#F5D76E" stroke-width="12" stroke-linejoin="round"/></g>
<rect width="1280" height="720" fill="url(#vig)"/>
</svg>
<div class="ban"><svg style="position:static;flex:none" width="104" height="96" viewBox="0 0 104 96"><path d="M52,6 L98,88 L6,88 Z" fill="#07050F" stroke="#07050F" stroke-width="10" stroke-linejoin="round"/><rect x="46" y="32" width="12" height="30" rx="5" fill="#F5D76E"/><circle cx="52" cy="74" r="7" fill="#F5D76E"/></svg><span>${txt}</span></div>
<div class="mc">MC</div></body></html>`}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(const v of ['a','b']){fs.writeFileSync(`m-${v}.html`,page(v));await p.goto('file://'+process.cwd()+`/m-${v}.html`);await p.waitForTimeout(400);
await p.screenshot({path:OUT+`miniatura-${v}.png`});}
const q=await b.newPage({viewport:{width:360,height:110}});
fs.writeFileSync('s.html',`<body style="margin:0;background:#fff;display:flex;gap:8px;padding:8px"><img src="file://${OUT}miniatura-a.png" width=168 height=94><img src="file://${OUT}miniatura-b.png" width=168 height=94></body>`);await q.goto('file://'+process.cwd()+'/s.html');await q.waitForTimeout(300);
await q.screenshot({path:'small.png'});await b.close();})();
