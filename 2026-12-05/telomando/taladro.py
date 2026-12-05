"""Reel 2026-12-05 · humor · "Sábado: 'hoy sí duermo hasta tarde'… 7:00 a. m.: el vecino estrena taladro." (Te lo mando así).
Opción 3 elegida por Samuel. Patrón de ej2.py / billete.py + personaje ÉL de personajes.py.
Uso: python taladro.py [t1 t2 t3]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from base import page
from render import video
from personajes import persona, JS_BASE, HEADCSS, O

D = 10.5
BG, AC = "#BFE3E0", "#1F7A72"
FRASE = "Sábado: “hoy sí *duermo* hasta tarde”… 7:00 a. m.: el vecino estrena *taladro*."

def frase_html(frase):
    out, on, ws = [], False, frase.split(" ")
    for i, wd in enumerate(ws):
        if wd.startswith("*"): on = True
        out.append(f'<span class="w{" hl" if on else ""}" id="w{i}">{wd.replace("*","")}</span>')
        if wd.replace(".", "").replace("…", "").endswith("*"): on = False
    return "".join(out), len(ws)

SMILE_H = '<path d="M-20,44 Q0,58 20,44" fill="none" stroke="#2A1F1A" stroke-width="6" stroke-linecap="round"/>'
PX, PY, S = 480, 610, .85
el = persona("e", PX, PY - 300 * S, "#8D5A3B", "#1E1E1E", "#2F5D8A", "hombre", s=S)
extra = (f'<g id="e_mf" style="opacity:0"><path d="M-18,48 L18,46" fill="none" stroke="#2A1F1A" stroke-width="6" stroke-linecap="round"/></g>'
         f'<ellipse id="e_mo" cx="0" cy="50" rx="15" ry="20" fill="#7A2E2A" {O} style="opacity:0"/>'
         f'<g id="e_lids" style="opacity:0"><path d="M-44,0 L-16,0 M16,0 L44,0" stroke="#2A1F1A" stroke-width="7" stroke-linecap="round"/></g>'
         f'<g id="e_spk" style="opacity:0"><path d="M-60,-92 L-74,-146 M-20,-104 L-22,-162 M20,-104 L26,-160 M60,-92 L80,-142" stroke="#1E1E1E" stroke-width="12" stroke-linecap="round"/></g>'
         f'<g id="e_mask"><rect x="-94" y="-22" width="188" height="50" rx="24" fill="#6C4AB6" {O}/>'
         f'<text x="0" y="16" text-anchor="middle" font-family="Cav" font-weight="700" font-size="34" fill="#fff">z z z</text></g>')
el = el.replace(SMILE_H, f'<g id="e_ms">{SMILE_H}</g>')
el = el[:-len("</g></g></g>")] + extra + "</g></g></g>"

dust = "".join(f'<circle id="d{i}" cx="800" cy="300" r="{7+i%3*3}" fill="#BBA88E"/>' for i in range(8))
scene = f'''<g id="room">
 <rect x="-40" y="-40" width="980" height="920" fill="#F4EBDD"/>
 <rect x="-40" y="700" width="980" height="180" fill="#C9A27A"/>
 <!-- ventana: noche -> día -->
 <rect x="50" y="50" width="230" height="230" rx="16" fill="#2B3A67" {O}/>
 <rect id="day" x="50" y="50" width="230" height="230" rx="16" fill="#9FD7F5" style="opacity:0"/>
 <circle id="moon" cx="210" cy="120" r="34" fill="#FFF3B0"/>
 <circle id="sun" cx="120" cy="130" r="40" fill="#FFD84D" style="opacity:0"/>
 <rect x="50" y="50" width="230" height="230" rx="16" fill="none" {O}/><path d="M165,50 L165,280 M50,165 L280,165" {O}/>
 <!-- cuadro en la pared -->
 <g id="cuadro" style="transform-origin:50% 0%"><path d="M450,6 L400,40 M450,6 L500,40" stroke="#2A1F1A" stroke-width="4"/>
  <rect x="375" y="38" width="150" height="104" rx="6" fill="#FFF" {O}/><path d="M392,126 L432,68 L462,106 L482,82 L510,126 Z" fill="#8FC79A" stroke="#2A1F1A" stroke-width="4"/>
  <circle cx="490" cy="60" r="11" fill="#FFD84D"/></g>
 <!-- letrero -->
 <g id="sign" style="transform-origin:50% 0%"><circle cx="170" cy="330" r="7" fill="#2A1F1A"/><path d="M170,330 L120,372 M170,330 L220,372" stroke="#2A1F1A" stroke-width="4"/>
  <rect x="90" y="370" width="160" height="78" rx="12" fill="#FFD84D" {O}/>
  <text x="170" y="402" text-anchor="middle" font-family="Cav" font-weight="700" font-size="32" fill="#2A1F1A">No</text>
  <text x="170" y="434" text-anchor="middle" font-family="Cav" font-weight="700" font-size="32" fill="#2A1F1A">molestar</text></g>
 <!-- reloj -->
 <g id="clkg" style="transform-origin:50% 50%"><rect x="560" y="300" width="190" height="90" rx="16" fill="#2A1F1A"/>
  <text id="clk" x="655" y="364" text-anchor="middle" font-family="Nu" font-weight="900" font-size="54" fill="#7CE0A3">6:59</text></g>
 <!-- broca del taladro (sale de la pared de la derecha) -->
 <g id="bit"><path d="M820,282 L700,300 L820,318 Z" fill="#B8C0C8" {O}/>
  <g id="spir"><path d="M800,286 L788,314 M776,290 L764,312 M752,293 L742,308 M730,296 L722,305" stroke="#6E7780" stroke-width="5" stroke-linecap="round"/></g></g>
 <path id="crk" d="M820,300 L790,262 L800,236 L772,206 M820,300 L788,338 L798,368 L770,396" fill="none" stroke="#5A4A3A" stroke-width="5" stroke-linecap="round" stroke-dasharray="260" stroke-dashoffset="260"/>
 {dust}
 <rect x="820" y="-40" width="120" height="740" fill="#E3D3BC" stroke="#2A1F1A" stroke-width="6"/>
 <text id="rr" x="640" y="240" text-anchor="middle" font-family="Fr" font-weight="900" font-size="66" fill="#E2574C" style="opacity:0">RRRRR!</text>
 <!-- cama -->
 <rect x="90" y="440" width="44" height="280" rx="12" fill="#9B6A43" {O}/>
 <ellipse id="pil1" cx="235" cy="585" rx="95" ry="38" fill="#FFFFFF" {O}/>
 <g id="lie" style="transform-box:view-box;transform-origin:{PX}px {PY}px">{el}</g>
 <g id="cup" style="opacity:0"><path d="M540,520 L616,520 L610,600 Q538,612 506,600 Z" fill="#FFFFFF" {O}/>
  <path d="M614,540 Q644,545 636,575 Q630,590 610,585" fill="none" {O}/><rect x="546" y="526" width="64" height="16" fill="#6B3B22"/>
  <circle cx="552" cy="582" r="22" fill="#8D5A3B" {O}/>
  <g id="stm"><path d="M560,500 q-12,-18 0,-36 q12,-18 0,-36 M592,500 q-12,-18 0,-36 q12,-18 0,-36" fill="none" stroke="#9AA5B1" stroke-width="7" stroke-linecap="round"/></g></g>
 <path id="blk" style="transform-origin:50% 100%" d="M250,660 Q240,560 300,500 Q360,450 470,462 Q600,470 700,500 Q780,520 800,560 L800,690 L250,690 Z" fill="#F2B33D" {O}/>
 <path id="blkp" d="M330,560 L760,560 M300,620 L790,620" stroke="#E2574C" stroke-width="10" stroke-linecap="round" opacity=".6"/>
 <rect x="120" y="645" width="690" height="115" rx="12" fill="#9B6A43" {O}/>
 <rect x="130" y="755" width="30" height="35" fill="#7A5232"/><rect x="770" y="755" width="30" height="35" fill="#7A5232"/>
 <ellipse id="pil2" cx="235" cy="585" rx="95" ry="38" fill="#FFFFFF" {O} style="opacity:0"/>
 <g id="zz" font-family="Cav" font-weight="700" fill="#1F7A72">
  <text id="z0" x="250" y="470" font-size="54">z</text><text id="z1" x="250" y="470" font-size="64">z</text><text id="z2" x="250" y="470" font-size="76">Z</text></g>
 <g id="bub2" style="opacity:0"><rect x="560" y="120" width="300" height="110" rx="55" fill="#fff" {O}/>
  <path d="M600,226 L580,268 L640,228" fill="#fff" {O}/>
  <text x="710" y="192" text-anchor="middle" font-family="Cav" font-weight="700" font-size="58" fill="#2A1F1A">Ni modo… ☕</text></g>
</g>'''

JS = r"""
const drill=t>3.0&&t<10.4, strong=t>3.0&&t<6.3;
// sacudida de toda la pieza
const sh=strong?6:(drill?2:0);T('room',`translate(${Math.sin(t*93)*sh}px,${Math.cos(t*71)*sh}px)`);
// noche -> día y reloj 7:00
const dd=ez((t-2.6)/.3);O('day',dd);O('sun',dd);O('moon',1-dd);
const c=document.getElementById('clk');c.textContent=t<2.7?'6:59':'7:00';c.setAttribute('fill',t<2.7?'#7CE0A3':'#FF6B5E');
const cp=t>2.7&&t<3.1?1+Math.sin((t-2.7)/.4*Math.PI)*.25:1;T('clkg',`scale(${cp})`);
// zzz mientras duerme
for(let i=0;i<3;i++){const p=((t+i*.8)%2.4)/2.4,z=$('z'+i);const on=t<2.7?1:0;z.style.opacity=on*Math.sin(p*Math.PI);
 z.setAttribute('x',280+p*90+i*10);z.setAttribute('y',480-p*170)}
