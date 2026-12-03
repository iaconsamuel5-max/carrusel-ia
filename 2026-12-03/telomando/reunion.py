"""Reel 2026-12-03 · humor · "El jefe dijo 'una reunión rapidita de 5 minutos'… y salimos cuando ya era de noche." (Te lo mando así).
Patrón de ej5.py/ej2.py + personajes.py. Uso: python reunion.py [t1 t2 t3] (cuadros fijos) · python reunion.py threads (imagen 1080×1350)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from base import page
from render import video
from personajes import persona, JS_BASE, HEADCSS, O

D = 10.0
BG, AC = "#BFE3E0", "#1F7A72"
FRASE = "El jefe dijo “una *reunión rapidita* de 5 minutos”… y salimos cuando ya era de noche."

def frase_html(frase):
    out, on = [], False
    for i, wd in enumerate(frase.split()):
        if wd.startswith("*"): on = True
        out.append(f'<span class="w{" hl" if on else ""}" id="w{i}">{wd.replace("*","")}</span>')
        if wd.rstrip(".,…”").endswith("*"): on = False
    return "".join(out), len(frase.split())

ella = dict(skin="#C68B64", hair="#3A2418", shirt="#E2574C", kind="mujer")
jefe = dict(skin="#E0AC85", hair="#8A8A8A", shirt="#5B5F97", kind="hombre")
bld = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{280-y}" fill="#3B4660"/>' +
              "".join(f'<rect class="lw" x="{x+10+c*22}" y="{y+14+r*30}" width="12" height="16" fill="#FFE07A"/>'
                      for r in range((262-y)//30) for c in range((w-14)//22))
              for x, y, w in [(64, 190, 70), (140, 150, 84), (232, 200, 60), (300, 170, 76)])
stars = "".join(f'<text x="{x}" y="{y}" font-size="22" fill="#FFF6B0">✦</text>' for x, y in [(90,60),(170,40),(250,80),(330,50),(210,120),(120,110)])
svg = f'''
<!-- ventana: el día pasa -->
<clipPath id="win"><rect x="60" y="20" width="320" height="260"/></clipPath>
<g clip-path="url(#win)"><rect id="sky" x="60" y="20" width="320" height="260" fill="#8FD3FF"/>
 <g id="stars" style="opacity:0">{stars}</g>
 <circle id="sun" cx="200" cy="90" r="38" fill="#FFD84D" {O}/>
 <g id="moon"><circle cx="300" cy="90" r="30" fill="#FFF3C4" {O}/><circle cx="314" cy="80" r="26" fill="#8FD3FF" id="moonc"/></g>
 {bld}</g>
<rect x="60" y="20" width="320" height="260" fill="none" stroke="#2A1F1A" stroke-width="10"/>
<path d="M220,20 V280 M60,150 H380" stroke="#2A1F1A" stroke-width="7"/>
<!-- reloj -->
<g transform="translate(470,110)"><circle r="68" fill="#fff" {O}/>
 {"".join(f'<line x1="0" y1="-56" x2="0" y2="-48" stroke="#2A1F1A" stroke-width="5" transform="rotate({a})"/>' for a in range(0,360,30))}
 <line id="hh" x1="0" y1="6" x2="0" y2="-32" stroke="#2A1F1A" stroke-width="9" stroke-linecap="round" style="transform-box:view-box;transform-origin:0 0"/>
 <line id="mh" x1="0" y1="8" x2="0" y2="-50" stroke="#E2574C" stroke-width="6" stroke-linecap="round" style="transform-box:view-box;transform-origin:0 0"/>
 <circle r="7" fill="#2A1F1A"/></g>
<rect x="398" y="190" width="144" height="46" rx="12" fill="#2A1F1A"/>
<text id="hora" x="470" y="224" text-anchor="middle" font-family="Nu" font-weight="900" font-size="30" fill="#7CFFB2">4:55 pm</text>
<!-- silla de ella y telaraña -->
<rect x="70" y="330" width="320" height="420" rx="40" fill="#6B7C8F" {O}/>
<g id="web" style="opacity:0"><path d="M76,336 L170,336 M76,336 L76,430 M76,336 L150,410 M76,336 L176,380 M76,336 L120,428" stroke="#fff" stroke-width="3"/>
 <path d="M106,336 Q100,356 76,362 M136,336 Q126,370 76,392 M164,336 Q150,384 76,420" fill="none" stroke="#fff" stroke-width="3"/>
 <g id="spider"><line x1="104" y1="336" x2="104" y2="420" stroke="#fff" stroke-width="2"/><circle cx="104" cy="426" r="10" fill="#2A1F1A"/></g></g>
<!-- ella -->
<g id="ella"><g id="pa">{persona("m", 230, 430, mouth="smile", **ella)}</g>
<g id="pb" style="opacity:0">{persona("n", 230, 430, mouth="flat", **ella)}</g></g>
<text id="zzz" x="335" y="378" font-family="Cav" font-weight="700" font-size="58" fill="#2A1F1A" style="opacity:0">z z z</text>
<!-- jefe -->
<g id="jefe">{persona("j", 690, 360, mouth="flat", **jefe)}
 <ellipse id="jm" cx="690" cy="406" rx="18" ry="5" fill="#7A2E2A" stroke="#2A1F1A" stroke-width="4"/>
 <path d="M680,500 L700,500 L708,600 L690,624 L672,600 Z" fill="#E2574C" {O}/>
 <g fill="none" stroke="#2A1F1A" stroke-width="5"><circle cx="660" cy="366" r="22"/><circle cx="720" cy="366" r="22"/><path d="M682,366 H698"/></g></g>
<!-- globo del jefe -->
<g id="bub"><rect x="550" y="118" width="336" height="104" rx="26" fill="#fff" {O}/>
 <path d="M660,220 L690,262 L700,220" fill="#fff" {O}/><rect x="658" y="210" width="46" height="14" fill="#fff"/>
 <text id="btx" x="718" y="184" text-anchor="middle" font-family="Cav" font-weight="700" font-size="44" fill="#2A1F1A"></text></g>
<!-- mesa -->
<rect x="-10" y="640" width="920" height="52" rx="12" fill="#B67B4E" {O}/>
<rect x="60" y="692" width="36" height="180" fill="#8E5C38" {O}/><rect x="804" y="692" width="36" height="180" fill="#8E5C38" {O}/>
<g transform="translate(430,600)"><rect x="-32" y="-44" width="64" height="84" rx="12" fill="#FFF6EA" {O}/>
 <path d="M32,-28 q26,0 26,20 q0,20 -26,20" fill="none" {O}/><text x="0" y="12" text-anchor="middle" font-size="30">☕</text></g>
<g id="steam" fill="none" stroke="#9B8B80" stroke-width="6" stroke-linecap="round"><path d="M420,540 q-10,-16 0,-30 q10,-14 0,-28"/><path d="M444,540 q-10,-16 0,-30 q10,-14 0,-28"/></g>
<g transform="translate(600,612) rotate(-4)"><rect x="-60" y="-24" width="120" height="30" rx="4" fill="#fff" {O}/><rect x="-54" y="-40" width="120" height="22" rx="4" fill="#fff" {O}/></g>
'''

JS = r"""
function lc(a,b,k){const p=s=>[1,3,5].map(i=>parseInt(s.substr(i,2),16));const A=p(a),B=p(b);return 'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')+')'}
const at=(id,k,v)=>{const e=$(id);if(e)e.setAttribute(k,v)};
blink('m',t,0.4);blink('j',t,1.7);
// el tiempo pasa: 1.4 s → 6.4 s
const p=cl((t-1.4)/5.0);
const sky=p<.45?lc('#8FD3FF','#FF9E6B',p/.45):lc('#FF9E6B','#1E2A55',(p-.45)/.55);
at('sky','fill',sky);at('moonc','fill',sky);
T('sun',`translateY(${ez(p/.55)*230}px)`);T('moon',`translateY(${(1-ez((p-.5)/.45))*240}px)`);
O('stars',ez((p-.75)/.2));document.querySelectorAll('.lw').forEach((e,i)=>e.style.opacity=ez((p-.6-(i%7)*.03)/.1));
const mins=Math.round(285*p),H=4+Math.floor((55+mins)/60),M=(55+mins)%60;
$('hora').textContent=H+':'+String(M).padStart(2,'0')+' pm';
T('mh',`rotate(${330+mins*6}deg)`);T('hh',`rotate(${(H%12)*30+M*.5}deg)`);
// globo del jefe
const S=[[0.3,'¡Rapidito, 5 min!'],[2.4,'Punto 7 de 23…'],[6.7,'…y un último puntico']];
let k=-1;S.forEach((s,i)=>{if(t>=s[0])k=i});$('btx').textContent=k>=0?S[k][1]:'';
const bt=k>=0?t-S[k][0]:0,bs=k>=0?ez(bt/.25)*(1+Math.sin(Math.min(1,bt/.3)*Math.PI)*.12):0;
O('bub',bs>0?1:0);T('bub',`scale(${bs})`);$('bub').style.transformOrigin='690px 262px';
const talk=Math.abs(Math.sin(t*13))*(t<9?1:0);at('jm','ry',4+talk*12);
T('jefe',`translateY(${Math.sin(t*4)*4}px) rotate(${Math.sin(t*2.2)*1.5}deg)`);$('jefe').style.transformOrigin='690px 700px';
// ella: sonríe → se pone seria → se duerme → se despierta asustada
const s1=ez((t-2.4)/.3);O('pa',1-s1);O('pb',s1);
const sl=ez((t-4.2)/.6)*(1-ez((t-6.7)/.2));
T('n_eyes',`scaleY(${t>6.8?1.35:Math.max(.12,1-sl*.88)})`);
T('n_head',`rotate(${sl*-12}deg) translateY(${sl*10}px)`);
O('zzz',sl);T('zzz',`translateY(${-((t*30)%40)}px)`);
// telaraña y café que se enfría
const w=ez((t-3.6)/.8);O('web',w);T('spider',`translateY(${Math.sin(t*2)*14}px)`);
O('steam',1-ez((t-2.0)/1.2));T('steam',`translateY(${-Math.sin(t*3)*4}px)`);
O('cta',ez((t-7.4)/.4));
"""

def build(threads=False):
    f, n = frase_html(FRASE)
    if threads:
        lay = dict(lbl=36, ft=96, fs=62, sv="top:395px;left:140px", sw=800, sh=782, cta=1186)
    else:
        lay = dict(lbl=140, ft=205, fs=76, sv="top:640px;left:0", sw=1080, sh=1056, cta=1712)
    body = f"""<style>{HEADCSS}
