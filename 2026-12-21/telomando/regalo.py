"""Cosas de mi mamá #3 (lunes 21-dic-2026) · “No quiero regalos”, dijo mi mamá. Ya revisó todas las bolsas.
Uso: python regalo.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = serie.BG, serie.AC
LABEL, FRASE = "COSAS DE MI MAMÁ #3", "“No quiero regalos”, dijo mi mamá. *Ya revisó todas las bolsas.*"
CTA, TITULO = "Envíaselo a tu mamá (la que no quiere nada) 🎁", "“No quiero *regalos*”"
O4 = O.replace('width="6"', 'width="4"')

mama = persona("a", 0, 0, "#C68B64", "#3A2418", "#E2574C", "mujer")
apron = (f'<path d="M-62,175 L62,175 L80,335 L-80,335 Z" fill="#FFD84D" {O}/><path d="M-62,175 Q0,120 62,175" fill="none" {O}/>')
mama = mama.replace('<g id="a_head">', apron + '<g id="a_head">', 1)
sm = '<path d="M-22,40 Q0,60 22,40" fill="none" ' + O + '/>'
assert sm in mama
mama = mama.replace(sm, f'<g id="m0">{sm}</g><g id="m1" style="opacity:0"><ellipse cx="0" cy="46" rx="13" ry="16" fill="#7A2A22" {O}/></g>'
  f'<g id="m2" style="opacity:0"><path d="M-32,34 L32,34 Q28,72 0,72 Q-28,72 -32,34Z" fill="#7A2A22" {O}/><path d="M-42,8 Q-30,-10 -18,8 M18,8 Q30,-10 42,8" fill="none" {O}/></g>'
  '<g id="rojo" style="opacity:0"><ellipse cx="-52" cy="32" rx="22" ry="15" fill="#E2372C" opacity=".75"/><ellipse cx="52" cy="32" rx="22" ry="15" fill="#E2372C" opacity=".75"/></g>', 1)
hijo = persona("b", 0, 0, "#8D5A3B", "#1E1E1E", "#2F5D8A", "hombre")

def bolsa(bid, x, y, c, s=1.0, extra=""):
    """Bolsa de regalo; (x,y) = centro de la base."""
    return f'''<g transform="translate({x},{y}) scale({s})"><g id="{bid}" style="transform-box:fill-box;transform-origin:50% 100%">
<path d="M-26,-128 Q-26,-168 0,-168 Q26,-168 26,-128" fill="none" stroke="#2A1F1A" stroke-width="7"/>
<path d="M-58,-128 L58,-128 L64,0 L-64,0 Z" fill="{c}" {O}/><path d="M0,-90 l9,20 22,2 -17,14 6,22 -20,-12 -20,12 6,-22 -17,-14 22,-2Z" fill="#fff" opacity=".85"/>{extra}</g></g>'''

COL = ["#4C8C6A", "#F2A33A", "#7A5AA6", "#2F8FA8", "#E2574C", "#F2A33A", "#4C8C6A", "#7A5AA6", "#2F8FA8"]
vuelan = "".join(f'<g id="fl{i}"><g transform="translate(0,45)">{bolsa(f"fb{i}", 0, 0, c, .55)}</g></g>' for i, c in enumerate(COL))
luces = "".join(f'<circle id="lu{i}" cx="{500+i*46}" cy="{22+26*(1-((i%5-2)/2)**2):.0f}" r="11" fill="{["#E2574C","#FFD84D","#4C8C6A","#2F8FA8"][i%4]}" {O4}/>' for i in range(11))
arbol = f'''<rect x="150" y="600" width="44" height="60" fill="#8A5A34" {O}/>
<path d="M172,190 L268,340 L232,340 L302,475 L258,475 L330,615 L14,615 L86,475 L42,475 L112,340 L76,340 Z" fill="#3F8F5F" {O}/>
<path d="M172,140 l14,32 34,3 -26,22 8,34 -30,-18 -30,18 8,-34 -26,-22 34,-3Z" fill="#FFD84D" {O4}/>''' + "".join(
  f'<circle id="ar{i}" cx="{x}" cy="{y}" r="14" fill="{c}" {O4}/>' for i, (x, y, c) in enumerate(
  [(172,285,"#E2574C"),(130,400,"#FFD84D"),(215,415,"#2F8FA8"),(90,560,"#E2574C"),(172,520,"#FFD84D"),(255,565,"#E2574C")]))
zig = "M0,0 " + " ".join(f"L{26 if i%2 else -26},{-12-i*13}" for i in range(9)) + " L0,-130"
regalo = f'''<g id="reg" style="opacity:0;transform-box:fill-box;transform-origin:50% 100%"><rect x="-72" y="-82" width="144" height="100" rx="6" fill="#D6453B" {O}/><rect x="-13" y="-82" width="26" height="100" fill="#FFD84D" {O4}/>
<path d="M0,-84 Q-52,-128 -46,-92 Q-40,-78 0,-84 Q52,-128 46,-92 Q40,-78 0,-84Z" fill="#FFD84D" {O4}/><circle cx="-70" cy="-30" r="17" fill="#8D5A3B" {O4}/><circle cx="70" cy="-30" r="17" fill="#8D5A3B" {O4}/></g>'''

css = """.f{font:900 78px/1.05 Fr!important}#cta{font-size:43px!important}.ab{position:absolute}.floor{position:absolute;left:0;right:0;top:640px;bottom:0;background:#E8C79A;border-top:6px solid #2A1F1A}
.cnt{left:28px;top:26px;padding:0 24px;height:88px;border-radius:24px;background:#2A1F1A;color:#7CFF8A;font:900 44px/88px Nu,'Noto Color Emoji';white-space:nowrap;z-index:5}
#nota{position:absolute;left:388px;top:132px;width:400px;background:#FFF3B0;border:6px solid #2A1F1A;border-radius:14px;padding:12px 14px;font:700 52px/1.0 Cav,'Noto Color Emoji';text-align:center;opacity:0;z-index:6;transform-origin:50% 100%}"""
stage = f"""<div class="floor"></div>
<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
<path d="M480,0 Q592,75 704,10 Q820,75 1000,5" fill="none" stroke="#2A1F1A" stroke-width="5" opacity=".0"/>{luces}
<g id="hx"><g transform="translate(300,440) scale(.72)">{hijo}</g><g transform="translate(300,610)">{regalo}</g></g>
{arbol}
<g id="mx"><g transform="translate(0,345) scale(.93)">{mama}</g></g>
<rect x="455" y="520" width="520" height="26" rx="6" fill="#A86B3C" {O}/><path d="M485,546 L485,670 M945,546 L945,670" stroke="#2A1F1A" stroke-width="30"/><path d="M485,546 L485,667 M945,546 L945,667" stroke="#A86B3C" stroke-width="18"/>
<g transform="translate(660,400)"><g id="res" style="transform-origin:0px 0px"><path d="{zig}" fill="none" stroke="#2A1F1A" stroke-width="13" stroke-linejoin="round"/><path d="{zig}" fill="none" stroke="#C9CED6" stroke-width="6" stroke-linejoin="round"/></g></g>
{bolsa("t0", 870, 520, "#2F8FA8", 1)}{bolsa("t1", 540, 520, "#4C8C6A", 1)}{bolsa("t2", 660, 520, "#D6453B", 1.05)}
<g id="arms"><path d="M-78,470 Q-62,420 -34,405 M78,470 Q62,420 34,405" fill="none" stroke="#2A1F1A" stroke-width="32" stroke-linecap="round"/><path d="M-78,470 Q-62,420 -34,405 M78,470 Q62,420 34,405" fill="none" stroke="#E2574C" stroke-width="20" stroke-linecap="round"/><circle cx="-32" cy="402" r="16" fill="#C68B64" {O4}/><circle cx="32" cy="402" r="16" fill="#C68B64" {O4}/></g>
{vuelan}</svg>
<div class="ab cnt" id="cnt">🛍️ Revisadas: 0</div>
<div id="nota">Sabía que ibas a buscar aquí, mamá 💛</div>"""
js = r"""
const S=2.7,sp=ez((t-S)/.14),X=[870,540,660];
let x=X[0]+(X[1]-X[0])*ez((t-.75)/.18)+(X[2]-X[1])*ez((t-1.55)/.18);
const rec=ez((t-S)/.16);x+=rec*216;
const dig=t<S?1:0,lau=ez((t-3.15)/.2);
T('mx',`translateX(${x}px)`);T('arms',`translate(${x}px,${dig*Math.sin(t*26)*14}px)`);O('arms',1-ez((t-S)/.06));
T('a',`translateY(${dig*(10+Math.abs(Math.sin(t*9))*22)-lau*Math.abs(Math.sin(t*11))*10}px)`);
T('a_head',`rotate(${dig?Math.sin(t*13)*9:lau*Math.sin(t*5)*5}deg)`);
T('a_eyes',`scale(${1+.55*sp})`);O('a_eyes',1-lau);O('m0',1-sp);O('m1',sp*(1-lau));O('m2',lau);O('rojo',lau);if(t<S-.1)blink('a',t,.4);
// bolsas en la mesa: se sacuden mientras las revisa y salen volando al terminar
[[0,0,.75],[1,.85,1.55],[2,1.65,S]].forEach(([i,a,b])=>{const on=t>=a&&t<b;T('t'+i,`rotate(${on?Math.sin(t*30)*5:0}deg)`);if(i<2)O('t'+i,1-ez((t-b)/.08))});
// bolsas ya revisadas: vuelan en arco y caen al piso
let n=0;const EX=[720,930,600,400,840,505,770,655,885],EY=[712,718,722,722,704,700,722,708,724];
for(let i=0;i<9;i++){const t0=-.2+.27*i,k=(t-t0)/.45,sx=t0<.75?870:(t0<1.55?540:660);
 if(k>=1)n++;const q=cl(k),px=sx+(EX[i]-sx)*q,py=400+(EY[i]-45-400)*q-4*230*q*(1-q);
 O('fl'+i,k>0?1:0);T('fl'+i,`translate(${px}px,${py}px) rotate(${(i%2?1:-1)*(360*q)+(q>=1?0:0)}deg)`)}
$('cnt').textContent='🛍️ Revisadas: '+n;$('cnt').style.color=n>=9?'#FF8A7D':'#7CFF8A';
const w=t>S?1+.35*Math.exp(-(t-S)*4)*Math.sin((t-S)*22):0,h=sp*w;
T('res',`scaleY(${h})`);O('res',sp);O('nota',sp);T('nota',`translateY(${(1-h)*130}px) rotate(${sp*(Math.sin(t*4)*2-1)}deg) scale(${.3+.7*sp})`);
const out=ez((t-3.0)/.25);T('hx',`translateX(${out*72+(1-out)*(12+Math.sin(t*4)*12)}px)`);T('b_head',`rotate(${t<3?8+Math.sin(t*4)*4:Math.sin(t*5)*5}deg)`);
O('reg',out);T('reg',`scale(${.5+.5*out}) translateY(${-Math.abs(Math.sin(t*5))*8*out}px)`);blink('b',t,1.1);
for(let i=0;i<11;i++)O('lu'+i,.45+.55*(Math.sin(t*6+i*2)>0));for(let i=0;i<6;i++)T('ar'+i,`scale(1)`);
"""
html = serie.reel(LABEL, FRASE, stage, js, CTA, css, bg=BG, ac=AC, stage_bg="#FFF1D6")

def extras():
    historia = page(1080, 1920, BG, f'''<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;color:{AC}}}
.card{{position:absolute;top:370px;left:150px;width:780px;border-radius:36px;overflow:hidden;border:8px solid #2A1F1A;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg);background:#fff}}
.card p{{font:900 58px/1.06 Fr;text-align:center;padding:26px 30px}}.hl{{color:{AC}}}
.card img{{width:100%;display:block}}
.q{{position:absolute;top:1230px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}.q span{{color:{AC}}}
.op{{position:absolute;top:1455px;left:0;right:0;text-align:center;font:700 60px Cav,'Noto Color Emoji'}}
.dm{{position:absolute;top:1550px;left:0;right:0;text-align:center;font:900 40px Nu,'Noto Color Emoji';color:#C2413A}}</style>
<div class="lbl">{LABEL}</div><div class="card"><p>{serie.frase_html(FRASE)}</p><img src="file://{HERE}/escena.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🎁 A mi mamá · 🎄 A mis herman@s</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "funky", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "funky", stills=[5.0])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=(.25, .79, 1.33, 1.87, 2.7, 3.05)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
