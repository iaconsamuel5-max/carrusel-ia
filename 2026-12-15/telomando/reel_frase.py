"""Reel corto de frase 2026-12-15 · estilo 4 (ilustración romántica) · "La misma mesa" (Te lo mando así).
Uso: python reel_frase.py [t1 t2 ...]  (con tiempos = solo cuadros fijos chk_N.jpg)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from PIL import Image
from base import page
from render import video, stills
from personajes import persona, JS_BASE, HEADCSS, O
import serie
D = 6.5
FLAT = '<path d="M-16,46 L16,46" fill="none" ' + O + '/>'
def cara(pid, skin, hair, shirt, kind):
    """Persona con cara que gira (grupo _face), cejas y boca seria/sonrisa."""
    p = persona(pid, 0, 0, skin, hair, shirt, kind, mouth="flat")
    p = p.replace(f'<g id="{pid}_eyes"', f'<g id="{pid}_face"><g id="{pid}_eyes"', 1)
    return p.replace(FLAT, f'<g id="{pid}_flat"><path d="M-14,48 Q0,40 14,48" fill="none" {O}/></g>'
        f'<g id="{pid}_sm"><path d="M-20,40 Q0,60 20,40" fill="none" {O}/></g>'
        f'<g id="{pid}_br"><path d="M-44,-22 L-18,-13 M44,-22 L18,-13" fill="none" {O}/></g></g>', 1)
SE, SK = "#E3B48E", "#B97A52"
ella = cara("a", SE, "#6B3B22", "#D9622B", "mujer")
el = cara("b", SK, "#2A1F1A", "#4C8C6A", "hombre")
def brazo(i, shirt, skin):
    return (f'<path id="{i}o" fill="none" stroke="#2A1F1A" stroke-width="62" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path id="{i}i" fill="none" stroke="{shirt}" stroke-width="50" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle id="{i}h" r="27" fill="{skin}" {O}/>')
def taza(i, c):
    return (f'<g id="{i}"><ellipse cx="0" cy="38" rx="62" ry="12" fill="#F4E3CB" {O}/><path d="M42,-18 q34,2 30,24 q-4,18 -36,14" fill="none" stroke="#2A1F1A" stroke-width="16"/>'
            f'<path d="M42,-18 q34,2 30,24 q-4,18 -36,14" fill="none" stroke="{c}" stroke-width="6"/>'
            f'<path d="M-46,-36 L46,-36 L36,34 Q0,44 -36,34 Z" fill="{c}" {O}/><ellipse cx="0" cy="-36" rx="46" ry="11" fill="#3A1D10" {O}/></g>')
city = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1120-y}" fill="{c}"/>' for x, y, w, c in
   [(385,965,80,"#1B2143"),(455,920,62,"#232A52"),(520,985,75,"#1B2143"),(590,935,60,"#232A52"),(645,975,60,"#1B2143")])
luces = "".join(f'<rect class="lz" x="{x}" y="{y}" width="13" height="17" rx="2" fill="#FFD27A"/>' for x, y in
   [(400,985),(428,1010),(470,942),(494,975),(470,1005),(538,1008),(566,1030),(604,958),(628,990),(604,1022),(660,998),(684,1024)])
guirn = "".join(f'<circle class="gz" cx="{x}" cy="{y}" r="10" fill="{c}" stroke="#2A1F1A" stroke-width="3"/>' for x, y, c in
   [(395,722,"#FF5A4E"),(450,742,"#FFD84D"),(505,752,"#6FD08C"),(565,752,"#FF5A4E"),(625,742,"#FFD84D"),(685,722,"#6FD08C")])
stars = "".join(f'<circle class="st" cx="{x}" cy="{y}" r="3.5" fill="#fff"/>' for x, y in [(420,800),(480,850),(560,790),(600,870),(690,900),(400,890),(520,890)])
HEART = "M0,58 C-20,36 -66,14 -66,-20 C-66,-58 -18,-62 0,-28 C18,-62 66,-58 66,-20 C66,14 20,36 0,58Z"
svg = f'''<svg width="1080" height="1920" style="position:absolute;left:0;top:0">
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d0d08"/><stop offset=".33" stop-color="#5a2413"/><stop offset=".55" stop-color="#a3441f"/><stop offset=".75" stop-color="#4a1d10"/><stop offset="1" stop-color="#150805"/></linearGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#ffd38a" stop-opacity=".75"/><stop offset="1" stop-color="#ffd38a" stop-opacity="0"/></radialGradient>
<linearGradient id="nt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0D1230"/><stop offset="1" stop-color="#3A3A72"/></linearGradient>
<linearGradient id="tb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C98B55"/><stop offset="1" stop-color="#9A5F34"/></linearGradient>
<filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter></defs>
<rect width="1080" height="1920" fill="url(#bg)"/><circle id="halo" cx="540" cy="980" r="620" fill="url(#sun)"/>
<rect x="365" y="700" width="350" height="430" rx="10" fill="url(#nt)"/>{stars}
<circle cx="650" cy="805" r="32" fill="#FFF3C9"/><circle cx="637" cy="796" r="27" fill="#161B40"/>
{city}{luces}
<path d="M365,710 Q540,790 715,710" fill="none" stroke="#2A1F1A" stroke-width="5"/>{guirn}
<rect x="365" y="700" width="350" height="440" rx="10" fill="none" stroke="#8A5A34" stroke-width="20"/>
<rect x="353" y="688" width="374" height="464" rx="14" fill="none" stroke="#2A1F1A" stroke-width="5"/>
<g transform="translate(235,885) scale(1.12)">{ella}</g><g transform="translate(845,885) scale(1.12)">{el}</g>
<path d="M60,1170 L1020,1170 L1080,1270 L1080,1325 L0,1325 L0,1270 Z" fill="url(#tb)" {O}/><path d="M0,1272 L1080,1272" stroke="#2A1F1A" stroke-width="6"/>
{brazo("a1","#D9622B",SE)}{brazo("b1","#4C8C6A",SK)}
<g filter="url(#bl)"><path id="s1" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round"/><path id="s2" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round"/></g>
<g id="hg"><path d="{HEART}" fill="#FF5A4E" fill-opacity=".25" stroke="#fff" stroke-width="13" stroke-linejoin="round"/></g>
{brazo("a2","#D9622B",SE)}{brazo("b2","#4C8C6A",SK)}
{taza("c1","#FFD84D")}{taza("c2","#FFF6E6")}
</svg>'''
body = f'''<style>{HEADCSS}
.l{{position:absolute;left:30px;right:30px;text-align:center;font:900 76px/1 Fr;color:#fff;text-shadow:0 4px 16px #000;white-space:nowrap;opacity:0}}
.s{{font-size:63px}}
#cta{{position:absolute;left:30px;right:30px;top:1356px;text-align:center;font:900 54px Nu,'Noto Color Emoji';color:#FFD84D;text-shadow:0 3px 10px #000;opacity:0}}
#cta2{{position:absolute;left:30px;right:30px;top:1430px;text-align:center;font:900 38px Nu;color:#fff;opacity:0}}
.brand{{bottom:auto!important;top:1508px;color:#fff}}</style>{svg}
<div class="l" id="l0" style="top:262px">Lo bonito no es que</div><div class="l" id="l1" style="top:350px">nunca discutamos…</div>
<div class="l s" id="l2" style="top:458px">es que siempre <span id="key" style="display:inline-block">volvemos</span></div><div class="l s" id="l3" style="top:540px">a sentarnos en la misma mesa.</div>
<div id="cta">Mándaselo a tu pareja 💛</div><div id="cta2">Sigue a @telomandoasi · uno nuevo cada día</div>'''
JS = r'''
const mx=(a,b,u)=>a+(b-a)*u,D=6.5;
[.35,.65,1.25,1.75].forEach((s,i)=>{const v=ez((t-s)/.4);O('l'+i,v);T('l'+i,`translateY(${(1-v)*24}px)`)});
const k=ez((t-2.7)/.25);$('key').style.color=k>.5?'#FF5A4E':'#fff';T('key',`scale(${1+.16*Math.sin(Math.PI*cl((t-2.7)/.4))})`);
// ella cede (2,0) y le acerca el tinto (2,1-2,75); el lo recibe y se miran
const ua=ez((t-1.9)/.4),r=ez((t-2.15)/.6),ub=ez((t-2.5)/.35),br=Math.sin(t*2.6);
T('a_face',`translateX(${mx(-20,20,ua)}px)`);T('b_face',`translateX(${mx(20,-20,ub)}px)`);
$('a_head').style.transform=`rotate(${mx(-7,5,ua)+br*.8}deg)`;$('b_head').style.transform=`rotate(${mx(7,-5,ub)-br*.8}deg)`;
for(const [p,u] of [['a',ub],['b',ub]]){O(p+'_flat',u<.5?1:0);O(p+'_sm',u<.5?0:1);O(p+'_br',1-u);}
blink('a',t,2.2);blink('b',t,1.0);
T('a',`translateY(${br*3}px)`);T('b',`translateY(${-br*3}px)`);
function arm(id,S,E,H){const d=`M${S} Q${E} ${H}`;$(id+'o').setAttribute('d',d);$(id+'i').setAttribute('d',d);$(id+'h').setAttribute('cx',H[0]);$(id+'h').setAttribute('cy',H[1]);}
const L=(a,b,u)=>[mx(a[0],b[0],u),mx(a[1],b[1],u)];
// tazas
const cx=mx(440,650,r);$('c1').setAttribute('transform','translate(330,1195)');$('c2').setAttribute('transform',`translate(${cx},1200)`);
// brazos cruzados -> abiertos
const back=ez((t-2.95)/.4);
arm('a1',[130,1120],L([170,1250],[150,1235],ua),L([315,1130],[252,1205],ua));
const g=ez((t-1.8)/.35);let ha=L([160,1150],[385,1212],g);ha=L(ha,[cx-66,1212],g);ha=L(ha,[500,1225],back);
arm('a2',[335,1110],L([310,1235],[370,1215],g),ha);
arm('b1',[950,1120],L([910,1250],[940,1235],ub),L([765,1130],[738,1205],ub));
arm('b2',[745,1110],L([770,1235],[690,1215],ub),L([920,1150],[568,1225],ez((t-2.95)/.4)*ub));
// vapor: dos hilos que se juntan en corazon
const st=ez((t-2.9)/.6),w=Math.sin(t*3)*9;
const s=(id,x,sg,o)=>{const ex=mx(x+sg*8,540,st),ey=mx(1030,985,st);$(id).setAttribute('d',`M${x},1150 C${x+sg*30+w},1105 ${mx(x-sg*26,540+(x-540)*.8,st)-w},1060 ${ex},${ey}`);O(id,o)};
s('s1',330,1,.55+.1*br);s('s2',cx,-1,.55-.1*br);
const h=ez((t-3.1)/.45);O('hg',h*.95);$('hg').setAttribute('transform',`translate(540,${925+Math.sin(t*2.2)*5}) scale(${(.5+.5*h)*(1.08+.05*Math.sin(t*5))})`);
document.querySelectorAll('.lz').forEach((e,i)=>e.style.opacity=.35+.65*(Math.sin(t*(1.3+i%4*.5)+i*2)>-.5?1:.2));
document.querySelectorAll('.gz').forEach((e,i)=>e.style.opacity=.6+.4*Math.sin(t*4+i*2));
document.querySelectorAll('.st').forEach((e,i)=>e.style.opacity=.5+.5*Math.sin(t*2+i*1.7));
O('halo',.75+.1*br+.15*st);O('cta',ez((t-3.3)/.3));O('cta2',ez((t-3.5)/.3));
'''
html = page(1080, 1920, "#1d0d08", body, f"<script>{JS_BASE}window.draw=function(t){{{JS}}};</script>")
AC = "#D6453B"
def historia():
    return page(1080, 1920, "#FFE9C7", f'''<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.card{{position:absolute;top:360px;left:50%;width:640px;height:800px;margin-left:-320px;border-radius:36px;overflow:hidden;border:8px solid #2A1F1A;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg)}}
.card img{{width:100%;height:100%;object-fit:cover}}
.q{{position:absolute;top:1230px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}.q span{{color:{AC}}}
.op{{position:absolute;top:1455px;left:0;right:0;text-align:center;font:700 60px Cav,'Noto Color Emoji'}}
.dm{{position:absolute;top:1550px;left:0;right:0;text-align:center;font:900 40px Nu,'Noto Color Emoji';color:#C2413A}}</style>
<div class="lbl">Para la pareja</div><div class="card"><img src="file://{HERE}/threads.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">💛 A mi pareja · 🕊️ A alguien con quien peleé</div><div class="dm">Cuéntame por mensaje 💬</div>''')
if __name__ == "__main__":
    os.chdir(HERE); st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "romantic", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "romantic", stills=[5.0]))
    im = Image.open("chk_0.jpg"); im.crop((0, 225, 1080, 1575)).save("threads.jpg", quality=92)
    im.crop((40, 670, 1040, 1330)).save("escena.jpg", quality=92)
    serie.cover("PARA LA PAREJA", "La *misma* mesa", "escena.jpg", "portada.jpg", bg="#FFE9C7")
    asyncio.run(stills([historia()], ["historia_pregunta.jpg"], 1080, 1920))
    asyncio.run(video(html, "reel.mp4", D, "romantic", pops=(2.7, 3.15)))
    for f in os.listdir("."):
        if f.startswith("chk_") or f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav"): os.remove(f)
