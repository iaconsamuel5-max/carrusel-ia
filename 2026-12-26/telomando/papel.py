"""Humor de casa (sábado 26-dic-2026) · Papá dobló el papel de regalo: “sirve para el otro año”.
Uso: python papel.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = serie.BG, serie.AC
LABEL, FRASE = "HUMOR DE CASA", "Papá dobló el papel de regalo: *“sirve para el otro año”.*"
CTA, TITULO = "Envíaselo a tu papá (o al que guarda todo) 🎁😂", "Sirve para el *otro año*"
O4 = O.replace('width="6"', 'width="4"')
random.seed(26)

papa = persona("p", 0, 0, "#B97A52", "#55504C", "#4C8C6A", "hombre")
sm = '<path d="M-20,44 Q0,58 20,44" fill="none" stroke="#2A1F1A" stroke-width="6" stroke-linecap="round"/>'
assert sm in papa
papa = papa.replace(sm, f'<g id="m0">{sm}</g><g id="m2" style="opacity:0"><ellipse cx="0" cy="50" rx="15" ry="19" fill="#7A2A22" {O4}/></g>', 1)

COLS = ["#E2574C", "#FFD84D", "#4C8C6A", "#2F8FA8", "#D9622B", "#B35FC2", "#E2574C"]
# 14 bolas de papel arrugado en el piso (izquierda y frente)
balls = []
for i in range(14):
    x = 40 + (i % 7) * 52 + random.randint(-10, 10); y = 650 + (i // 7) * 50 + random.randint(-8, 8)
    r = random.randint(24, 32); n = 9
    pts = " ".join(f"{x + (r + random.randint(-7, 7)) * math.cos(2 * math.pi * k / n):.0f},{y + (r + random.randint(-7, 7)) * math.sin(2 * math.pi * k / n):.0f}" for k in range(n))
    c = COLS[i % 7]
    balls.append(f'<g id="bo{i}" data-x="{x}" data-y="{y}"><polygon points="{pts}" fill="{c}" {O4}/>'
                 f'<path d="M{x-12},{y-6} l10,8 l9,-10 M{x-8},{y+10} l12,-4" stroke="#fff" stroke-width="4" fill="none" opacity=".7"/></g>')
# Pila ordenada en la mesita
pila = "".join(f'<rect id="pl{i}" x="548" y="{512 - (i+1) * 9}" width="120" height="9" fill="{COLS[i % 7]}" stroke="#2A1F1A" stroke-width="3" style="opacity:0"/>' for i in range(14))
mesa = f'<rect x="536" y="512" width="144" height="16" rx="4" fill="#8A5A34" {O4}/><rect x="550" y="528" width="14" height="76" fill="#8A5A34" {O4}/><rect x="652" y="528" width="14" height="76" fill="#8A5A34" {O4}/>'
# Clóset
YEARS = ["2016", "2019", "2022", "2013", "2020", "2018", "2015", "2021", "2017", "2023", "2014", "2024", "2012", "2025", "2019", "2016", "2022", "2020"]
dentro = "".join(f'<rect x="{722 + (i%2)*120}" y="{110 + (i//2)*52}" width="112" height="46" rx="4" fill="{COLS[i%7]}" {O4}/>' for i in range(18))
closet = f'''<rect x="708" y="92" width="270" height="512" fill="#5A3A22" {O}/>{dentro}
<g id="pI" style="transform-box:fill-box;transform-origin:0% 50%"><rect x="708" y="92" width="135" height="512" fill="#A0703E" {O}/><circle cx="828" cy="350" r="9" fill="#FFD84D" {O4}/></g>
<g id="pD" style="transform-box:fill-box;transform-origin:100% 50%"><rect x="843" y="92" width="135" height="512" fill="#A0703E" {O}/><circle cx="858" cy="350" r="9" fill="#FFD84D" {O4}/></g>'''
# Avalancha: papeles doblados con el año
ava = []
for i in range(18):
    sx, sy = 740 + (i % 2) * 120, 110 + (i // 2) * 52
    tx = 335 + (i % 6) * 62 + random.randint(-14, 14); ty = 520 + (i // 6) * 36 + random.randint(-10, 10)
    rot = random.randint(-35, 35)
    ava.append(f'<g id="av{i}" data-sx="{sx}" data-sy="{sy}" data-tx="{tx}" data-ty="{ty}" data-r="{rot}" style="opacity:0">'
               f'<rect x="-56" y="-23" width="112" height="46" rx="4" fill="{COLS[i%7]}" {O4}/>'
               f'<rect x="-34" y="-14" width="68" height="28" rx="4" fill="#fff" stroke="#2A1F1A" stroke-width="3"/>'
               f'<text y="9" text-anchor="middle" font-family="Nu" font-weight="900" font-size="24" fill="#2A1F1A">{YEARS[i]}</text></g>')
# Hoja que le cae en la cabeza
hoja = f'<g id="hoja" style="opacity:0"><rect x="-70" y="-14" width="140" height="28" rx="4" fill="#FFD84D" {O4}/><path d="M-70,0 L70,0" stroke="#E2574C" stroke-width="5"/></g>'
# Hoja que dobla en las manos
dobla = f'''<g id="dob" transform="translate(420,470)"><g id="dobi"><rect x="-60" y="-40" width="120" height="80" rx="4" fill="#E2574C" {O4}/>
<path d="M-60,-10 L60,-10 M-20,-40 L-20,40" stroke="#FFD84D" stroke-width="7"/></g>
<circle cx="-62" cy="8" r="20" fill="#B97A52" {O4}/><circle cx="62" cy="8" r="20" fill="#B97A52" {O4}/></g>'''

css = """.f{font:900 66px/1.05 Fr!important}#cta{font-size:40px!important}.ab{position:absolute}
.floor{position:absolute;left:0;right:0;top:604px;bottom:0;background:#E8C79A;border-top:6px solid #2A1F1A}
.cnt{left:24px;top:24px;padding:0 22px;height:78px;border-radius:24px;background:#2A1F1A;color:#7CFF8A;font:900 40px/78px Nu,'Noto Color Emoji';white-space:nowrap;z-index:5}
#bub{position:absolute;left:30px;top:140px;background:#fff;border:6px solid #2A1F1A;border-radius:30px;padding:10px 22px;font:900 44px Nu,'Noto Color Emoji';opacity:0;z-index:6;white-space:nowrap;transform-origin:80% 100%}
#pow{position:absolute;left:520px;top:100px;font:900 62px Nu;color:#D6453B;-webkit-text-stroke:3px #2A1F1A;opacity:0;z-index:6}"""
stage = f"""<div class="floor"></div>
<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
<g id="guir">{''.join(f'<circle cx="{40+i*62}" cy="{18+14*(i%2)}" r="10" fill="{COLS[i%5]}" {O4}/>' for i in range(11))}</g>
{closet}{mesa}{pila}{''.join(balls)}
<g id="px"><g transform="translate(420,322) scale(.8)">{papa}{hoja}</g></g>
{dobla}
{''.join(ava)}
</svg>
<div class="ab cnt" id="cnt">🎁 Papeles guardados: 0</div>
<div id="pow">¡FLUSH!</div>
<div id="bub">Este sí lo usamos 😅</div>"""
js = r"""
const S=2.8,P=i=>.08+i*.17;
let n=0;for(let i=0;i<14;i++)if(t>=P(i)+.15)n++;
// bolas: vuelan a las manos de papá y desaparecen; la pila crece
for(let i=0;i<14;i++){const e=$('bo'+i),a=cl((t-P(i))/.15),x=+e.dataset.x,y=+e.dataset.y;
 e.style.transform=`translate(${(420-x)*ez(a)}px,${(470-y)*ez(a)-Math.sin(Math.PI*a)*80}px) scale(${1-.5*a})`;e.style.opacity=a>=1?0:1;
 O('pl'+i,t>=P(i)+.15?1:0);}
$('cnt').textContent=t<S+.15?'🎁 Papeles guardados: '+n:'🎁 Guardados: 14 + ¡10 años!';
$('cnt').style.color=t<S+.15?'#7CFF8A':'#FF8A7D';
// doblando: la hoja se pliega una y otra vez
const fp=(t*5.9)%1;T('dobi',`scaleX(${t<S-.3?1-.7*Math.sin(Math.PI*fp):1}) scaleY(${t<S-.3?1-.35*Math.sin(Math.PI*fp):1})`);
O('dob',1-ez((t-(S-.25))/.15));
// papá: contento mientras dobla; luego se agacha/sienta tapado
const down=ez((t-S-.1)/.3);
T('px',`translate(${70*ez((t-S+.4)/.4)}px,${t<S?Math.abs(Math.sin(t*6))*-6:110*down}px)`);
T('p_head',`rotate(${t<S?Math.sin(t*5)*5:-8*down}deg)`);
O('m0',1-down);O('m2',down);if(t<S)blink('p',t,.4);else T('p_eyes',`scale(${1+.4*down})`);
// clóset se abre
const op=ez((t-S)/.15);T('pI',`scaleX(${1-1.15*op})`);T('pD',`scaleX(${1-1.15*op})`);
// avalancha
for(let i=0;i<18;i++){const g=$('av'+i),d=g.dataset,a=cl((t-S-.05-i*.03)/.45),e=ez(a);
 const x=+d.sx+(+d.tx-(+d.sx))*e,y=+d.sy+(+d.ty-(+d.sy))*e-Math.sin(Math.PI*a)*120;
 g.setAttribute('transform',`translate(${x},${y}) rotate(${+d.r*e})`);g.style.opacity=t>S+.02?1:0;}
const pw=ez((t-S)/.12)*(1-ez((t-S-.9)/.2));O('pow',pw);T('pow',`scale(${.6+.5*pw}) rotate(-8deg)`);
// hoja en la cabeza
const h=ez((t-3.2)/.3);O('hoja',t>3.2?1:0);$('hoja').setAttribute('transform',`translate(0,${-260+150*h}) rotate(${-14*h})`);
const bb=ez((t-3.45)/.2);O('bub',bb);T('bub',`scale(${.5+.5*bb})`);
for(let i=0;i<11;i++){}
"""
html = serie.reel(LABEL, FRASE, stage, js, CTA, css, bg=BG, ac=AC, stage_bg="#FFF1D6")

def extras():
    historia = page(1080, 1920, BG, f'''<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;color:{AC}}}
.card{{position:absolute;top:370px;left:150px;width:780px;border-radius:36px;overflow:hidden;border:8px solid #2A1F1A;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg);background:#fff}}
.card p{{font:900 50px/1.06 Fr;text-align:center;padding:26px 30px}}.hl{{color:{AC}}}
.card img{{width:100%;display:block}}
.q{{position:absolute;top:1250px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}.q span{{color:{AC}}}
.op{{position:absolute;top:1470px;left:0;right:0;text-align:center;font:700 58px Cav,'Noto Color Emoji'}}
.dm{{position:absolute;top:1560px;left:0;right:0;text-align:center;font:900 40px Nu,'Noto Color Emoji';color:#C2413A}}</style>
<div class="lbl">{LABEL}</div><div class="card"><p>{serie.frase_html(FRASE)}</p><img src="file://{HERE}/escena.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🎁 A mi papá · 📦 Al que guarda todo</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "funky", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "funky", stills=[5.0])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=tuple(round(.08+i*.34+.15, 2) for i in range(7)) + (2.8, 3.45)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
