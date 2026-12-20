const {chromium}=require('playwright');const fs=require('fs');
const FONT='file:///home/user/andresr004/youtube/video-01/assets/fonts/space-grotesk-latin-700-normal.woff2';
const OUT='/home/user/andresr004/youtube/video-01/';
const person=`<path d="M20,560 C20,400 60,330 150,318 C240,330 280,400 280,560 Z"/><path d="M118,330 L118,270 L182,270 L182,330 Z"/><ellipse cx="150" cy="190" rx="74" ry="92"/>`;
const gorilla=`<path d="M-150,620 C-150,400 -70,250 40,225 L220,225 C330,250 410,400 410,620 Z"/><path d="M60,120 C50,60 95,30 130,26 C165,30 210,60 200,120 C245,140 258,205 240,245 C228,285 190,305 130,306 C70,305 32,285 20,245 C2,205 15,140 60,120 Z"/><ellipse cx="22" cy="175" rx="14" ry="20"/><ellipse cx="238" cy="175" rx="14" ry="20"/>`;
const brow=(c)=>`<path d="M62,150 Q130,118 198,150" fill="none" stroke="${c}" stroke-width="6" stroke-linecap="round" filter="url(#g2)"/>`;
const hand=`<rect x="0" y="0" width="70" height="34" rx="17"/><rect x="6" y="38" width="76" height="34" rx="17"/><rect x="4" y="76" width="74" height="34" rx="17"/><rect x="10" y="114" width="62" height="32" rx="16"/>`;
const eyes=(x1=100,x2=160,y=172)=>`<g filter="url(#g2)"><ellipse cx="${x1}" cy="${y}" rx="11" ry="7" fill="#FFF1B8"/><ellipse cx="${x2}" cy="${y}" rx="11" ry="7" fill="#FFF1B8"/></g>`;
function rim(shape,color,tx,ty,s,extra=''){return `<g transform="translate(${tx},${ty}) scale(${s})">
<g fill="${color}" stroke="${color}" stroke-width="16" filter="url(#g1)" opacity=".85">${shape}</g><g fill="${color}" stroke="${color}" stroke-width="7">${shape}</g>
<g fill="#07050F">${shape}</g>${extra}</g>`}
function page(v){const A=v==='a';
const text=A?`<div class="t"><div class="w l1">NO LO</div><div class="w l2 gold">VES</div></div>`
:`<div class="t b"><div class="w l1">TU CEREBRO</div><div class="w l2 gold">LO OCULTA</div></div>`;
const scene=A?`
<rect x="1050" y="0" width="240" height="720" fill="#0B0816"/>
${rim(gorilla,"#9B8CFF",870,200,1.0,brow('#9B8CFF')+eyes())}
<rect x="1100" y="0" width="200" height="720" fill="#07050F"/><rect x="1096" y="0" width="5" height="720" fill="#9B8CFF" opacity=".5"/>
${rim(hand,"#9B8CFF",1045,150,1.0)}
${rim(person,'#F5D76E',600,175,1.0)}`
:`
${rim(gorilla,'#9B8CFF',960,70,1.6,brow('#9B8CFF')+eyes())}
${rim(person,'#F5D76E',640,250,0.85)}`;
const lx=A?750:850;
return `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:SG;src:url(${FONT})}
html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:#05040E}
.t{position:absolute;left:56px;top:${A?150:200}px;font-family:SG;color:#fff;line-height:.92;z-index:3;text-shadow:0 6px 24px rgba(0,0,0,.9)}
.w{font-weight:700;letter-spacing:-2px}
.l1{font-size:${A?175:112}px}.l2{font-size:${A?235:132}px}
.gold{color:#F5D76E;text-shadow:0 0 28px rgba(245,215,110,.75),0 0 60px rgba(245,215,110,.45),0 6px 20px rgba(0,0,0,.8)}
.mc{position:absolute;right:26px;bottom:20px;font-family:SG;font-weight:700;font-size:26px;color:#9B8CFF;border:2px solid #9B8CFF;border-radius:50%;width:54px;height:54px;line-height:54px;text-align:center;z-index:4;opacity:.9}
svg{position:absolute;inset:0}
</style></head><body><svg width="1280" height="720" viewBox="0 0 1280 720">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040E"/><stop offset=".6" stop-color="#1B0E45"/><stop offset="1" stop-color="#3A1670"/></linearGradient>
<radialGradient id="halo" cx="${lx}" cy="${A?330:380}" r="${A?420:380}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFF1B8" stop-opacity=".95"/><stop offset=".25" stop-color="#F5D76E" stop-opacity=".55"/><stop offset=".6" stop-color="#F5D76E" stop-opacity=".12"/><stop offset="1" stop-color="#F5D76E" stop-opacity="0"/></radialGradient>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF1B8" stop-opacity=".55"/><stop offset="1" stop-color="#F5D76E" stop-opacity="0.05"/></linearGradient>
<radialGradient id="floor" cx="${lx}" cy="700" r="300" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#F5D76E" stop-opacity=".6"/><stop offset="1" stop-color="#F5D76E" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx="640" cy="360" r="800" gradientUnits="userSpaceOnUse"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>
<filter id="g1" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="g2" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="blur30"><feGaussianBlur stdDeviation="30"/></filter>
</defs>
<rect width="1280" height="720" fill="url(#bg)"/>
${Array.from({length:60},(_,i)=>{const x=(i*197)%1280,y=(i*89)%420;return `<circle cx="${x}" cy="${y}" r="${i%3?1:1.8}" fill="#fff" opacity="${.2+(i%5)*.1}"/>`}).join('')}
<polygon points="${lx-60},0 ${lx+60},0 ${lx+300},720 ${lx-300},720" fill="url(#beam)" filter="url(#blur30)" opacity=".8"/>
<rect width="1280" height="720" fill="url(#halo)"/>
<ellipse cx="${lx}" cy="705" rx="340" ry="60" fill="url(#floor)"/>
${scene}
<path d="M0,720 L0,640 C120,610 220,650 340,630 C420,618 470,660 520,720 Z" fill="#0B0816"/>
${Array.from({length:40},(_,i)=>`<circle cx="${lx-250+(i*53)%500}" cy="${80+(i*71)%560}" r="${1.5+(i%3)}" fill="#F5D76E" opacity="${.3+(i%4)*.15}"/>`).join('')}
<rect width="1280" height="720" fill="url(#vig)"/>
</svg>${text}<div class="mc">MC</div></body></html>`}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(const v of ['a','b']){fs.writeFileSync(`m-${v}.html`,page(v));await p.goto('file://'+process.cwd()+`/m-${v}.html`);await p.waitForTimeout(400);
await p.screenshot({path:OUT+`miniatura-${v}.png`});}
const q=await b.newPage({viewport:{width:360,height:110}});
fs.writeFileSync('s.html',`<body style="margin:0;background:#fff;display:flex;gap:8px;padding:8px"><img src="file://${OUT}miniatura-a.png" width=168 height=94><img src="file://${OUT}miniatura-b.png" width=168 height=94></body>`);await q.goto('file://'+process.cwd()+'/s.html');await q.waitForTimeout(300);
await q.screenshot({path:'small.png'});await b.close();})();
