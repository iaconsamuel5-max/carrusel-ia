"""Reel 2026-12-09 · superación · "Te caíste. Bien. Ahora ya sabes dónde estaba el hueco." (Te lo mando así).
Patrón de 2026-12-07 vela.py (ej5.py) + ELLA de personajes.py. Uso: python hueco.py [t1 t2 t3]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from base import page
from render import video
from personajes import persona, JS_BASE, HEADCSS, O

D = 8.5
BG, AC = "linear-gradient(#FFF6EA,#FFE3D1)", "#E0662E"
FRASE = "Te caíste. Bien. Ahora ya sabes dónde estaba el *hueco*."
SKIN = "#C68B64"
ANG = -math.degrees(math.atan(370 / 700))  # inclinación de la loma

def frase_html(frase):
    out, on = [], False
    for i, wd in enumerate(frase.split()):
        if wd.startswith("*"): on = True
        out.append(f'<span class="w{" hl" if on else ""}" id="w{i}">{wd.replace("*","")}</span>')
        if wd.replace(".", "").replace("…", "").endswith("*"): on = False
    return "".join(out), len(frase.split())

# ELLA (colores de la guía) con casco amarillo y caras extra (ay / guiño)
ella = persona("a", 0, 0, SKIN, "#3A2418", "#E2574C", "mujer", s=1.0)
extra = (f'<path d="M-94,-14 Q-96,-122 0,-124 Q96,-122 94,-14 Z" fill="#FFD23F" {O}/>'
         f'<path d="M-40,-112 L-30,-60 M0,-124 L0,-66 M40,-112 L30,-60" stroke="#2A1F1A" stroke-width="5" opacity=".35"/>'
         f'<path d="M-104,-14 L104,-14" stroke="#2A1F1A" stroke-width="9" stroke-linecap="round"/>'
         f'<g id="a_x" style="opacity:0"><ellipse cx="-30" cy="6" rx="15" ry="17" fill="{SKIN}"/><ellipse cx="30" cy="6" rx="15" ry="17" fill="{SKIN}"/>'
         '<path d="M-42,-6 L-18,18 M-18,-6 L-42,18 M18,-6 L42,18 M42,-6 L18,18" stroke="#2A1F1A" stroke-width="6" stroke-linecap="round"/>'
         f'<ellipse cx="0" cy="50" rx="12" ry="9" fill="#7A2E2A" {O}/></g>'
         f'<g id="a_wk" style="opacity:0"><ellipse cx="30" cy="6" rx="15" ry="17" fill="{SKIN}"/>'
         '<path d="M16,10 Q30,-4 44,10" fill="none" stroke="#2A1F1A" stroke-width="7" stroke-linecap="round"/>'
         f'<path d="M-30,36 Q0,74 30,36 Z" fill="#7A2E2A" {O}/></g>')
ella = ella[:-len("</g></g></g>")] + extra + "</g></g></g>"

def wheel(wid, x):
    spokes = "".join(f'<line x1="0" y1="0" x2="{40*math.cos(k*math.pi/4):.1f}" y2="{40*math.sin(k*math.pi/4):.1f}" stroke="#2A1F1A" stroke-width="3"/>' for k in range(8))
    return (f'<g transform="translate({x},-48)"><circle r="46" fill="#ffffff55" stroke="#2A1F1A" stroke-width="11"/>'
            f'<g id="{wid}">{spokes}</g><circle r="7" fill="#2A1F1A"/></g>')

FR = 'stroke="#2FA4A0" stroke-width="11" stroke-linecap="round" fill="none"'
rider = f'''<g id="rider">
 <path id="legB" d="" stroke="#22344A" stroke-width="20" stroke-linecap="round" fill="none"/>
 {wheel("rw", -70)}{wheel("fw", 70)}
 <path d="M-70,-48 L-30,-118 L-5,-55 Z M-5,-55 L50,-122 L-30,-118 M50,-122 L70,-48" {FR}/>
 <ellipse cx="-32" cy="-124" rx="22" ry="8" fill="#2A1F1A"/>
 <path d="M50,-122 L44,-142 L64,-146" stroke="#2A1F1A" stroke-width="8" stroke-linecap="round" fill="none"/>
 <circle id="crank" cx="-5" cy="-55" r="10" fill="#2A1F1A"/>
 <g id="body"><g transform="translate(-20,-266) rotate(8) scale(.4)">{ella}</g></g>
 <path id="legF" d="" stroke="#34495E" stroke-width="20" stroke-linecap="round" fill="none"/>
 <circle id="shoeF" r="11" fill="#2A1F1A"/>
 <g id="armsD"><path d="M-8,-196 Q20,-170 52,-146" stroke="#E2574C" stroke-width="18" stroke-linecap="round" fill="none"/><circle cx="54" cy="-145" r="10" fill="{SKIN}" {O.replace('6"','4"')}/></g>
 <g id="armsU" style="opacity:0"><path d="M-38,-200 Q-60,-250 -56,-300" stroke="#E2574C" stroke-width="18" stroke-linecap="round" fill="none"/><circle cx="-56" cy="-306" r="11" fill="{SKIN}" {O.replace('6"','4"')}/>
  <path d="M4,-200 Q30,-250 30,-300" stroke="#E2574C" stroke-width="18" stroke-linecap="round" fill="none"/><circle cx="30" cy="-306" r="11" fill="{SKIN}" {O.replace('6"','4"')}/></g>
 <g id="stars" style="opacity:0"><g id="starsR">{"".join(f'<text x="{48*math.cos(k*2.09):.0f}" y="{18*math.sin(k*2.09):.0f}" font-size="34" fill="#FFD23F" stroke="#2A1F1A" stroke-width="2" text-anchor="middle">★</text>' for k in range(3))}</g></g>
</g>'''

clouds = "".join(f'<g id="cl{i}" transform="translate({x},{y})"><ellipse rx="70" ry="26" fill="#fff"/><ellipse cx="-30" cy="-16" rx="34" ry="26" fill="#fff"/><ellipse cx="22" cy="-22" rx="38" ry="30" fill="#fff"/></g>'
                 for i, (x, y) in enumerate([(160, 120), (520, 70), (820, 190)]))
dust = "".join(f'<circle id="du{i}" r="{14+i%3*5}" fill="#D9C29A" stroke="#2A1F1A" stroke-width="3" opacity="0"/>' for i in range(6))
conf = "".join(f'<rect id="cf{i}" x="-7" y="-12" width="14" height="24" rx="3" fill="{c}" opacity="0"/>'
               for i, c in enumerate(["#E2574C", "#FFD23F", "#2FA4A0", "#E0662E", "#7B6CF6", "#FFD23F", "#E2574C", "#2FA4A0", "#7B6CF6", "#E0662E", "#FFD23F", "#E2574C"]))

SVG = f'''<rect x="0" y="0" width="900" height="836" fill="#BFE6F7"/>
<g id="sun" transform="translate(770,120)"><g id="rays">{"".join(f'<line x1="0" y1="-70" x2="0" y2="-96" stroke="#FFB52E" stroke-width="10" stroke-linecap="round" transform="rotate({k*30})"/>' for k in range(12))}</g>
 <circle r="56" fill="#FFD23F" {O}/></g>
{clouds}
<path d="M-60,560 Q120,470 300,520 Q480,560 640,470 Q780,400 960,440 L960,836 L-60,836Z" fill="#A8D88F" opacity=".7"/>
<path d="M-60,800 L640,430 L960,430 L960,836 L-60,836 Z" fill="#7CC36E" {O}/>
<path d="M-60,800 L640,430 L960,430" stroke="#C9A97A" stroke-width="22" fill="none" stroke-linejoin="round"/>
<path d="M-60,800 L640,430 L960,430" stroke="#2A1F1A" stroke-width="5" fill="none" stroke-linejoin="round" transform="translate(0,-12)"/>
<g transform="translate(365,575) rotate({ANG:.2f})"><ellipse rx="54" ry="15" fill="#3B2A20" {O.replace('6"','4"')}/><ellipse cy="-3" rx="38" ry="7" fill="#1E1410"/></g>
<g id="sign" transform="translate(470,526) scale(.85)" style="opacity:0"><g id="signI" style="transform-box:fill-box;transform-origin:50% 100%">
 <line x1="0" y1="0" x2="0" y2="-120" stroke="#8B5A2B" stroke-width="10" stroke-linecap="round"/>
 <g transform="translate(0,-130) rotate(-6)"><rect x="-100" y="-40" width="200" height="70" rx="10" fill="#FFD23F" {O}/>
 <text y="12" text-anchor="middle" font-family="Cav" font-weight="700" font-size="46" fill="#2A1F1A">¡Ojo, hueco!</text></g></g></g>
<g transform="translate(820,430)"><line x1="0" y1="0" x2="0" y2="-150" stroke="#2A1F1A" stroke-width="8" stroke-linecap="round"/>
 <path id="flag" d="M0,-150 L90,-128 L0,-104 Z" fill="#E0662E" {O.replace('6"','4"')}/></g>
{dust}
<text id="pum" x="380" y="470" text-anchor="middle" font-family="Fr" font-weight="900" font-size="78" fill="#E2574C" stroke="#2A1F1A" stroke-width="4" style="opacity:0;transform-box:fill-box;transform-origin:center">¡PUM!</text>
<text id="hop" x="300" y="430" text-anchor="middle" font-family="Cav" font-weight="700" font-size="64" fill="#2A1F1A" style="opacity:0">¡hop!</text>
{rider}
{conf}
'''

JS = f"""
const ANG={ANG:.4f};
const gy=x=>x<640?800+(x+60)*(-370/700):430;
const angAt=x=>x<600?ANG:(x<680?ANG*(1-ez((x-600)/80)):0);
// posición en la loma
let x,fall=0,dy=0,hop=0;
if(t<0.95){{x=40+ez(t/0.95)*0+263*(t/0.95)}}
else if(t<1.9){{x=303;fall=ez((t-0.95)/0.32)*80;dy=ez((t-0.95)/0.2)*12}}
else if(t<2.35){{const u=ez((t-1.9)/0.45);x=303-u*113;fall=80*(1-u);dy=12*(1-u)}}
else if(t<3.45){{const u=(t-2.35)/1.1;x=190+u*(720-190);const h=(t-2.52)/0.38;if(h>0&&h<1)hop=Math.sin(h*Math.PI)}}
else{{x=720}}
const a=angAt(x);
$('rider').setAttribute('transform',`translate(${{x}},${{gy(x)+dy-hop*85}}) rotate(${{a-hop*10}}) translate(70,0) rotate(${{fall}}) translate(-70,0)`);
// ruedas y pedales
const dist=(t<0.95?x-40:(t<2.35?263:263+(x-190)));
T('rw',`rotate(${{dist*1.3}}deg)`);T('fw',`rotate(${{dist*1.3}}deg)`);
const th=dist*0.045,moving=(t<0.95)||(t>2.35&&t<3.45);
function leg(id,ph,shoe){{const px=-5+22*Math.cos(th+ph),py=-55+22*Math.sin(th+ph);const hx=-24,hy=-140;
 const mx=(hx+px)/2,my=(hy+py)/2;$(id).setAttribute('d',`M${{hx}},${{hy}} Q${{mx+34}},${{my-26}} ${{px}},${{py}}`);
 if(shoe){{$(shoe).setAttribute('cx',px+6);$(shoe).setAttribute('cy',py)}}}}
