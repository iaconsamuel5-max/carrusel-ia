"""Reel de pareja del 1-ene-2027 · Propósito de año nuevo: cero domicilios. Los dos pedimos a escondidas.
Uso: python domicilios.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = "#FFE9C7", "#D6453B"
LABEL = "PROPÓSITOS EN PAREJA"
FRASE = "Propósito de año nuevo:<br>cero domicilios.<br>*Los dos pedimos a escondidas.*"
CTA, TITULO = "Envíaselo a tu cómplice de domicilios 🍕💛", "Cero domicilios en *2027*"
O4 = O.replace('width="6"', 'width="4"')
ESK, EHA, ESH = "#E3B48E", "#6B3B22", "#D9622B"   # ella
HSK, HHA, HSH = "#B97A52", "#2A1F1A", "#4C8C6A"   # él

def caras(p, pid):
    sm = '<path d="M-22,40 Q0,60 22,40" fill="none" ' + O + '/>'
    if sm not in p:
        sm = '<path d="M-20,44 Q0,58 20,44" fill="none" stroke="#2A1F1A" stroke-width="6" stroke-linecap="round"/>'
    assert sm in p
    p = p.replace(sm, f'<g id="{pid}m0">{sm}</g><g id="{pid}m1" style="opacity:0"><ellipse cx="0" cy="46" rx="12" ry="15" fill="#7A2A22" {O}/></g>'
        f'<g id="{pid}m2" style="opacity:0"><path d="M-32,34 L32,34 Q28,72 0,72 Q-28,72 -32,34Z" fill="#7A2A22" {O}/></g>', 1)
    return p.replace(f'<g id="{pid}_eyes"', f'<path id="{pid}_cl" style="opacity:0" d="M-42,8 Q-30,-6 -18,8 M18,8 Q30,-6 42,8" fill="none" ' + O + f'/><g id="{pid}_eyes"', 1)

ella = caras(persona("a", 0, 0, ESK, EHA, ESH, "mujer"), "a")
el = caras(persona("b", 0, 0, HSK, HHA, HSH, "hombre"), "b")

nevera = (f'<g><rect x="18" y="190" width="150" height="450" rx="18" fill="#F4F4F0" {O}/>'
          f'<path d="M18,350 L168,350" stroke="#2A1F1A" stroke-width="6"/><rect x="146" y="240" width="10" height="70" rx="5" fill="#9AA5AD"/>'
          f'<rect x="146" y="380" width="10" height="90" rx="5" fill="#9AA5AD"/>'
          f'<g transform="translate(93,470) rotate(-4)"><rect x="-66" y="-92" width="132" height="184" rx="6" fill="#fff" {O4}/>'
          f'<circle cx="0" cy="-90" r="10" fill="#D6453B" {O4}/>'
          f'<text text-anchor="middle" font-family="Cav" font-weight="700" fill="#2A1F1A"><tspan x="0" y="-46" font-size="38">2027:</tspan>'
          f'<tspan x="0" y="-4" font-size="32" fill="#D6453B">CERO</tspan><tspan x="0" y="30" font-size="26" fill="#D6453B">DOMICILIOS</tspan>'
          f'<tspan x="0" y="72" font-size="28">✍️ ✍️</tspan></text></g></g>')
puerta = (f'<rect x="850" y="200" width="140" height="440" fill="#5A3A22" {O}/>'
          f'<g id="door"><rect x="856" y="206" width="128" height="428" fill="#A8683A" {O4}/>'
          f'<rect x="874" y="230" width="92" height="160" rx="6" fill="none" stroke="#7A4A28" stroke-width="6"/>'
          f'<rect x="874" y="420" width="92" height="180" rx="6" fill="none" stroke="#7A4A28" stroke-width="6"/>'
          f'<circle cx="872" cy="420" r="9" fill="#FFD84D" {O4}/></g>')
estufa = (f'<g><rect x="430" y="540" width="140" height="100" rx="10" fill="#E6E6E0" {O}/>'
          f'<circle cx="470" cy="600" r="12" fill="#2A1F1A"/><circle cx="530" cy="600" r="12" fill="#2A1F1A"/>'
          f'<g id="pan"><ellipse cx="500" cy="534" rx="62" ry="16" fill="#3A3A3A" {O4}/><path d="M560,530 L640,516" stroke="#2A1F1A" stroke-width="14" stroke-linecap="round"/>'
          f'<ellipse id="huevo" cx="500" cy="528" rx="26" ry="8" fill="#5A4030"/></g></g>'
          + "".join(f'<circle id="hu{i}" r="22" fill="#8E8E8E" style="opacity:0"/>' for i in range(8)))
reloj = (f'<g transform="translate(915,110)"><circle r="58" fill="#fff" {O}/>'
         + "".join(f'<circle cx="{40*__import__("math").sin(k*0.5236):.1f}" cy="{-40*__import__("math").cos(k*0.5236):.1f}" r="4" fill="#2A1F1A"/>' for k in range(12))
         + '<path id="hh" d="M0,0 L0,-26" stroke="#2A1F1A" stroke-width="8" stroke-linecap="round"/>'
           '<path id="mh" d="M0,0 L0,-42" stroke="#D6453B" stroke-width="5" stroke-linecap="round"/><circle r="6" fill="#2A1F1A"/></g>')
def cel(cid):
    return (f'<g id="{cid}"><rect x="-22" y="-38" width="44" height="76" rx="8" fill="#2A1F1A"/>'
            f'<rect id="{cid}s" x="-16" y="-30" width="32" height="58" rx="4" fill="#7FD3F0"/>'
            f'<circle cx="0" cy="-2" r="11" fill="#fff"/><text x="0" y="6" text-anchor="middle" font-size="18">🛵</text></g>')
def brazo(i, c, sk):
    return (f'<path id="{i}o" fill="none" stroke="#2A1F1A" stroke-width="32" stroke-linecap="round"/><path id="{i}c" fill="none" stroke="{c}" stroke-width="20" stroke-linecap="round"/>'
            f'<circle id="{i}h" r="17" fill="{sk}" {O4}/>')

# montaña de domicilios: piezas con posición final
random.seed(7)
def pieza(k, kind):
    if kind == 0:   # caja de pizza
        return (f'<rect x="-62" y="-20" width="124" height="40" rx="5" fill="#E9C48A" {O4}/>'
                f'<text x="0" y="11" text-anchor="middle" font-family="Nu" font-weight="900" font-size="24" fill="#D6453B">PIZZA</text>')
    if kind == 1:   # bolsa de papel
        return (f'<path d="M-40,-40 L40,-40 L46,40 L-46,40Z" fill="#C98E55" {O4}/><path d="M-16,-40 Q0,-64 16,-40" fill="none" stroke="#2A1F1A" stroke-width="5"/>'
                f'<text x="0" y="16" text-anchor="middle" font-size="40">🍔</text>')
    if kind == 2:   # caja de empanadas
        return (f'<rect x="-50" y="-34" width="100" height="68" rx="8" fill="#FFD84D" {O4}/>'
                f'<text x="0" y="16" text-anchor="middle" font-size="42">🥟</text>')
    return (f'<rect x="-44" y="-34" width="88" height="68" rx="8" fill="#fff" {O4}/>'
            f'<text x="0" y="15" text-anchor="middle" font-size="40">🫓</text>')
pos = []
for row, y in enumerate([720, 670, 620, 570, 525]):
    x0 = 235 + (row % 2) * 40
    for x in range(x0, 990, 92):
        pos.append((x, y))
for y in range(480, 270, -56):                  # torre junto a la puerta hasta el techo
    pos.append((925 + random.randint(-10, 10), y))
pos.sort(key=lambda p: (-abs(p[0] - 920) * 0.6 + (760 - p[1]) * 0.9) * -1)  # primero cerca de la puerta
pos.sort(key=lambda p: abs(p[0] - 920) + (760 - p[1]) * 0.7)
pile = "".join(f'<g id="pz{i}" style="opacity:0">{pieza(i, random.randint(0, 3))}</g>' for i in range(len(pos)))
POS = "[" + ",".join(f"[{x},{y},{random.randint(-14,14)}]" for x, y in pos) + "]"

css = """.f{font:900 64px/1.06 Fr!important}#cta{font-size:40px!important}.ab{position:absolute}
.floor{position:absolute;left:0;right:0;top:640px;bottom:0;background:#E8C79A;border-top:6px solid #2A1F1A}
.cnt{left:200px;top:40px;padding:0 26px;height:84px;border-radius:24px;background:#2A1F1A;color:#FFD84D;font:900 42px/84px Nu,'Noto Color Emoji';white-space:nowrap;z-index:5}
.hora{left:810px;top:176px;font:900 34px Nu;color:#2A1F1A;background:#fff;border:5px solid #2A1F1A;border-radius:16px;padding:0 12px;z-index:5;white-space:nowrap}
.bub{position:absolute;opacity:0;z-index:6;white-space:nowrap}
.ok{font:900 30px Nu,'Noto Color Emoji';background:#fff;border:5px solid #2A1F1A;border-radius:20px;padding:6px 14px;color:#2E8B57}
#oka{left:120px;top:300px}#okb{left:640px;top:300px}
#din{left:600px;top:240px;font:900 56px Nu;color:#fff;background:#D6453B;border:6px solid #2A1F1A;border-radius:26px;padding:4px 20px;transform-origin:80% 100%}
#ja{left:390px;top:150px;font:700 70px Cav;color:#D6453B}"""
stage = f"""<div class="floor"></div>
<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
{nevera}{puerta}{reloj}{estufa}
<g id="aw"><g transform="translate(300,430) scale(.6)">{ella}</g></g>
<g id="bw"><g transform="translate(700,430) scale(.6)">{el}</g></g>
{brazo("aR", ESH, ESK)}{brazo("bR", HSH, HSK)}
<g id="ca" transform="translate(238,540)">{cel("pa")}</g><g id="cb" transform="translate(762,540)">{cel("pb")}</g>
{pile}
<g id="emp" style="opacity:0"><path d="M-40,8 Q0,-46 40,8 Z" fill="#F2B84B" {O4}/><path d="M-30,2 q10,8 20,0 q10,8 20,0 q10,8 20,0" fill="none" stroke="#C47F22" stroke-width="4"/></g>
<path id="hrt" style="opacity:0" d="M0,18 C-40,-12 -26,-46 0,-26 C26,-46 40,-12 0,18Z" fill="#E2372C" stroke="#2A1F1A" stroke-width="5"/>
</svg>
<div class="ab cnt" id="cnt">🍳 Intentos de cocinar: 1</div>
<div class="ab hora" id="hora">12:00 m.</div>
<div class="bub ok" id="oka">Pedido confirmado ✅</div>
<div class="bub ok" id="okb">Pedido confirmado ✅</div>
<div class="bub" id="din">¡DIN DON! 🔔</div>
<div class="bub" id="ja">¡jajaja!</div>"""
js = r"""
const S=2.8,L=(a,b,k)=>a+(b-a)*k,P=""" + POS + r""";
// reloj: 12:00 m. -> 7:00 p. m.
const hk=cl(t/2.6),hrs=7*hk;
$('hh').setAttribute('transform',`rotate(${hrs*30})`);$('mh').setAttribute('transform',`rotate(${hrs*360})`);
const H=Math.floor(hrs),M=Math.floor((hrs-H)*60/15)*15;
$('hora').textContent=H==0?(M?`12:${String(M).padStart(2,'0')} p. m.`:'12:00 m.'):`${H}:${String(M).padStart(2,'0')} p. m.`;
// intentos de cocinar 1 -> 5, humo cada vez mayor
const n=Math.min(5,1+Math.floor(cl(t/2.5)*4.999));
$('cnt').textContent='🍳 Intentos de cocinar: '+n;$('cnt').style.color=n>=5?'#FF8A7D':'#FFD84D';
$('huevo').setAttribute('fill',['#F5E6B0','#C9A56A','#8A6A40','#4A3424','#1E1612'][n-1]);
for(let i=0;i<8;i++){const ph=((t*0.9+i/8)%1),gr=.4+n*.15;const e=$('hu'+i);
 e.setAttribute('cx',500+Math.sin(ph*6+i)*26);e.setAttribute('cy',515-ph*200);e.setAttribute('r',(12+ph*30)*gr);
 e.style.opacity=(t<S+.3?1:Math.max(0,1-(t-S-.3)*3))*(1-ph)*.75;}
T('pan',`translate(0px,${Math.sin(t*20)*2}px)`);
// cada uno de espaldas teclea a escondidas y mira hacia atrás
const tapA=Math.sin(t*26)*4,tapB=Math.sin(t*24+1)*4;
$('ca').setAttribute('transform',`translate(238,${540+tapA}) rotate(-8)`);$('cb').setAttribute('transform',`translate(762,${540+tapB}) rotate(8)`);
const look=t<S?Math.sin(t*3.2):0;
T('a_head',`rotate(${t<S?-8+look*10:0}deg)`);T('b_head',`rotate(${t<S?8-look*10:0}deg)`);
$('pas').setAttribute('fill',(t>1.0&&t<1.9)?'#8EE6A0':'#7FD3F0');$('pbs').setAttribute('fill',(t>1.8&&t<2.7)?'#8EE6A0':'#7FD3F0');
O('oka',ez((t-1.0)/.15)*(1-ez((t-1.9)/.2)));O('okb',ez((t-1.8)/.15)*(1-ez((t-2.65)/.15)));
function arm(id,sx,sy,hx,hy){const mx=(sx+hx)/2,my=(sy+hy)/2+34,d=`M${sx},${sy} Q${mx},${my} ${hx},${hy}`;
 $(id+'o').setAttribute('d',d);$(id+'c').setAttribute('d',d);$(id+'h').setAttribute('cx',hx);$(id+'h').setAttribute('cy',hy)}
arm('aR',262,528,246,568+tapA);arm('bR',738,528,754,568+tapB);
// sorpresa: timbre, se abre la puerta y entra la montaña de domicilios
const db=ez((t-2.7)/.12);O('din',db*(1-ez((t-3.6)/.2)));T('din',`scale(${.5+.5*db}) rotate(${Math.sin(t*30)*4*db}deg)`);
const dop=ez((t-S)/.2);$('door').setAttribute('transform',`translate(${856*dop},0) scale(${1-dop*.85},1)`);
for(let i=0;i<P.length;i++){const k=ez((t-S-.05-i*.011)/.22),e=$('pz'+i);
 const x=L(920,P[i][0],k),y=L(430,P[i][1],k)-Math.sin(k*Math.PI)*60;
 e.style.opacity=k>0?1:0;e.setAttribute('transform',`translate(${x},${y}) rotate(${P[i][2]*k}) scale(${.5+.5*k})`);}
// caras: pillados y luego risa
const sur=cl((t-2.75)/.1)*(1-cl((t-3.35)/.1)),lau=ez((t-3.35)/.15);
['a','b'].forEach((p,j)=>{O(p+'m0',1-Math.max(sur,lau));O(p+'m1',sur*(1-lau));O(p+'m2',lau);O(p+'_cl',lau);O(p+'_eyes',1-lau);
 if(lau<.5)blink(p,t,j*1.3+.3);});
T('aw',`translate(${-lau*0}px,${-lau*Math.abs(Math.sin(t*12))*10}px)`);T('bw',`translate(0px,${-lau*Math.abs(Math.sin(t*12+1))*10}px)`);
O('ja',lau);T('ja',`translateY(${-Math.abs(Math.sin(t*12))*10}px)`);
// comparten una empanada
const em=ez((t-3.8)/.25);O('emp',em);$('emp').setAttribute('transform',`translate(500,${470-em*10}) scale(${.6+.6*em})`);
const hk2=ez((t-4.2)/.3);O('hrt',hk2);$('hrt').setAttribute('transform',`translate(500,${390-hk2*40-Math.sin(t*3)*6}) scale(${.6+.5*hk2})`);
"""
html = serie.reel(LABEL, FRASE, stage, js, CTA, css, bg=BG, ac=AC, stage_bg="#FFF1D6")

def extras():
    historia = page(1080, 1920, BG, f'''<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;color:{AC}}}
.card{{position:absolute;top:370px;left:150px;width:780px;border-radius:36px;overflow:hidden;border:8px solid #2A1F1A;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg);background:#fff}}
.card p{{font:900 50px/1.06 Fr;text-align:center;padding:26px 30px}}.hl{{color:{AC}}}
.card img{{width:100%;display:block}}
.q{{position:absolute;top:1250px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}.q span{{color:{AC}}}
.op{{position:absolute;top:1475px;left:0;right:0;text-align:center;font:700 60px Cav,'Noto Color Emoji'}}
.dm{{position:absolute;top:1570px;left:0;right:0;text-align:center;font:900 40px Nu,'Noto Color Emoji';color:#C2413A}}</style>
<div class="lbl">{LABEL}</div><div class="card"><p>{serie.frase_html(FRASE)}</p><img src="file://{HERE}/escena.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🍕 A mi pareja · 🛵 A mi roomie</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "funky", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "funky", stills=[4.6])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=(1.0, 1.8, 2.75, 2.85, 3.35, 3.8)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
