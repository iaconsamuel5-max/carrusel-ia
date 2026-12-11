"""Reel 2026-12-11 · humor · "Grupo de la familia: “ya organicemos la novena”… 248 mensajes después, nadie sabe en qué casa toca."
(Te lo mando así). Patrón de ej2.py / 2026-12-09 hueco.py + ELLA de personajes.py.
Uso: python novena.py [t1 t2 t3]  (con tiempos = solo cuadros fijos chk_N.jpg)."""
import asyncio, os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from base import page
from render import video
from personajes import persona, JS_BASE, HEADCSS, O

D = 8.0
BG, AC = "#BFE3E0", "#D6453B"
FRASE = "Grupo de la familia: “ya organicemos la *novena*”… 248 mensajes después, nadie sabe en qué casa toca."
SKIN = "#C68B64"

def frase_html(frase):
    out, on = [], False
    for i, wd in enumerate(frase.split()):
        if wd.startswith("*") or wd.startswith("“*"): on = True
        out.append(f'<span class="w{" hl" if on else ""}" id="w{i}">{wd.replace("*","")}</span>')
        if "*" in wd[2:]: on = False
    return "".join(out), len(frase.split())

# ELLA con caras extra: ojos en espiral (mareada) y cara seria
ella = persona("a", 0, 0, SKIN, "#3A2418", "#E2574C", "mujer", s=1.0)
sp = lambda cx: (f'<path d="M{cx},6 m-2,0 a3,3 0 1,1 5,2 a7,7 0 1,1 -11,-5 a11,11 0 1,1 17,9" fill="none" '
                 'stroke="#2A1F1A" stroke-width="4.5" stroke-linecap="round"/>')
extra = (f'<g id="a_sp" style="opacity:0;transform-box:fill-box;transform-origin:center"><ellipse cx="-30" cy="6" rx="18" ry="19" fill="{SKIN}"/>'
         f'<ellipse cx="30" cy="6" rx="18" ry="19" fill="{SKIN}"/>{sp(-30)}{sp(30)}</g>'
         f'<g id="a_ser" style="opacity:0"><ellipse cx="0" cy="48" rx="30" ry="16" fill="{SKIN}"/>'
         '<path d="M-18,48 L18,48" stroke="#2A1F1A" stroke-width="6" stroke-linecap="round"/>'
         '<path d="M-44,-18 L-16,-12 M16,-12 L44,-18" stroke="#2A1F1A" stroke-width="6" stroke-linecap="round"/>'
         '<path d="M70,-40 Q62,-22 70,-16 Q78,-22 70,-40Z" fill="#7EC8F0" stroke="#2A1F1A" stroke-width="3"/></g>')
ella = ella[:-len("</g></g></g>")] + extra + "</g></g></g>"

MSGS = [("Tía Gloria", "yo puedo el 18 🙋"), ("Primo Andrés", "🎤 0:47"), ("Abuelo", "Bendiciones 🌹🙏"),
        ("Tío Hernán", "¿quién tiene el pesebre?"), ("Prima Vale", "😂😂😂"), ("Mamá", "🎤 1:32"),
        ("Tía Gloria", "📷 Foto"), ("Tío Hernán", "en mi casa no, que estoy pintando"), ("Primo Andrés", "jajaja"),
        ("Abuela", "🎤 2:05"), ("Prima Vale", "¿y los buñuelos? 👀"), ("Tía Gloria", "📷 Foto"), ("Tío Hernán", "🎤 0:58"),
        ("Primo Andrés", "yo llevo la música 🎶"), ("Mamá", "🙏🙏"), ("Abuelo", "📷 Foto"), ("Prima Vale", "🎤 1:10"),
        ("Tía Gloria", "el 20 sí no puedo"), ("Tío Hernán", "😂"), ("Primo Andrés", "🎤 0:33")]
