"""Reel 2026-12-07 · pareja · "El amor no es que nunca se te apague la vela… es que alguien acerque la suya." (Te lo mando así).
Patrón de ej5.py / 2026-12-04 billete.py + LA PAREJA de personajes.py. Uso: python vela.py [t1 t2 t3]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from base import page
from render import video
from personajes import persona, JS_BASE, HEADCSS, O

D = 8.5
BG, AC = "#FFE9C7", "#D9622B"
FRASE = "El amor no es que nunca se te apague la *vela*… es que alguien acerque la suya."

def frase_html(frase):
    out, on = [], False
    for i, wd in enumerate(frase.split()):
        if wd.startswith("*"): on = True
        out.append(f'<span class="w{" hl" if on else ""}" id="w{i}">{wd.replace("*","")}</span>')
        if wd.replace(".", "").replace("…", "").endswith("*"): on = False
    return "".join(out), len(frase.split())

def llama(fid, s=1.0):
    return f'''<g id="{fid}" style="transform-box:fill-box;transform-origin:50% 100%">
 <circle cx="0" cy="-26" r="{44*s}" fill="url(#glow)"/>
 <path d="M0,{-62*s} C{18*s},{-34*s} {16*s},{-6*s} 0,0 C{-16*s},{-6*s} {-18*s},{-34*s} 0,{-62*s}Z" fill="#FF9A2E" stroke="#2A1F1A" stroke-width="4"/>
 <path d="M0,{-38*s} C{8*s},{-22*s} {7*s},{-6*s} 0,{-3*s} C{-7*s},{-6*s} {-8*s},{-22*s} 0,{-38*s}Z" fill="#FFE66B"/></g>'''

def vela(gid, fid, x, y, color="#FFF6EA"):
    # vela en la mano: el origen (0,0) es la base de la mano
    return f'''<g id="{gid}" transform="translate({x},{y})" style="transform-box:view-box;transform-origin:0px 0px">
 <rect x="-17" y="-96" width="34" height="96" rx="6" fill="{color}" {O}/>
 <path d="M-17,-80 q8,10 0,22" fill="none" stroke="#E8D9C4" stroke-width="5"/>
 <path d="M0,-96 L0,-110" stroke="#2A1F1A" stroke-width="5" stroke-linecap="round"/>
 <g transform="translate(0,-106)">{llama(fid)}</g>
 <ellipse cx="0" cy="4" rx="46" ry="12" fill="#E0B34A" {O}/>
 <circle cx="0" cy="18" r="27" fill="HAND" {O}/></g>'''

# LA PAREJA (colores de la guía): ella #E3B48E/#6B3B22/#D9622B, él #B97A52/#2A1F1A/#4C8C6A
SM_M = '<path d="M-22,40 Q0,60 22,40" fill="none" ' + O + '/>'
ella = persona("a", 300, 330, "#E3B48E", "#6B3B22", "#D9622B", "mujer", s=.9).replace(
    SM_M, f'<g id="a_sm">{SM_M}</g><g id="a_oh" style="opacity:0"><ellipse cx="0" cy="50" rx="11" ry="14" fill="#7A2E2A" {O}/>'
          '<path d="M-48,-26 L-18,-34 M48,-26 L18,-34" stroke="#2A1F1A" stroke-width="7" stroke-linecap="round"/></g>')
el = persona("b", 610, 330, "#B97A52", "#2A1F1A", "#4C8C6A", "hombre", s=.9)

farol = lambda i, x, y, c: f'''<g transform="translate({x},{y})"><g id="fa{i}" style="transform-box:view-box;transform-origin:{x}px {y-40}px">
 <line x1="0" y1="-40" x2="0" y2="0" stroke="#2A1F1A" stroke-width="4"/>
 <circle cx="0" cy="40" r="58" fill="url(#glow)"/>
 <ellipse cx="0" cy="40" rx="36" ry="44" fill="{c}" {O}/>
 <path d="M-20,4 Q-34,40 -20,80 M0,-4 L0,84 M20,4 Q34,40 20,80" fill="none" stroke="#2A1F1A" stroke-width="3" opacity=".45"/>
 <rect x="-16" y="-6" width="32" height="12" rx="3" fill="#2A1F1A"/><rect x="-14" y="78" width="28" height="10" rx="3" fill="#2A1F1A"/></g></g>'''

velitas = "".join(f'''<g transform="translate({x},768)"><rect x="-12" y="-44" width="24" height="44" rx="4" fill="#FFF6EA" {O}/>
 <g transform="translate(0,-50)">{llama(f"v{i}", .55)}</g></g>''' for i, x in enumerate([40, 130, 770, 860]))

stars = "".join(f'<text id="s{i}" x="{x}" y="{y}" font-size="{sz}" fill="#FFF3B0" text-anchor="middle">✦</text>'
                for i, (x, y, sz) in enumerate([(90, 70, 26), (230, 40, 18), (420, 90, 22), (560, 50, 16), (700, 110, 24), (840, 60, 20), (330, 170, 14), (780, 200, 16)]))

wind = "".join(f'<path id="wd{i}" d="M0,0 q60,-26 120,0 q40,18 70,-4" fill="none" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity="0"/>' for i in range(3))

SVG = f'''<defs><radialGradient id="glow"><stop offset="0" stop-color="#FFD66B" stop-opacity=".75"/><stop offset="1" stop-color="#FFD66B" stop-opacity="0"/></radialGradient>
 <radialGradient id="glowB"><stop offset="0" stop-color="#FFB347" stop-opacity=".9"/><stop offset="1" stop-color="#FFB347" stop-opacity="0"/></radialGradient></defs>
<rect x="0" y="0" width="900" height="836" fill="#22305A"/>
{stars}
<circle cx="140" cy="150" r="52" fill="#FFF3C4" {O}/><circle cx="160" cy="136" r="10" fill="#F2DFA0"/><circle cx="124" cy="170" r="7" fill="#F2DFA0"/>
<path d="M0,250 Q450,330 900,240" fill="none" stroke="#2A1F1A" stroke-width="4"/>
{farol(0, 250, 300, "#F28AA0")}{farol(1, 450, 318, "#FFD84D")}{farol(2, 650, 296, "#8FD3C8")}
<rect x="0" y="740" width="900" height="96" fill="#8C8F9E" {O}/><rect x="0" y="740" width="900" height="16" fill="#A9ACBA"/>
{velitas}
{el}
{ella}
<g id="bw"><path id="barm" d="M640,470 Q560,520 520,560" fill="none" stroke="#4C8C6A" stroke-width="46" stroke-linecap="round"/>
{vela("cb", "fb", 520, 560).replace("HAND", "#B97A52")}</g>
<g id="aw"><path d="M260,470 Q330,540 390,560" fill="none" stroke="#D9622B" stroke-width="46" stroke-linecap="round"/>
{vela("ca", "fa", 395, 560).replace("HAND", "#E3B48E")}</g>
<g id="smk"><path d="M395,436 q-16,-20 0,-40 q16,-20 0,-40" fill="none" stroke="#C9CCD6" stroke-width="8" stroke-linecap="round"/></g>
<g transform="translate(-60,430)">{wind}</g>
<g id="hrt" style="opacity:0;transform-box:fill-box;transform-origin:50% 100%">
 <circle cx="455" cy="400" r="120" fill="url(#glowB)"/>
 <path d="M455,445 c-50,-36 -86,-66 -86,-104 c0,-30 24,-50 50,-50 c18,0 30,10 36,24 c6,-14 18,-24 36,-24 c26,0 50,20 50,50 c0,38 -36,68 -86,104z" fill="#FF9A2E" stroke="#2A1F1A" stroke-width="5"/>
 <path d="M455,420 c-28,-22 -48,-40 -48,-62 c0,-16 12,-26 26,-26 c10,0 18,6 22,14 c4,-8 12,-14 22,-14 c14,0 26,10 26,26 c0,22 -20,40 -48,62z" fill="#FFE66B"/></g>
'''

JS = r"""
blink('b',t,1.2);
const fl=(id,k)=>T(id,`scaleY(${1+Math.sin(t*17+k)*.07}) scaleX(${1+Math.sin(t*11+k)*.05})`);
for(let i=0;i<4;i++)fl('v'+i,i*1.7);
for(let i=0;i<3;i++)T('fa'+i,`rotate(${Math.sin(t*1.6+i)*4}deg)`);
for(let i=0;i<8;i++)O('s'+i,.45+.55*Math.abs(Math.sin(t*1.3+i)));
// viento (0,6-1,4 s) que llega por la izquierda
for(let i=0;i<3;i++){const u=(t-0.55-i*.12)/.75;O('wd'+i,u>0&&u<1?Math.sin(u*Math.PI)*.85:0);T('wd'+i,`translate(${u*520}px,${i*42-30}px)`)}
// la vela de ella se apaga en 1,2 s
const off=ez((t-1.0)/.25), relit=ez((t-2.55)/.25);
const fa=(1-off)+relit*(off);
O('fa',t<1.25?1:relit);T('fa',`scaleY(${(t<1.25?(1-off*.8)*(1+Math.sin(t*30)*.2):relit*(1+Math.sin(t*17)*.07))}) skewX(${t<1.25?off*-30:0}deg)`);
const sm=t-1.2;O('smk',sm>0&&sm<1.6?(1-sm/1.6)*.9:0);T('smk',`translateY(${-Math.max(0,sm)*50}px)`);
// cara de "ay no"
const oh=t>1.25&&t<2.6;O('a_oh',oh?1:0);O('a_sm',oh?0:1);
T('a_eyes',`scaleY(${oh?1.25:(((t+.4)%3.3)<0.13?0.1:1)})`);
// él acerca su vela (1,7-2,5 s) y luego se quedan juntas
const go=ez((t-1.7)/.7), stay=ez((t-3.0)/.5);
$('cb').setAttribute('transform',`translate(${520-go*62+stay*18},${560-go*8+stay*8}) rotate(${-go*38+stay*30})`);
$('barm').setAttribute('d',`M640,470 Q${560-go*40+stay*14},520 ${520-go*62+stay*18},${560-go*8+stay*8}`);
fl('fb',3);
T('b_head',`rotate(${-go*6}deg)`);
// corazón de luz (3,0 s)
const h=ez((t-3.0)/.45),hb=h<1?Math.sin(h*Math.PI)*.25:0;O('hrt',h);T('hrt',`translateY(${-ez((t-3.5)/1.1)*235}px) scale(${(h*(1+hb)+Math.sin(t*3)*.03*h)*(1-.25*ez((t-3.5)/1.1))})`);
// ella recuesta la cabeza en el hombro de él (3,6 s)
const lean=ez((t-3.6)/.6);T('a',`translateX(${lean*45}px)`);T('a_head',`rotate(${lean*14}deg)`);T('aw',`translateX(${lean*30}px)`);T('b_head',`rotate(${-go*6+lean*4}deg)`);
T('a_eyes',`scaleY(${oh?1.25:(lean>0.9?0.15:(((t+.4)%3.3)<0.13?0.1:1))})`);
O('cta',ez((t-5.6)/.4));O('cta2',ez((t-6.0)/.4));
"""

f, n = frase_html(FRASE)
body = f"""<style>{HEADCSS}
.lbl{{position:absolute;top:150px;left:0;right:0;text-align:center;font:900 38px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.f{{position:absolute;top:220px;left:70px;right:70px;text-align:center;font:900 76px/1.1 Fr}}
.w{{display:inline-block;padding:0 8px}} .hl{{color:{AC};background:linear-gradient(transparent 62%,#FFFFFFAA 62%)}}
.stage{{position:absolute;left:40px;top:600px;width:1000px;height:930px;overflow:hidden;border-radius:44px;border:8px solid #2A1F1A}}
svg *{{transform-box:fill-box}}
#cta{{position:absolute;top:1580px;left:40px;right:40px;text-align:center;font:900 46px Nu;opacity:0}}
#cta2{{position:absolute;top:1660px;left:40px;right:40px;text-align:center;font:700 54px Cav;color:{AC};opacity:0}}
</style><div class="lbl">Para la pareja</div><div class="f">{f}</div>
<div class="stage"><svg width="984" height="914" viewBox="0 0 900 836">{SVG}</svg></div>
<div id="cta">Envíaselo a quien te prende la vela 🕯️💛</div>
<div id="cta2">Cada día una de estas · Sigue a @telomandoasi</div>"""
html = page(1080, 1920, BG, body, f"<script>{JS_BASE}const N={n};window.draw=function(t){{words(t,N,0.1);{JS}}};</script>")

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    asyncio.run(video(html, "reel.mp4", D, "romantic", pops=(1.2, 2.6, 3.0), stills=st))