leg('legF',0,'shoeF');leg('legB',Math.PI,null);
// caras
const ay=t>1.05&&t<2.05, wk=t>2.5&&t<3.1;
O('a_x',ay?1:0);O('a_wk',wk?1:0);blink('a',t,.3);
O('stars',ay&&t>1.25?1:0);$('stars').setAttribute('transform','translate(-20,-330)');T('starsR',`rotate(${{t*400}}deg)`);
// brazos arriba al llegar
const up=t>3.45;O('armsU',up?1:0);O('armsD',up?0:1);
T('body',up?`translateY(${{-Math.abs(Math.sin(t*6))*6}}px)`:'');
// ¡PUM! y polvo
const p=(t-1.0)/0.7;O('pum',p>0&&p<1?Math.min(1,p*5)*(1-ez((p-.7)/.3)):0);T('pum',`scale(${{.6+ez(p*3)*.5}}) rotate(-8deg)`);
for(let i=0;i<6;i++){{const e=$('du'+i);const u=(t-1.02-(i%2)*.05)/.7, u2=(t-2.0-(i%2)*.05)/.6;const uu=(u>0&&u<1)?u:((u2>0&&u2<1)?u2:-1);
 const cx=(uu===u?395:330)+Math.cos(i*1.05)*uu*90,cy=(uu===u?560:610)-Math.abs(Math.sin(i*1.05))*uu*70;
 e.setAttribute('cx',cx);e.setAttribute('cy',cy);e.setAttribute('opacity',uu<0?0:(1-uu)*.9)}}