COL = {"Tía Gloria": "#C2413A", "Primo Andrés": "#2F6FB0", "Abuelo": "#7B4FA8", "Tío Hernán": "#1E8C6E",
       "Prima Vale": "#D9622B", "Mamá": "#B0306A", "Abuela": "#7B4FA8"}
msgs = "".join(f'<div class="m"><b style="color:{COL[n]}">{n}</b>{t}</div>' for n, t in MSGS)
FLY = ["🎤", "😂", "🎄", "📷", "🙏", "🎶", "🌹", "👀", "🎤", "😂"]
fly = "".join(f'<div class="fl" id="fl{i}">{e}</div>' for i, e in enumerate(FLY))

f, n = frase_html(FRASE)
body = f"""<style>{HEADCSS}
.lbl{{position:absolute;top:150px;left:0;right:0;text-align:center;font:900 38px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.f{{position:absolute;top:215px;left:60px;right:60px;text-align:center;font:900 64px/1.08 Fr}}
.w{{display:inline-block;padding:0 7px}} .hl{{color:{AC};background:linear-gradient(transparent 62%,#FFD84D 62%)}}
.stage{{position:absolute;left:40px;top:580px;width:1000px;height:910px;overflow:hidden;border-radius:44px;border:8px solid #2A1F1A;background:#FFF6E0}}
#dim{{position:absolute;inset:0;background:#2A1F1A;opacity:0}}
#ella{{position:absolute;left:0;top:0}}
.ph{{position:absolute;left:400px;top:50px;width:540px;height:830px;background:#2A1F1A;border-radius:56px;padding:18px}}
.scr{{position:relative;width:100%;height:100%;background:#EFE7DC;border-radius:40px;overflow:hidden}}
.hd{{position:absolute;left:0;right:0;top:0;height:118px;background:#2FA4A0;color:#fff;padding:20px 28px;z-index:2}}
.hd b{{font:900 40px Nu;display:block}} #st{{font:700 25px Nu;opacity:.95;white-space:nowrap;overflow:hidden}}
#list{{position:absolute;left:18px;right:18px;top:132px}}
.m{{background:#fff;border-radius:22px;padding:12px 18px;margin-bottom:12px;font:700 30px/1.15 Nu;width:fit-content;max-width:420px;box-shadow:0 2px 0 #0002}}
.m b{{display:block;font:900 22px Nu}}
.first{{background:#fff;border:4px solid {AC}}}
#mine{{position:absolute;right:18px;bottom:96px;background:#C9F2C7;border-radius:22px;padding:14px 20px;font:700 34px/1.15 Nu;max-width:440px;opacity:0;z-index:3;box-shadow:0 2px 0 #0002}}
#seen{{position:absolute;right:26px;bottom:58px;font:700 26px Nu;color:#4A90D9;opacity:0;z-index:3}}
.inp{{position:absolute;left:14px;right:14px;bottom:10px;height:40px;background:#fff;border-radius:20px;z-index:2}}
#badge{{position:absolute;right:30px;top:16px;min-width:110px;height:110px;padding:0 18px;border-radius:60px;background:{AC};color:#fff;
  font:900 60px/110px Nu;text-align:center;border:7px solid #2A1F1A;z-index:5;transform-origin:right center}}
.fl{{position:absolute;font-size:74px;opacity:0;z-index:6}}
#cri{{position:absolute;left:60px;top:150px;font:700 70px Cav;color:#fff;opacity:0;z-index:7}}
#bug{{position:absolute;left:300px;top:760px;font-size:90px;opacity:0;z-index:7}}
#cta{{position:absolute;top:1550px;left:40px;right:40px;text-align:center;font:900 46px Nu;opacity:0}}
#cta2{{position:absolute;top:1630px;left:40px;right:40px;text-align:center;font:700 54px Cav;color:{AC};opacity:0}}
</style><div class="lbl">Diciembre en familia</div><div class="f">{f}</div>
<div class="stage">
 <svg id="ella" width="400" height="920" viewBox="0 0 400 920"><g transform="translate(190,520)">{ella}</g></svg>
 <div class="ph"><div class="scr">
  <div class="hd"><b>Familia 🎄</b><div id="st">Tía Gloria, Primo Andrés escribiendo…</div></div>
  <div id="list"><div class="m first"><b style="color:#B0306A">Mamá</b>Ya organicemos la novena 🙏</div>{msgs}</div>
  <div id="mine">¿Y entonces en qué casa?</div><div id="seen">Visto por 23 ✓✓</div><div class="inp"></div>
 </div></div>
 <div id="badge">1</div>{fly}
 <div id="dim"></div><div id="cri">cri… cri…</div><div id="bug">🦗</div>
</div>
<div id="cta">Envíaselo al grupo de la familia 🎄</div>
<div id="cta2">Cada día una de estas · Sigue a @telomandoasi</div>"""