.lbl{{position:absolute;top:{lay['lbl']}px;left:0;right:0;text-align:center;font:900 38px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.f{{position:absolute;top:{lay['ft']}px;left:70px;right:70px;text-align:center;font:900 {lay['fs']}px/1.12 Fr}}
.w{{display:inline-block;padding:0 8px}} .hl{{color:{AC};background:linear-gradient(transparent 62%,#FFFFFFAA 62%)}}
svg{{position:absolute;{lay['sv']}}} svg *{{transform-box:fill-box}}
#cta{{position:absolute;top:{lay['cta']}px;left:0;right:0;text-align:center;font:900 44px Nu;opacity:0}}
</style><div class="lbl">Humor de oficina</div><div class="f">{f}</div>
<svg width="{lay['sw']}" height="{lay['sh']}" viewBox="0 0 900 880">{svg}</svg>
<div id="cta">Envíaselo a tu compañero de reuniones 😩</div>"""
    if threads:
        body = "<style>.brand{bottom:22px!important}</style>" + body
    return page(1080, 1350 if threads else 1920, BG, body,
                f"<script>{JS_BASE}const N={n};window.draw=function(t){{words(t,N,0.1);{JS}}};</script>")

if __name__ == "__main__":
    os.chdir(HERE)
    if sys.argv[1:] == ["threads"]:
        from playwright.async_api import async_playwright
        async def th():
            open("tmp.html", "w").write(build(True))
            async with async_playwright() as pw:
                b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
                pg = await b.new_page(viewport={"width": 1080, "height": 1350})
                await pg.goto("file://" + os.path.abspath("tmp.html")); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
                await pg.evaluate(f"draw({D-0.05})"); await pg.screenshot(path="threads.jpg", type="jpeg", quality=92)
                await b.close()
        asyncio.run(th())
    else:
        st = [float(a) for a in sys.argv[1:]]
        asyncio.run(video(build(), "reel.mp4", D, "funky", pops=(0.3, 2.4, 4.2, 6.7), stills=st))
