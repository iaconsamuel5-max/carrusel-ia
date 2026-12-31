"""Cosas de mi mamá #7 (jueves 31-dic-2026) · “Este año algo pequeñito”, dijo mi mamá. Llegaron cuarenta.
Uso: python pequenito.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = serie.BG, serie.AC
LABEL, FRASE = "COSAS DE MI MAMÁ #7", "“Este año algo pequeñito”, dijo mi mamá. *Llegaron cuarenta.*"
CTA, TITULO = "Envíaselo a tu mamá (la del «algo pequeñito») 🍲😂", "Este año algo *pequeñito*"
O4 = O.replace('width="6"', 'width="4"')

mama = persona("a", 0, 0, "#C68B64", "#3A2418", "#E2574C", "mujer")
apron = (f'<path d="M-62,175 L62,175 L80,335 L-80,335 Z" fill="#FFD84D" {O}/><path d="M-62,175 Q0,120 62,175" fill="none" {O}/>')
mama = mama.replace('<g id="a_head">', apron + '<g id="a_head">', 1)
sm = '<path d="M-22,40 Q0,60 22,40" fill="none" ' + O + '/>'
assert sm in mama
mama = mama.replace(sm, f'<g id="m0">{sm}</g><g id="m2" style="opacity:0"><path d="M-32,34 L32,34 Q28,72 0,72 Q-28,72 -32,34Z" fill="#7A2A22" {O}/></g>', 1)
hijo = persona("b", 0, 0, "#8D5A3B", "#1E1E1E", "#2F5D8A", "hombre", mouth="flat")
fl = '<path d="M-16,46 L16,46" fill="none" ' + O + '/>'
assert fl in hijo
hijo = hijo.replace(fl, f'<g id="h0">{fl}</g><g id="h2" style="opacity:0"><ellipse cx="0" cy="50" rx="14" ry="18" fill="#7A2A22" {O4}/></g>', 1)

# ---------- escena (coordenadas de escena: casa 0..1000, calle 1040..1900) ----------
casa = (f'<rect x="-50" y="-900" width="1050" height="1532" fill="#FFF1D6"/>'
        + "".join(f'<rect x="-50" y="{y}" width="1050" height="4" fill="#F3E2C0"/>' for y in range(-880, 632, 62))
        + f'<rect x="-50" y="632" width="1090" height="200" fill="#D9C3A0" {O}/>')
calle = (f'<rect x="1040" y="-900" width="900" height="1532" fill="#1F2E52"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF6C8"/>' for x, y, r in
                   [(1120, 120, 4), (1260, 40, 3), (1400, 160, 5), (1560, 60, 3), (1700, 140, 4), (1820, 30, 3),
                    (1180, -200, 4), (1350, -320, 3), (1620, -150, 4), (1780, -380, 5), (1480, -40, 3)])
         + f'<circle cx="1640" cy="-120" r="46" fill="#FFF6C8"/>'
         + f'<rect x="1040" y="632" width="900" height="200" fill="#7E8791" {O}/>'
         + f'<rect x="1100" y="690" width="90" height="12" fill="#fff"/><rect x="1300" y="690" width="90" height="12" fill="#fff"/><rect x="1500" y="690" width="90" height="12" fill="#fff"/><rect x="1700" y="690" width="90" height="12" fill="#fff"/>'
         + f'<rect x="1650" y="250" width="16" height="382" fill="#3A3F45"/><path d="M1658,250 L1610,250" stroke="#3A3F45" stroke-width="14"/>'
         + f'<ellipse cx="1606" cy="262" rx="26" ry="14" fill="#FFD84D" {O4}/>'
         # guirnalda de banderines en la calle
         + '<path d="M1040,300 Q1400,380 1900,290" fill="none" stroke="#2A1F1A" stroke-width="3"/>'
         + "".join(f'<path d="M{x},{y} l18,0 l-9,26z" fill="{c}"/>' for x, y, c in
                   [(1090, 310, "#FFD84D"), (1170, 328, "#E2574C"), (1250, 342, "#4E9A3E"), (1330, 350, "#2BB3F3"),
                    (1410, 352, "#FFD84D"), (1490, 348, "#E2574C"), (1570, 340, "#4E9A3E"), (1650, 328, "#2BB3F3"),
                    (1730, 314, "#FFD84D"), (1810, 300, "#E2574C")]))
pared = f'<rect x="1000" y="-900" width="44" height="1532" fill="#E8D3AE" {O}/>'
grieta = ('<g id="grieta" style="opacity:0"><path d="M1000,430 L1044,430 L1044,610 L1000,610 Z" fill="#1F2E52"/>'
          '<path d="M1000,430 l14,-30 l10,22 l12,-34 M1000,610 l16,26 l12,-20 l14,30" fill="none" stroke="#2A1F1A" stroke-width="5"/></g>')
random.seed(31)
ladrillos = "".join(f'<rect id="l{i}" x="-16" y="-10" width="32" height="20" rx="3" fill="#C8643C" {O4} style="opacity:0"/>' for i in range(7))
LD_JS = "[" + ",".join(f"[{random.uniform(-60, 120):.0f},{random.uniform(-260, -80):.0f},{random.uniform(-300, 300):.0f}]" for _ in range(7)) + "]"

puerta = (f'<rect x="620" y="300" width="170" height="332" fill="#3A2418" {O}/>'
          + "".join(f'<g id="g{i}" style="opacity:0"><circle cx="{650 + (i % 3) * 55}" cy="{350 + (i // 3) * 62}" r="26" fill="{c}" {O4}/>'
                    f'<circle cx="{641 + (i % 3) * 55}" cy="{347 + (i // 3) * 62}" r="3.5" fill="#2A1F1A"/><circle cx="{659 + (i % 3) * 55}" cy="{347 + (i // 3) * 62}" r="3.5" fill="#2A1F1A"/></g>'
                    for i, c in enumerate(["#C68B64", "#8D5A3B", "#E3B48E", "#B97A52", "#C68B64", "#8D5A3B", "#E3B48E", "#B97A52", "#C68B64"]))
          + f'<g id="hoja" style="transform-box:fill-box;transform-origin:0% 50%"><rect x="620" y="300" width="170" height="332" fill="#A8693A" {O}/>'
          f'<circle cx="770" cy="470" r="9" fill="#FFD84D" {O4}/></g>')
# sillas plásticas apiladas que carga el hijo
SC = ["#E2574C", "#2BB3F3", "#4E9A3E", "#FFD84D", "#FF8A2A", "#E2574C", "#2BB3F3", "#4E9A3E"]
sillas = "".join(f'<g id="s{i}" style="opacity:0"><path d="M832,{240 - i * 26} L912,{240 - i * 26} L906,{258 - i * 26} L838,{258 - i * 26}Z" fill="{c}" {O4}/>'
                 f'<path d="M842,{240 - i * 26} L846,{200 - i * 26} L898,{200 - i * 26} L902,{240 - i * 26}" fill="none" stroke="{c}" stroke-width="8"/></g>'
                 for i, c in enumerate(SC))
# invitados sentados a lo largo de la mesa (aparecen con la mesa larga)
random.seed(7)
inv = []
for i in range(30):
    x = 640 + i * 34
    skin = random.choice(["#C68B64", "#8D5A3B", "#E3B48E", "#B97A52", "#F0C9A4"])
    hair = random.choice(["#1E1E1E", "#3A2418", "#6B3B22", "#9A9A9A", "#C9A227"])
    shirt = random.choice(["#E2574C", "#2F5D8A", "#4E9A3E", "#FFD84D", "#8E5AB5", "#FF8A2A"])
    y = 470 + (i % 2) * 6
    inv.append(f'<g id="i{i}" style="opacity:0"><rect x="{x - 18}" y="{y + 14}" width="36" height="40" rx="12" fill="{shirt}" {O4}/>'
               f'<circle cx="{x}" cy="{y}" r="19" fill="{skin}" {O4}/><path d="M{x - 19},{y - 4} Q{x},{y - 30} {x + 19},{y - 4}" fill="{hair}" stroke="#2A1F1A" stroke-width="3"/>'
               f'<path d="M{x - 7},{y + 7} Q{x},{y + 13} {x + 7},{y + 7}" fill="none" stroke="#2A1F1A" stroke-width="3"/></g>')
invitados = "".join(inv)
# mesa que se estira (de 260-560 a 260-1880)
mesa = (f'<g id="patas"><rect x="276" y="534" width="14" height="98" fill="#8A5A34" {O4}/><rect id="pataD" x="530" y="534" width="14" height="98" fill="#8A5A34" {O4}/></g>'
        + "".join(f'<rect id="pl{i}" x="{700 + i * 200}" y="534" width="14" height="98" fill="#8A5A34" {O4} style="opacity:0"/>' for i in range(5))
        + f'<rect id="mesa" x="260" y="508" width="300" height="30" rx="6" fill="#FFFDF4" {O}/>'
        + f'<path id="mantel" d="M260,538 L560,538" stroke="#E2574C" stroke-width="10" stroke-dasharray="20 14"/>')
platos = "".join(f'<g id="pt{i}" style="opacity:{1 if i < 4 else 0}"><ellipse cx="{300 + i * 70 if i < 4 else 600 + (i - 4) * 29}" cy="506" rx="{24 if i < 4 else 15}" ry="{8 if i < 4 else 5}" fill="#fff" {O4}/></g>' for i in range(40))
# olla gigante de sancocho
olla = (f'<g id="ollaP" transform="translate(1330,508)"><g id="olla" style="transform-box:fill-box;transform-origin:50% 100%">'
        f'<path d="M-170,-230 L170,-230 L150,0 L-150,0 Z" fill="#8E9AA6" {O}/>'
        f'<ellipse cx="0" cy="-232" rx="176" ry="30" fill="#E9B44C" {O}/>'
        f'<ellipse cx="-60" cy="-236" rx="26" ry="10" fill="#FFE38A"/><ellipse cx="50" cy="-230" rx="30" ry="10" fill="#FFE38A"/>'
        f'<rect x="-30" y="-248" width="60" height="18" rx="8" fill="#4E9A3E"/>'
        f'<rect x="-210" y="-190" width="44" height="22" rx="8" fill="#5F6B76" {O4}/><rect x="166" y="-190" width="44" height="22" rx="8" fill="#5F6B76" {O4}/>'
        f'<text x="0" y="-90" text-anchor="middle" font-family="Fr" font-weight="900" font-size="58" fill="#fff">SANCOCHO</text>'
        + "".join(f'<path id="v{k}" d="M{x},-270 q-22,-40 0,-80 q22,-40 0,-80" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".85"/>' for k, x in enumerate((-90, 0, 90)))
        + '</g></g>')

css = """.f{font:900 66px/1.05 Fr!important}#cta{font-size:38px!important}.ab{position:absolute}
.cnt{left:200px;top:24px;padding:0 22px;height:78px;border-radius:24px;background:#2A1F1A;color:#7CFF8A;font:900 40px/78px Nu,'Noto Color Emoji';white-space:nowrap;z-index:5}
.bub{position:absolute;background:#fff;border:6px solid #2A1F1A;border-radius:30px;padding:10px 24px;font:900 42px Nu,'Noto Color Emoji';opacity:0;z-index:6;white-space:nowrap;transform-origin:20% 100%}
.ding{position:absolute;font:900 40px Fr;color:#D6453B;-webkit-text-stroke:2px #2A1F1A;opacity:0;z-index:6}
#pow{position:absolute;left:520px;top:300px;font:900 92px Fr;color:#D6453B;-webkit-text-stroke:3px #2A1F1A;opacity:0;z-index:7}"""
stage = f"""<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
<g id="cam">{calle}{casa}{puerta}
<g id="hx"><g transform="translate(870,345) scale(.72)">{hijo}</g></g>{sillas}
<g id="mx"><g transform="translate(150,335) scale(.8)">{mama}</g></g>
{pared}{grieta}{invitados}{mesa}{platos}{olla}{ladrillos}</g>
</svg>
<div class="ab cnt" id="cnt">🚪 Invitados: 4</div>
<div class="bub" id="b1" style="left:250px;top:150px">Solo nosotros 😌</div>
<div class="bub" id="b2" style="left:40px;top:120px;background:#FFD84D">¡Alcanza para todos! 🍲</div>
<div class="ding" id="d1" style="left:600px;top:95px">¡DING DONG!</div>
<div id="pow">¡CRAC!</div>"""
js = r"""
const S=2.8,LD=""" + LD_JS + r""";
// invitados: 4 -> 40 entre 0,2 y 2,6 s
const n=t<S?4+Math.round(36*ez((t-.2)/2.4)):40;
$('cnt').textContent='🚪 Invitados: '+n;$('cnt').style.color=n>=40?'#FF8A7D':'#7CFF8A';
// timbre que suena una y otra vez
const dd=Math.sin(t*9)>0&&t>.2&&t<2.75?1:0;O('d1',dd);T('d1',`rotate(${Math.sin(t*20)*6}deg)`);
T('hoja',`scaleX(${t>.2&&t<S?.25+.15*Math.sin(t*6):1})`);
const k=Math.min(9,Math.floor((n-4)/4));for(let i=0;i<9;i++)O('g'+i,i<k&&t<S?1:0);
// el hijo carga sillas que se apilan
const ns=Math.min(8,1+Math.floor((n-4)/5));for(let i=0;i<8;i++)O('s'+i,i<ns&&t<S?1:0);
T('b_head',`rotate(${t<S?Math.sin(t*5)*5:-6}deg)`);
$('hx').setAttribute('transform',`translate(0,${t<S?-Math.abs(Math.sin(t*8))*8:0})`);
// mamá tranquila, luego feliz
const b1=ez((t-.15)/.15)*(1-ez((t-2.7)/.12));O('b1',b1);T('b1',`scale(${.7+.3*b1})`);
const hap=ez((t-3.0)/.3);
T('a_head',`rotate(${Math.sin(t*4)*5}deg)`);O('m0',1-hap);O('m2',hap);blink('a',t,.3);
const jal=ez((t-S)/.25)*(1-ez((t-S-.45)/.2));
$('mx').setAttribute('transform',`translate(${-30*jal},${-Math.abs(Math.sin(t*7))*16*hap})`);
// la mesa se estira y atraviesa la pared hasta la calle
const st=ez((t-S)/.55),xr=560+1130*st;
$('mesa').setAttribute('width',xr-260);$('mantel').setAttribute('d',`M260,538 L${xr},538`);
$('pataD').setAttribute('x',xr-30);
for(let i=0;i<5;i++)O('pl'+i,xr>720+i*200?1:0);
for(let i=4;i<40;i++)O('pt'+i,xr>620+(i-4)*29?1:0);
for(let i=0;i<30;i++){const a=ez((t-S-.15-i*.012)/.2);O('i'+i,xr>660+i*34?a:0)}
O('grieta',t>S+.18?1:0);
LD.forEach((l,i)=>{const a=cl((t-S-.18)/.6);O('l'+i,a>0&&a<1?1:0);$('l'+i).setAttribute('transform',`translate(${1022+l[0]*a},${520+l[1]*a+300*a*a}) rotate(${l[2]*a})`)});
const pw=ez((t-S-.15)/.1)*(1-ez((t-S-.5)/.15));O('pow',pw);T('pow',`scale(${.6+.5*pw}) rotate(-8deg)`);
// la cámara se aleja para mostrar la mesa hasta la calle
const z=ez((t-S-.3)/.6),sc=1-.42*z;
$('cam').setAttribute('transform',`translate(0,${760*(1-sc)}) scale(${sc})`);
// olla gigante de sancocho
const ol=ez((t-3.2)/.35);T('olla',`scale(${ol*(1+.04*Math.sin(t*6))})`);
for(let i=0;i<3;i++)$('v'+i).setAttribute('transform',`translate(0,${-((t*60+i*25)%40)})`);
const sur=ez((t-2.9)/.2);T('b_eyes',`scale(${1+.6*sur})`);if(t<2.9)blink('b',t,1.1);O('h0',1-sur);O('h2',sur);
const b2=ez((t-3.15)/.18);O('b2',b2);T('b2',`scale(${.6+.4*b2}) rotate(${-3*b2}deg)`);
"""
html = serie.reel(LABEL, FRASE, stage, js, CTA, css, bg=BG, ac=AC, stage_bg="#FFF1D6")


def extras():
    historia = page(1080, 1920, BG, f'''<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;color:{AC}}}
.card{{position:absolute;top:370px;left:150px;width:780px;border-radius:36px;overflow:hidden;border:8px solid #2A1F1A;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg);background:#fff}}
.card p{{font:900 46px/1.06 Fr;text-align:center;padding:26px 30px}}.hl{{color:{AC}}}
.card img{{width:100%;display:block}}
.q{{position:absolute;top:1250px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}.q span{{color:{AC}}}
.op{{position:absolute;top:1470px;left:0;right:0;text-align:center;font:700 58px Cav,'Noto Color Emoji'}}
.dm{{position:absolute;top:1560px;left:0;right:0;text-align:center;font:900 40px Nu,'Noto Color Emoji';color:#C2413A}}</style>
<div class="lbl">{LABEL}</div><div class="card"><p>{serie.frase_html(FRASE)}</p><img src="file://{HERE}/escena.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🍲 A mi mamá · 🎉 A la que invita a todos</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))


if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "funky", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "funky", stills=[5.0])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=(.3, .9, 1.5, 2.1, 2.8, 2.98, 3.2)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
