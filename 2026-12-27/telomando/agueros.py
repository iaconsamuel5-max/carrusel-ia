"""Cosas de mi mamá #5 (domingo 27-dic-2026) · “Yo no creo en agüeros”, dijo mi mamá. Tiene la maleta lista.
Uso: python agueros.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = serie.BG, serie.AC
LABEL, FRASE = "COSAS DE MI MAMÁ #5", "“Yo no creo en agüeros”, dijo mi mamá. *Tiene la maleta lista.*"
CTA, TITULO = "Envíaselo a tu mamá (la que “no cree”) 🍇😂", "Yo no creo en *agüeros*"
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

# Mesa con el platico de uvas, las lentejas
mesa = (f'<rect x="560" y="470" width="250" height="18" rx="5" fill="#8A5A34" {O4}/>'
        f'<rect x="578" y="488" width="16" height="144" fill="#8A5A34" {O4}/><rect x="776" y="488" width="16" height="144" fill="#8A5A34" {O4}/>')
plato = f'<ellipse cx="640" cy="466" rx="66" ry="14" fill="#fff" {O4}/>'
GR = [(612, 452), (634, 452), (656, 452), (678, 452), (602, 434), (624, 434), (646, 434), (668, 434),
      (614, 416), (636, 416), (658, 416), (636, 398)]
uvas = "".join(f'<g id="u{i}" style="opacity:0"><circle cx="{x}" cy="{y}" r="12" fill="#7B3FA0" {O4}/>'
               f'<circle cx="{x-4}" cy="{y-4}" r="3" fill="#fff" opacity=".7"/></g>' for i, (x, y) in enumerate(GR))
lentejas = (f'<g id="len" style="opacity:0"><path d="M712,440 L792,440 Q788,470 752,470 Q716,470 712,440Z" fill="#E2574C" {O4}/>'
            + "".join(f'<circle cx="{722+k*9}" cy="{437 - (k%2)*3}" r="5" fill="#B5833E"/>' for k in range(8))
            + f'<text x="752" y="415" text-anchor="middle" font-family="Cav" font-weight="700" font-size="30" fill="#2A1F1A">lentejas</text></g>')
# Zapato con billete y escoba
zapato = (f'<g id="zap" style="opacity:0"><rect x="458" y="642" width="72" height="40" rx="6" fill="#7CBF6A" {O4}/>'
          f'<text x="494" y="670" text-anchor="middle" font-family="Nu" font-weight="900" font-size="22" fill="#1E4A1A">$</text>'
          f'<path d="M440,700 Q440,660 480,664 L560,676 Q590,682 590,700 Z" fill="#2A1F1A" {O4}/></g>')
escoba = (f'<g id="esc" style="opacity:0"><path d="M520,250 L548,600" stroke="#B5833E" stroke-width="12" stroke-linecap="round"/>'
          f'<path d="M520,596 L578,596 L592,676 L510,676 Z" fill="#F2C230" {O4}/>'
          + "".join(f'<path d="M{520+k*12},640 L{518+k*12},674" stroke="#B5833E" stroke-width="3"/>' for k in range(7)) + '</g>')
# Clóset (derecha)
closet = f'''<rect x="830" y="120" width="160" height="512" fill="#5A3A22" {O}/>
<g id="pI" style="transform-box:fill-box;transform-origin:0% 50%"><rect x="830" y="120" width="80" height="512" fill="#A0703E" {O}/><circle cx="898" cy="380" r="8" fill="#FFD84D" {O4}/></g>
<g id="pD" style="transform-box:fill-box;transform-origin:100% 50%"><rect x="910" y="120" width="80" height="512" fill="#A0703E" {O}/><circle cx="922" cy="380" r="8" fill="#FFD84D" {O4}/></g>'''
# Calendario
cal = f'''<rect x="40" y="132" width="110" height="118" rx="10" fill="#fff" {O}/><rect x="40" y="132" width="110" height="38" rx="10" fill="#D6453B" {O}/>
<text x="95" y="160" text-anchor="middle" font-family="Nu" font-weight="900" font-size="26" fill="#fff">DIC</text>
<text x="95" y="234" text-anchor="middle" font-family="Fr" font-weight="900" font-size="62" fill="#2A1F1A">27</text>'''
# Maleta (coordenadas locales: base en y=0, centro x=0)
maleta = f'''<g id="mal" style="opacity:0"><g id="mali">
<path d="M-50,-330 L-50,-380 L50,-380 L50,-330" fill="none" stroke="#2A1F1A" stroke-width="14" stroke-linejoin="round"/>
<rect x="-140" y="-335" width="280" height="310" rx="30" fill="#2F8FA8" {O}/>
<path d="M-70,-335 L-70,-25 M70,-335 L70,-25" stroke="#1F6E84" stroke-width="10"/>
<rect x="-140" y="-200" width="280" height="22" fill="#FFD84D" {O4}/>
<g id="w1" transform="translate(-95,-10)"><g id="w1i"><circle r="20" fill="#2A1F1A"/><path d="M-14,0 L14,0" stroke="#fff" stroke-width="5"/></g></g>
<g id="w2" transform="translate(95,-10)"><g id="w2i"><circle r="20" fill="#2A1F1A"/><path d="M-14,0 L14,0" stroke="#fff" stroke-width="5"/></g></g>
<path d="M-40,-336 Q-90,-390 -60,-400 Q-30,-405 0,-338 Q30,-405 60,-400 Q90,-390 40,-336 Z" fill="#FFD84D" {O4}/>
<circle cx="0" cy="-340" r="14" fill="#F2C230" {O4}/>
<path d="M0,-326 L-10,-160" stroke="#2A1F1A" stroke-width="4"/>
<g transform="translate(-100,-165) rotate(-5)"><rect x="-10" y="0" width="200" height="104" rx="10" fill="#FFF6D0" {O4}/>
<text x="90" y="44" text-anchor="middle" font-family="Fr" font-weight="900" font-size="40" fill="#D6453B">31-DIC</text>
<text x="90" y="74" text-anchor="middle" font-family="Cav" font-weight="700" font-size="28" fill="#2A1F1A">vuelta a la</text>
<text x="90" y="98" text-anchor="middle" font-family="Cav" font-weight="700" font-size="28" fill="#2A1F1A">manzana</text></g>
</g></g>'''

css = """.f{font:900 70px/1.05 Fr!important}#cta{font-size:40px!important}.ab{position:absolute}
.floor{position:absolute;left:0;right:0;top:632px;bottom:0;background:#E8C79A;border-top:6px solid #2A1F1A}
.wall{position:absolute;left:0;right:0;top:0;height:632px;background:repeating-linear-gradient(90deg,#FFF1D6 0 60px,#FCE8C4 60px 120px)}
.cnt{left:200px;top:24px;padding:0 22px;height:78px;border-radius:24px;background:#2A1F1A;color:#7CFF8A;font:900 42px/78px Nu,'Noto Color Emoji';white-space:nowrap;z-index:5}
.bub{position:absolute;background:#fff;border:6px solid #2A1F1A;border-radius:30px;padding:10px 24px;font:900 42px Nu,'Noto Color Emoji';opacity:0;z-index:6;white-space:nowrap;transform-origin:30% 100%}
#pow{position:absolute;left:700px;top:150px;font:900 84px Fr;color:#D6453B;-webkit-text-stroke:3px #2A1F1A;opacity:0;z-index:7}
#ojo{position:absolute;left:150px;top:150px;font:900 70px Nu,'Noto Color Emoji';opacity:0;z-index:6}"""
stage = f"""<div class="wall"></div><div class="floor"></div>
<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
{cal}{closet}{mesa}{plato}{uvas}{lentejas}{escoba}
<g id="hx"><g transform="translate(150,355) scale(.8)">{hijo}</g></g>
<g id="mx"><g transform="translate(390,343) scale(.85)">{mama}</g></g>
{zapato}
<g id="malp">{maleta}</g>
</svg>
<div class="ab cnt" id="cnt">🍇 Uvas: 0</div>
<div class="bub" id="b1" style="left:250px;top:120px">¡Eso son bobadas! 🙄</div>
<div class="bub" id="b2" style="left:250px;top:120px;background:#FFD84D">¡Es por si acaso! 🧳</div>
<div id="pow">¡PUM!</div><div id="ojo">😳</div>"""
js = r"""
const S=2.8,P=i=>.05+i*.2;
let n=0;for(let i=0;i<12;i++){const a=(t-P(i))/.12;if(a>0)n++;O('u'+i,a>0?1:0);
 T('u'+i,`translateY(${a>0?-30*Math.exp(-a*2)*Math.abs(Math.cos(a*4)):0}px)`);}
$('cnt').textContent='🍇 Uvas: '+n;$('cnt').style.color=n>=12?'#FF8A7D':'#7CFF8A';
const pop=(id,a)=>{const v=ez((t-a)/.2);O(id,v);T(id,`translateY(${(1-v)*-40}px)`)};
pop('len',.8);pop('zap',1.5);pop('esc',2.2);
// burbujas
const b1=ez((t-.15)/.15)*(1-ez((t-2.7)/.12));O('b1',b1);T('b1',`scale(${.7+.3*b1})`);
const b2=ez((t-3.15)/.18);O('b2',b2);T('b2',`scale(${.6+.4*b2}) rotate(${-3*b2}deg)`);
// mamá: niega con la cabeza mientras cuenta; luego salta feliz
const hap=ez((t-3.1)/.3);
T('a_head',`rotate(${t<S?Math.sin(t*10)*7:Math.sin(t*5)*5}deg)`);
T('a',`translateY(${t<S?Math.abs(Math.sin(t*8))*-5:-Math.abs(Math.sin(t*7))*18*hap}px)`);
O('m0',1-hap);O('m2',hap);blink('a',t,.3);
// hijo: mira, y a la sorpresa ojos grandes y boca abierta
const sur=ez((t-3.0)/.2);
T('b_eyes',`scale(${1+.6*sur})`);if(t<3)blink('b',t,1.1);O('h0',1-sur);O('h2',sur);
T('b_head',`rotate(${t<S?Math.sin(t*2)*3:-6*sur}deg)`);
O('ojo',sur);T('ojo',`translateY(${Math.sin(t*6)*5}px)`);
// clóset se abre y sale rodando la maleta, que crece
const op=ez((t-S)/.15);T('pI',`scaleX(${1-1.2*op})`);T('pD',`scaleX(${1-1.2*op})`);
const r=ez((t-S-.05)/.45),x=910-215*r,sc=.35+.85*r,bo=Math.abs(Math.sin(r*Math.PI*3))*(1-r)*-30;
O('mal',t>S+.03?1:0);
$('malp').setAttribute('transform',`translate(${x},${712+bo}) scale(${sc})`);
T('mali',`rotate(${t>S+.5?Math.sin((t-S-.5)*9)*2*(1-ez((t-S-1)/.6)):-6*(1-r)}deg)`);
['w1i','w2i'].forEach(w=>T(w,`rotate(${-r*900}deg)`));
const pw=ez((t-S)/.1)*(1-ez((t-S-.8)/.2));O('pow',pw);T('pow',`scale(${.6+.5*pw}) rotate(-8deg)`);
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
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🧳 A mi mamá · 🍇 Al grupo de la familia</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))


if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "funky", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "funky", stills=[5.0])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=tuple(round(P + .05, 2) for P in [.05 + i * .2 for i in range(0, 12, 2)]) + (2.8, 3.15)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
