"""Reel 2026-12-02 · ellas · "Ella siempre pregunta '¿ya comiste?'… Hoy pregúntale tú." (Te lo mando así).
Patrón de ej5.py + personaje ELLA de personajes.py. Uso: python comiste.py [t1 t2 t3]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from base import page
from render import video
from personajes import persona, nota, JS_BASE, HEADCSS, O

D = 9.5
BG, AC = "#F9D9D3", "#C2413A"
FRASE = "Ella siempre pregunta “¿ya *comiste?”*… Hoy pregúntale tú."

def frase_html(frase):
    out, on = [], False
    for i, wd in enumerate(frase.split()):
        if wd.startswith("*"): on = True
        out.append(f'<span class="w{" hl" if on else ""}" id="w{i}">{wd.replace("*","")}</span>')
        if wd.replace(".", "").replace("…", "").endswith("*"): on = False
    return "".join(out), len(frase.split())

def lonchera(i, x, color, name):
    return f'''<g transform="translate({x},548)"><g id="lb{i}" style="transform-box:fill-box;transform-origin:50% 100%">
 <rect x="-62" y="-40" width="124" height="82" rx="14" fill="{color}" {O}/>
 <rect x="-62" y="-40" width="124" height="22" rx="10" fill="#ffffff66"/>
 <path d="M-26,-40 Q-26,-66 0,-66 Q26,-66 26,-40" fill="none" {O}/>
 <rect x="-46" y="-6" width="92" height="38" rx="6" fill="#fff" {O}/>
 <text x="0" y="24" text-anchor="middle" font-family="Cav" font-weight="700" font-size="34" fill="#2A1F1A">{name}</text></g></g>'''

ella = dict(skin="#C68B64", hair="#3A2418", shirt="#E2574C", kind="mujer")
svg = (f'<g id="pfl">{persona("m", 250, 270, mouth="flat", **ella)}</g>'
       f'<g id="psm" style="opacity:0">{persona("n", 250, 270, mouth="smile", **ella)}</g>') + f'''
<rect x="-20" y="590" width="940" height="56" rx="14" fill="#B67B4E" {O}/>
<rect x="60" y="646" width="40" height="190" fill="#8E5C38" {O}/><rect x="800" y="646" width="40" height="190" fill="#8E5C38" {O}/>
<!-- tinto frío -->
<g transform="translate(110,560)"><rect x="-34" y="-50" width="68" height="78" rx="12" fill="#FFF6EA" {O}/>
 <path d="M34,-34 q26,0 26,20 q0,20 -26,20" fill="none" {O}/><rect x="-26" y="-42" width="52" height="12" rx="5" fill="#5A3A22"/></g>
<text id="frio" x="100" y="455" text-anchor="middle" font-size="46">❄️</text>
<!-- su plato vacío -->
<ellipse cx="300" cy="586" rx="92" ry="20" fill="#fff" {O}/><ellipse cx="300" cy="584" rx="56" ry="10" fill="#EFE6DC"/>
''' + lonchera(0, 500, "#4FA3E0", "Papá") + lonchera(1, 630, "#FFD84D", "Juanes") + lonchera(2, 760, "#7CC48B", "Vale") + f'''
<!-- la mano que trae la arepa -->
<g id="gift">
 <g id="plate2"><ellipse cx="560" cy="586" rx="96" ry="21" fill="#fff" {O}/>
  <ellipse cx="560" cy="566" rx="64" ry="24" fill="#F2C46B" {O}/><path d="M520,560 q12,-6 22,0 M566,556 q12,-6 22,0" fill="none" stroke="#C98B2E" stroke-width="5" stroke-linecap="round"/>
  <path id="heart" d="M560,520 c-10,-18 -38,-14 -38,8 c0,18 22,30 38,44 c16,-14 38,-26 38,-44 c0,-22 -28,-26 -38,-8z" fill="none" stroke="#9B8B80" stroke-width="7" stroke-linejoin="round"/></g>
 <g id="arm"><path d="M640,600 L960,600" stroke="#4C8C6A" stroke-width="64" stroke-linecap="round"/>
  <path d="M640,600 L960,600" stroke="#2A1F1A" stroke-width="76" stroke-linecap="round" opacity="0"/>
  <ellipse cx="628" cy="596" rx="40" ry="30" fill="#8D5A3B" {O}/></g>
</g>''' + nota("nt", 690, 330, -5, "#FFD84D", "¿Y tú ya", "comiste? 💛")

JS = r"""
blink('m',t,0.4);blink('n',t,0.4);
// 1) llena y reparte las loncheras
for(let i=0;i<3;i++){const a=ez((t-0.5-i*.4)/.3),b=ez((t-2.3-i*.35)/.45),bo=a<1?Math.sin(a*Math.PI)*.25:0;
  O('lb'+i,a>0&&b<1?1:0);T('lb'+i,`translateX(${b*520}px) scale(${a*(1+bo)}) rotate(${b*12}deg)`)}
