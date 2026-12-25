"""Reel de pareja en Navidad (viernes 25-dic-2026) · Su regalo venía con quince metros de cinta. El mío también.
Uso: python cinta.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = "#FFE9C7", "#D6453B"
LABEL, FRASE = "NAVIDAD EN PAREJA", "Su regalo venía con quince metros de cinta.<br>*El mío también.*"
CTA, TITULO = "Envíaselo a quien envuelve igual de mal 🎁💛", "Quince metros de *cinta*"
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
for pid in ("a", "b"):  # ojos cerrados de risa
    src = ella if pid == "a" else el
    src = src.replace(f'<g id="{pid}_eyes"', f'<path id="{pid}_cl" style="opacity:0" d="M-42,8 Q-30,-6 -18,8 M18,8 Q30,-6 42,8" fill="none" ' + O + f'/><g id="{pid}_eyes"', 1)
    if pid == "a": ella = src
    else: el = src

# regalos deformes (papel + montaña de cinta)
def regalo(gid, paper, rib, tag=""):
    t = (f'<g transform="translate(58,-40) rotate(14)"><rect x="-38" y="-22" width="84" height="44" rx="8" fill="#fff" {O4}/>'
         f'<text x="4" y="13" text-anchor="middle" font-family="Nu" font-weight="900" font-size="30" fill="#D6453B">15 m</text></g>') if tag else ""
    return (f'<g id="{gid}"><path d="M-82,-30 Q-70,-62 -30,-52 Q0,-74 40,-56 Q86,-60 80,-20 Q96,20 74,52 Q30,70 -10,58 Q-60,72 -84,40 Q-100,0 -82,-30Z" fill="{paper}" {O}/>'
            f'<path d="M-8,-64 Q-2,0 -6,64 M-90,6 Q0,-8 92,10" stroke="{rib}" stroke-width="16" fill="none"/>'
            + "".join(f'<path d="M{x},{y} q{a},-34 {b},-4 q-20,22 {c},-30" stroke="{rib}" stroke-width="9" fill="none" stroke-linecap="round"/>'
                      for x, y, a, b, c in [(-40, -60, -30, 10, 26), (-10, -66, 20, 36, -30), (20, -58, 30, 40, -10), (-24, -70, -6, 20, 14), (6, -76, 26, 6, -22)])
            + f'<path d="M-30,-62 q-26,-60 6,-60 q30,4 24,58 q22,-60 50,-44 q16,24 -40,48" stroke="{rib}" stroke-width="10" fill="none" stroke-linecap="round"/>{t}</g>')

arbol = (f'<g transform="translate(95,0)"><rect x="-16" y="560" width="32" height="70" fill="#8A5A34" {O4}/>'
         f'<path d="M0,200 L80,330 L45,330 L105,450 L60,450 L125,580 L-125,580 L-60,450 L-105,450 L-45,330 L-80,330Z" fill="#3F8F5F" {O}/>'
         f'<path d="M0,170 l10,22 24,2 -18,16 6,24 -22,-13 -22,13 6,-24 -18,-16 24,-2Z" fill="#FFD84D" {O4}/>'
         + "".join(f'<circle id="lu{i}" cx="{x}" cy="{y}" r="11" fill="{c}" {O4}/>' for i, (x, y, c) in enumerate(
             [(-30, 320, "#E2574C"), (35, 300, "#2F8FA8"), (-50, 420, "#FFD84D"), (50, 440, "#E2574C"), (0, 380, "#FFD84D"),
              (-80, 540, "#2F8FA8"), (-10, 520, "#E2574C"), (75, 550, "#FFD84D")])) + '</g>')
ventana = (f'<g transform="translate(560,150)"><rect x="-90" y="-80" width="180" height="160" rx="8" fill="#BFE3F2" {O4}/>'
           f'<path d="M0,-80 L0,80 M-90,0 L90,0" stroke="#2A1F1A" stroke-width="6"/></g>')
guir = "".join(f'<circle id="gu{i}" cx="{230+i*72}" cy="{26+16*(i%2)}" r="10" fill="{["#E2574C","#FFD84D","#4C8C6A","#2F8FA8"][i%4]}" {O4}/>' for i in range(11))
def brazo(i, c, sk):
    return (f'<path id="{i}o" fill="none" stroke="#2A1F1A" stroke-width="32" stroke-linecap="round"/><path id="{i}c" fill="none" stroke="{c}" stroke-width="20" stroke-linecap="round"/>'
            f'<circle id="{i}h" r="17" fill="{sk}" {O4}/>')
heart = '<path id="hrt" style="opacity:0" d="M0,18 C-40,-12 -26,-46 0,-26 C26,-46 40,-12 0,18Z" fill="#E2372C" stroke="#2A1F1A" stroke-width="5"/>'

css = """.f{font:900 76px/1.06 Fr!important}#cta{font-size:40px!important}.ab{position:absolute}
.floor{position:absolute;left:0;right:0;top:640px;bottom:0;background:#E8C79A;border-top:6px solid #2A1F1A}
.cnt{left:250px;top:76px;padding:0 26px;height:88px;border-radius:24px;background:#2A1F1A;color:#FFD84D;font:900 46px/88px Nu,'Noto Color Emoji';white-space:nowrap;z-index:5}
.bub{position:absolute;opacity:0;z-index:6;white-space:nowrap}
#ja{left:330px;top:205px;font:700 66px Cav;color:#D6453B}
#tb{left:560px;top:180px;font:900 44px/1.05 Nu,'Noto Color Emoji';background:#fff;border:6px solid #2A1F1A;border-radius:28px;padding:10px 22px;transform-origin:70% 100%}
#tb b{color:#D6453B}"""
stage = f"""<div class="floor"></div>
<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
{guir}{arbol}
<path id="rib0" fill="none" stroke="#2A1F1A" stroke-width="22" stroke-linecap="round"/>
<path id="rib" fill="none" stroke="#E2372C" stroke-width="12" stroke-linecap="round"/>
<g transform="translate(360,430) scale(.6)">{ella}</g>
<g transform="translate(760,430) scale(.6)">{el}</g>
<g id="g1w">{regalo("g1", "#2F8FA8", "#E2372C")}</g>
<g id="g2w" style="opacity:0">{regalo("g2", "#E2574C", "#FFD84D", tag=True)}</g>
<path id="rib2" fill="none" stroke="#FFD84D" stroke-width="12" stroke-linecap="round" style="opacity:0"/>
{brazo("aL", ESH, ESK)}{brazo("aR", ESH, ESK)}{brazo("bL", HSH, HSK)}{brazo("bR", HSH, HSK)}
{heart}</svg>
<div class="ab cnt" id="cnt">🎀 Cinta: 1 m</div>
<div class="bub" id="ja">¡jajaja!</div>
<div class="bub" id="tb">¿Y este? <b>15 m</b> 😅</div>"""
js = r"""
const S=2.8,L=(a,b,k)=>a+(b-a)*k;
// cinta roja: sale del regalo de ella y da vueltas alrededor de sus brazos hasta el piso
if(!window._rp){let p=[],N=240;for(let i=0;i<=N;i++){const k=i/N,a=k*Math.PI*9;
 const cx=360+Math.sin(k*5)*18,cy=590-30*Math.sin(k*Math.PI)+k*60,r=70+k*70;
 p.push([cx+Math.cos(a)*r,cy+Math.sin(a)*r*.38+k*k*40]);}
 window._rp='M'+p.map(q=>q[0].toFixed(1)+','+q[1].toFixed(1)).join(' L');
 ['rib0','rib'].forEach(i=>$(i).setAttribute('d',window._rp));window._rl=$('rib').getTotalLength();}
const prog=ez(cl((t-.0)/2.6)*1.0)*.98+.02;
['rib0','rib'].forEach(i=>{$(i).style.strokeDasharray=window._rl;$(i).style.strokeDashoffset=window._rl*(1-prog)});
const m=Math.min(15,1+Math.floor(cl(t/2.6)*14.999));
$('cnt').textContent='🎀 Cinta: '+m+' m';$('cnt').style.color=m>=15?'#FF8A7D':'#FFD84D';
// regalo de ella: gira mientras desenrolla
const sp=t<2.6?Math.sin(t*16)*10:0;
$('g1w').setAttribute('transform',`translate(360,${605+Math.sin(t*8)*4*(t<2.6?1:0)}) rotate(${sp}) scale(.8)`);
// regalo de él: aparece a los 2,8 s igual de deforme
const g2=ez((t-S)/.22),bo=g2*(1+.15*Math.exp(-(t-S)*6)*Math.sin((t-S)*22));
O('g2w',g2);$('g2w').setAttribute('transform',`translate(760,${L(660,600,g2)}) scale(${.88*bo})`);
O('tb',ez((t-2.95)/.2));T('tb',`scale(${.5+.5*ez((t-2.95)/.2)})`);
// cinta amarilla que cuelga del regalo de él
const y0=L(660,600,g2);$('rib2').setAttribute('d',`M760,${y0+36} q-40,25 0,45 q50,20 -10,40`);O('rib2',g2);
// caras
const sur=cl((t-.5)/.1)*(1-cl((t-2.75)/.08)),lau=ez((t-2.95)/.15);
O('am0',1-Math.max(sur,lau));O('am1',sur*(1-lau));O('am2',lau);O('a_cl',lau);O('a_eyes',1-lau);
O('bm0',1-lau);O('bm1',0);O('bm2',lau);O('b_cl',lau*(t>3.2?1:0));O('b_eyes',1-lau*(t>3.2?1:0));
if(lau<.5)blink('a',t,.3);blink('b',t,1.4);
T('a',`translateY(${-lau*Math.abs(Math.sin(t*12))*12}px)`);T('b',`translateY(${-lau*Math.abs(Math.sin(t*12+1))*10}px)`);
T('a_head',`rotate(${t<2.6?Math.sin(t*5)*4:lau*Math.sin(t*12)*6}deg)`);T('b_head',`rotate(${t<S?-6:lau*Math.sin(t*11)*6}deg)`);
O('ja',lau);T('ja',`translateY(${-Math.abs(Math.sin(t*12))*10}px)`);
function arm(id,sx,sy,hx,hy){const mx=(sx+hx)/2+(hx>sx?-18:18),my=(sy+hy)/2+30,d=`M${sx},${sy} Q${mx},${my} ${hx},${hy}`;
 $(id+'o').setAttribute('d',d);$(id+'c').setAttribute('d',d);$(id+'h').setAttribute('cx',hx);$(id+'h').setAttribute('cy',hy)}
const pull=t<2.6?Math.sin(t*16)*22:0;
arm('aL',318,528,300+pull,605);arm('aR',402,528,425-pull*.6,L(600,585,cl(t/2.6)));
arm('bL',718,528,L(735,700,g2),L(600,600,g2));arm('bR',802,528,L(790,820,g2),L(600,600,g2));
// corazón
const hk=ez((t-3.2)/.3);O('hrt',hk);$('hrt').setAttribute('transform',`translate(560,${420-hk*60-Math.sin(t*3)*6}) scale(${.6+.6*hk+.06*Math.sin(t*7)*hk})`);
for(let i=0;i<8;i++)O('lu'+i,.45+.55*(Math.sin(t*6+i*2)>0));
for(let i=0;i<11;i++)O('gu'+i,.45+.55*(Math.sin(t*5+i*1.7)>0));
"""
html = serie.reel(LABEL, FRASE, stage, js, CTA, css, bg=BG, ac=AC, stage_bg="#FFF1D6")

def extras():
    historia = page(1080, 1920, BG, f'''<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;color:{AC}}}
.card{{position:absolute;top:370px;left:150px;width:780px;border-radius:36px;overflow:hidden;border:8px solid #2A1F1A;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg);background:#fff}}
.card p{{font:900 54px/1.06 Fr;text-align:center;padding:26px 30px}}.hl{{color:{AC}}}
.card img{{width:100%;display:block}}
.q{{position:absolute;top:1240px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}.q span{{color:{AC}}}
.op{{position:absolute;top:1465px;left:0;right:0;text-align:center;font:700 60px Cav,'Noto Color Emoji'}}
.dm{{position:absolute;top:1560px;left:0;right:0;text-align:center;font:900 40px Nu,'Noto Color Emoji';color:#C2413A}}</style>
<div class="lbl">{LABEL}</div><div class="card"><p>{serie.frase_html(FRASE)}</p><img src="file://{HERE}/escena.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">🎁 A mi pareja · 💛 A mi familia</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "romantic", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "romantic", stills=[3.6])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "romantic", pops=(0.5, 1.3, 2.0, 2.6, 2.8, 2.95, 3.2)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
