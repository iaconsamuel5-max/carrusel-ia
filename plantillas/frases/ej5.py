import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))), sys
from base import page
from render import video
from personajes import persona, nota, JS_BASE, HEADCSS, O

def frase_html(frase, ac):
    out, on = [], False
    for i, wd in enumerate(frase.split()):
        if wd.startswith("*"): on = True
        out.append(f'<span class="w{" hl" if on else ""}" id="w{i}">{wd.replace("*","")}</span>')
        if wd.replace(".", "").replace("…", "").endswith("*"): on = False
    return "".join(out), len(frase.split())

def escena(lbl, bg, ac, frase, svg, js, D, out, music, pops, st):
    f, n = frase_html(frase, ac)
    body = f"""<style>{HEADCSS}
.lbl{{position:absolute;top:150px;left:0;right:0;text-align:center;font:900 38px Nu;letter-spacing:6px;text-transform:uppercase;color:{ac}}}
.f{{position:absolute;top:225px;left:80px;right:80px;text-align:center;font:900 82px/1.12 Fr}}
.w{{display:inline-block;padding:0 9px}} .hl{{color:{ac};background:linear-gradient(transparent 62%,#FFFFFFAA 62%)}}
svg{{position:absolute;left:0;top:690px}} svg *{{transform-box:fill-box}}
</style><div class="lbl">{lbl}</div><div class="f">{f}</div>
<svg width="1080" height="984" viewBox="0 0 900 820">{svg}</svg>"""
    html = page(1080, 1920, bg, body, f"<script>{JS_BASE}const N={n};window.draw=function(t){{words(t,N,0.1);{js}}};</script>")
    asyncio.run(video(html, out, D, music, pops=pops, stills=st))

# ---------- 1. PARA ELLAS: las notas que ella siempre recuerda ----------
svg1 = persona("m", 300, 300, "#C68B64", "#3A2418", "#E2574C", "mujer") + f'''
<g transform="translate(300,520)"><g id="mug">
 <path id="st1" d="M-20,-70 q-14,-22 0,-44 q14,-22 0,-44" fill="none" stroke="#9B8B80" stroke-width="7" stroke-linecap="round"/>
 <path id="st2" d="M20,-70 q-14,-22 0,-44 q14,-22 0,-44" fill="none" stroke="#9B8B80" stroke-width="7" stroke-linecap="round"/>
 <rect x="-52" y="-58" width="104" height="112" rx="16" fill="#FFF6EA" {O}/><text x="0" y="16" text-anchor="middle" font-size="44">♡</text>
 <circle cx="-62" cy="10" r="24" fill="#C68B64" {O}/><circle cx="62" cy="10" r="24" fill="#C68B64" {O}/></g></g>''' + \
 nota("n1", 690, 140, -6, "#FFD84D", "Su cumpleaños", "es el 14 🎂") + \
 nota("n2", 720, 400, 5, "#F7B6C2", "Lo que te", "contó ayer") + \
 nota("n3", 680, 650, -4, "#B9DDF5", "Llamarla", "sin motivo 📞")
js1 = """
blink('m',t,0.4);
const tilt=ez((t-4.6)/.5)*7;T('m_head',`rotate(${tilt}deg)`);
['n1','n2','n3'].forEach((id,i)=>{const e=cl((t-2.6-i*.55)/.35),b=e<1?Math.sin(e*Math.PI)*0.25:0;O(id,e>0?1:0);T(id,`scale(${e*(1+b)}) rotate(${Math.sin(t*2+i)*2}deg)`)});
O('st1',.5+.5*Math.sin(t*3));O('st2',.5+.5*Math.sin(t*3+1.5));T('st1',`translateY(${-((t*30)%20)}px)`);T('st2',`translateY(${-((t*30+10)%20)}px)`);
T('mug',`translateY(${Math.sin(t*1.6)*4}px)`);
"""

# ---------- 2. PARA ELLOS: arregla el tubo en silencio, pila al 2% ----------
svg2 = f'''<rect x="520" y="535" width="400" height="50" fill="#9AA5B1" {O}/><rect x="600" y="515" width="70" height="90" rx="10" fill="#C3CBD3" {O}/>
<g id="drops">{''.join(f'<path id="d{i}" d="M635,610 q-14,24 0,30 q14,-6 0,-30z" fill="#4FA3E0" stroke="#2A1F1A" stroke-width="4"/>' for i in range(3))}</g>''' + \
 persona("h", 300, 300, "#8D5A3B", "#1E1E1E", "#2F5D8A", "hombre", mouth="flat") + f'''
<path d="M395,470 Q500,520 560,555" fill="none" stroke="#2F5D8A" stroke-width="56" stroke-linecap="round"/>
<path d="M395,470 Q500,520 560,555" fill="none" stroke="#2A1F1A" stroke-width="6" stroke-dasharray="0" opacity="0"/>
<g transform="translate(635,560)"><g id="wr" style="transform-origin:0px 0px;transform-box:view-box">
 <rect x="-150" y="-14" width="150" height="28" rx="12" fill="#B0B8C0" {O}/><path d="M-10,-34 a34,34 0 1 1 0,68 l0,-22 a12,12 0 0 0 0,-24 z" fill="#B0B8C0" {O}/></g></g>
<circle cx="560" cy="555" r="30" fill="#8D5A3B" {O}/>
<path id="sw" d="M385,215 q-12,22 0,28 q12,-6 0,-28z" fill="#8FD3FF" stroke="#2A1F1A" stroke-width="4"/>
<g id="cloud" style="transform-origin:640px 220px;transform-box:view-box">
 <circle cx="455" cy="230" r="12" fill="#fff" {O}/><circle cx="490" cy="195" r="18" fill="#fff" {O}/>
 <ellipse cx="660" cy="150" rx="150" ry="95" fill="#fff" {O}/>
 <rect x="590" y="115" width="130" height="66" rx="12" fill="none" {O}/><rect x="720" y="136" width="14" height="24" rx="4" fill="#2A1F1A"/>
 <rect id="bat" x="600" y="125" width="10" height="46" rx="6" fill="#E2574C"/>
 <text x="655" y="235" text-anchor="middle" font-family="Fr" font-weight="900" font-size="40" fill="#E2574C">2%</text></g>'''
