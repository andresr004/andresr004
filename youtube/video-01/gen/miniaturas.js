const {chromium}=require('playwright');const fs=require('fs');
const FONT='file:///home/user/andresr004/youtube/video-01/assets/fonts/space-grotesk-latin-700-normal.woff2';
const OUT='/home/user/andresr004/youtube/video-01/';
// GORILA explícito (caja ~420x600)
const gBody=`<path d="M70,600 C45,450 55,320 120,265 C160,238 260,238 300,265 C365,320 375,450 350,600 Z"/>
<path d="M118,275 C70,320 45,420 40,520 C38,545 48,560 68,560 C90,560 100,545 98,520 C102,440 120,370 150,330 Z"/>
<path d="M300,272 C340,240 365,190 378,130 L420,138 C410,205 380,275 330,320 Z"/>
<path d="M130,200 C118,128 160,84 210,82 C260,84 302,128 290,200 C300,242 266,280 210,283 C154,280 120,242 130,200 Z"/>`;
const gHand=`<g transform="translate(398,105)"><ellipse cx="0" cy="0" rx="34" ry="30"/>${[-40,-15,10,35].map((a,i)=>`<rect x="-9" y="-62" width="18" height="50" rx="9" transform="rotate(${a})"/>`).join('')}<rect x="-9" y="-48" width="18" height="40" rx="9" transform="rotate(-80)"/></g>`;
const gDetail=`
<path d="M160,190 C158,158 262,158 260,190 C268,222 252,268 210,272 C168,268 152,222 160,190 Z" fill="#6A5872"/>
<path d="M150,182 Q210,150 270,182 L268,196 Q210,170 152,196 Z" fill="#120E1C"/>
<circle cx="188" cy="202" r="7" fill="#FFF1B8"/><circle cx="232" cy="202" r="7" fill="#FFF1B8"/><circle cx="189" cy="203" r="3.5" fill="#120E1C"/><circle cx="233" cy="203" r="3.5" fill="#120E1C"/>
<ellipse cx="210" cy="238" rx="38" ry="26" fill="#7D6A85"/>
<ellipse cx="198" cy="232" rx="7" ry="5" fill="#120E1C"/><ellipse cx="222" cy="232" rx="7" ry="5" fill="#120E1C"/>
<path d="M190,255 Q210,264 230,255" fill="none" stroke="#120E1C" stroke-width="4" stroke-linecap="round"/>
<path d="M140,330 Q180,300 208,335 Q180,370 140,350 Z M280,330 Q240,300 212,335 Q240,370 280,350 Z" fill="#3E3250"/>`;
const player=`<circle cx="0" cy="-200" r="42"/><path d="M-70,200 C-75,60 -60,-120 0,-150 C60,-120 75,60 70,200 Z"/><path d="M-62,-120 L-40,-262 L-14,-258 L-30,-112 Z"/><path d="M62,-120 L40,-262 L14,-258 L30,-112 Z"/><path d="M-70,-110 Q0,-175 70,-110 L72,-60 L-72,-60 Z"/>`;
const rim=(shape,c,w=8)=>`<g fill="${c}" stroke="${c}" stroke-width="${w*2.2}" filter="url(#g1)" opacity=".8">${shape}</g><g fill="${c}" stroke="${c}" stroke-width="${w}">${shape}</g>`;
function page(v){const A=v==='a';
const L=A?['TU CEREBRO','TE ESCONDE','LO QUE DESEAS']:['TU META ESTÁ','FRENTE A TI','Y NO LA VES'];const gi=A?2:2;
return `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:SG;src:url(${FONT})}
html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:#05040E}
svg{position:absolute;inset:0}
.t{position:absolute;left:44px;top:120px;z-index:5;font-family:SG;font-weight:700;line-height:1.02;letter-spacing:-2px}
.t div{font-size:86px;color:#fff;text-shadow:0 6px 22px rgba(0,0,0,.95);white-space:nowrap}
.t .g{color:#F5D76E;font-size:92px;text-shadow:0 0 26px rgba(245,215,110,.8),0 0 55px rgba(245,215,110,.45),0 6px 20px rgba(0,0,0,.9)}
.mc{position:absolute;left:24px;bottom:18px;font-family:SG;font-weight:700;font-size:24px;color:#9B8CFF;border:2px solid #9B8CFF;border-radius:50%;width:50px;height:50px;line-height:50px;text-align:center;z-index:4}
</style></head><body><svg width="1280" height="720" viewBox="0 0 1280 720"><defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040E"/><stop offset=".6" stop-color="#1B0E45"/><stop offset="1" stop-color="#3A1670"/></linearGradient>
<radialGradient id="halo" cx="900" cy="330" r="430" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFF1B8" stop-opacity=".9"/><stop offset=".3" stop-color="#F5D76E" stop-opacity=".45"/><stop offset=".7" stop-color="#F5D76E" stop-opacity=".08"/><stop offset="1" stop-color="#F5D76E" stop-opacity="0"/></radialGradient>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF1B8" stop-opacity=".5"/><stop offset="1" stop-color="#F5D76E" stop-opacity=".04"/></linearGradient>
<radialGradient id="fur" cx=".55" cy=".25" r=".9"><stop offset="0" stop-color="#4A3E5C"/><stop offset=".6" stop-color="#2A2238"/><stop offset="1" stop-color="#16111F"/></radialGradient>
<radialGradient id="ball" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#FFC58A"/><stop offset=".5" stop-color="#F59E5B"/><stop offset="1" stop-color="#B0478F"/></radialGradient>
<radialGradient id="floor" cx="900" cy="705" r="380" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#F5D76E" stop-opacity=".55"/><stop offset="1" stop-color="#F5D76E" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx="760" cy="360" r="820" gradientUnits="userSpaceOnUse"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>
<filter id="g1" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="12"/></filter>
<filter id="b30"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="g3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="1280" height="720" fill="url(#bg)"/>
${Array.from({length:60},(_,i)=>`<circle cx="${(i*197)%1280}" cy="${(i*89)%500}" r="${i%3?1:1.7}" fill="#fff" opacity="${.2+(i%5)*.1}"/>`).join('')}
<polygon points="850,0 950,0 1180,720 620,720" fill="url(#beam)" filter="url(#b30)"/>
<rect width="1280" height="720" fill="url(#halo)"/>
<ellipse cx="900" cy="705" rx="380" ry="55" fill="url(#floor)"/>
<!-- gorila -->
<g transform="translate(760,110)">${rim(gBody+gHand,'#F5D76E',7)}<g fill="url(#fur)">${gBody}${gHand}</g>${gDetail}</g>
<rect width="1280" height="720" fill="url(#vig)"/>
</svg>
<div class="t">${L.map((l,i)=>`<div class="${i===gi?'g':''}">${l}</div>`).join('')}</div>
<div class="mc">MC</div></body></html>`}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(const v of ['a','b']){fs.writeFileSync(`m-${v}.html`,page(v));await p.goto('file://'+process.cwd()+`/m-${v}.html`);await p.waitForTimeout(400);await p.screenshot({path:OUT+`miniatura-${v}.png`});}
const q=await b.newPage({viewport:{width:360,height:110}});
fs.writeFileSync('s.html',`<body style="margin:0;background:#fff;display:flex;gap:8px;padding:8px"><img src="file://${OUT}miniatura-a.png" width=168 height=94><img src="file://${OUT}miniatura-b.png" width=168 height=94></body>`);await q.goto('file://'+process.cwd()+'/s.html');await q.waitForTimeout(300);await q.screenshot({path:'small.png'});await b.close();})();