JS = r"""
// contador de mensajes: 1 → 12 → 87 → 248 (para en seco al 3,4 s)
let c=1;if(t>0.7){const u=cl((t-0.7)/2.0);c=Math.round(1+247*Math.pow(u,1.6))}
$('badge').textContent=c;const pulse=t>0.7&&t<2.75?1+0.12*Math.abs(Math.sin(t*16)):1;T('badge',`scale(${pulse}) rotate(${Math.sin(t*9)*(t<2.75&&t>0.7?6:0)}deg)`);
// el chat sube cada vez más rápido
const sc=t<0.8?0:Math.pow(cl((t-0.8)/1.9),1.7)*1450;$('list').style.transform=`translateY(${-sc}px)`;
$('st').textContent=t<3.4?(Math.floor(t*4)%2?'Tío Hernán, Mamá grabando audio…':'Tía Gloria, Primo Andrés escribiendo…'):'';
// emojis que se salen de la pantalla
for(let i=0;i<10;i++){const u=(t-0.9-i*0.17)/0.9,e=$('fl'+i);if(u<0||u>1||t>3.4){e.style.opacity=0;continue}
 const ang=-2.6+i*0.42,r=120+u*360;e.style.left=(650+Math.cos(ang)*r)+'px';e.style.top=(420+Math.sin(ang)*r*0.9)+'px';
 e.style.opacity=u<.8?1:(1-u)*5;e.style.transform=`scale(${0.6+u*0.7}) rotate(${(i%2?1:-1)*u*60}deg)`}
// ELLA: mira, se marea, escribe, se queda seria
blink('a',t,.4);
const dz=t>1.9&&t<2.9;O('a_sp',dz?1:0);T('a_sp',dz?`rotate(${t*500}deg)`:'');
O('a_ser',t>3.45?1:0);
const wob=dz?Math.sin(t*10)*8:(t>2.9&&t<3.4?-4:0);T('a_head',`rotate(${wob}deg)`);
// su mensaje se escribe 2,9 → 3,3
const msg='¿Y entonces en qué casa?';const k=Math.round(msg.length*cl((t-2.9)/0.4));$('mine').textContent=msg.slice(0,Math.max(1,k));
O('mine',t>2.9?1:0);O('seen',ez((t-3.5)/.2));
// silencio total
O('dim',0.35*ez((t-3.4)/.25));O('cri',ez((t-3.7)/.3)*(0.6+0.4*Math.abs(Math.sin(t*5))));
O('bug',ez((t-3.6)/.3));T('bug',`translateY(${-Math.abs(Math.sin((t-3.6)*7))*40}px)`);
O('cta',ez((t-4.6)/.4));O('cta2',ez((t-5.0)/.4));
"""
html = page(1080, 1920, BG, body, f"<script>{JS_BASE}const N={n};window.draw=function(t){{words(t,N,0.1);{JS}}};</script>")

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=(0.1, 0.9, 1.5, 2.1, 2.9, 3.4), stills=st))
