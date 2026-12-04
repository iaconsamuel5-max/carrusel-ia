"""Reel 2026-12-04 · ellos · "Un papá no te pregunta si tienes plata… te mete un billete en el bolsillo y dice 'para el bus'." (Te lo mando así).
Patrón de ej5.py / comiste.py + personaje ÉL (papá) de personajes.py. Uso: python billete.py [t1 t2 t3]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from base import page
from render import video
from personajes import persona, nota, JS_BASE, HEADCSS, O

D = 10.0
BG, AC = "#D5E2EE", "#2F5D8A"
FRASE = "Un *papá* no te pregunta si tienes plata… te mete un billete en el bolsillo y dice “para el bus”."

def frase_html(frase):
    out, on = [], False
    for i, wd in enumerate(frase.split()):
        if wd.startswith("*"): on = True
        out.append(f'<span class="w{" hl" if on else ""}" id="w{i}">{wd.replace("*","")}</span>')
        if wd.replace(".", "").replace("…", "").endswith("*"): on = False
    return "".join(out), len(frase.split())

SMILE_H = '<path d="M-20,44 Q0,58 20,44" fill="none" stroke="#2A1F1A" stroke-width="6" stroke-linecap="round"/>'
def hijo(pid, x, y, s, laugh=False):
    """El hijo: joven, sin barba, chaqueta mostaza."""
    g = persona(pid, x, y, "#A56B47", "#2A1F1A", "#E9A23B", "hombre", s=s)
    g = re.sub(r'<path d="M-74,18[^>]*/>', "", g)  # sin barba
    if laugh:
        g = g.replace(SMILE_H, SMILE_H + f'<path id="{pid}_lm" d="M-26,38 Q0,80 26,38 Z" fill="#7A2E2A" {O} style="opacity:0"/>')
    return g

def billete(bid, w, h, extra=""):
    return f'''<g id="{bid}" style="transform-box:fill-box;transform-origin:center">
 <rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="{h*.12}" fill="#8CCB8F" {O}/>
 <rect x="{-w/2+w*.08}" y="{-h/2+h*.16}" width="{w*.84}" height="{h*.68}" rx="{h*.1}" fill="none" stroke="#3F7F4A" stroke-width="4"/>
 <circle r="{h*.24}" fill="#B9E2B6" stroke="#3F7F4A" stroke-width="4"/>
 <text y="{h*.12}" text-anchor="middle" font-family="Fr" font-weight="900" font-size="{h*.34}" fill="#2F6A3A">$</text>{extra}</g>'''

papa = persona("p", 300, 300, "#8D5A3B", "#1E1E1E", "#2F5D8A", "hombre")
# ---------------- ESCENA A: la despedida en la puerta ----------------
sceneA = f'''<g id="sA">
 <rect x="640" y="20" width="260" height="800" fill="#B67B4E" {O}/><rect x="672" y="52" width="196" height="330" rx="10" fill="#C98E5F" {O}/>
 <rect x="672" y="420" width="196" height="330" rx="10" fill="#C98E5F" {O}/><circle cx="690" cy="430" r="14" fill="#FFD84D" {O}/>
 <rect x="-40" y="800" width="980" height="40" fill="#9AA5B1"/>
 {papa}
 {hijo("h", 580, 330, .9)}
 <g id="bill1g" transform="translate(522,590)">{billete("bill1", 96, 52)}</g>
 <path d="M462,560 L582,560 L576,636 Q522,650 468,636 Z" fill="#D88E2A" {O}/>
 <path id="armHug" d="M410,500 Q520,400 650,470" fill="none" stroke="#2F5D8A" stroke-width="54" stroke-linecap="round"/>
 <circle id="handHug" cx="654" cy="476" r="27" fill="#8D5A3B" {O}/>
 <g id="sneak"><path d="M380,640 L470,612" stroke="#2F5D8A" stroke-width="50" stroke-linecap="round"/><circle cx="478" cy="610" r="26" fill="#8D5A3B" {O}/></g>
 <g id="wink"><path d="M268,306 q12,-10 24,0" fill="none" stroke="#2A1F1A" stroke-width="7" stroke-linecap="round"/></g>
</g>'''

# ---------------- ESCENA B: en el bus ----------------
city = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{480-y}" fill="{c}" stroke="#2A1F1A" stroke-width="5"/>'
               + "".join(f'<rect x="{x+14+j*28}" y="{y+20+k*44}" width="16" height="22" fill="#FFF3B0"/>' for j in range(max(1,(w-20)//28)) for k in range((480-y-30)//44))
               for x, y, w, c in [(0,250,110,"#E8A0A0"),(130,180,90,"#9EC1E0"),(240,290,140,"#F2C46B"),(400,210,100,"#A9D3A2"),
                                  (520,270,120,"#E8A0A0"),(660,170,110,"#C9B6E4"),(790,260,130,"#9EC1E0"),(940,220,100,"#F2C46B")])
sceneB = f'''<g id="sB" style="opacity:0">
 <rect x="-40" y="0" width="980" height="840" fill="#E9EEF2"/>
 <defs><clipPath id="win"><rect x="70" y="40" width="760" height="440" rx="44"/></clipPath></defs>
 <g clip-path="url(#win)"><rect x="70" y="40" width="760" height="440" fill="#BFE3F5"/>
  <g id="city">{city}<g transform="translate(1040,0)">{city}</g></g>
  <rect x="70" y="40" width="760" height="440" fill="#FFFFFF" opacity=".42"/>
  <path id="heartS" d="M250,105 c-14,-34 -66,-28 -66,10 c0,32 40,52 66,78 c26,-26 66,-46 66,-78 c0,-38 -52,-44 -66,-10z" fill="none" stroke="#6FA3CC" stroke-width="24" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="420" stroke-dashoffset="420"/>
  <path id="heartW" d="M250,105 c-14,-34 -66,-28 -66,10 c0,32 40,52 66,78 c26,-26 66,-46 66,-78 c0,-38 -52,-44 -66,-10z" fill="none" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="420" stroke-dashoffset="420"/>
 </g>
 <rect x="70" y="40" width="760" height="440" rx="44" fill="none" stroke="#2A1F1A" stroke-width="10"/>
 <rect x="70" y="250" width="760" height="12" fill="#2A1F1A"/>
 <rect x="80" y="440" width="380" height="380" rx="40" fill="#4C8C6A" {O}/>
 {hijo("s", 270, 400, 1.0, laugh=True)}
 <g id="handB"><circle cx="0" cy="0" r="28" fill="#A56B47" {O}/></g>
 <g id="bill2g" transform="translate(600,620)">{billete("bill2", 300, 160)}</g>
 <g id="ntg">{nota("nt", 640, 520, -6, "#FFD84D", "para el", "bus 💛")}</g>
 <g id="bub" style="opacity:0"><circle cx="440" cy="250" r="12" fill="#fff" {O}/><circle cx="470" cy="205" r="18" fill="#fff" {O}/>
  <rect x="440" y="80" width="360" height="110" rx="55" fill="#fff" {O}/>
  <text x="620" y="152" text-anchor="middle" font-size="46">🚌🚌🚌🚌🚌</text></g>
</g>'''

JS = r"""
// ---------- escena A ----------
blink('p',t,0.4);
const hug=ez((t-0.2)/.6);T('p_head',`rotate(${hug*8}deg)`);T('h_head',`rotate(${-hug*10}deg)`);
T('h_eyes',`scaleY(${t>0.5&&t<3.6?0.15:1})`);   // el hijo cierra los ojos en el abrazo: no se da cuenta
const sn=ez((t-1.0)/.8),back=ez((t-2.7)/.4);T('sneak',`translateX(${-60+sn*60-back*90}px) translateY(${(1-sn)*40}px)`);O('sneak',t<3.2?1:0);
const into=ez((t-2.1)/.5);O('bill1',t>0.9?1:0);
T('bill1',`translate(${-150+sn*150}px,${(1-sn)*40-20+into*58}px) rotate(${-20+sn*10}deg)`);
O('wink',ez((t-2.8)/.15)*(1-ez((t-3.3)/.15)));
const ch=ez((t-3.6)/.6);T('sA',`translateX(${-ch*1000}px)`);O('sB',ch>0?1:0);T('sB',`translateX(${(1-ch)*1000}px)`);
// ---------- escena B: en el bus ----------
T('city',`translateX(${-((t*160)%1040)}px)`);
blink('s',t,1.3);
const r=ez((t-4.5)/.5),up=ez((t-5.0)/.5);
const hx=180+r*20+up*330, hy=760-up*130;T('handB',`translate(${hx}px,${hy}px)`);O('handB',t>4.3&&t<6.1?1:0);
const g=ez((t-5.1)/.6);O('bill2',t>5.0?1:0);T('bill2',`translate(${(hx-600)*(1-g)}px,${(hy-620)*(1-g)}px) scale(${.3+.7*g}) rotate(${(1-g)*-25+Math.sin(t*2)*2*g}deg)`);
const nn=ez((t-5.8)/.35),bn=nn<1?Math.sin(nn*Math.PI)*.25:0;O('nt',nn>0?1:0);T('nt',`scale(${nn*(1+bn)}) rotate(${Math.sin(t*2)*2}deg)`);
const lg=t>6.3;O('s_lm',lg?1:0);T('s_head',`rotate(${lg?Math.sin(t*14)*3:0}deg)`);T('s_eyes',`scaleY(${lg&&t<7.2?0.2:1})`);
const bb=ez((t-6.6)/.4);O('bub',bb);T('bub',`translateY(${(1-bb)*30}px)`);
const hw=ez((t-7.3)/1.1);const he=document.getElementById('heartW');if(he)he.style.strokeDashoffset=420*(1-hw);const hs=document.getElementById('heartS');if(hs)hs.style.strokeDashoffset=420*(1-hw);
O('cta',ez((t-7.9)/.4));
"""

f, n = frase_html(FRASE)
body = f"""<style>{HEADCSS}
.lbl{{position:absolute;top:150px;left:0;right:0;text-align:center;font:900 38px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.f{{position:absolute;top:220px;left:70px;right:70px;text-align:center;font:900 74px/1.1 Fr}}
.w{{display:inline-block;padding:0 8px}} .hl{{color:{AC};background:linear-gradient(transparent 62%,#FFFFFFAA 62%)}}
.stage{{position:absolute;left:0;top:600px;width:1080px;height:1004px;overflow:hidden}}
svg *{{transform-box:fill-box}}
#cta{{position:absolute;top:1712px;left:0;right:0;text-align:center;font:900 44px Nu;opacity:0}}
</style><div class="lbl">Para ellos</div><div class="f">{f}</div>
<div class="stage"><svg width="1080" height="1004" viewBox="0 0 900 836">{sceneA}{sceneB}</svg></div>
<div id="cta">Envíaselo a tu papá 💛</div>"""
html = page(1080, 1920, BG, body, f"<script>{JS_BASE}const N={n};window.draw=function(t){{words(t,N,0.1);{JS}}};</script>")

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    asyncio.run(video(html, "reel.mp4", D, "romantic", pops=(2.5, 5.8, 7.3), stills=st))
