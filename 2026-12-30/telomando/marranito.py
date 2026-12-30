"""Reel de superación (miércoles 30-dic-2026) · Una moneda diaria parecía poquito. Mira el marranito.
Uso: python marranito.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = "#D9EDCB", "#D6453B"
LABEL, FRASE = "POQUITO A POCO", "Una moneda diaria parecía poquito. *Mira el marranito.*"
CTA, TITULO = "Envíaselo al que está ahorrando 🐷💪", "Mira el *marranito*"
O4 = O.replace('width="6"', 'width="4"')

ella = persona("a", 0, 0, "#C68B64", "#3A2418", "#E2574C", "mujer")
sm = '<path d="M-22,40 Q0,60 22,40" fill="none" ' + O + '/>'
assert sm in ella
ella = ella.replace(sm, f'<g id="m0">{sm}</g><g id="m2" style="opacity:0"><path d="M-32,34 L32,34 Q28,72 0,72 Q-28,72 -32,34Z" fill="#7A2A22" {O}/></g>', 1)

cal = f'''<rect x="40" y="132" width="150" height="124" rx="10" fill="#fff" {O}/><rect x="40" y="132" width="150" height="40" rx="10" fill="#D6453B" {O}/>
<text x="115" y="162" text-anchor="middle" font-family="Nu" font-weight="900" font-size="24" fill="#fff">2026</text>
<g id="hoja" style="transform-box:fill-box;transform-origin:50% 0%"><text id="calN" x="115" y="236" text-anchor="middle" font-family="Fr" font-weight="900" font-size="52" fill="#2A1F1A">ENE</text></g>'''
mesa = (f'<g id="mesa"><rect x="250" y="470" width="400" height="26" rx="6" fill="#A0673A" {O}/>'
        f'<rect x="280" y="496" width="22" height="136" fill="#8A5A34" {O4}/><rect x="598" y="496" width="22" height="136" fill="#8A5A34" {O4}/></g>')
# Marranito de barro: origen en el centro de la base
flores = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#FFD84D" stroke="#2A1F1A" stroke-width="3"/><circle cx="{x}" cy="{y}" r="3" fill="#D6453B"/>'
                 for x, y in [(-40, -95), (10, -60), (-10, -110), (40, -95), (-55, -55)])
cerdo = (f'<path d="M-96,-66 Q-128,-86 -112,-104 Q-100,-114 -110,-124" fill="none" {O4}/>'
         + "".join(f'<rect x="{x}" y="-30" width="26" height="32" rx="6" fill="#C96F45" {O4}/>' for x in (-70, -34, 14, 48))
         + f'<ellipse cx="0" cy="-78" rx="100" ry="66" fill="#E08A5C" {O}/>' + flores
         + f'<rect x="-26" y="-148" width="52" height="12" rx="6" fill="#2A1F1A"/>'
         + f'<path d="M50,-130 L66,-168 L84,-126Z" fill="#C96F45" {O4}/>'
         + f'<ellipse cx="102" cy="-76" rx="18" ry="24" fill="#F2A07A" {O4}/><circle cx="98" cy="-84" r="4" fill="#2A1F1A"/><circle cx="98" cy="-68" r="4" fill="#2A1F1A"/>'
         + f'<ellipse cx="64" cy="-98" rx="7" ry="10" fill="#2A1F1A"/>'
         + f'<path d="M50,-60 Q64,-50 78,-60" fill="none" stroke="#2A1F1A" stroke-width="4" stroke-linecap="round"/>'
         + f'<g id="grieta" style="opacity:0"><path d="M-20,-140 L-6,-110 L-26,-84 L-4,-56 L-18,-20" fill="none" stroke="#2A1F1A" stroke-width="5"/>'
           f'<path d="M30,-140 L20,-112 L42,-90" fill="none" stroke="#2A1F1A" stroke-width="4"/></g>')
marr = f'<g id="mP"><g id="marr">{cerdo}</g></g>'
moneda = f'<g id="mon"><ellipse rx="20" ry="20" fill="#FFC93C" {O4}/><text y="9" text-anchor="middle" font-family="Fr" font-weight="900" font-size="24" fill="#B07A10">$</text></g>'
escalera = (f'<g id="esc" style="opacity:0"><path d="M790,632 L820,250 M890,632 L860,250" stroke="#8A5A34" stroke-width="14" stroke-linecap="round"/>'
            + "".join(f'<path d="M{794+ (632-y)*30/382:.0f},{y} L{886-(632-y)*30/382:.0f},{y}" stroke="#8A5A34" stroke-width="10" stroke-linecap="round"/>'
                      for y in (570, 500, 430, 360, 290)) + '</g>')
martillo = (f'<g id="hamP"><g id="ham"><rect x="-8" y="-10" width="16" height="120" rx="6" fill="#A0673A" {O4}/>'
            f'<rect x="-40" y="-40" width="80" height="36" rx="6" fill="#6E7883" {O4}/></g></g>')

random.seed(30)
CN = []
for i in range(40):
    CN.append((random.uniform(30, 970), random.uniform(560, 730), random.uniform(0, .35), random.uniform(-260, 260)))
coins = "".join(f'<g id="c{i}" style="opacity:0"><ellipse rx="22" ry="22" fill="#FFC93C" {O4}/><ellipse rx="10" ry="10" fill="none" stroke="#B07A10" stroke-width="3"/></g>' for i in range(len(CN)))
CN_JS = "[" + ",".join(f"[{x:.0f},{y:.0f},{d:.2f},{h:.0f}]" for x, y, d, h in CN) + "]"
random.seed(7)
pila_coins = "".join(f'<ellipse cx="{random.uniform(10, 990):.0f}" cy="{random.uniform(585, 750):.0f}" rx="22" ry="12" fill="#FFD95A" stroke="#B07A10" stroke-width="3"/>' for _ in range(70))
pila = (f'<g id="pila" style="opacity:0"><path d="M0,760 L0,600 Q80,570 170,590 Q260,560 360,585 Q470,555 560,582 Q660,556 760,584 Q870,560 1000,590 L1000,760Z" fill="#FFC93C" {O}/>{pila_coins}</g>')

css = """.f{font:900 74px/1.05 Fr!important}#cta{font-size:38px!important}.ab{position:absolute}
.floor{position:absolute;left:0;right:0;top:632px;bottom:0;background:#D9C3A0;border-top:6px solid #2A1F1A}
.wall{position:absolute;left:0;right:0;top:0;height:632px;background:repeating-linear-gradient(90deg,#FFF1D6 0 58px,#F3E2C0 58px 62px)}
.cnt{left:230px;top:24px;padding:0 22px;height:78px;border-radius:24px;background:#2A1F1A;color:#7CFF8A;font:900 42px/78px Nu,'Noto Color Emoji';white-space:nowrap;z-index:5}
.bub{position:absolute;background:#fff;border:6px solid #2A1F1A;border-radius:30px;padding:10px 24px;font:900 42px Nu,'Noto Color Emoji';opacity:0;z-index:6;white-space:nowrap;transform-origin:80% 100%}
#pow{position:absolute;left:250px;top:150px;font:900 96px Fr;color:#D6453B;-webkit-text-stroke:3px #2A1F1A;opacity:0;z-index:7}"""
stage = f"""<div class="wall"></div><div class="floor"></div>
<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
{cal}{mesa}{escalera}{marr}{moneda}
<g id="ax">{ella}</g>
{martillo}{pila}{coins}
</svg>
<div class="ab cnt" id="cnt">🪙 Días: 1</div>
<div class="bub" id="b1" style="left:300px;top:130px">¡Sí sumó! 🪙🎉</div>
<div id="pow">¡CRAC!</div>"""
js = r"""
const S=2.8,TAP=3.4,M=['ENE','FEB','MAR','ABR','MAY','JUN','JUL','AGO','SEP','OCT','NOV','DIC'],CN=""" + CN_JS + r""";
const p=cl(t/2.6),dias=Math.round(1+364*p);
$('cnt').textContent='🪙 Días: '+dias;$('cnt').style.color=dias>=365?'#FFD84D':'#7CFF8A';
const mi=Math.min(11,Math.floor(p*12));$('calN').textContent=M[mi];
const ph=(p*12)%1;T('hoja',`scaleY(${t>.2&&t<2.6?.5+.5*cl(ph/.25):1})`);
// el marranito engorda poquito a poco y luego se vuelve gigante
const g=ez((t-S)/.35);
const sc=(.62+.38*p)*(1-g)+2.95*g, x=450*(1-g)+350*g, y=470*(1-g)+632*g;
$('mP').setAttribute('transform',`translate(${x},${y}) scale(${sc})`);
T('marr',`scaleY(${1+.04*Math.sin(t*12)*(t<S?1:0)})`);$('marr').style.transformBox='fill-box';$('marr').style.transformOrigin='50% 100%';
O('mesa',1-g);
// moneda diaria que cae en la ranura
const ct=(t%.26)/.26, slot=470-148*(.62+.38*p);
$('mon').setAttribute('transform',`translate(450,${170+(slot-170)*ct*ct})`);O('mon',t<2.6?(ct<.9?1:0):0);
// ELLA: junto a la mesa; luego sube a la escalera con el martillo
const up=ez((t-S-.05)/.3);
$('ax').setAttribute('transform',`translate(${800+20*up},${360-170*up}) scale(.8)`);
O('esc',ez((t-S)/.2));
blink('a',t,.4);T('a_head',`rotate(${Math.sin(t*4)*4}deg)`);
const sw=t<TAP-.15?0:(t<TAP?ez((t-TAP+.15)/.15):1);
O('hamP',up*(1-ez((t-TAP-.25)/.2)));$('hamP').setAttribute('transform',`translate(${745},${220})`);
T('ham',`rotate(${-30-70*sw+ (t>TAP? 100*ez((t-TAP)/.3):0)}deg)`);$('ham').style.transformBox='fill-box';$('ham').style.transformOrigin='50% 95%';
// golpe: grieta, ¡CRAC! y lluvia de monedas
O('grieta',t>TAP?1:0);
const br=ez((t-TAP-.12)/.2);O('mP',1-br);
const pw=ez((t-TAP)/.08)*(1-ez((t-TAP-.45)/.15));O('pow',pw);T('pow',`scale(${.6+.5*pw}) rotate(-8deg)`);
CN.forEach((c,i)=>{const a=cl((t-TAP-.05-c[2])/.55);O('c'+i,a>0&&a<1?1:(a>=1?1:0));
 const cx=400+(c[0]-400)*a,cy=330+(c[1]-330)*a-c[3]*Math.sin(a*Math.PI)-120*Math.sin(a*Math.PI);
 $('c'+i).setAttribute('transform',`translate(${cx},${cy}) scale(${.6+.4*a},1)`)});
const pl=ez((t-TAP-.2)/.6);O('pila',pl>0?1:0);$('pila').setAttribute('transform',`translate(0,${200*(1-pl)})`);
// ella feliz, salta en la escalera
const hap=ez((t-TAP-.3)/.25);O('m0',1-hap);O('m2',hap);
T('a',`translateY(${-Math.abs(Math.sin(t*7))*18*hap}px)`);
const b1=ez((t-TAP-.4)/.2);O('b1',b1);T('b1',`scale(${.6+.4*b1}) rotate(${-3*b1}deg)`);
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
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🐷 Al que ahorra · 💪 Al que empieza en enero</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))


if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "romantic", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "romantic", stills=[4.6])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "romantic", pops=(.5, 1.0, 1.5, 2.0, 2.8, 3.4, 3.6)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
