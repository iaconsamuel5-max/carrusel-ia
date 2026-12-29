"""Reel corto de frase 2026-12-29 · estilo 2 (noche con lluvia · superación) · "Todavía está creciendo" (Te lo mando así).
Uso: python reel_frase.py [t1 t2 ...]  (con tiempos = solo cuadros fijos chk_N.jpg)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from PIL import Image
from base import page
from render import video, stills
from personajes import JS_BASE
import serie
D = 6.0
YEL = "#FFD84A"
N_RAIN = 150
rain = "".join(f'<line id="r{i}" x1="0" y1="0" x2="-14" y2="70" stroke="#cfe3ff" stroke-width="2.4" opacity="{.18+(i%5)*.08:.2f}"/>' for i in range(N_RAIN))
INK = "#1b1400"
SL = 'stroke="#0d1a10" stroke-width="5" stroke-linejoin="round"'
leaf = lambda x, y, r, s: f'<path transform="translate({x},{y}) rotate({r}) scale({s})" d="M0,0 Q40,-38 92,-8 Q44,26 0,0Z" fill="#6DBF5B" {SL}/>'
flor = "".join(f'<ellipse cx="0" cy="-34" rx="20" ry="34" transform="rotate({a})" fill="#FFD84A" {SL}/>' for a in range(0, 360, 45))
svg = f'''<svg width="1080" height="1920" style="position:absolute;left:0;top:0">
 <defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070d"/><stop offset=".6" stop-color="#17222f"/><stop offset="1" stop-color="#0b0f16"/></linearGradient>
  <radialGradient id="glow"><stop offset="0" stop-color="#ffe9b0" stop-opacity=".9"/><stop offset="1" stop-color="#ffe9b0" stop-opacity="0"/></radialGradient>
  <radialGradient id="mglow"><stop offset="0" stop-color="#fff7d6" stop-opacity=".55"/><stop offset="1" stop-color="#fff7d6" stop-opacity="0"/></radialGradient>
  <linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2230"/><stop offset="1" stop-color="#2b3444"/></linearGradient>
 </defs>
 <rect width="1080" height="1920" fill="url(#sky)"/>
 <g id="luna" opacity="0"><circle cx="960" cy="620" r="150" fill="url(#mglow)"/><circle cx="960" cy="620" r="52" fill="#FFF3C4"/><circle cx="922" cy="744" r="46" fill="#17222f" opacity=".0"/></g>
 <g fill="#0a0d13">
  <path d="M0,1250 L0,990 L90,970 L130,1050 L250,1030 L270,1250Z"/><path d="M1080,1250 L1080,980 L960,1000 L930,1080 L820,1070 L810,1250Z"/>
  <rect x="140" y="780" width="12" height="470"/><rect x="920" y="840" width="10" height="410"/></g>
 <g id="farol1"><circle cx="146" cy="780" r="160" fill="url(#glow)"/><circle cx="146" cy="780" r="14" fill="#fff6d8"/></g>
 <g id="farol2"><circle cx="925" cy="840" r="120" fill="url(#glow)"/><circle cx="925" cy="840" r="11" fill="#fff6d8"/></g>
 <path d="M0,1250 L1080,1250 L1080,1920 L0,1920Z" fill="url(#road)"/>
 <ellipse cx="540" cy="1262" rx="190" ry="16" fill="#000" opacity=".45"/>
 <g id="planta">
  <path id="tallo" d="M540,1110 C530,1040 552,980 540,900" fill="none" stroke="#3F8F3A" stroke-width="12" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
  <g id="l1">{leaf(540,1060,-30,1.1)}</g><g id="l2">{leaf(540,1010,210,1.0)}</g><g id="l3">{leaf(542,960,-40,.85)}</g>
  <g id="fl" transform="translate(540,890) scale(0)">{flor}<circle r="20" fill="#E98A2B" {SL}/></g>
 </g>
 <g id="brote"><path d="M540,1112 q-4,-26 4,-40" fill="none" stroke="#3F8F3A" stroke-width="9" stroke-linecap="round"/></g>
 <path d="M440,1110 L640,1110 L612,1250 L468,1250Z" fill="#B5562F" stroke="#3a1a0c" stroke-width="6" stroke-linejoin="round"/>
 <rect x="425" y="1090" width="230" height="38" rx="8" fill="#C9653A" stroke="#3a1a0c" stroke-width="6"/>
 <ellipse cx="540" cy="1094" rx="100" ry="9" fill="#3b2416"/>
 <g id="lluvia">{rain}</g>
</svg>'''
body = f'''<style>
.f{{position:absolute;left:70px;right:70px;top:280px;text-align:center;font:900 84px/1.13 Nu;color:{YEL};
 text-shadow:0 5px 0 #000,0 0 30px rgba(0,0,0,.8);-webkit-text-stroke:3px {INK}}}
#key{{display:inline-block}}
#atte{{position:absolute;left:0;right:0;top:700px;text-align:center;font:900 60px Nu;color:{YEL};text-shadow:0 4px 0 #000;-webkit-text-stroke:2px {INK};opacity:0}}
.cnt{{position:absolute;left:70px;top:1272px;font:900 44px Nu,'Noto Color Emoji';color:#cfe3ff;opacity:.85}}
#cta{{position:absolute;left:30px;right:30px;top:1345px;text-align:center;font:900 42px Nu,'Noto Color Emoji';color:#fff;opacity:0;text-shadow:0 3px 0 #000}}
#cta2{{position:absolute;left:30px;right:30px;top:1418px;text-align:center;font:900 40px Nu;color:{YEL};opacity:0;text-shadow:0 3px 0 #000}}
.brand{{bottom:auto!important;top:1500px;color:#fff}}</style>{svg}
<div class="f">Que no se vea todavía no significa que no esté <span id="key">creciendo</span>.</div>
<div id="atte">Atte: la semilla 🌱</div>
<div class="cnt">🌧️ Días de lluvia: <span id="n">1</span></div>
<div id="cta">Mándaselo a quien siente que no avanzó 💛</div>
<div id="cta2">Sigue a @telomandoasi · uno nuevo cada día</div>'''
JS = r'''
const arr=2.6, g=ez((t-arr)/.35);
// lluvia: cae siempre; afloja después del remate
const dens=1-.7*ez((t-arr)/.8);
for(let i=0;i<NR;i++){const x0=(i*137)%1120, y0=(i*251)%1990, sp=1500+(i%7)*120;
 const y=((y0+t*sp)%1990)-70, x=x0-(y+70)*.2;
 const e=$('r'+i); e.setAttribute('transform',`translate(${x},${y})`); e.style.display=(i/NR)<dens?'':'none';}
// contador de días de lluvia
$('n').textContent=Math.min(365,1+Math.floor(Math.pow(cl(t/arr),1.6)*364));
// brote y planta que crece de golpe a los 2,8 s
$('brote').style.opacity=t<arr?(.35+.25*Math.sin(t*3)):0;
$('tallo').style.strokeDashoffset=1-g;
const L=(id,s)=>{const v=ez((t-arr-s)/.3);const e=$(id);e.style.opacity=v;e.style.transformOrigin='540px 1060px';};
for(const [id,y] of [['l1',1060],['l2',1010],['l3',960]]){const e=$(id);e.style.transformBox='view-box';e.style.transformOrigin=`540px ${y}px`;
 const v=ez((t-arr-({l1:.08,l2:.14,l3:.2})[id])/.3);e.style.transform=`scale(${v})`;}
const fv=ez((t-arr-.22)/.25), bump=1+.15*Math.sin(Math.PI*cl((t-arr-.22)/.5));
$('fl').setAttribute('transform',`translate(540,890) scale(${fv*bump}) rotate(${t*10+Math.sin(t*2)*4})`);
// luna y faroles
$('luna').style.opacity=ez((t-arr-.2)/.6);
$('farol1').style.opacity=.85+.15*Math.sin(t*7);
$('farol2').style.opacity=.85+.15*Math.sin(t*5+1);
// palabra clave y firma
$('key').style.color=t>=arr?'#8EE07A':'#FFD84A';
$('key').style.transform=`scale(${1+.05*Math.sin(Math.PI*cl((t-arr)/.45))})`;
O('atte',ez((t-arr-.1)/.3));
'''.replace("NR", str(N_RAIN))
html = page(1080, 1920, "#05070d", body, f"<script>{JS_BASE}window.draw=function(t){{{JS}O('cta',ez((t-3.3)/.3));O('cta2',ez((t-3.5)/.3));}};</script>")
AC = "#E0A400"
def historia():
    return page(1080, 1920, "#0e1620", f'''<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;text-transform:uppercase;color:{YEL}}}
.card{{position:absolute;top:360px;left:50%;width:640px;height:800px;margin-left:-320px;border-radius:36px;overflow:hidden;border:8px solid #fff;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg)}}
.card img{{width:100%;height:100%;object-fit:cover}}
.q{{position:absolute;top:1230px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr;color:#fff}}.q span{{color:{YEL}}}
.op{{position:absolute;top:1455px;left:0;right:0;text-align:center;font:900 52px Nu,'Noto Color Emoji';color:#fff}}
.dm{{position:absolute;top:1550px;left:0;right:0;text-align:center;font:900 40px Nu,'Noto Color Emoji';color:{YEL}}}
.brand{{color:#fff}}</style>
<div class="lbl">Frase del día</div><div class="card"><img src="file://{HERE}/card.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🌱 A mi mejor amig@ · 💛 A mí mism@</div><div class="dm">Cuéntame por mensaje 💬</div>''')
if __name__ == "__main__":
    os.chdir(HERE); st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "romantico", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "romantico", stills=[5.0]))
    im = Image.open("chk_0.jpg"); im.crop((0, 225, 1080, 1575)).save("card.jpg", quality=92)
    im.crop((40, 670, 1040, 1255)).save("escena.jpg", quality=92)
    serie.cover("FRASE DEL DÍA", "Todavía está *creciendo*", "escena.jpg", "portada.jpg", bg="#FFF3D6", ac="#D98E00")
    asyncio.run(stills([historia()], ["historia_pregunta.jpg"], 1080, 1920))
    asyncio.run(video(html, "reel.mp4", D, "romantico", pops=(2.6, 3.3)))
    for f in os.listdir("."):
        if f.startswith("chk_") or f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "card.jpg"): os.remove(f)
