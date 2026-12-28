"""Cosas de mi mamá #6 (lunes 28-dic-2026) · “Hoy no cocino, hay recalentado”, dijo mi mamá. Van cuatro días.
Uso: python recalentado.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = serie.BG, serie.AC
LABEL, FRASE = "COSAS DE MI MAMÁ #6", "“Hoy no cocino, hay recalentado”, dijo mi mamá. *Van cuatro días.*"
CTA, TITULO = "Envíaselo a quien sigue comiendo recalentado 🍲😂", "Hay *recalentado*"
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

# Calendario que cambia 25 → 28
cal = f'''<rect x="40" y="132" width="120" height="124" rx="10" fill="#fff" {O}/><rect x="40" y="132" width="120" height="40" rx="10" fill="#D6453B" {O}/>
<text x="100" y="162" text-anchor="middle" font-family="Nu" font-weight="900" font-size="26" fill="#fff">DIC</text>
<g id="hoja" style="transform-box:fill-box;transform-origin:50% 0%"><text id="calN" x="100" y="240" text-anchor="middle" font-family="Fr" font-weight="900" font-size="64" fill="#2A1F1A">25</text></g>'''
# Estufa y olla (centro x=520)
estufa = (f'<rect x="400" y="480" width="240" height="152" rx="8" fill="#E9EEF2" {O}/>'
          f'<rect x="425" y="530" width="190" height="70" rx="8" fill="#3A3F45" {O4}/>'
          f'<circle cx="440" cy="502" r="9" fill="#2A1F1A"/><circle cx="600" cy="502" r="9" fill="#2A1F1A"/>'
          f'<rect x="392" y="466" width="256" height="18" rx="5" fill="#C9D1D8" {O4}/>')
fuego = '<g id="fuego">' + "".join(
    f'<path d="M{x},466 Q{x-12},446 {x},428 Q{x+12},446 {x},466Z" fill="#FF8A2A" stroke="#D6453B" stroke-width="3"/>'
    for x in (470, 500, 540, 570)) + '</g>'
# contenido de la olla (crece cada día): arroz, tamal, lechona
monton = (f'<g id="mon" style="transform-box:fill-box;transform-origin:50% 100%">'
          f'<path d="M448,392 Q450,300 520,290 Q590,300 592,392 Z" fill="#FFFDF4" {O4}/>'
          + "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4" fill="#E9E0C6"/>' for x, y in
                    [(480, 360), (505, 330), (540, 340), (560, 370), (500, 375), (530, 310), (575, 350)])
          + f'<rect x="470" y="318" width="44" height="30" rx="6" fill="#4E9A3E" {O4} transform="rotate(-12 492 333)"/>'
          f'<path d="M540,360 Q556,326 584,350 Q574,378 540,360Z" fill="#B5652B" {O4}/></g>')
olla = (f'<path d="M440,388 L600,388 L590,468 L450,468 Z" fill="#8E9AA6" {O}/>'
        f'<rect x="418" y="400" width="26" height="14" rx="6" fill="#5F6B76" {O4}/><rect x="596" y="400" width="26" height="14" rx="6" fill="#5F6B76" {O4}/>'
        f'<text x="520" y="442" text-anchor="middle" font-family="Cav" font-weight="700" font-size="30" fill="#fff">del 24</text>')
tapa = (f'<g id="tapaP"><g id="tapa"><ellipse cx="0" cy="0" rx="92" ry="16" fill="#AAB4BE" {O}/>'
        f'<rect x="-16" y="-26" width="32" height="18" rx="6" fill="#5F6B76" {O4}/></g></g>')
# Plato del hijo
plato = (f'<g id="plato"><ellipse cx="330" cy="520" rx="64" ry="15" fill="#fff" {O4}/>'
         f'<path id="pm" d="M290,514 Q330,470 370,514Z" fill="#FFFDF4" {O4} style="transform-box:fill-box;transform-origin:50% 100%"/></g>')
cuchara = (f'<g id="cuc" style="transform-box:fill-box;transform-origin:90% 90%"><path d="M780,470 L700,330" stroke="#8A5A34" stroke-width="12" stroke-linecap="round"/>'
           f'<path d="M672,318 Q700,286 726,318 Q700,344 672,318Z" fill="#8E9AA6" {O4}/></g>')

# Erupción: piezas de comida que salen de la olla y llenan la cocina
random.seed(28)
pz = []
for i in range(34):
    tx, ty = random.uniform(30, 970), random.uniform(330, 720)
    k = i % 3
    if k == 0:
        sh = f'<ellipse rx="34" ry="24" fill="#FFFDF4" {O4}/><ellipse cx="-8" cy="-4" rx="7" ry="4" fill="#E9E0C6"/><ellipse cx="10" cy="6" rx="7" ry="4" fill="#E9E0C6"/>'
    elif k == 1:
        sh = f'<rect x="-30" y="-20" width="60" height="40" rx="8" fill="#4E9A3E" {O4}/><path d="M0,-20 L0,20" stroke="#2A1F1A" stroke-width="3"/>'
    else:
        sh = f'<path d="M-30,6 Q-10,-30 30,-6 Q20,24 -30,6Z" fill="#B5652B" {O4}/><path d="M-18,0 Q0,-14 18,-4" stroke="#FFD84D" stroke-width="4" fill="none"/>'
    pz.append((tx, ty, random.uniform(-200, 200), random.uniform(0, .45)))
    pz[-1] = pz[-1] + (sh,)
piezas = "".join(f'<g id="p{i}" style="opacity:0"><g id="pi{i}">{s}</g></g>' for i, (_, _, _, _, s) in enumerate(pz))
PZ_JS = "[" + ",".join(f"[{x:.0f},{y:.0f},{r:.0f},{d:.2f}]" for x, y, r, d, _ in pz) + "]"
lava = (f'<path id="lava" d="M0,760 L0,640 Q120,580 270,590 Q380,420 520,380 Q660,420 780,510 Q900,470 1000,540 L1000,760Z" '
        f'fill="#FFFDF4" {O} style="opacity:0;transform-box:fill-box;transform-origin:52% 100%"/>')

css = """.f{font:900 66px/1.05 Fr!important}#cta{font-size:38px!important}.ab{position:absolute}
.floor{position:absolute;left:0;right:0;top:632px;bottom:0;background:#D9C3A0;border-top:6px solid #2A1F1A}
.wall{position:absolute;left:0;right:0;top:0;height:632px;background:repeating-linear-gradient(0deg,#FFF1D6 0 58px,#F3E2C0 58px 62px)}
.cnt{left:200px;top:24px;padding:0 22px;height:78px;border-radius:24px;background:#2A1F1A;color:#7CFF8A;font:900 40px/78px Nu,'Noto Color Emoji';white-space:nowrap;z-index:5}
.bub{position:absolute;background:#fff;border:6px solid #2A1F1A;border-radius:30px;padding:10px 24px;font:900 42px Nu,'Noto Color Emoji';opacity:0;z-index:6;white-space:nowrap;transform-origin:70% 100%}
#pow{position:absolute;left:330px;top:120px;font:900 92px Fr;color:#D6453B;-webkit-text-stroke:3px #2A1F1A;opacity:0;z-index:7}
#ojo{position:absolute;left:270px;top:190px;font:900 70px Nu,'Noto Color Emoji';opacity:0;z-index:6}"""
stage = f"""<div class="wall"></div><div class="floor"></div>
<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
{cal}{estufa}{fuego}{monton}{olla}
<g id="hx"><g transform="translate(210,355) scale(.8)">{hijo}</g></g>
{plato}
<g id="mx"><g transform="translate(850,343) scale(.85)">{mama}</g></g>
{cuchara}
{lava}{piezas}
<g transform="translate(520,388)">{tapa}</g>
</svg>
<div class="ab cnt" id="cnt">🍲 Día de recalentado: 1</div>
<div class="bub" id="b1" style="left:470px;top:130px">Hay recalentado 😌</div>
<div class="bub" id="b2" style="left:470px;top:110px;background:#FFD84D">¡Y todavía queda! 🍲</div>
<div id="pow">¡FUUUM!</div><div id="ojo">😳</div>"""
js = r"""
const S=2.8,DAYS=[0,.7,1.4,2.1],PZ=""" + PZ_JS + r""";
let d=0;DAYS.forEach(x=>{if(t>=x)d++});
$('cnt').textContent='🍲 Día de recalentado: '+d;$('cnt').style.color=d>=4?'#FF8A7D':'#7CFF8A';
$('calN').textContent=String(24+d);
const fl=DAYS.slice(1).map(x=>cl((t-x)/.15)).reduce((a,v,i)=>t>=DAYS[i+1]&&t<DAYS[i+1]+.15?v:a,1);
T('hoja',`scaleY(${.4+.6*fl})`);
// el montón de la olla CRECE cada día (en vez de bajar)
let g=0;DAYS.forEach((x,i)=>{g+=ez((t-x-.35)/.25)});
T('mon',`scale(${.95+.08*g},${.35+.3*g})`);
// el hijo sirve: el plato sube y baja hacia la olla y se llena
let sv=0;DAYS.forEach(x=>{const a=(t-x-.05)/.45;if(a>0&&a<1)sv=Math.sin(a*Math.PI)});
$('plato').setAttribute('transform',`translate(${40*sv},${-30*sv})`);
T('pm',`scaleY(${Math.min(1,.2+.2*d)})`);
T('b_head',`rotate(${t<S?-4+Math.sin(t*3)*3:-8}deg)`);
// fuego titila
T('fuego',`scaleY(${1+.12*Math.sin(t*23)})`);$('fuego').style.transformBox='fill-box';$('fuego').style.transformOrigin='50% 100%';
// mamá contenta, burbuja antes de la sorpresa
const b1=ez((t-.15)/.15)*(1-ez((t-2.7)/.12));O('b1',b1);T('b1',`scale(${.7+.3*b1})`);
const hap=ez((t-3.05)/.3);
T('a_head',`rotate(${Math.sin(t*4)*5}deg)`);
T('a',`translateY(${-Math.abs(Math.sin(t*7))*16*hap}px)`);O('m0',1-hap);O('m2',hap);blink('a',t,.3);
T('cuc',`rotate(${t<S?Math.sin(t*5)*6:-25*hap+Math.sin(t*9)*6*hap}deg)`);
const b2=ez((t-3.1)/.18);O('b2',b2);T('b2',`scale(${.6+.4*b2}) rotate(${-3*b2}deg)`);
// sorpresa: la tapa sale volando y la olla hace erupción
const tp=cl((t-S)/.9);
$('tapaP').setAttribute('transform',t>S?`translate(${-620*tp},${-700*tp})`:`translate(0,${Math.sin(t*30)*2*cl((t-2)/.8)})`);
T('tapa',`rotate(${-540*tp}deg)`);
const lv=ez((t-S-.1)/.6);O('lava',t>S+.08?1:0);T('lava',`scale(${.15+.85*lv},${lv})`);
PZ.forEach((p,i)=>{const a=cl((t-S-p[3]*.6)/.5);O('p'+i,a>0?1:0);
 const x=520+(p[0]-520)*a,y=380+(p[1]-380)*a-260*Math.sin(a*Math.PI);
 $('p'+i).setAttribute('transform',`translate(${x},${y})`);T('pi'+i,`rotate(${p[2]*a}deg) scale(${.5+.5*a})`)});
const pw=ez((t-S)/.1)*(1-ez((t-S-.3)/.15));O('pow',pw);T('pow',`scale(${.6+.5*pw}) rotate(-8deg)`);
const sur=ez((t-2.95)/.2);T('b_eyes',`scale(${1+.6*sur})`);if(t<2.95)blink('b',t,1.1);O('h0',1-sur);O('h2',sur);
O('ojo',sur);T('ojo',`translateY(${Math.sin(t*6)*5}px)`);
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
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🍲 A mi mamá · 😂 Al grupo de la familia</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))


if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "funky", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "funky", stills=[5.0])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=(.05, .75, 1.45, 2.15, 2.8, 3.1)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
