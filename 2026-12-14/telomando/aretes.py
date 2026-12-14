"""Reel 2026-12-14 · reel frase (ellas) · "Hay días en que nadie le dice que está linda… y ella igual se pone los aretes y sale."
(Te lo mando así). Patrón de ej5.py / 2026-12-12 visita.py + ELLA de personajes.py.
Uso: python aretes.py [t1 t2 t3]  (con tiempos = solo cuadros fijos chk_N.jpg)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from base import page
from render import video
from personajes import persona, JS_BASE, HEADCSS, O

D = 8.5
BG, AC = "#F9D9D3", "#D6453B"
FRASE = "Hay días en que nadie le dice que está linda… y ella igual se pone los *aretes* y sale."

def frase_html(frase):
    out = []
    for i, wd in enumerate(frase.split()):
        hl = "*" in wd
        out.append(f'<span class="w{" hl" if hl else ""}" id="w{i}">{wd.replace("*","")}</span>')
    return "".join(out), len(frase.split())

SMILE = '<path d="M-22,40 Q0,60 22,40" fill="none" ' + O + '/>'
def ella_con_aretes(pid, s=1.0):
    p = persona(pid, 0, 0, "#C68B64", "#3A2418", "#E2574C", "mujer", s=s)
    p = p.replace(SMILE, f'<g id="{pid}_smile" opacity="0">{SMILE}</g>'
                         f'<g id="{pid}_sad"><path d="M-18,52 Q0,38 18,52" fill="none" {O}/></g>', 1)
    ar = (f'<g id="{pid}_ar" opacity="0">'
          f'<g id="{pid}_arL"><path d="M-92,40 L-92,58" stroke="#E0A100" stroke-width="5"/>'
          f'<circle cx="-92" cy="74" r="17" fill="#E2242B" stroke="#2A1F1A" stroke-width="5"/>'
          f'<circle cx="-97" cy="68" r="5" fill="#fff" opacity=".8"/></g>'
          f'<g id="{pid}_arR"><path d="M92,40 L92,58" stroke="#E0A100" stroke-width="5"/>'
          f'<circle cx="92" cy="74" r="17" fill="#E2242B" stroke="#2A1F1A" stroke-width="5"/>'
          f'<circle cx="87" cy="68" r="5" fill="#fff" opacity=".8"/></g></g>')
    return p[:-len("</g></g></g>")] + ar + "</g></g></g>"

ella = ella_con_aretes("a")
espejo = ella_con_aretes("m")
RAIN = "".join(f'<line class="rd" x1="{x}" y1="0" x2="{x-6}" y2="26" stroke="#6F8FB8" stroke-width="7" stroke-linecap="round"/>'
               for x in (40, 75, 110, 145, 180))
SPK = [(10, 420), (300, 400), (0, 570), (320, 570), (140, 300)]
spk = "".join(f'<div class="sp" id="sp{i}" style="left:{x}px;top:{y}px">✨</div>' for i, (x, y) in enumerate(SPK))

f, n = frase_html(FRASE)
body = f"""<style>{HEADCSS}
.lbl{{position:absolute;top:150px;left:0;right:0;text-align:center;font:900 38px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.f{{position:absolute;top:215px;left:60px;right:60px;text-align:center;font:900 64px/1.08 Fr}}
.w{{display:inline-block;padding:0 7px}} .hl{{color:{AC};background:linear-gradient(transparent 62%,#FFD84D 62%)}}
.stage{{position:absolute;left:40px;top:580px;width:1000px;height:910px;overflow:hidden;border-radius:44px;border:8px solid #2A1F1A;background:#FFF1EA}}
#wall{{position:absolute;inset:0;background:repeating-linear-gradient(90deg,#FFF1EA 0 60px,#FBE3DA 60px 120px)}}
.floor{{position:absolute;left:0;right:0;top:770px;bottom:0;background:#D9A98A;border-top:6px solid #2A1F1A}}
.mirror{{position:absolute;left:40px;top:150px;width:250px;height:360px;border-radius:50%;border:12px solid #C98B55;
  background:linear-gradient(160deg,#E8F4FA,#BFDCEB);overflow:hidden;box-shadow:0 0 0 6px #2A1F1A}}
.mirror svg{{position:absolute;left:0;top:0}}
.shine{{position:absolute;left:40px;top:40px;width:30px;height:120px;border-radius:20px;background:#ffffffaa;transform:rotate(25deg)}}
.table{{position:absolute;left:30px;top:560px;width:280px;height:40px;background:#C98B55;border:6px solid #2A1F1A;border-radius:10px}}
.table2{{position:absolute;left:60px;top:600px;width:220px;height:170px;background:#B97A48;border:6px solid #2A1F1A;border-top:none}}
#box{{position:absolute;left:120px;top:500px;font-size:70px}}
.door{{position:absolute;left:690px;top:150px;width:270px;height:626px;border:10px solid #8A5A34;border-bottom:none;
  background:linear-gradient(#9FD8FF,#FFF3B0);overflow:hidden}}
.door .sunout{{position:absolute;left:70px;top:40px;font-size:110px}}
.door .grass{{position:absolute;left:0;right:0;bottom:0;height:120px;background:#8CCB6E;border-top:5px solid #2A1F1A}}
#panel{{position:absolute;left:0;top:0;width:100%;height:100%;background:#C98B55;border:6px solid #2A1F1A;transform-origin:100% 50%;z-index:3}}
#panel .kn{{position:absolute;left:24px;top:330px;width:34px;height:34px;border-radius:50%;background:#FFD84D;border:5px solid #2A1F1A}}
#panel .pp{{position:absolute;left:40px;right:40px;top:60px;height:200px;border:5px solid #2A1F1A;border-radius:10px}}
#panel .pp2{{position:absolute;left:40px;right:40px;top:300px;height:240px;border:5px solid #2A1F1A;border-radius:10px}}
#light{{position:absolute;left:560px;top:150px;width:420px;height:760px;background:radial-gradient(ellipse at 75% 40%,#FFF3B0cc,#FFF3B000 70%);opacity:0;z-index:2}}
#who{{position:absolute;left:300px;top:0;z-index:4}}
#ella{{position:absolute;left:0;top:0}}
#sky{{position:absolute;left:60px;top:170px;width:240px;height:200px}}
#cloud{{position:absolute;left:0;top:0}}
#sun{{position:absolute;left:55px;top:0;font-size:130px;opacity:0}}
.sp{{position:absolute;font-size:70px;opacity:0;z-index:6}}
#cta{{position:absolute;top:1550px;left:30px;right:30px;text-align:center;font:900 42px Nu;opacity:0}}
#cta2{{position:absolute;top:1630px;left:40px;right:40px;text-align:center;font:700 54px Cav;color:{AC};opacity:0}}
</style><div class="lbl">Para ellas</div><div class="f">{f}</div>
<div class="stage">
 <div id="wall"></div><div class="floor"></div>
 <div class="mirror"><svg width="250" height="360" viewBox="0 0 250 360"><g transform="translate(125,200) scale(-0.95,0.95)">{espejo}</g></svg><div class="shine"></div></div>
 <div class="table"></div><div class="table2"></div><div id="box">💍</div>
 <div class="door"><div class="sunout">☀️</div><div class="grass"></div><div id="panel"><div class="pp"></div><div class="pp2"></div><div class="kn"></div></div></div>
 <div id="light"></div>
 <div id="who">
  <svg id="ella" width="380" height="920" viewBox="0 0 380 920"><g transform="translate(180,478) scale(.85)">{ella}</g></svg>
  <div id="sky"><svg id="cloud" width="240" height="190" viewBox="0 0 240 190">
    <path d="M40,110 Q10,110 14,80 Q18,52 50,58 Q58,20 100,24 Q138,10 160,46 Q206,40 210,80 Q230,112 196,116 Z" fill="#9AA3AE" {O}/>
    <g id="rain" transform="translate(0,120)">{RAIN}</g></svg><div id="sun">☀️</div></div>
  {spk}
 </div>
</div>
<div id="cta">Mándaselo a esa amiga que lo necesita hoy 💛</div>
<div id="cta2">Cada día una de estas · Sigue a @telomandoasi</div>"""

JS = r"""
// nube gris que llueve (0-2,4) → se vuelve sol (2,4-2,9)
const rp=(t*90)%40;document.querySelectorAll('.rd').forEach((e,i)=>e.setAttribute('transform',`translate(0,${(rp+i*8)%40})`));
const g=ez((t-2.4)/.45);O('cloud',1-g);T('cloud',`scale(${1-0.5*g})`);
O('sun',g);T('sun',`scale(${0.4+0.6*g}) rotate(${t*40}deg)`);
// aretes: aparecen con rebote a 1,4 s (ella y su reflejo)
const a=cl((t-1.35)/.35),bo=a<1?(1+Math.sin(a*Math.PI)*0.6):1;
for(const p of ['a','m']){O(p+'_ar',a);
 const sw=t>1.7?Math.sin(t*5)*8:0;
 for(const s of ['L','R']){const e=$(p+'_ar'+s);if(e){e.style.transformBox='fill-box';e.style.transformOrigin='50% 0%';e.style.transform=`scale(${bo}) rotate(${sw}deg)`}}
 // de triste a sonrisa (2,3 s)
 const sm=ez((t-2.25)/.3);O(p+'_smile',sm);O(p+'_sad',1-sm);
 blink(p,t,p=='a'?.3:.3)}
O('box',1-ez((t-1.3)/.2));
// cabeza: baja (triste), luego sube orgullosa
const hd=t<2.2?6:(t<2.6?6-14*ez((t-2.2)/.4):-8+Math.sin(t*3)*2);T('a_head',`rotate(${hd}deg)`);
// destellos en los aretes
for(let i=0;i<5;i++){const u=(t-1.5-i*0.12)/0.8;O('sp'+i,u>0&&u<1?Math.sin(u*Math.PI):(t>3.9?0.5+0.5*Math.sin(t*4+i):0));T('sp'+i,`scale(${0.6+0.5*cl(u)})`)}
// la puerta se abre (2,9) y ella sale caminando segura (3,0-3,9)
const op=ez((t-2.85)/.35);T('panel',`scaleX(${1-0.88*op})`);O('light',op);
const w=ez((t-3.0)/.9),bob=(t>3&&t<3.9)?-Math.abs(Math.sin((t-3)*14))*16:0;
$('who').style.transform=`translate(${w*320}px,${bob}px)`;
O('cta',ez((t-4.6)/.4));O('cta2',ez((t-5.0)/.4));
"""
html = page(1080, 1920, BG, body, f"<script>{JS_BASE}const N={n};window.draw=function(t){{words(t,N,0.1);{JS}}};</script>")

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    asyncio.run(video(html, "reel.mp4", D, "romantic", pops=(0.1, 1.4, 1.55, 2.45, 2.9, 3.9), stills=st))
