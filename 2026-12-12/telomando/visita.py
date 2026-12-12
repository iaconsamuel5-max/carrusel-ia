"""Reel 2026-12-12 · humor · "Avisan que llega visita en 10 minutos: mi mamá deja la casa de revista… y todo el desorden termina en mi cuarto."
(Te lo mando así). Patrón de ej2.py / 2026-12-11 novena.py + ELLA y ÉL de personajes.py.
Uso: python visita.py [t1 t2 t3]  (con tiempos = solo cuadros fijos chk_N.jpg)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from base import page
from render import video
from personajes import persona, JS_BASE, HEADCSS, O

D = 8.0
BG, AC = "#BFE3E0", "#D6453B"
FRASE = "Avisan que llega *visita* en 10 minutos: mi mamá deja la casa de revista… y todo el desorden termina en mi cuarto."

def frase_html(frase):
    out = []
    for i, wd in enumerate(frase.split()):
        hl = "*" in wd
        out.append(f'<span class="w{" hl" if hl else ""}" id="w{i}">{wd.replace("*","")}</span>')
    return "".join(out), len(frase.split())

# MAMÁ (ELLA) con delantal
ella = persona("a", 0, 0, "#C68B64", "#3A2418", "#E2574C", "mujer", s=1.0)
apron = (f'<path d="M-62,175 L62,175 L80,335 L-80,335 Z" fill="#FFD84D" {O}/>'
         f'<path d="M-62,175 Q0,120 62,175" fill="none" {O}/>'
         f'<rect x="-30" y="235" width="60" height="40" rx="6" fill="#fff" {O}/>')
ella = ella.replace('<g id="a_head">', apron + '<g id="a_head">', 1)

# ÉL (el hijo) con ojos grandes de susto
el = persona("b", 0, 0, "#8D5A3B", "#1E1E1E", "#2F5D8A", "hombre", s=1.0, mouth="flat")
big = ('<g id="b_big"><circle cx="-30" cy="4" r="22" fill="#fff" stroke="#2A1F1A" stroke-width="5"/>'
       '<circle cx="30" cy="4" r="22" fill="#fff" stroke="#2A1F1A" stroke-width="5"/>'
       '<circle cx="-30" cy="6" r="8" fill="#2A1F1A"/><circle cx="30" cy="6" r="8" fill="#2A1F1A"/>'
       '<ellipse cx="0" cy="50" rx="14" ry="18" fill="#2A1F1A"/></g>')
el = el[:-len("</g></g></g>")] + big + "</g></g></g>"

ITEMS = [("👕", 300, 690), ("🧦", 430, 790), ("🍽️", 350, 560), ("👟", 530, 760), ("🧸", 470, 640),
         ("📚", 300, 800), ("🥤", 540, 560), ("🐕", 420, 700)]
items = "".join(f'<div class="it" id="it{i}" style="left:{x}px;top:{y}px">{e}</div>' for i, (e, x, y) in enumerate(ITEMS))
SPK = [(330, 300), (480, 420), (260, 520), (560, 700), (380, 760), (150, 300), (500, 250)]
spk = "".join(f'<div class="sp" id="sp{i}" style="left:{x}px;top:{y}px">✨</div>' for i, (x, y) in enumerate(SPK))
PILE = [("👕", 10, 430), ("🧦", 200, 420), ("👟", 40, 520), ("🍽️", 190, 520), ("🧸", 110, 560), ("📚", 0, 610),
        ("🥤", 220, 610), ("👖", 120, 460), ("🎒", 20, 360), ("🧺", 210, 340)]
pile = "".join(f'<div class="pi" style="left:{x}px;top:{y}px">{e}</div>' for e, x, y in PILE)

f, n = frase_html(FRASE)
body = f"""<style>{HEADCSS}
.lbl{{position:absolute;top:150px;left:0;right:0;text-align:center;font:900 38px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.f{{position:absolute;top:215px;left:60px;right:60px;text-align:center;font:900 62px/1.08 Fr}}
.w{{display:inline-block;padding:0 7px}} .hl{{color:{AC};background:linear-gradient(transparent 62%,#FFD84D 62%)}}
.stage{{position:absolute;left:40px;top:580px;width:1000px;height:910px;overflow:hidden;border-radius:44px;border:8px solid #2A1F1A;background:#FFF1D6}}
.floor{{position:absolute;left:0;right:0;top:770px;bottom:0;background:#E8C79A;border-top:6px solid #2A1F1A}}
#ella{{position:absolute;left:0;top:0}}
.clk{{position:absolute;left:300px;top:40px;width:260px;height:120px;border-radius:24px;background:#2A1F1A;color:#7CFF8A;
  font:900 74px/120px Nu;text-align:center;border:6px solid #2A1F1A}}
#clk.red{{color:#FF5A4D}}
.door{{position:absolute;left:620px;top:150px;width:330px;height:626px;border:10px solid #8A5A34;border-bottom:none;background:#5B4636;overflow:hidden}}
#panel{{position:absolute;left:0;top:0;width:100%;height:100%;background:#C98B55;border:6px solid #2A1F1A;transform-origin:100% 50%;z-index:3}}
#panel .pl{{position:absolute;left:40px;right:40px;top:90px;padding:10px 0;background:#FFF6E0;border:5px solid #2A1F1A;border-radius:12px;
  text-align:center;font:700 52px Cav}}
#panel .kn{{position:absolute;left:30px;top:330px;width:34px;height:34px;border-radius:50%;background:#FFD84D;border:5px solid #2A1F1A}}
#inside{{position:absolute;left:0;top:0;width:310px;height:626px}}
.pi{{position:absolute;font-size:96px}}
#dog2{{position:absolute;left:100px;top:150px;font-size:110px}}
.it{{position:absolute;font-size:96px;z-index:4}}
.sp{{position:absolute;font-size:80px;opacity:0;z-index:5}}
#bub{{position:absolute;left:30px;top:190px;background:#fff;border:6px solid #2A1F1A;border-radius:30px;padding:14px 22px;font:900 44px Nu;opacity:0;z-index:6}}
#phone{{position:absolute;left:220px;top:380px;font-size:80px;z-index:6}}
#broom{{position:absolute;left:285px;top:480px;font-size:120px;opacity:0;z-index:6;transform-origin:50% 90%}}
#ding{{position:absolute;left:0;right:360px;top:200px;text-align:center;font:900 76px Nu;color:{AC};opacity:0;z-index:7;-webkit-text-stroke:3px #2A1F1A}}
#lines{{position:absolute;left:0;top:300px;opacity:0;z-index:2}}
#cta{{position:absolute;top:1550px;left:40px;right:40px;text-align:center;font:900 46px Nu;opacity:0}}
#cta2{{position:absolute;top:1630px;left:40px;right:40px;text-align:center;font:700 54px Cav;color:{AC};opacity:0}}
</style><div class="lbl">Diciembre en casa</div><div class="f">{f}</div>
<div class="stage">
 <div class="floor"></div>
 <div class="clk"><span id="clk">10:00</span></div>
 <div class="door"><div id="inside">{pile}
   <svg width="310" height="626" viewBox="0 0 310 626" style="position:absolute;left:0;top:0"><g transform="translate(155,330) scale(.72)">{el}</g></svg>
   <div class="pi" style="left:-10px;top:470px">🧥</div><div class="pi" style="left:200px;top:470px">🍳</div>
   <div class="pi" style="left:90px;top:520px">👕</div>
   <div id="dog2">🐕</div></div>
  <div id="panel"><div class="pl">Mi cuarto</div><div class="kn"></div></div></div>
 <svg id="lines" width="330" height="400"><g stroke="#2A1F1A" stroke-width="7" stroke-linecap="round">
   <path d="M20,60 L90,60"/><path d="M0,150 L80,150"/><path d="M20,240 L100,240"/></g></svg>
 <svg id="ella" width="380" height="920" viewBox="0 0 380 920"><g transform="translate(180,478) scale(.85)">{ella}</g></svg>
 <div id="phone">📱</div><div id="broom">🧹</div>
 <div id="bub">¡Viene la tía! 😱</div>
 {items}{spk}
 <div id="ding">🔔 ¡DIN DON!</div>
</div>
<div id="cta">Envíaselo a tu mamá o a tu hermano 🧹</div>
<div id="cta2">Cada día una de estas · Sigue a @telomandoasi</div>"""

JS = r"""
// reloj: 10:00 → 0:00 entre 0,5 y 2,5 s
const rem=Math.max(0,600*(1-cl((t-0.5)/2.0)));const mm=Math.floor(rem/60),ss=Math.floor(rem%60);
$('clk').textContent=mm+':'+String(ss).padStart(2,'0');$('clk').className=rem<120?'red':'';
// mamá: teléfono y globo (0-0,7), luego limpieza a toda velocidad
O('bub',t<0.75?ez((t-0.05)/.15):1-ez((t-0.75)/.15));T('bub',`scale(${0.8+0.2*ez((t-0.05)/.2)})`);
O('phone',t<0.7?1:0);
const busy=t>0.7&&t<2.5;O('broom',busy?1:0);T('broom',`rotate(${Math.sin(t*28)*30}deg)`);
O('lines',busy?0.8:0);
const mx=busy?Math.sin(t*18)*30:0;$('ella').style.transform=`translateX(${mx}px)`;
T('a_head',`rotate(${busy?Math.sin(t*22)*7:(t>3.3?-8:0)}deg)`);blink('a',t,.3);
// los objetos vuelan al cuarto
for(let i=0;i<8;i++){const e=$('it'+i),u=cl((t-0.75-i*0.2)/0.35);
 const x0=parseFloat(e.style.left),y0=parseFloat(e.style.top),tx=720,ty=430;
 const dx=(tx-x0)*u,dy=(ty-y0)*u-Math.sin(u*Math.PI)*220;
 e.style.transform=`translate(${dx}px,${dy}px) rotate(${u*540}deg) scale(${1-0.5*u})`;e.style.opacity=u>=1?0:1}
// la puerta se abre mientras entra el reguero, se cierra de golpe y al final se abre del todo
let sx=1;if(t>0.7&&t<2.45)sx=0.35;else if(t>=2.45&&t<3.25)sx=1;else if(t>=3.25)sx=1-0.9*ez((t-3.25)/.25);
if(t>=2.45&&t<2.6)sx=1+Math.sin((t-2.45)*60)*0.03;
T('panel',`scaleX(${sx})`);
// timbre y casa brillante
O('ding',t>2.5&&t<3.3?1:0);T('ding',`scale(${1+0.08*Math.sin(t*30)})`);
for(let i=0;i<7;i++){const u=(t-2.55-i*0.06)/0.7;O('sp'+i,u>0&&u<1?Math.sin(u*Math.PI):0);T('sp'+i,`scale(${0.5+u})`)}
// el hijo enterrado
O("inside",t>3.2?1:0);const sh=t>3.35&&t<4.2?Math.sin(t*40)*4:0;$('inside').style.transform=`translateX(${sh}px)`;
T('dog2',`translateY(${t>3.5?-Math.abs(Math.sin((t-3.5)*5))*18:0}px)`);
O('cta',ez((t-4.5)/.4));O('cta2',ez((t-4.9)/.4));
"""
html = page(1080, 1920, BG, body, f"<script>{JS_BASE}const N={n};window.draw=function(t){{words(t,N,0.1);{JS}}};</script>")

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=(0.1, 0.8, 1.2, 1.6, 2.0, 2.45, 2.55, 3.3), stills=st))
