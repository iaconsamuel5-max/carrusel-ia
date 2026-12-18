"""Para ellos · Él no dice "te extraño". Pregunta si llegaste bien… cada diez minutos.
Uso: python ya_llegaste.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = "#D5E2EE", "#2F5D8A"
LABEL = "PARA ELLOS"
FRASE = "Él no dice “te extraño”. Pregunta si llegaste bien… *cada diez minutos.*"
CTA, TITULO = "Envíaselo a quien te pregunta si llegaste 💛", "¿Ya *llegaste*?"
el = persona("b", 0, 0, "#8D5A3B", "#1E1E1E", "#2F5D8A", "hombre", mouth="flat")
cel = f'<g id="b_cel"><rect x="-34" y="170" width="68" height="110" rx="12" fill="#2A1F1A" {O}/><rect x="-24" y="184" width="48" height="76" rx="6" fill="#8FD3FF"/>' \
      f'<circle cx="-50" cy="235" r="24" fill="#8D5A3B" {O}/><circle cx="50" cy="235" r="24" fill="#8D5A3B" {O}/></g>'
el = el.replace('<g id="b_head">', cel + '<g id="b_head">', 1)
css = f""".f{{font-size:66px!important}}.ab{{position:absolute}}.floor{{position:absolute;left:0;right:0;top:640px;bottom:0;background:#C9A57A;border-top:6px solid #2A1F1A}}
.win{{left:330px;top:60px;width:220px;height:200px;background:#1F2B55;border:10px solid #8A5A34;border-radius:8px;overflow:hidden}}
#moon{{position:absolute;left:120px;top:30px;font-size:70px}}
.clk{{left:40px;top:40px;width:250px;height:118px;border-radius:24px;background:#2A1F1A;color:#7CFF8A;text-align:center;padding-top:8px}}
#clk{{font:900 66px/72px Nu}} .clk small{{display:block;font:900 26px Nu;color:#9BB}}
.phone{{left:595px;top:110px;width:370px;height:620px;border-radius:44px;background:#2A1F1A;padding:18px}}
.scr{{position:relative;width:100%;height:100%;border-radius:30px;background:#F4F7FB;overflow:hidden}}
.hd{{background:{AC};color:#fff;font:900 30px Nu;padding:16px 20px;text-align:left}}
.ms{{position:absolute;right:14px;background:#DCF8C6;border:4px solid #2A1F1A;border-radius:22px 22px 4px 22px;padding:6px 16px;font:900 30px Nu;opacity:0}}
#rep{{position:absolute;left:14px;right:40px;top:400px;background:#fff;border:5px solid #2A1F1A;border-radius:22px 22px 22px 4px;padding:10px 16px;font:900 31px/1.15 Nu;opacity:0}}
#badge{{position:absolute;left:850px;top:96px;width:96px;height:96px;border-radius:48px;background:#E2574C;color:#fff;border:6px solid #2A1F1A;font:900 50px/84px Nu;text-align:center;z-index:5}}
#sw{{position:absolute;left:300px;top:250px;font-size:56px}}#z{{position:absolute;left:150px;top:200px;font:900 64px Cav;color:{AC};opacity:0}}
#hrt{{position:absolute;left:290px;top:260px;font-size:70px;opacity:0}}"""
msgs = "".join(f'<div class="ms" id="m{i}" style="top:{90+i*72}px">¿Ya llegaste?</div>' for i in range(4))
stage = f"""<div class="floor"></div><div class="ab win"><div id="moon">🌙</div></div>
<div class="ab clk"><div id="clk">9:00</div><small>P. M.</small></div>
<svg class="ab" style="left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
<rect x="40" y="440" width="470" height="150" rx="30" fill="#E2574C" {O}/><rect x="40" y="380" width="70" height="230" rx="26" fill="#C2413A" {O}/>
<rect x="440" y="380" width="70" height="230" rx="26" fill="#C2413A" {O}/><rect x="60" y="590" width="30" height="50" fill="#5A3A22" {O}/><rect x="460" y="590" width="30" height="50" fill="#5A3A22" {O}/>
<g id="him" transform="translate(275,300) scale(.9)">{el}</g></svg>
<div id="sw">💧</div><div id="z">z z z</div><div id="hrt">💛</div>
<div class="ab phone"><div class="scr"><div class="hd">Ella 💛</div>{msgs}<div id="rep">Llegué hace una hora 🙈💛</div></div></div>
<div id="badge">1</div>"""
js = r"""
const u=ez((t-0.2)/2.4),m=Math.round(540+90*u),h=Math.floor(m/60);
$('clk').textContent=(h>12?h-12:h)+':'+String(m%60).padStart(2,'0');$('clk').style.color=u>.95?'#FF5A4D':'#7CFF8A';
T('moon',`translateY(${-20*u}px)`);
const n=t<2.75?1+Math.floor(8*cl((t-0.2)/2.3)):9;$('badge').textContent=n;
const pk=((t-0.2)*8/2.3)%1;T('badge',`scale(${t<2.75?1+.25*Math.max(0,1-pk*4):1})`);
[1,3,6,9].forEach((k,i)=>{O('m'+i,n>=k&&t<2.75?1:(t>=2.75?.35:0))});
const r=ez((t-2.8)/.2);O('rep',r);T('rep',`scale(${.7+.3*r})`);O('badge',1-ez((t-2.8)/.2));
const g=document.getElementById('him');
if(t<2.8){const x=275+Math.sin(t*3.3+0.8)*90;g.setAttribute('transform',`translate(${x},300) scale(.9)`);
 T('b_head',`rotate(${Math.sin(t*9)*5}deg)`);O('sw',1);$('sw').style.left=(x+40)+'px';T('sw',`translateY(${(t*60)%40}px)`);T('b_eyes','scaleY(1)');O('z',0);O('hrt',0);}
else{const s=ez((t-2.8)/.35);g.setAttribute('transform',`translate(${275},${300+70*s}) scale(.9) rotate(${-14*s})`);
 T('b_head','rotate(-8deg)');O('sw',0);T('b_eyes',`scaleY(${t>3.2?.12:1})`);
 O('z',ez((t-3.3)/.3));T('z',`translateY(${-((t*30)%60)}px)`);O('hrt',ez((t-2.95)/.2));T('hrt',`translateY(${-40*ez((t-2.95)/1)}px) scale(${1+.1*Math.sin(t*6)})`);}
"""
html = serie.reel(LABEL, FRASE, stage, js, CTA, css, bg=BG, ac=AC)

def extras():
    threads = page(1080, 1350, BG, f'''<style>
.lbl{{position:absolute;top:56px;left:0;right:0;text-align:center;font:900 36px Nu;letter-spacing:5px;color:{AC}}}
.f{{position:absolute;top:120px;height:300px;left:50px;right:50px;display:flex;align-items:center;justify-content:center;text-align:center;font:900 80px/1.06 Fr}}.hl{{color:{AC}}}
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
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">💛 A mi novio · 📱 A mi papá</div><div class="dm">Cuéntame por mensaje 💬</div>''')
    asyncio.run(stills([threads], ["threads.jpg"], 1080, 1350))
    asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))

if __name__ == "__main__":
    os.chdir(HERE)
    st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "romantic", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "romantic", stills=[5.0])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    extras()
    asyncio.run(video(html, "reel.mp4", D, "romantic", pops=(.2, .9, 1.5, 2.2, 2.8)))
    for f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav", "chk_0.jpg"): os.path.exists(f) and os.remove(f)