// broca: entra y gira
const bi=ez((t-3.0)/.35);T('bit',`translateX(${(1-bi)*130}px)`);T('spir',`translateX(${-((t*240)%24)}px)`);O('spir',drill?1:0);
const ck=document.getElementById('crk');ck.style.strokeDashoffset=260*(1-ez((t-3.3)/1.2));
for(let i=0;i<8;i++){const p=((t*1.6+i*.13)%1),d=$('d'+i);d.style.opacity=drill?(1-p)*(strong?1:.5):0;
 d.setAttribute('cx',800-p*(60+i*14));d.setAttribute('cy',300+(i%2?1:-1)*p*(30+i*9)+p*p*90)}
const rr=$('rr');rr.style.opacity=strong?1:0;
T('rr',`rotate(${Math.sin(t*40)*4}deg)`);
// cuadro y letrero se tuercen
const sw=t>3.0?Math.min(1,(t-3.0)/1.5):0;T('cuadro',`rotate(${sw*14+(strong?Math.sin(t*30)*4:0)}deg)`);
T('sign',`rotate(${t>3.0?Math.sin((t-3)*7)*22*Math.exp(-(t-3)*.5):0}deg)`);
// él: acostado -> se sienta del susto
const up=ez((t-3.15)/.35);T('lie',`rotate(${-80*(1-up)}deg)`);
T('blk',`scaleY(${1-up*.45})`);O('blkp',1-up);
const shock=t>3.2&&t<4.7;T('e_mask',`translateY(${-ez((t-3.2)/.2)*64}px)`);
O('e_spk',shock?1:0);T('e_eyes',`scale(${shock?1.6:1})`);
// almohada en la cabeza 4.7-6.2
const pi=ez((t-4.7)/.35),po=ez((t-6.2)/.35),pw=pi*(1-po);
O('pil2',pi>0&&po<1?1:0);O('pil1',pw>.5?0:1);
T('pil2',`translate(${pw*245}px,${-pw*285}px) rotate(${pw*-8}deg) scale(${1+pw*.15},${1+pw*.5})`);
// final: tinto y "ni modo"
const fin=t>6.4;O('cup',ez((t-6.4)/.35));T('stm',`translateY(${-((t*30)%20)}px)`);
O('e_ms',!shock&&!fin?1:0);O('e_mo',shock?1:0);O('e_mf',fin?1:0);O('e_lids',fin?1:0);
if(fin)T('e_eyes',`translateY(4px) scaleY(.45)`);else if(!shock)blink('e',t,.3);
if(t<3.15)T('e_eyes','scaleY(.1)');
T('e_head',`rotate(${fin?-4+Math.sin(t*1.5)*1.5:0}deg)`);
const bb=ez((t-6.9)/.4);O('bub2',bb);T('bub2',`translateY(${(1-bb)*24}px)`);
O('cta',ez((t-8.0)/.4));
"""

f, n = frase_html(FRASE)
body = f"""<style>{HEADCSS}
.lbl{{position:absolute;top:150px;left:0;right:0;text-align:center;font:900 38px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.f{{position:absolute;top:220px;left:60px;right:60px;text-align:center;font:900 76px/1.1 Fr}}
.w{{display:inline-block;padding:0 8px}} .hl{{color:{AC};background:linear-gradient(transparent 62%,#FFFFFFAA 62%)}}
.stage{{position:absolute;left:0;top:620px;width:1080px;height:1004px;overflow:hidden}}
svg *{{transform-box:fill-box}}
#cta{{position:absolute;top:1700px;left:40px;right:40px;text-align:center;font:900 42px Nu;opacity:0}}
</style><div class="lbl">Humor de sábado</div><div class="f">{f}</div>
<div class="stage"><svg width="1080" height="1004" viewBox="0 0 900 836">{scene}</svg></div>
<div id="cta">Envíaselo a tu compañero de apartamento 😴</div>"""
html = page(1080, 1920, BG, body, f"<script>{JS_BASE}const N={n};window.draw=function(t){{words(t,N,0.1);{JS}}};</script>")

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=(2.7, 3.05, 6.9), stills=st))