// letrero "¡Ojo, hueco!" que ella clava al pararse
const s=ez((t-2.05)/.25);O('sign',s);T('signI',`scaleY(${{s<1?s*1.15:1+Math.sin((t-2.3)*14)*.04*Math.max(0,1-(t-2.3)*2)}})`);
const hh=(t-2.55)/.5;O('hop',hh>0&&hh<1?Math.sin(hh*Math.PI):0);
// sol, nubes, bandera, confeti
T('rays',`rotate(${{t*20}}deg)`);for(let i=0;i<3;i++)T('cl'+i,`translateX(${{Math.sin(t*.5+i)*14}}px)`);
T('flag',`skewY(${{Math.sin(t*7)*6}}deg)`);
for(let i=0;i<12;i++){{const u=(t-3.5-i*.03)/1.6;const e=$('cf'+i);if(u<0){{e.setAttribute('opacity',0);continue}}
 const ang=-Math.PI/2+(i-5.5)*.22, v=260+(i%4)*40;const cx=720+Math.cos(ang)*v*u, cy=150+Math.sin(ang)*v*u+300*u*u;
 e.setAttribute('opacity',u<1?1:Math.max(0,2-u));e.setAttribute('transform',`translate(${{cx}},${{cy}}) rotate(${{t*300+i*40}})`)}}
