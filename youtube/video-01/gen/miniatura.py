import sys; sys.path.insert(0,'gen')
from lib import *
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1280" height="720">{DEFS[DEFS.index('<defs>'):DEFS.index('</defs>')+7]}
{sky(901,"bgA",60,700)}{ridge(902,880,25,"url(#hillF)",VIO)}
{cone(1380,-60,200,1380,960,900,op=.9)}{floor_glow(1380,960,520,90,.7)}{halo(1380,560,420,op=.7)}
{person("th",1380,980,3.0,GOLD,sw=3.5)}{dust(903,22,1000,1800,200,900)}
{ridge(904,1020,20,INK)}
<g font-family="Space Grotesk" font-weight="700">
<text x="90" y="500" font-size="176" fill="{GOLD}" filter="url(#blur)" opacity=".8">MANIFIESTA</text>
<text x="90" y="330" font-size="150" fill="#fff">TU CEREBRO</text>
<text x="90" y="500" font-size="176" fill="{GOLD}">MANIFIESTA</text></g>
<text x="96" y="600" font-family="Space Grotesk" font-weight="500" font-size="44" letter-spacing="8" fill="#DCD5FF">(Y LA CIENCIA SABE CÓMO)</text>
</svg>'''
html=f'''<html><head><style>@font-face{{font-family:"Space Grotesk";font-weight:500;src:url("../assets/fonts/space-grotesk-latin-500-normal.woff2")}}@font-face{{font-family:"Space Grotesk";font-weight:700;src:url("../assets/fonts/space-grotesk-latin-700-normal.woff2")}}body{{margin:0;background:#05040E}}svg{{display:block}}</style></head><body>{svg}</body></html>'''
open('work-voz/mini.html','w').write(html)
