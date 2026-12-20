"""Cosas de mi mamá #2 (domingo 20-dic-2026) · Moví una ovejita del pesebre un centímetro. Mi mamá se dio cuenta.
Uso: python ovejita.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = serie.BG, serie.AC
LABEL, FRASE = "COSAS DE MI MAMÁ #2", "Moví una ovejita del pesebre un centímetro. *Mi mamá se dio cuenta.*"
CTA, TITULO = "Envíaselo a tu mamá (ella todo lo ve) 🐑", "¿Quién movió la *oveja*?"
hijo = persona("b", 0, 0, "#8D5A3B", "#1E1E1E", "#2F5D8A", "hombre", mouth="flat")
pelos = ('<g id="pelos" style="opacity:0">' + "".join(
    f'<path d="M{x},-96 L{x+dx},-150" stroke="#1E1E1E" stroke-width="12" stroke-linecap="round"/>'
    for x, dx in [(-60, -22), (-30, -10), (0, 0), (30, 10), (60, 22)]) + '</g>')
hijo = hijo.replace('<g id="b_head">', '<g id="b_head">' + pelos, 1)

def oveja(oid, x, y, s=1.0):
    return f'''<g transform="translate({x},{y}) scale({s})"><g id="{oid}">
<ellipse cx="-12" cy="22" rx="5" ry="10" fill="#2A1F1A"/><ellipse cx="12" cy="22" rx="5" ry="10" fill="#2A1F1A"/>
<path d="M-28,8 Q-34,-14 -16,-18 Q-8,-32 8,-24 Q26,-28 28,-8 Q38,8 22,16 Q0,24 -20,18 Q-36,18 -28,8Z" fill="#fff" {O.replace('6','4',1)}/>
<ellipse cx="30" cy="-10" rx="11" ry="13" fill="#2A1F1A"/><circle cx="33" cy="-12" r="2.5" fill="#fff"/></g></g>'''

# Mamá de espaldas revolviendo la natilla (delantal amarillo amarrado atrás)
mama = f'''<g transform="translate(790,470) scale(.82)"><g id="m">
<path d="M-135,340 Q-135,150 0,142 Q135,150 135,340 Z" fill="#E2574C" {O}/>
<path d="M-118,250 L118,250" stroke="#FFD84D" stroke-width="16"/><path d="M0,250 L-40,215 L-40,285 Z M0,250 L40,215 L40,285 Z" fill="#FFD84D" {O}/>
<g id="m_arm" style="transform-box:fill-box;transform-origin:0% 0%"><path d="M100,190 Q170,170 205,120" fill="none" stroke="#2A1F1A" stroke-width="30" stroke-linecap="round"/><path d="M100,190 Q170,170 205,120" fill="none" stroke="#E2574C" stroke-width="18" stroke-linecap="round"/>
<path d="M205,120 L215,10" stroke="#8A5A34" stroke-width="12" stroke-linecap="round"/></g>
<g id="m_head"><circle r="86" fill="#3A2418" {O}/><circle cx="0" cy="-92" r="34" fill="#3A2418" {O}/>
<g id="ojos" style="opacity:0"><ellipse cx="-28" cy="0" rx="18" ry="20" fill="#fff" stroke="#2A1F1A" stroke-width="5"/><ellipse cx="28" cy="0" rx="18" ry="20" fill="#fff" stroke="#2A1F1A" stroke-width="5"/>
<circle id="p1" cx="-30" cy="4" r="9" fill="#2A1F1A"/><circle id="p2" cx="26" cy="4" r="9" fill="#2A1F1A"/></g></g></g></g>'''

css = """.f{font:900 68px/1.04 Fr!important}.ab{position:absolute}.floor{position:absolute;left:0;right:0;top:640px;bottom:0;background:#E8C79A;border-top:6px solid #2A1F1A}
.coc{left:600px;top:60px;width:380px;height:586px;background:repeating-linear-gradient(0deg,#D7EEF0 0 58px,#B9DCE0 58px 62px),#D7EEF0;border:8px solid #8A5A34;border-bottom:none}
.cnt{left:40px;top:34px;padding:0 26px;height:96px;border-radius:24px;background:#2A1F1A;color:#7CFF8A;font:900 58px/96px Nu,'Noto Color Emoji';white-space:nowrap}
.bub{position:absolute;background:#FFD84D;border:6px solid #2A1F1A;border-radius:30px;padding:10px 24px;font:900 44px Nu;opacity:0;z-index:6;white-space:nowrap}
.st{position:absolute;font:900 40px Cav;color:#9AA;opacity:.8}
#tin{position:absolute;left:400px;top:360px;font:900 54px Nu,'Noto Color Emoji';color:#D6453B;opacity:0;z-index:6}
#exc{position:absolute;left:330px;top:150px;font:900 90px Nu;color:#D6453B;opacity:0}"""
stage = f"""<div class="floor"></div><div class="ab coc"></div>
<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
<rect x="905" y="430" width="95" height="210" fill="#8A5A34" {O}/><path d="M880,430 L1000,430" stroke="#2A1F1A" stroke-width="8"/>
<path d="M910,430 L915,370 L985,370 L990,430 Z" fill="#6B6B6B" {O}/>
<g transform="translate(445,300) scale(.7)">{hijo}</g>
{mama}
<rect x="40" y="478" width="520" height="30" rx="6" fill="#A86B3C" {O}/><rect x="70" y="508" width="460" height="132" fill="#8A5A34" {O}/>
<path d="M70,476 L70,360 L190,290 L310,360 L310,476" fill="#C9894F" {O}/><path d="M50,370 L190,280 L330,370" fill="none" stroke="#7A4A26" stroke-width="22" stroke-linecap="round"/>
<path d="M190,200 l10,24 26,2 -20,16 8,26 -24,-14 -24,14 8,-26 -20,-16 26,-2Z" fill="#FFD84D" {O.replace('6','4',1)}/>
<ellipse cx="190" cy="450" rx="44" ry="18" fill="#F2D27A" {O.replace('6','4',1)}/><circle cx="190" cy="438" r="14" fill="#E3B48E" {O.replace('6','4',1)}/>
{oveja('o1', 360, 452, .9)}{oveja('o2', 430, 458, .8)}{oveja('ov', 505, 452, .9)}
<g id="mano"><path d="M520,370 Q540,410 545,432" fill="none" stroke="#2A1F1A" stroke-width="26" stroke-linecap="round"/><path d="M520,370 Q540,410 545,432" fill="none" stroke="#2F5D8A" stroke-width="15" stroke-linecap="round"/><circle cx="545" cy="438" r="15" fill="#8D5A3B" {O.replace('6','4',1)}/></g>
<g id="regla"><rect x="470" y="490" width="110" height="26" fill="#FFE14D" stroke="#2A1F1A" stroke-width="4"/>{''.join(f'<path d="M{475+i*10},490 l0,{12 if i%5==0 else 7}" stroke="#2A1F1A" stroke-width="3"/>' for i in range(11))}</g>
</svg>
<div class="st" id="s1" style="left:935px;top:300px">~</div><div class="st" id="s2" style="left:960px;top:300px">~</div>
<div class="ab cnt" id="cnt">📏 0,0 cm</div><div id="exc">!!</div><div id="tin">✨ ¡tin!</div>
<div class="bub" id="b1" style="right:24px;top:250px;text-align:center;line-height:1.1">¡Pon esa oveja<br>donde estaba!</div>"""
js = r"""
const push=ez((t-0.5)/1.6),back=ez((t-3.0)/0.35),d=push*(1-back);
T('ov',`translateX(${d*22}px)`);T('mano',`translateX(${d*22-(t>2.3?ez((t-2.3)/.3)*60:0)}px)`);O('mano',t>2.6?1-ez((t-2.6)/.2):1);
$('cnt').textContent='📏 '+(push*(1-back)).toFixed(1).replace('.',',')+' cm';$('cnt').style.color=push>.98&&back<.5?'#FF5A4D':'#7CFF8A';
T('b_head',`rotate(${t<0.45?Math.sin(t*14)*10:(t<2.7?6:0)}deg)`);
const sp=ez((t-2.75)/.15);O('pelos',sp);T('b_eyes',`scale(${1+.7*sp})`);O('exc',sp);T('exc',`scale(${.6+.4*sp}) rotate(${Math.sin(t*30)*4*sp}deg)`);
T('b',`translateY(${t<2.7?-Math.abs(Math.sin(t*5))*8:-22*sp}px)`);
T('m_arm',`rotate(${t<2.6?Math.sin(t*7)*8:0}deg)`);
const oj=ez((t-2.55)/.15);O('ojos',oj);T('ojos',`scaleY(${oj})`);$('ojos').style.transformBox='fill-box';$('ojos').style.transformOrigin='center';
const lk=t>2.7?-1:0;T('p1',`translate(${lk*6}px,0)`);T('p2',`translate(${lk*6}px,0)`);
const bv=ez((t-2.75)/.14);O('b1',bv);T('b1',`scale(${.8+.2*bv})`);
const tv=ez((t-3.15)/.12)*(1-ez((t-4.2)/.3));O('tin',tv);T('tin',`translateY(${-20*tv}px)`);
O('s1',.4+.4*Math.sin(t*4));O('s2',.4+.4*Math.sin(t*4+2));T('s1',`translateY(${-((t*40)%50)}px)`);T('s2',`translateY(${-((t*40+25)%50)}px)`);
if(t<2.7)blink('b',t,.3);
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
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🐑 A mi mamá · 🎄 A mi herman@</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([threads], ["threads.jpg"], 1080, 1350))
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "funky", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "funky", stills=[5.0])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=(.5, 2.55, 2.75, 3.15)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
