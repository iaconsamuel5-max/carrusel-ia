"""Cosas de mi mamá #1 · "Ya nos vamos", dijo la visita. Hace dos horas.
Uso: python serie_mama_01.py <carpeta_salida> [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from render import video
from personajes import persona, O
import serie
D = 7.0
LABEL, FRASE = "COSAS DE MI MAMÁ #1", "“Ya nos vamos”, dijo la visita. *Hace dos horas.*"
CTA, TITULO = "Envíaselo a tu mamá (ella sabe) 😂", "“Ya nos *vamos*”"
mama = persona("a", 0, 0, "#C68B64", "#3A2418", "#E2574C", "mujer")
apron = (f'<path d="M-62,175 L62,175 L80,335 L-80,335 Z" fill="#FFD84D" {O}/><path d="M-62,175 Q0,120 62,175" fill="none" {O}/>')
mama = mama.replace('<g id="a_head">', apron + '<g id="a_head">', 1)
tia = persona("v", 0, 0, "#E3B48E", "#8A4B2A", "#7A5AA6", "mujer")
hijo = persona("b", 0, 0, "#8D5A3B", "#1E1E1E", "#2F5D8A", "hombre", mouth="flat")
css = """.ab{position:absolute}.floor{position:absolute;left:0;right:0;top:640px;bottom:0;background:#E8C79A;border-top:6px solid #2A1F1A}
.door{left:690px;top:120px;width:270px;height:526px;border:10px solid #8A5A34;border-bottom:none;overflow:hidden}
#sun,#moon{position:absolute;font-size:90px;left:90px}
.clk{left:40px;top:34px;width:230px;height:104px;border-radius:24px;background:#2A1F1A;color:#7CFF8A;font:900 72px/104px Nu;text-align:center}
.bub{position:absolute;background:#fff;border:6px solid #2A1F1A;border-radius:30px;padding:10px 24px;font:900 42px Nu;opacity:0;z-index:6;white-space:nowrap}
#z{position:absolute;left:190px;top:330px;font:900 64px Cav;color:#2F5D8A}#cup{position:absolute;left:500px;top:555px;font-size:100px;opacity:0;z-index:5}"""
stage = f"""<div class="floor"></div><div class="ab door" id="sky"><div id="sun">☀️</div><div id="moon">🌙</div></div>
<div class="ab clk" id="clk">8:00</div>
<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
<g transform="translate(130,535) scale(.72)">{hijo}</g><g transform="translate(425,455) scale(.95)">{mama}</g><g transform="translate(745,460) scale(.95)">{tia}</g></svg>
<div id="z">z z z</div><div id="cup">☕</div>
<div class="bub" id="b1" style="right:40px;top:170px">¡Ya nos vamos!</div><div class="bub" id="b2" style="right:40px;top:170px">Ah, ¿y supiste lo de Marta?</div>
<div class="bub" id="b3" style="right:40px;top:170px">Ahora sí, chao… 👋</div><div class="bub" id="b4" style="left:350px;top:170px;background:#FFD84D">¿Otro tintico? ☕</div>"""
js = r"""
const u=ez((t-0.7)/1.9),m=Math.round(480+120*u),h=Math.floor(m/60);
$('clk').textContent=h+':'+String(m%60).padStart(2,'0');$('clk').style.color=u>.95?'#FF5A4D':'#7CFF8A';
$('sky').style.background='#1F2B55';$('sun').style.display='none';T('moon',`translateY(${330-290*u}px)`);
const on=(id,a,b)=>{const v=ez((t-a)/.14)*(1-ez((t-b)/.12));O(id,v);T(id,`scale(${.8+.2*v})`)};
O('b1',t<.85?1:1-ez((t-.85)/.12));on('b2',1.0,1.9);on('b3',2.0,2.75);on('b4',2.85,99);
const tk=t<2.8;T('v_head',`rotate(${tk?Math.sin(t*13)*6:0}deg)`);T('a_head',`rotate(${tk?Math.sin(t*9)*4:-5}deg)`);
$('v').style.transform=`translateX(${t<.6?ez(t/.5)*40:(t<2.9?40:40-70*ez((t-2.9)/.3))}px)`;
$('b').style.transform=`rotate(${7*ez((t-.8)/1)}deg) translateY(${Math.sin(t*3)*5}px)`;T('b_eyes',`scaleY(${t>1.0?.12:1})`);
O('z',t>1.1?1:0);T('z',`translateY(${-((t*30)%60)}px)`);O('cup',ez((t-2.8)/.15));T('cup',`translateY(${Math.sin(t*5)*6}px)`);blink('a',t,.3);blink('v',t,1.2);
"""
html = serie.reel(LABEL, FRASE, stage, js, CTA, css)
if __name__ == "__main__":
    out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True); os.chdir(out)
    st = [float(a) for a in sys.argv[2:]]
    if st: asyncio.run(video(html, "", D, "funky", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "funky", stills=[5.0])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg")
    asyncio.run(video(html, "reel.mp4", D, "funky", pops=(.05, 1.0, 2.0, 2.85)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