T('m_head',`rotate(${t<2.3?Math.sin(t*5)*3:0}deg)`);
// 2) se queda con el plato vacío y el tinto frío
const fr=ez((t-3.6)/.4);O('frio',fr);T('frio',`translateY(${Math.sin(t*3)*5}px)`);
const sad=ez((t-3.7)/.4);T('m_head',`rotate(${t<2.3?Math.sin(t*5)*3:-sad*6}deg) translateY(${sad*6}px)`);
// 3) entra una mano con la arepa y la nota
const g=ez((t-4.6)/.7),back=ez((t-5.6)/.5);T('plate2',`translateX(${(1-g)*560}px)`);T('arm',`translateX(${(1-g)*560+back*560}px)`);
const nn=ez((t-5.3)/.35),bn=nn<1?Math.sin(nn*Math.PI)*.25:0;O('nt',nn>0?1:0);T('nt',`scale(${nn*(1+bn)}) rotate(${Math.sin(t*2)*2}deg)`);
// 4) ella sonríe y sale vapor en forma de corazón
const sm=ez((t-6.1)/.3);O('pfl',1-sm);O('psm',sm);O('frio',fr*(1-sm));
const lean=ez((t-6.2)/.5);T('n_head',`rotate(${lean*8}deg)`);
const h=t-6.4;O('heart',h>0?Math.min(1,h*2)*(0.6+0.4*Math.sin(t*3)):0);T('heart',`translateY(${-((Math.max(0,h)*24)%60)}px) scale(${1+Math.max(0,Math.min(1,h))*.15})`);
O('cta',ez((t-7.0)/.4));
"""

f, n = frase_html(FRASE)
body = f"""<style>{HEADCSS}
.lbl{{position:absolute;top:150px;left:0;right:0;text-align:center;font:900 38px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.f{{position:absolute;top:225px;left:80px;right:80px;text-align:center;font:900 82px/1.12 Fr}}
.w{{display:inline-block;padding:0 9px}} .hl{{color:{AC};background:linear-gradient(transparent 62%,#FFFFFFAA 62%)}}
svg{{position:absolute;left:0;top:500px}} svg *{{transform-box:fill-box}}
#cta{{position:absolute;top:1712px;left:0;right:0;text-align:center;font:900 44px Nu;opacity:0}}
</style><div class="lbl">Para ellas</div><div class="f">{f}</div>
<svg width="1080" height="1129" viewBox="60 0 800 836">{svg}</svg>
<div id="cta">Envíaselo a la que siempre pregunta 💛</div>"""
html = page(1080, 1920, BG, body, f"<script>{JS_BASE}const N={n};window.draw=function(t){{words(t,N,0.1);{JS}}};</script>")

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    asyncio.run(video(html, "reel.mp4", D, "romantic", pops=(0.5, 0.9, 1.3, 5.3, 6.4), stills=st))
