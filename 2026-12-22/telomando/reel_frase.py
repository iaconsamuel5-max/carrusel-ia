"""Reel corto de frase 2026-12-22 · estilo 1 (dibujito tierno) · "La tortuga" (Te lo mando así).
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
INK = "#2A1F1A"
S = f'stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
HEART = "M0,10 C-14,-6 -30,4 -18,20 L0,36 L18,20 C30,4 14,-6 0,10Z"

# tortuga de líneas (centro en el caparazón, mira a la derecha)
tortuga = f'''<g id="tor">
 <g id="pa1"><ellipse cx="-62" cy="42" rx="22" ry="30" fill="#CFE8C4" {S}/></g>
 <g id="pa2"><ellipse cx="58" cy="42" rx="22" ry="30" fill="#CFE8C4" {S}/></g>
 <path d="M-118,18 L-150,30 L-116,36Z" fill="#CFE8C4" {S}/>
 <g id="cab"><ellipse cx="130" cy="-18" rx="52" ry="44" fill="#CFE8C4" {S}/>
  <g id="ojo"><ellipse cx="146" cy="-30" rx="8" ry="11" fill="{INK}"/></g>
  <path id="boca0" d="M150,0 Q160,6 170,-2" fill="none" {S}/>
  <path id="boca1" d="M140,-4 Q158,20 176,-6" fill="none" {S} opacity="0"/>
  <ellipse cx="128" cy="2" rx="13" ry="7" fill="#E2574C" opacity=".35"/></g>
 <path d="M-125,30 Q-120,-110 0,-112 Q120,-110 125,30 Z" fill="#F7D9A8" {S}/>
 <path d="M-60,-95 L-40,-40 L40,-40 L60,-95 M-40,-40 L-70,30 M40,-40 L70,30 M-40,-40 Q0,-20 40,-40" fill="none" {S} opacity=".75"/>
 <path d="M-135,32 L135,32" {S}/>
</g>'''
# conejo veloz de líneas (mira a la derecha)
conejo = f'''<g id="con">
 <g id="rayas" opacity=".8"><path d="M-260,-40 L-140,-40 M-300,0 L-150,0 M-250,40 L-150,40" fill="none" {S}/></g>
 <path d="M30,-120 Q10,-230 50,-235 Q80,-230 62,-120" fill="#fff" {S}/>
 <path d="M64,-118 Q70,-220 110,-210 Q130,-195 90,-110" fill="#fff" {S}/>
 <ellipse cx="-20" cy="10" rx="120" ry="70" fill="#fff" {S}/>
 <circle cx="-140" cy="0" r="24" fill="#fff" {S}/>
 <circle cx="90" cy="-60" r="70" fill="#fff" {S}/>
 <ellipse cx="112" cy="-72" rx="7" ry="10" fill="{INK}"/>
 <path d="M150,-48 l10,4" {S}/>
 <path d="M-80,60 L-140,90 M60,60 L120,85" fill="none" {S}/>
 <text x="-300" y="-95" font-family="Cav" font-weight="700" font-size="56" fill="{INK}">¡zuuum!</text>
</g>'''
flor = f'''<g id="flor">
 <path d="M0,0 Q-8,-80 0,-150" fill="none" stroke="#5E9B54" stroke-width="10" stroke-linecap="round"/>
 <path d="M0,-70 Q40,-100 56,-70 Q30,-56 0,-70Z" fill="#8CC77F" {S}/>
 <g id="cor">{"".join(f'<ellipse cx="0" cy="-196" rx="22" ry="36" transform="rotate({a} 0 -150)" fill="#FFD84D" {S}/>' for a in range(0,360,60))}
 <circle cx="0" cy="-150" r="22" fill="#E2574C" {S}/></g>
</g>'''
hojas = "".join(f'<path d="M{x},{y} q6,-26 12,0" fill="none" stroke="#5E9B54" stroke-width="5" stroke-linecap="round"/>' for x, y in
                [(120, 1185), (300, 1192), (470, 1180), (640, 1190), (980, 1186), (60, 1200)])
svg = f'''<svg width="1080" height="1920" style="position:absolute;left:0;top:0">
 <circle id="sol" cx="900" cy="720" r="60" fill="#FFE7A3" stroke="{INK}" stroke-width="6"/>
 <g id="nube" opacity=".8"><path d="M140,760 q10,-50 60,-40 q20,-40 70,-14 q50,-6 50,40 Z" fill="#fff" {S}/></g>
 <path d="M30,1200 L1050,1200" {S} opacity=".55"/>{hojas}
 <g transform="translate(880,1200)">{flor}</g>
 <g id="hc">{"".join(f'<path id="h{i}" d="{HEART}" fill="#E2574C"/>' for i in range(3))}</g>
 <g id="torw">{tortuga}</g>
 <g id="conw">{conejo}</g>
</svg>'''
body = f'''<style>
.f{{position:absolute;left:50px;right:50px;top:265px;text-align:center;font:700 98px/1.08 Cav;color:{INK}}}
#key{{display:inline-block;color:#E2574C;transition:none}}
.cnt{{position:absolute;left:70px;top:1235px;font:700 54px Cav;color:{INK};opacity:.8}}
#cta{{position:absolute;left:30px;right:30px;top:1345px;text-align:center;font:900 50px Nu,'Noto Color Emoji';color:{INK};opacity:0}}
#cta2{{position:absolute;left:30px;right:30px;top:1418px;text-align:center;font:900 40px Nu;color:#D6453B;opacity:0}}
.brand{{bottom:auto!important;top:1500px}}
#tor *, #cab, #pa1, #pa2{{transform-box:fill-box}}
#ojo{{transform-origin:50% 50%}}</style>{svg}
<div class="f">La tortuga no se compara<br>con nadie. Por eso llega<br><span id="key">tranquila</span>.</div>
<div class="cnt">Pasitos: <span id="n">1</span></div>
<div id="cta">Mándaselo a quien siente que va tarde 💛</div>
<div id="cta2">Sigue a @telomandoasi · uno nuevo cada día</div>'''
JS = r'''
const mx=(a,b,u)=>a+(b-a)*u, arr=2.8;
// tortuga: camina de x=200 a x=640, llega a los 2,8 s
const u=cl(t/arr), x=mx(200,600,u), walk=t<arr?1:0, ph=t*9;
const by=1168-(walk?Math.abs(Math.sin(ph))*6:0);
const sit=ez((t-arr)/.3);
$('torw').setAttribute('transform',`translate(${x},${by+sit*10}) scale(1.05)`);
$('pa1').setAttribute('transform',`translate(${walk?Math.sin(ph)*10:0},${-sit*10})`);
$('pa2').setAttribute('transform',`translate(${walk?-Math.sin(ph)*10:0},${-sit*10})`);
$('cab').setAttribute('transform',`rotate(${walk?Math.sin(ph)*2:-6*sit} 90 0)`);
$('boca0').style.opacity=t<arr?1:0;$('boca1').style.opacity=t<arr?0:1;
const bl=((t+.7)%2.6)<.12?.15:1;$('ojo').style.transform=`scaleY(${bl})`;
$('n').textContent=Math.min(37,1+Math.floor(u*36));
// conejo: cruza volando de 0,8 a 2,2 s y se va
const c=cl((t-.8)/1.4),cx=mx(-350,1450,c*c*(1.2-.2*c));
$('conw').setAttribute('transform',`translate(${cx},${990-Math.abs(Math.sin(t*14))*28})`);
$('conw').style.opacity=(t>.8&&t<2.3)?1:0;
// palabra clave
const k=ez((t-arr)/.25);$('key').style.color=k>.5?'#E2574C':'#2A1F1A';
$('key').style.transform=`scale(${1+.18*Math.sin(Math.PI*cl((t-arr)/.45))})`;
// corazones
for(let i=0;i<3;i++){const s=arr+.15+i*.35,v=cl((t-s)/1.6);
 $('h'+i).setAttribute('transform',`translate(${660+i*30-15+Math.sin(t*3+i)*10},${1030-v*190}) scale(${v>0?1.3-.4*v:0})`);
 $('h'+i).style.opacity=v>0?(1-v)*1.2:0;}
// detalles vivos: flor se mece, sol late, nube flota
$('flor').setAttribute('transform',`rotate(${Math.sin(t*2.2)*4})`);
$('cor').setAttribute('transform',`rotate(${t*8} 0 -150)`);
$('sol').setAttribute('r',60+Math.sin(t*3)*3);
$('nube').setAttribute('transform',`translate(${Math.sin(t*.9)*14},0)`);
'''
html = page(1080, 1920, "#FBF6EE", body, f"<script>{JS_BASE}window.draw=function(t){{{JS}O('cta',ez((t-3.3)/.3));O('cta2',ez((t-3.5)/.3));}};</script>")
AC = "#D6453B"
def historia():
    return page(1080, 1920, "#FBF6EE", f'''<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.card{{position:absolute;top:360px;left:50%;width:640px;height:800px;margin-left:-320px;border-radius:36px;overflow:hidden;border:8px solid #2A1F1A;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg)}}
.card img{{width:100%;height:100%;object-fit:cover}}
.q{{position:absolute;top:1230px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}.q span{{color:{AC}}}
.op{{position:absolute;top:1455px;left:0;right:0;text-align:center;font:700 60px Cav,'Noto Color Emoji'}}
.dm{{position:absolute;top:1550px;left:0;right:0;text-align:center;font:900 40px Nu,'Noto Color Emoji';color:#C2413A}}</style>
<div class="lbl">Frase del día</div><div class="card"><img src="file://{HERE}/card.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🐢 A mi mejor amig@ · 💛 A mí mism@</div><div class="dm">Cuéntame por mensaje 💬</div>''')
if __name__ == "__main__":
    os.chdir(HERE); st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "cajita", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "cajita", stills=[5.0]))
    im = Image.open("chk_0.jpg"); im.crop((0, 225, 1080, 1575)).save("card.jpg", quality=92)
    im.crop((20, 620, 1060, 1300)).save("escena.jpg", quality=92)
    serie.cover("FRASE DEL DÍA", "La tortuga no se *compara*", "escena.jpg", "portada.jpg", bg="#FBF6EE")
    asyncio.run(stills([historia()], ["historia_pregunta.jpg"], 1080, 1920))
    asyncio.run(video(html, "reel.mp4", D, "cajita", pops=(2.8, 3.3)))
    for f in os.listdir("."):
        if f.startswith("chk_") or f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "card.jpg"): os.remove(f)
