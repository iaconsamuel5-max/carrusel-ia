"""Reel superación en pareja (miércoles 23-dic-2026) · Se nos cayó dos veces. A la tercera, lo armamos juntos.
Uso: python mueble.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = "#FFE9C7", "#D6453B"
LABEL, FRASE = "VOLVER A INTENTARLO", "Se nos cayó dos veces.<br>A la tercera,<br>*lo armamos juntos.*"
CTA, TITULO = "Envíaselo a quien arma la vida contigo 🔧💛", "A la tercera, *juntos*"
O4 = O.replace('width="6"', 'width="4"')
ESK, EHA, ESH = "#E3B48E", "#6B3B22", "#D9622B"   # ella
HSK, HHA, HSH = "#B97A52", "#2A1F1A", "#4C8C6A"   # él

def caras(p, pid):
    sm = '<path d="M-22,40 Q0,60 22,40" fill="none" ' + O + '/>'
    if sm not in p:
        sm = '<path d="M-20,44 Q0,58 20,44" fill="none" stroke="#2A1F1A" stroke-width="6" stroke-linecap="round"/>'
    assert sm in p
    return p.replace(sm, f'<g id="{pid}m0">{sm}</g><g id="{pid}m1" style="opacity:0"><ellipse cx="0" cy="46" rx="12" ry="15" fill="#7A2A22" {O}/></g>'
        f'<g id="{pid}m2" style="opacity:0"><path d="M-32,34 L32,34 Q28,72 0,72 Q-28,72 -32,34Z" fill="#7A2A22" {O}/></g>', 1)

ella = caras(persona("a", 0, 0, ESK, EHA, ESH, "mujer"), "a")
el = caras(persona("b", 0, 0, HSK, HHA, HSH, "hombre"), "b")
# risa con ojos cerrados (para ella)
ella = ella.replace('<g id="a_eyes"', '<path id="a_cl" style="opacity:0" d="M-42,8 Q-30,-6 -18,8 M18,8 Q30,-6 42,8" fill="none" ' + O + '/><g id="a_eyes"', 1)

WOOD, WOOD2 = "#C98A4B", "#E0A869"
# piezas del mueble: id, ancho, alto, color, (x,y,rot) de pie, (x,y,rot,escalaY) caído
PZ = [("pk", 218, 316, WOOD2, (235, 482, 0), (240, 712, -4, .14)),
      ("p0", 26, 330, WOOD, (113, 475, 0), (175, 702, -87, 1)),
      ("p1", 26, 330, WOOD, (357, 475, 0), (285, 728, 92, 1)),
      ("p2", 270, 24, WOOD, (235, 312, 0), (330, 688, 13, 1)),
      ("p3", 218, 20, WOOD, (235, 400, 0), (110, 668, -21, 1)),
      ("p4", 218, 20, WOOD, (235, 490, 0), (395, 742, 9, 1)),
      ("p5", 218, 20, WOOD, (235, 580, 0), (95, 740, 28, 1))]
piezas = "".join(f'<g id="{i}"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="4" fill="{c}" {O4}/></g>' for i, w, h, c, *_ in PZ)
libros = (f'<g id="lib" style="opacity:0"><rect x="140" y="345" width="22" height="55" fill="#2F8FA8" {O4}/><rect x="164" y="352" width="22" height="48" fill="#E2574C" {O4}/>'
          f'<rect x="188" y="340" width="20" height="60" fill="#4C8C6A" {O4}/><path d="M290,400 L290,370 Q290,350 310,350 Q330,350 330,370 L330,400Z" fill="#E0E0E0" {O4}/>'
          f'<path d="M310,350 Q300,320 285,312 M310,350 Q318,318 336,310" fill="none" stroke="#3F8F5F" stroke-width="8" stroke-linecap="round"/></g>')
tornillos = "".join(f'<g transform="translate({x},{y}) rotate({r})"><rect x="-4" y="-12" width="8" height="24" rx="2" fill="#9AA3AD" {O4}/><rect x="-9" y="-16" width="18" height="7" rx="2" fill="#9AA3AD" {O4}/></g>'
                    for x, y, r in [(470, 705, 70), (520, 735, -30), (585, 712, 15), (940, 735, 60)])
instructivo = (f'<g transform="translate(760,712) rotate(176)"><rect x="-95" y="-34" width="190" height="68" rx="4" fill="#fff" {O4}/>'
               f'<text x="0" y="-4" text-anchor="middle" font-family="Nu" font-weight="900" font-size="24" fill="#2A1F1A">INSTRUCCIONES</text>'
               f'<path d="M-60,16 L60,16" stroke="#2A1F1A" stroke-width="4"/></g>')
screw = (f'<g id="screw"><rect x="-7" y="-34" width="14" height="44" rx="3" fill="#9AA3AD" {O4}/><rect x="-16" y="-44" width="32" height="12" rx="3" fill="#9AA3AD" {O4}/>'
         '<path d="M-7,-20 L7,-14 M-7,-10 L7,-4 M-7,0 L7,6" stroke="#2A1F1A" stroke-width="3"/></g>')
def brazo(i, c, sk):
    return (f'<path id="{i}o" fill="none" stroke="#2A1F1A" stroke-width="32" stroke-linecap="round"/><path id="{i}c" fill="none" stroke="{c}" stroke-width="20" stroke-linecap="round"/>'
            f'<circle id="{i}h" r="17" fill="{sk}" {O4}/>')
heart = '<path id="hrt" style="opacity:0" d="M0,18 C-40,-12 -26,-46 0,-26 C26,-46 40,-12 0,18Z" fill="#E2372C" stroke="#2A1F1A" stroke-width="5"/>'
spark = "".join(f'<path id="sp{i}" style="opacity:0" d="M0,-22 L6,-6 22,0 6,6 0,22 -6,6 -22,0 -6,-6Z" fill="#FFD84D" {O4}/>' for i in range(5))

css = """.f{font:900 80px/1.06 Fr!important}#cta{font-size:42px!important}.ab{position:absolute}
.floor{position:absolute;left:0;right:0;top:640px;bottom:0;background:#E8C79A;border-top:6px solid #2A1F1A}
.cnt{left:28px;top:26px;padding:0 26px;height:88px;border-radius:24px;background:#2A1F1A;color:#FFD84D;font:900 46px/88px Nu,'Noto Color Emoji';white-space:nowrap;z-index:5}
.bub{position:absolute;font:900 64px Fr;color:#fff;-webkit-text-stroke:3px #2A1F1A;opacity:0;z-index:6;white-space:nowrap}
#cat{left:70px;top:150px;background:#E2574C;border:6px solid #2A1F1A;border-radius:30px;padding:4px 26px;transform-origin:50% 50%}
#ja{left:420px;top:180px;font:700 64px Cav;color:#D6453B;-webkit-text-stroke:0}
#yeste{left:500px;top:150px;font:700 54px Cav,'Noto Color Emoji';color:#2A1F1A;-webkit-text-stroke:0;background:#fff;border:6px solid #2A1F1A;border-radius:26px;padding:4px 22px}
#ok{left:120px;top:150px;background:#4C8C6A;border:6px solid #2A1F1A;border-radius:30px;padding:4px 26px;font-size:56px}"""
stage = f"""<div class="floor"></div>
<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
<g transform="translate(880,170)"><rect x="-70" y="-60" width="140" height="120" rx="6" fill="#fff" {O4}/><path d="M0,22 C-34,-4 -22,-34 0,-18 C22,-34 34,-4 0,22Z" fill="#F2A33A"/></g>
{tornillos}{instructivo}
<g id="mueble" style="transform-origin:235px 640px">{piezas}{libros}</g>
<g transform="translate(520,430) scale(.6)">{ella}</g>
<g transform="translate(860,430) scale(.6)">{el}</g>
{brazo("aL", ESH, ESK)}{brazo("aR", ESH, ESK)}{brazo("bL", HSH, HSK)}{brazo("bR", HSH, HSK)}
<g id="scw">{screw}</g>{spark}{heart}</svg>
<div class="ab cnt" id="cnt">🔧 Intento 1</div>
<div class="bub" id="cat">¡CATAPLUM!</div><div class="bub" id="ja">¡jajaja!</div>
<div class="bub" id="ok">¡Quedó firme!</div><div class="bub" id="yeste">¿Y este tornillo? 🤷</div>"""
js = r"""
const P=""" + str([[p[4][0], p[4][1], p[4][2], p[5][0], p[5][1], p[5][2], p[5][3]] for p in PZ]) + r""";
function B(t){if(t<.95)return 1;if(t<1.2){const k=(t-.95)/.25;return 1-k*k}if(t<1.3)return 0;if(t<1.6)return ez((t-1.3)/.3);
 if(t<1.75)return 1;if(t<2.0){const k=(t-1.75)/.25;return 1-k*k}if(t<2.2)return 0;if(t<2.65)return ez((t-2.2)/.45);return 1}
for(let i=0;i<P.length;i++){const p=P[i],b=cl(B(t-i*.025)),q=1-b,bo=(b<.02&&((t>1.2&&t<1.3)||(t>2.0&&t<2.2)))?0:0;
 const x=p[3]+(p[0]-p[3])*b,y=p[4]+(p[1]-p[4])*b,r=p[5]*q+(i%2?1:-1)*Math.sin(q*Math.PI)*25,s=p[6]+(1-p[6])*b;
 const e=$(P.length&&['pk','p0','p1','p2','p3','p4','p5'][i]);e.setAttribute('transform',`translate(${x},${y}) rotate(${r}) scale(1,${s})`)}
let w=0;if(t<.95)w=Math.sin(t*14)*ez((t-.25)/.6)*3.5;else if(t>1.55&&t<1.75)w=Math.sin(t*18)*4;else if(t>2.6&&t<2.85)w=Math.sin(t*20)*2*(1-ez((t-2.6)/.25));
$('mueble').style.transform=`rotate(${w}deg)`;
const firm=ez((t-2.8)/.12);O('lib',firm);
$('cnt').textContent=t<1.3?'🔧 Intento 1':(t<2.2?'🔧 Intento 2':(t<2.8?'🔧 Intento 3':'🔧 Intento 3 ✅'));$('cnt').style.color=t>=2.8?'#7CFF8A':'#FFD84D';
const c1=cl((t-1.0)/.08)*(1-ez((t-1.5)/.12)),c2=cl((t-1.8)/.08)*(1-ez((t-2.25)/.12)),cc=Math.max(c1,c2);
O('cat',cc);T('cat',`scale(${.6+.4*cc+.08*Math.sin(t*30)*cc}) rotate(${-6+Math.sin(t*20)*4}deg)`);
O('ok',firm*(1-ez((t-3.6)/.2)));T('ok',`scale(${.5+.5*firm})`);
// caras
const f1=cl((t-1.0)/.06)*(1-cl((t-1.35)/.06)),f2=cl((t-1.85)/.06)*(1-cl((t-2.6)/.08)),hi=ez((t-2.85)/.15);
O('bm0',1-Math.max(f1,cl((t-1.8)/.06)*(1-cl((t-2.2)/.06)))*1);O('bm1',Math.max(f1,cl((t-1.8)/.06)*(1-cl((t-2.2)/.06))));O('bm2',0);
O('am0',1-Math.max(f1,f2,hi*(1-ez((t-3.6)/.2))));O('am1',f1);O('am2',Math.max(f2,hi*(1-ez((t-3.6)/.2))));
O('a_cl',f2);O('a_eyes',1-f2);O('ja',f2);T('ja',`translateY(${-Math.abs(Math.sin(t*12))*10}px)`);
T('a',`translateY(${-f2*Math.abs(Math.sin(t*14))*12-hi*(1-ez((t-3.4)/.3))*14}px)`);T('a_head',`rotate(${f2*Math.sin(t*12)*6}deg)`);
T('b',`translateY(${-hi*(1-ez((t-3.4)/.3))*14}px)`);T('b_head',`rotate(${t>3.5?Math.sin(t*4)*5:0}deg)`);
if(f2<.5)blink('a',t,.3);blink('b',t,1.4);
// brazos: [hombro x,y, mano reposo x,y]
const L=(a,b,k)=>a+(b-a)*k,hf=hi*(1-ez((t-3.35)/.25)),gr=ez((t-3.45)/.2);
function arm(id,sx,sy,hx,hy){const mx=(sx+hx)/2+(hx>sx?-18:18),my=(sy+hy)/2+30,d=`M${sx},${sy} Q${mx},${my} ${hx},${hy}`;
 $(id+'o').setAttribute('d',d);$(id+'c').setAttribute('d',d);$(id+'h').setAttribute('cx',hx);$(id+'h').setAttribute('cy',hy)}
// ella: trabaja (mano que aprieta) y luego se tapa la cara
const wk=Math.sin(t*10)*8*(t<.95||(t>1.3&&t<1.75)||(t>2.2&&t<2.65)?1:0);
arm('aL',478,528,L(L(450,488,f2),480,0),L(L(600,446,f2),600,0));
arm('aR',562,528,L(L(L(595,552,f2),690,hf),595,0)+wk,L(L(L(598,446,f2),300,hf),598,0));
arm('bL',818,528,L(780,690,hf),L(598,300,hf));
arm('bR',902,528,L(925,945,gr),L(600,440,gr));
O('scw',gr);$('scw').setAttribute('transform',`translate(945,${440-4*Math.sin(t*6)*gr}) rotate(${-15+Math.sin(t*6)*6})`);
O('yeste',ez((t-3.5)/.2));T('yeste',`scale(${.6+.4*ez((t-3.5)/.2)})`);
// corazón y chispas
const hk=ez((t-2.95)/.3);O('hrt',hk);$('hrt').setAttribute('transform',`translate(690,${265-hk*60-Math.sin(t*3)*6}) scale(${.6+.5*hk+.06*Math.sin(t*7)*hk})`);
const SP=[[90,300],[380,290],[60,450],[400,430],[235,250]];
for(let i=0;i<5;i++){const k=cl((t-2.8-i*.05)/.5);O('sp'+i,Math.sin(k*Math.PI)+(t>3.5?.35*(Math.sin(t*5+i)>0):0));
 $('sp'+i).setAttribute('transform',`translate(${SP[i][0]},${SP[i][1]}) scale(${.6+k*.6}) rotate(${k*90})`)}
"""
html = serie.reel(LABEL, FRASE, stage, js, CTA, css, bg=BG, ac=AC, stage_bg="#FFF1D6")

def extras():
    historia = page(1080, 1920, BG, f'''<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;color:{AC}}}
.card{{position:absolute;top:370px;left:150px;width:780px;border-radius:36px;overflow:hidden;border:8px solid #2A1F1A;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg);background:#fff}}
.card p{{font:900 56px/1.06 Fr;text-align:center;padding:26px 30px}}.hl{{color:{AC}}}
.card img{{width:100%;display:block}}
.q{{position:absolute;top:1240px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}.q span{{color:{AC}}}
.op{{position:absolute;top:1465px;left:0;right:0;text-align:center;font:700 60px Cav,'Noto Color Emoji'}}
.dm{{position:absolute;top:1560px;left:0;right:0;text-align:center;font:900 40px Nu,'Noto Color Emoji';color:#C2413A}}</style>
<div class="lbl">{LABEL}</div><div class="card"><p>{serie.frase_html(FRASE)}</p><img src="file://{HERE}/escena.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🔧 A mi pareja · 💛 A mi mejor amig@</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "romantic", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "romantic", stills=[3.1])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "romantic", pops=(1.0, 1.3, 1.8, 2.2, 2.8, 2.9, 3.5)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
