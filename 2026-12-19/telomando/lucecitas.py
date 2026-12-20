"""Humor de casa (sábado 19-dic-2026) · Papá apaga todos los bombillos… y prende 300 lucecitas en el balcón.
Uso: python lucecitas.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = serie.BG, serie.AC
LABEL, FRASE = "HUMOR DE CASA", "Papá apaga todos los bombillos… y prende 300 *lucecitas* en el balcón."
CTA, TITULO = "Envíaselo a tu papá 🎄", "Papá y las *lucecitas*"
papa = persona("p", 0, 0, "#B97A52", "#55504C", "#4C8C6A", "hombre")
hija = persona("h", 0, 0, "#C68B64", "#3A2418", "#E2574C", "mujer", mouth="flat")
# Celular con linterna en la mano de la hija
phone = '<rect x="70" y="150" width="34" height="58" rx="8" fill="#222" stroke="#2A1F1A" stroke-width="5"/>'
hija = hija.replace('<g id="h_head">', phone + '<g id="h_head">', 1)

# Lucecitas: 4 guirnaldas colgando dentro de la puerta del balcón (x 650-980)
cols = ["#FF4D4D", "#FFD84D", "#4DD2FF", "#7CFF8A", "#FF8AE2", "#FFA94D"]
bulbs, wires = [], []
for k, (y0, sag) in enumerate([(110, 60), (210, 55), (310, 50), (410, 40)]):
    x1, x2, n = 655, 975, 22
    pts = []
    for i in range(n):
        u = i / (n - 1); x = x1 + (x2 - x1) * u; y = y0 + sag * 4 * u * (1 - u)
        pts.append((x, y))
        bulbs.append(f'<circle class="lz" data-i="{len(bulbs)}" cx="{x:.0f}" cy="{y+9:.0f}" r="9" fill="{cols[(i+k)%6]}"/>')
    wires.append('<polyline points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + '" fill="none" stroke="#2A1F1A" stroke-width="3"/>')
# Baranda
rail = '<rect x="650" y="470" width="330" height="14" fill="#2A1F1A"/>' + "".join(
    f'<rect x="{660+i*40}" y="484" width="8" height="116" fill="#2A1F1A"/>' for i in range(8))
star = ('<polygon id="star" points="815,22 828,52 860,55 836,75 844,106 815,90 786,106 794,75 770,55 802,52" '
        f'fill="#8A8A8A" {O}/>')

css = """.f{font:900 70px/1.06 Fr!important}.ab{position:absolute}.floor{position:absolute;left:0;right:0;top:600px;bottom:0;background:#E8C79A;border-top:6px solid #2A1F1A}
.door{left:640px;top:0;width:360px;height:606px;background:#1A2450;border-left:12px solid #8A5A34}
.cnt{left:24px;top:22px;padding:6px 22px;border-radius:22px;background:#2A1F1A;color:#FFD84D;font:900 40px/58px Nu;z-index:7}
.met{left:24px;top:98px;padding:4px 20px;border-radius:20px;background:#fff;border:5px solid #2A1F1A;font:900 34px/50px Nu;z-index:7;opacity:0}
.met b{color:#D6453B;font-family:monospace;font-size:40px}
.lamp{position:absolute;top:0;width:8px;height:70px;background:#2A1F1A}
.bulb{position:absolute;top:66px;width:56px;height:56px;border-radius:50%;border:5px solid #2A1F1A;background:#FFE27A;box-shadow:0 0 60px 30px #FFE27A88}
#dark{position:absolute;left:0;top:0;width:640px;height:760px;background:#0B1026;opacity:0;z-index:3;pointer-events:none}
#beam{position:absolute;left:150px;top:150px;width:320px;height:300px;z-index:4;opacity:0;
 background:linear-gradient(200deg,#FFF6B000 0%,#FFF6B088 70%);clip-path:polygon(0% 100%,100% 0%,100% 35%,12% 100%);}
#flash{position:absolute;left:640px;top:0;width:360px;height:760px;background:#fff;opacity:0;z-index:6}
#glow{position:absolute;left:300px;top:0;width:700px;height:760px;z-index:2;opacity:0;
 background:radial-gradient(circle at 75% 40%,#FFD84D66,#FF4D4D33 40%,transparent 70%)}
#chars{z-index:5}
#reno{position:absolute;left:880px;top:385px;font-size:90px;z-index:4;opacity:.35}
.bub{position:absolute;background:#fff;border:6px solid #2A1F1A;border-radius:30px;padding:10px 24px;font:900 40px Nu;opacity:0;z-index:8;white-space:nowrap}"""
stage = f"""<div class="ab door"></div><div class="floor"></div><div id="glow"></div>
<div class="lamp" style="left:380px"></div><div class="bulb" id="l1" style="left:356px"></div>
<div class="lamp" style="left:550px"></div><div class="bulb" id="l2" style="left:526px"></div>
<svg class="ab" style="left:0;top:0;z-index:1" width="1000" height="760" viewBox="0 0 1000 760">{star}{''.join(wires)}{''.join(bulbs)}{rail}</svg>
<div id="reno">🦌</div><div id="dark"></div><div id="beam"></div>
<svg class="ab" id="chars" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
<g transform="translate(130,500) scale(.76)">{hija}</g><g transform="translate(330,470) scale(.8)">{papa}</g></svg>
<div id="flash"></div><div class="ab cnt" id="cnt">💡 Apagados: 0</div><div class="ab met" id="met">⚡ Medidor: <b id="kwh">000120</b></div>
<div class="bub" id="b1" style="left:300px;top:200px">¡Esto no es un hotel!</div>
<div class="bub" id="b2" style="left:250px;top:250px;background:#FFD84D">Eso es distinto: ¡es Navidad! 🎄</div>"""
js = r"""
const n=t<0.15?0:Math.min(8,1+Math.floor(ez(t/2.5)*7.99));$('cnt').textContent='💡 Apagados: '+n;
const dk=ez(t/2.5)*.72;O('dark',dk);
const l1=t<0.55?1:0,l2=t<1.35?1:0;['l1','l2'].forEach((id,k)=>{const on=k?l2:l1;$(id).style.background=on?'#FFE27A':'#8E8E8E';$(id).style.boxShadow=on?'0 0 60px 30px #FFE27A88':'none'});
O('b1',ez((t-.1)/.15)*(1-ez((t-1.6)/.15)));
const walk=ez((t-.2)/2.4);$('p').style.transform=`translateX(${walk*520}px) translateY(${t<2.6?-Math.abs(Math.sin(t*9))*14:0}px)`;
const on=t>=2.8;$('h').style.filter=`brightness(${1-dk*.6})`;
$('p').style.filter=`brightness(${on?1.05:1-dk*.5*(1-walk)})`;
O('beam',ez((t-1.3)/.25)*(on?0.3:1));T('h_eyes',`scaleY(${t>1.0&&!on?.35:1})`);
if(on){T('h_head','rotate(-6deg)')}
document.querySelectorAll('.lz').forEach(e=>{const i=+e.dataset.i;e.style.opacity=on?(.55+.45*Math.sin(t*9+i*1.7)):.25;e.style.filter=on?'drop-shadow(0 0 8px '+e.getAttribute('fill')+')':'none'});
$('star').setAttribute('fill',on?'#FFD84D':'#8A8A8A');$('star').style.filter=on?'drop-shadow(0 0 18px #FFD84D)':'none';
O('reno',on?1:.35);O('flash',on?(1-ez((t-2.8)/.35))*.9:0);O('glow',on?ez((t-2.8)/.3):0);
O('met',ez((t-2.85)/.2));const kw=Math.floor(120+Math.pow(Math.max(0,t-2.85),2)*9000);$('kwh').textContent=String(kw).padStart(6,'0');
T('met',`rotate(${on?Math.sin(t*40)*2:0}deg)`);
const v=ez((t-3.0)/.15);O('b2',v);T('b2',`scale(${.8+.2*v})`);
T('p_head',`rotate(${on?Math.sin(t*6)*5:0}deg)`);blink('p',t,.4);
"""
html = serie.reel(LABEL, FRASE, stage, js, CTA, css, bg=BG, ac=AC, stage_bg="#FFF1D6")

def extras():
    threads = page(1080, 1350, BG, f'''<style>
.lbl{{position:absolute;top:56px;left:0;right:0;text-align:center;font:900 36px Nu;letter-spacing:5px;color:{AC}}}
.f{{position:absolute;top:115px;height:310px;left:50px;right:50px;display:flex;align-items:center;justify-content:center;text-align:center;font:900 78px/1.06 Fr}}.hl{{color:{AC}}}
.sc{{position:absolute;top:450px;left:50px;width:980px;border-radius:40px;overflow:hidden;border:8px solid #2A1F1A}}.sc img{{width:100%;display:block}}</style>
<div class="lbl">{LABEL}</div><div class="f"><div>{serie.frase_html(FRASE)}</div></div><div class="sc"><img src="file://{HERE}/escena.jpg"></div>''')
    historia = page(1080, 1920, BG, f'''<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;color:{AC}}}
.card{{position:absolute;top:360px;left:50%;width:640px;height:800px;margin-left:-320px;border-radius:36px;overflow:hidden;border:8px solid #2A1F1A;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg)}}
.card img{{width:100%;height:100%;object-fit:cover}}
.q{{position:absolute;top:1230px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}.q span{{color:{AC}}}
.op{{position:absolute;top:1455px;left:0;right:0;text-align:center;font:700 60px Cav,'Noto Color Emoji'}}
.dm{{position:absolute;top:1550px;left:0;right:0;text-align:center;font:900 40px Nu,'Noto Color Emoji';color:#C2413A}}</style>
<div class="lbl">{LABEL}</div><div class="card"><img src="file://{HERE}/threads.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🎄 A mi papá · 📱 Al grupo de la familia</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([threads], ["threads.jpg"], 1080, 1350))
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "funky", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "funky", stills=[5.0])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=(.55, 1.35, 2.8, 3.0)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
