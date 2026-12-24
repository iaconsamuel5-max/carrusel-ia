"""Cosas de mi mamá #4 (jueves 24-dic-2026, Nochebuena) · Mi estreno de Navidad: dos tallas más grande. “Para que le dure”.
Uso: python estreno.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = serie.BG, serie.AC
LABEL, FRASE = "COSAS DE MI MAMÁ #4", "Mi estreno de Navidad: dos tallas más grande. *“Para que le dure”.*"
CTA, TITULO = "Envíaselo a tu mamá (y a tu hermano) 👕😂", "Para que le *dure*"
O4 = O.replace('width="6"', 'width="4"')

mama = persona("a", 0, 0, "#C68B64", "#3A2418", "#E2574C", "mujer")
apron = (f'<path d="M-62,175 L62,175 L80,335 L-80,335 Z" fill="#FFD84D" {O}/><path d="M-62,175 Q0,120 62,175" fill="none" {O}/>')
mama = mama.replace('<g id="a_head">', apron + '<g id="a_head">', 1)
sm = '<path d="M-22,40 Q0,60 22,40" fill="none" ' + O + '/>'
assert sm in mama
mama = mama.replace(sm, f'<g id="m0">{sm}</g><g id="m2" style="opacity:0"><path d="M-32,34 L32,34 Q28,72 0,72 Q-28,72 -32,34Z" fill="#7A2A22" {O}/></g>', 1)
hijo = persona("b", 0, 0, "#8D5A3B", "#1E1E1E", "#2F5D8A", "hombre", mouth="flat")

SH = "#4C8C6A"  # camisa nueva (verde)
pins = "".join(f'''<g id="p{i}" style="opacity:0"><g id="pi{i}"><ellipse cx="0" cy="0" rx="26" ry="9" fill="none" stroke="#2A1F1A" stroke-width="9"/>
<ellipse cx="0" cy="0" rx="26" ry="9" fill="none" stroke="#D9DEE5" stroke-width="4"/><circle cx="-26" cy="0" r="8" fill="#FFD84D" {O4}/></g></g>''' for i in range(12))
manga = lambda s: f'<path id="sl{s}" fill="{SH}" {O}/><rect id="cf{s}" width="70" height="20" rx="6" fill="#3B7556" {O4}/>'
hijo_g = f'''<g id="hj" transform="translate(440,205) scale(.8)">
<g id="legs"><rect x="-74" y="490" width="60" height="42" fill="#2F5D8A" {O}/><rect x="14" y="490" width="60" height="42" fill="#2F5D8A" {O}/>
<path d="M-86,532 L-8,532 L-8,512 Q-50,500 -86,516Z" fill="#2A1F1A"/><path d="M86,532 L8,532 L8,512 Q50,500 86,516Z" fill="#2A1F1A"/></g>
<circle id="hL" r="20" fill="#8D5A3B" {O4}/><circle id="hR" r="20" fill="#8D5A3B" {O4}/>
<g id="mangas">{manga("L")}{manga("R")}</g>
<rect x="-26" y="70" width="52" height="80" fill="#8D5A3B" {O}/>
<path id="cam" fill="{SH}" {O}/>
<g id="btn">{"".join(f'<circle cx="0" cy="{y}" r="8" fill="#fff" {O4}/>' for y in (215, 290, 365, 440))}</g>
<path id="cue" d="M-40,138 L0,178 L40,138" fill="#fff" {O}/>
{hijo}
<path id="gota" d="M92,-40 Q108,-12 92,-4 Q76,-12 92,-40Z" fill="#7CC4F2" {O4} style="opacity:0"/>
{pins}
</g>'''
luces = "".join(f'<circle id="lu{i}" cx="{30+i*94}" cy="{20+18*(i%2)}" r="11" fill="{["#E2574C","#FFD84D","#4C8C6A","#2F8FA8"][i%4]}" {O4}/>' for i in range(11))
espejo = f'''<ellipse cx="125" cy="395" rx="80" ry="125" fill="#8A5A34" {O}/><ellipse cx="125" cy="395" rx="62" ry="106" fill="#CFE9F2" {O4}/>
<path d="M92,340 L122,310 M95,375 L150,322" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".8"/>'''
cal = f'''<rect x="40" y="128" width="100" height="112" rx="10" fill="#fff" {O}/><rect x="40" y="128" width="110" height="36" rx="10" fill="#D6453B" {O}/>
<text x="90" y="156" text-anchor="middle" font-family="Nu" font-weight="900" font-size="26" fill="#fff">DIC</text>
<text x="90" y="226" text-anchor="middle" font-family="Fr" font-weight="900" font-size="62" fill="#2A1F1A">24</text>'''
cuerdas = f'''<g id="cuerdas" style="opacity:0"><path id="cuL" stroke="#2A1F1A" stroke-width="5" stroke-dasharray="14 9" fill="none"/><path id="cuR" stroke="#2A1F1A" stroke-width="5" stroke-dasharray="14 9" fill="none"/>
<path d="M200,612 l12,24 12,-24Z" fill="#8A5A34" {O4}/><path d="M656,612 l12,24 12,-24Z" fill="#8A5A34" {O4}/></g>'''

css = """.f{font:900 78px/1.05 Fr!important}#cta{font-size:43px!important}.ab{position:absolute}
.floor{position:absolute;left:0;right:0;top:632px;bottom:0;background:#E8C79A;border-top:6px solid #2A1F1A}
.cnt{left:28px;top:26px;padding:0 24px;height:84px;border-radius:24px;background:#2A1F1A;color:#7CFF8A;font:900 44px/84px Nu,'Noto Color Emoji';white-space:nowrap;z-index:5}
#bub{position:absolute;left:575px;top:70px;width:395px;background:#fff;border:6px solid #2A1F1A;border-radius:30px;padding:12px 16px;font:900 40px/1.08 Nu,'Noto Color Emoji';text-align:center;opacity:0;z-index:6;transform-origin:80% 100%}
#bub b{color:#D6453B}
#b_body{display:none}"""
stage = f"""<div class="floor"></div>
<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
{luces}{espejo}{cal}{cuerdas}
<g id="mx"><g transform="translate(0,330) scale(.85)">{mama}</g></g>
{hijo_g}
<path id="brazo" fill="none" stroke="#2A1F1A" stroke-width="30" stroke-linecap="round"/><path id="brazo2" fill="none" stroke="#E2574C" stroke-width="18" stroke-linecap="round"/>
<circle id="mano" r="16" fill="#C68B64" {O4}/>
</svg>
<div class="ab cnt" id="cnt">🧷 Ganchos: 0</div>
<div id="bub">¡Quedó perfecta! Te dura hasta <b>2030</b> ✨</div>"""
js = r"""
const S=2.8,P=i=>.05+i*.21,hj=[440,205,.8];
const L2S=(x,y)=>[hj[0]+hj[2]*x,hj[1]+hj[2]*y];
let n=0;for(let i=0;i<12;i++)if(t>=P(i))n++;
const prog=Math.min(1,cl((t-.05)/2.52)),Lc=372-170*prog;           // largo de la manga
const u=ez((t-3.05)/.4);                                             // levanta los brazos: modo carpa
// camisa
const sx=150-30*u,sy=150-220*u,hx=165+30*u;
$('cam').setAttribute('d',`M${-hx},505 L${hx},505 L${sx},${sy} Q${(sx+26)/2},${(sy+140)/2-10*u} 26,140 L-26,140 Q${-(sx+26)/2},${(sy+140)/2-10*u} ${-sx},${sy} Z`);
$('cue').style.opacity=1-u;$('btn').style.opacity=1;
// mangas (cuelgan) y manos
['L','R'].forEach((s,j)=>{const g=j?1:-1,x0=g*150,x1=g*218;
 $('sl'+s).setAttribute('d',`M${x0},160 L${x1},175 L${x1+g*4},${160+Lc} L${x0+g*4},${160+Lc} Z`);
 $('cf'+s).setAttribute('x',Math.min(x0,x1)+g*4-2);$('cf'+s).setAttribute('y',160+Lc-20);
 const hy=160+Lc+16;T('h'+s,`translate(${g*186}px,${hy}px)`);O('h'+s,ez((262-Lc)/25)*(1-u));});
O('mangas',1-u);
// ganchos: se van amontonando en el puño de cada manga
for(let i=0;i<12;i++){const g=i%2?1:-1,k=Math.floor(i/2),a=(t-P(i))/.12;
 const y=160+Lc-34-k*22;T('p'+i,`translate(${g*186}px,${y}px)`);O('p'+i,(a>0?1:0)*(1-u));
 T('pi'+i,`rotate(${g*8+k*3}deg) scale(${a>0?1+.6*Math.exp(-a*3)*Math.sin(a*6):0})`);}
$('cnt').textContent='🧷 Ganchos: '+n;$('cnt').style.color=n>=12?'#FF8A7D':'#7CFF8A';
// hijo: cabeza y cara
T('b_head',`rotate(${t<S?-6+Math.sin(t*3)*3:Math.sin(t*5)*2}deg)`);blink('b',t,.9);
O('gota',ez((t-3.4)/.2));T('gota',`translateY(${ez((t-3.4)/1.2)*30}px)`);
// cuerdas de carpa
const pk=[L2S(-sx,sy),L2S(sx,sy)];O('cuerdas',ez((t-3.5)/.3));
$('cuL').setAttribute('d',`M${pk[0][0]},${pk[0][1]} L212,612`);$('cuR').setAttribute('d',`M${pk[1][0]},${pk[1][1]} L668,612`);
// mamá: pone ganchos (mano va al último gancho), luego se aleja feliz
const away=ez((t-S)/.35),mx=720+120*away;
T('mx',`translateX(${mx}px)`);
T('a',`translateY(${t<S?Math.abs(Math.sin(t*9))*10:-Math.abs(Math.sin(t*8))*16*away}px)`);
T('a_head',`rotate(${t<S?Math.sin(t*7)*6:Math.sin(t*4)*5}deg)`);O('m0',1-away);O('m2',away);if(t<S)blink('a',t,.3);
const cur=Math.max(1,n-(n%2?0:1)),g=1,ky=160+Lc-34-Math.floor(cur/2)*22,tg=L2S(g*186+30,ky);
const sh=[mx-70,470],hb=t<S?Math.sin(t*30)*6:0,arm=1-ez((t-S)/.15);
const hx2=tg[0]+hb,hy2=tg[1]+hb;
$('brazo').setAttribute('d',`M${sh[0]},${sh[1]} Q${(sh[0]+hx2)/2},${Math.max(sh[1],hy2)+40} ${hx2},${hy2}`);$('brazo2').setAttribute('d',$('brazo').getAttribute('d'));
O('brazo',arm);O('brazo2',arm);O('mano',arm);T('mano',`translate(${hx2}px,${hy2}px)`);
const bb=ez((t-S)/.2);O('bub',bb);T('bub',`scale(${.4+.6*bb+.08*Math.exp(-(t-S)*5)*Math.sin((t-S)*20)*bb})`);
for(let i=0;i<11;i++)O('lu'+i,.45+.55*(Math.sin(t*6+i*2)>0));
"""
html = serie.reel(LABEL, FRASE, stage, js, CTA, css, bg=BG, ac=AC, stage_bg="#FFF1D6")

def extras():
    historia = page(1080, 1920, BG, f'''<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;color:{AC}}}
.card{{position:absolute;top:370px;left:150px;width:780px;border-radius:36px;overflow:hidden;border:8px solid #2A1F1A;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg);background:#fff}}
.card p{{font:900 54px/1.06 Fr;text-align:center;padding:26px 30px}}.hl{{color:{AC}}}
.card img{{width:100%;display:block}}
.q{{position:absolute;top:1250px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}.q span{{color:{AC}}}
.op{{position:absolute;top:1470px;left:0;right:0;text-align:center;font:700 60px Cav,'Noto Color Emoji'}}
.dm{{position:absolute;top:1560px;left:0;right:0;text-align:center;font:900 40px Nu,'Noto Color Emoji';color:#C2413A}}</style>
<div class="lbl">{LABEL}</div><div class="card"><p>{serie.frase_html(FRASE)}</p><img src="file://{HERE}/escena.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">👕 A mi mamá · 😂 A mi herman@</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "funky", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "funky", stills=[5.0])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=tuple(round(.05+i*.21, 2) for i in range(12)) + (2.8, 3.5)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