O('cta',ez((t-5.0)/.4));O('cta2',ez((t-5.4)/.4));
"""

f, n = frase_html(FRASE)
body = f"""<style>{HEADCSS}
.lbl{{position:absolute;top:150px;left:0;right:0;text-align:center;font:900 38px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.f{{position:absolute;top:220px;left:70px;right:70px;text-align:center;font:900 80px/1.1 Fr}}
.w{{display:inline-block;padding:0 8px}} .hl{{color:{AC};background:linear-gradient(transparent 62%,#FFFFFFAA 62%)}}
.stage{{position:absolute;left:40px;top:600px;width:1000px;height:930px;overflow:hidden;border-radius:44px;border:8px solid #2A1F1A}}
#cta{{position:absolute;top:1580px;left:40px;right:40px;text-align:center;font:900 46px Nu;opacity:0}}
#cta2{{position:absolute;top:1660px;left:40px;right:40px;text-align:center;font:700 54px Cav;color:{AC};opacity:0}}
</style><div class="lbl">Para seguir subiendo</div><div class="f">{f}</div>
<div class="stage"><svg width="984" height="914" viewBox="0 0 900 836">{SVG}</svg></div>
<div id="cta">Envíaselo a quien se cayó esta semana 💪</div>
<div id="cta2">Cada día una de estas · Sigue a @telomandoasi</div>"""
html = page(1080, 1920, BG, body, f"<script>{JS_BASE}const N={n};window.draw=function(t){{words(t,N,0.1);{JS}}};</script>")

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    asyncio.run(video(html, "reel.mp4", D, "corporate", pops=(1.0, 2.1, 2.6, 3.5), stills=st))