js2 = """
blink('h',t,1.1);
const fixing=t<4.6;T('wr',`rotate(${fixing?Math.sin(t*7)*22-10:-10}deg)`);
for(let i=0;i<3;i++){const u=((t*1.1+i/3)%1);const on=t<4.6||u>((t-4.6)*1.1);T('d'+i,`translateY(${u*190}px)`);O('d'+i,t<4.6?1-u*.6:0)}
T('h_head',`rotate(${fixing?Math.sin(t*7)*1.5:0}deg) translateY(${fixing?0:ez((t-4.6)/.4)*6}px)`);
const sw=(t%1.6)/1.6;O('sw',t>1.5&&t<4.8?1-sw:0);T('sw',`translateY(${sw*60}px)`);
const c=ez((t-5.0)/.45);O('cloud',c);T('cloud',`scale(${.7+.3*c})`);
$('bat').style.opacity=(Math.floor(t*3)%2)?1:.25;
"""

# ---------- 3. PARA LA PAREJA: el último pedazo, partido en dos ----------
svg3 = persona("a", 215, 300, "#E3B48E", "#6B3B22", "#D9622B", "mujer", s=.92) + \
       persona("b", 685, 300, "#B97A52", "#2A1F1A", "#4C8C6A", "hombre", s=.92) + f'''
<rect x="20" y="585" width="860" height="60" rx="14" fill="#B67B4E" {O}/><rect x="60" y="645" width="40" height="175" fill="#8E5C38" {O}/><rect x="800" y="645" width="40" height="175" fill="#8E5C38" {O}/>
<ellipse cx="450" cy="580" rx="150" ry="22" fill="#fff" {O}/>
<g id="cL"><path d="M360,575 L360,505 L450,505 L450,575 Z" fill="#F6D7A7" {O}/><rect x="360" y="530" width="90" height="12" fill="#E2574C"/><path d="M360,505 L450,505" stroke="#fff" stroke-width="16"/></g>
<g id="cR"><path d="M450,575 L450,505 L540,505 L540,575 Z" fill="#F6D7A7" {O}/><rect x="450" y="530" width="90" height="12" fill="#E2574C"/><path d="M450,505 L540,505" stroke="#fff" stroke-width="16"/><circle cx="500" cy="490" r="16" fill="#E2574C" {O}/></g>
<g id="kn"><rect x="441" y="330" width="18" height="120" rx="4" fill="#DDE3E8" {O}/><rect x="437" y="270" width="26" height="70" rx="8" fill="#6B3B22" {O}/></g>
<g id="hearts">{''.join(f'<text id="ht{i}" x="{450+(i-2)*70}" y="300" text-anchor="middle" font-size="64">{"❤️" if i%2 else "💛"}</text>' for i in range(5))}</g>'''
js3 = """
blink('a',t,0.2);blink('b',t,1.7);
const k=ez((t-2.4)/.5),up=ez((t-3.1)/.4);T('kn',`translateY(${k*150-up*400}px)`);O('kn',1-up);
const sp=ez((t-3.0)/.6);T('cL',`translateX(${-sp*70}px)`);T('cR',`translateX(${sp*70}px)`);
const lean=ez((t-3.6)/.6);T('a_head',`rotate(${lean*9}deg)`);T('b_head',`rotate(${-lean*9}deg)`);
for(let i=0;i<5;i++){const u=t-4.0-i*.18;O('ht'+i,u>0?cl(1-u/2.2):0);T('ht'+i,`translateY(${-Math.max(0,u)*130}px) scale(${.6+cl(u*2)*.5})`)}
"""

which = sys.argv[1]; st = [float(a) for a in sys.argv[2:]]
if which == "1": escena("Para ellas", "#F9D9D3", "#C2413A", "Ella no pedía mucho. Pedía que te *acordaras* sin que ella te lo recordara.", svg1, js1, 8.0, "ejemplo5_ellas_animado.mp4", "romantic", (2.6, 3.15, 3.7), st)
if which == "2": escena("Para ellos", "#D5E2EE", "#2F5D8A", "Él también se cansa. Solo que lo dice *arreglando cosas* en silencio.", svg2, js2, 8.0, "ejemplo5_ellos_animado.mp4", "romantic", (4.6, 5.0), st)
if which == "3": escena("Para la pareja", "#FFE9C7", "#D9622B", "Amor es que te guarden el último pedazo… y que tú lo *partas en dos*.", svg3, js3, 8.0, "ejemplo5_pareja_animado.mp4", "romantic", (3.0, 4.0), st)
