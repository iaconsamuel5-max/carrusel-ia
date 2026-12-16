"""Reel de superación 2026-12-16 · El calendario · "El año no salió como querías. Tú sí saliste."
Uso: python calendario.py [t1 t2 ...]  (con tiempos = solo cuadros fijos)."""
import asyncio, math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import video, stills
from personajes import persona, O
from base import page
import serie
D = 7.0
BG, AC = "#FFE3B8", "#D6453B"
LABEL, FRASE = "PARA CERRAR EL AÑO", "El año no salió como querías. *Tú sí saliste.*"
CTA, TITULO = "Envíaselo a quien tuvo un año difícil 💛", "*Tú* sí saliste"
random.seed(16)

ella = persona("a", 0, 0, "#C68B64", "#3A2418", "#E2574C", "mujer")
smile = '<path d="M-22,40 Q0,60 22,40" fill="none" ' + O + '/>'
assert smile in ella
ella = ella.replace(smile, f'<path id="sad" d="M-20,54 Q0,36 20,54" fill="none" {O}/><g id="happy"><path d="M-30,34 Q0,42 30,34 Q24,70 0,70 Q-24,70 -30,34Z" fill="#7A1F1F" {O}/><path d="M-22,39 Q0,45 22,39 L19,47 Q0,52 -19,47Z" fill="#fff"/></g>')
# pelos despeinados que van saliendo
pelos = "".join(f'<path class="pelo" d="{d}" fill="none" stroke="#2A1F1A" stroke-width="9" stroke-linecap="round"/>' for d in
    ["M-40,-108 Q-62,-142 -92,-138", "M-8,-116 Q-16,-154 8,-172", "M30,-112 Q52,-148 84,-146", "M-88,-58 Q-122,-72 -134,-52", "M88,-58 Q124,-78 140,-56"])
ella = ella.replace("</g></g></g>", pelos + "</g></g></g>", 1) if ella.count("</g></g></g>") == 1 else ella
assert "pelo" in ella
def pierna(i, x): return f'<g id="{i}" style="transform-origin:{x}px 320px"><path d="M{x},320 L{x},445" stroke="#2A1F1A" stroke-width="56" stroke-linecap="round"/><path d="M{x},320 L{x},445" stroke="#35507A" stroke-width="44" stroke-linecap="round"/><path d="M{x-26},478 L{x-26},446 L{x+22},446 Q{x+52},456 {x+50},478Z" fill="#fff" {O}/></g>'
def brazo(i, x): return f'<g id="{i}" style="transform-origin:{x}px 195px"><path d="M{x},195 L{x},318" stroke="#2A1F1A" stroke-width="54" stroke-linecap="round"/><circle cx="{x}" cy="345" r="24" fill="#C68B64" {O}/><path d="M{x},195 L{x},312" stroke="#E2574C" stroke-width="42" stroke-linecap="round"/></g>'
mujer = pierna("p1", -42) + pierna("p2", 42) + brazo("m1", -104) + brazo("m2", 104) + ella

def hoja(i, mes):  # hoja gigante de 1000x760
    dias = "".join(f'<rect x="{40+c*133}" y="{196+r*138}" width="122" height="126" rx="12" fill="#fff" stroke="#E3D3B8" stroke-width="5"/><text x="{58+c*133}" y="{238+r*138}" font-family="Nu" font-weight="900" font-size="34" fill="#CDB994">{r*7+c+1}</text>' for r in range(4) for c in range(7))
    return f'<g id="h{i}"><rect x="0" y="0" width="1000" height="770" fill="#FFF8EA"/><rect x="0" y="0" width="1000" height="168" fill="{"#D6453B" if i==11 else ["#3D7EA6","#5B8C5A","#C77D33"][i%3]}"/><rect x="0" y="162" width="1000" height="6" fill="#2A1F1A"/><text x="952" y="132" text-anchor="end" font-family="Nu" font-weight="900" font-size="130" letter-spacing="8" fill="#fff">{mes}</text>{dias}</g>'
MES = "ENE FEB MAR ABR MAY JUN JUL AGO SEP OCT NOV DIC".split()
hojas = "".join(hoja(i, MES[i]) for i in reversed(range(12)))
# borde rasgado del hueco
N = 34
pol = [((1.0 if k % 2 else .84) * random.uniform(.95, 1.05), 2*math.pi*k/N) for k in range(N)]
pts = " ".join(f"{r*math.cos(a)*100:.1f},{r*math.sin(a)*78:.1f}" for r, a in pol)
rayos = "".join(f'<path d="M0,0 L{900*math.cos(a-.09):.0f},{900*math.sin(a-.09):.0f} L{900*math.cos(a+.09):.0f},{900*math.sin(a+.09):.0f}Z" fill="#FFE58A"/>' for a in [k*math.pi/9 for k in range(18)])
COL = ["#E2574C", "#3D7EA6", "#FFD84D", "#5B8C5A", "#fff", "#F08FB0"]
conf = "".join(f'<rect class="cf" data-x="{random.randint(10,990)}" data-y="{random.randint(0,800)}" data-v="{random.randint(130,260)}" x="-11" y="-7" width="22" height="14" rx="3" fill="{random.choice(COL)}"/>' for _ in range(46))
trozos = "".join(f'<path class="tz" data-a="{2*math.pi*k/14+random.uniform(-.2,.2):.2f}" data-v="{random.randint(420,760)}" d="M-34,-22 L28,-30 L38,16 L-12,32Z" fill="{"#D6453B" if k%4==0 else "#FFF8EA"}" {O}/>' for k in range(14))
lluvia = "".join(f'<path class="dr" data-x="{-120+i*27}" data-o="{random.random():.2f}" d="M0,0 L-7,30" stroke="#3D7EA6" stroke-width="9" stroke-linecap="round"/>' for i in range(10))
llanta = f'<circle r="86" fill="#3B3B3B" {O}/><circle r="50" fill="#CFD6DB" {O}/>' + "".join(f'<path d="M0,0 L{46*math.cos(a):.0f},{46*math.sin(a):.0f}" {O}/>' for a in [k*2*math.pi/5 for k in range(5)]) + '<circle r="12" fill="#2A1F1A"/>'
stage = f"""<svg style="position:absolute;left:0;top:0" width="1000" height="760" viewBox="0 0 1000 760">
<defs><mask id="mk"><rect width="1000" height="770" fill="#fff"/><g transform="translate(500,400)"><polygon id="hole" points="{pts}" fill="#000"/></g></mask></defs>
<rect width="1000" height="770" fill="#FFCF4A"/><g transform="translate(205,190)"><g id="ray">{rayos}</g><circle r="96" fill="#FFF3B0" {O}/><circle r="70" fill="#FFB52E"/></g>
<path d="M0,650 Q260,590 520,640 T1000,620 L1000,770 L0,770Z" fill="#7DB46C" {O}/>
<g transform="translate(765,365) scale(.88)"><g id="ene"><rect x="-120" y="-140" width="240" height="290" rx="18" fill="#fff" {O}/><path d="M-120,-60 L-120,-122 Q-120,-140 -102,-140 L102,-140 Q120,-140 120,-122 L120,-60Z" fill="#3D7EA6" {O}/><text y="-78" text-anchor="middle" font-family="Nu" font-weight="900" font-size="62" letter-spacing="4" fill="#fff">ENE</text><path d="M-60,-165 L-60,-120 M60,-165 L60,-120" {O}/></g></g>
<g mask="url(#mk)"><g id="cal">{hojas}</g></g>
<g transform="translate(500,400)"><polygon id="edge" points="{pts}" fill="none" stroke="#2A1F1A" stroke-width="6" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></g>
<g id="conf">{conf}</g>
<ellipse id="som" cx="470" cy="722" rx="130" ry="16" fill="#2A1F1A" opacity=".18"/>
<g id="bill"><rect x="-82" y="-104" width="164" height="208" rx="8" fill="#fff" {O}/><text y="-56" text-anchor="middle" font-family="Nu" font-weight="900" font-size="36" fill="#D6453B">POR</text><text y="-18" text-anchor="middle" font-family="Nu" font-weight="900" font-size="36" fill="#D6453B">PAGAR</text><text y="66" text-anchor="middle" font-family="Nu" font-weight="900" font-size="76" fill="#2A1F1A">$$$</text></g>
{trozos}<g transform="translate(470,345)"><g id="yo"><g transform="scale(.8)">{mujer}</g></g></g>
<g id="nube">{lluvia}<path d="M-150,0 Q-165,-62 -98,-66 Q-78,-118 -10,-104 Q46,-136 88,-80 Q158,-82 150,0Z" fill="#8B9BAA" {O}/></g>
<g id="llanta"><g id="rueda">{llanta}</g></g><g id="bill2"></g>
<g id="pss" font-family="Cav" font-weight="700" font-size="66" fill="#2A1F1A"><text>¡pssss!</text></g></svg>"""
js = r"""
const X=2.72, $$=s=>document.querySelectorAll(s), A=(id,s)=>$(id).setAttribute('transform',s);
// hojas ENE..DIC
for(let i=0;i<12;i++){const s=.16+i*.205, e=i<11?cl((t-s)/.17):0;A('h'+i,`translate(${-120*e},${-900*e*e}) rotate(${-14*e})`);$('h'+i).style.visibility=e>=1||t<s-.3?( e>=1?'hidden':(i>0&&t<s-.25?'hidden':'visible')):'visible';}
$('h11').style.visibility='visible';
const j=ez((t-X)/.3), over=Math.exp(-Math.max(0,t-X-.3)*7)*Math.sin(Math.max(0,t-X-.3)*20)*.08;
const hs=t<X?0:(j*5.2*(1+over));A('hole',`scale(${hs})`);A('edge',`scale(${hs})`);O('edge',t<X?0:1);
// temblor del golpe
const sh=t>X&&t<X+.35?(X+.35-t)*40:0;A('cal',`translate(${Math.sin(t*90)*sh},${Math.cos(t*80)*sh*.6})`);
// caminar
const w=t<2.45?1:0, ph=t*12, crouch=ez((t-2.45)/.2)*(1-ez((t-X)/.1));
const air=Math.max(0,Math.sin(Math.PI*cl((t-X)/.62)));
const f=ez((t-X-.5)/.2), hop=t>X+.9?Math.abs(Math.sin((t-X-.9)*4.2))*16:0;
const hit=(a)=>{const v=t-a;return v>0&&v<.3?Math.sin(v/.3*Math.PI):0}, gol=hit(1.1)+hit(1.95);
$('yo').style.transform=`translate(${-26*gol}px,${-Math.abs(Math.sin(ph))*10*w+38*crouch-150*air-hop-44*j}px) rotate(${(3*w)-9*gol}deg) scale(${1+.1*j},${(1+.1*j)*(1-.1*crouch)})`;
const sw=Math.sin(ph)*26*w;
T('p1',`rotate(${sw+26*air}deg)`);T('p2',`rotate(${-sw-26*air}deg)`);
const up=j*(148+Math.sin(t*9)*7);
T('m1',`rotate(${t<X?14-sw:14+up-14}deg)`);T('m2',`rotate(${t<X?-14-sw:-up}deg)`);
T('a_head',`rotate(${t<X?Math.sin(ph/2)*3-7*gol:Math.sin(t*4.2)*4}deg)`);
O('sad',t<X?1:0);O('happy',t<X?0:1);
const el=$$('.pelo');[.5,.9,1.3,1.7,2.1].forEach((a,i)=>el[i].style.opacity=t>a?1:0);
if(gol>.2||crouch>.3)T('a_eyes','scaleY(.15)');else blink('a',t,.4);
// lluvia ene-abr
const nx=t<.85?475+Math.sin(t*5)*12:475-900*ez((t-.85)/.4);A('nube',`translate(${nx},${215})`);
$$('.dr').forEach(e=>{const k=(t*2.6+ +e.dataset.o)%1;e.setAttribute('transform',`translate(${+e.dataset.x-k*20},${10+k*250})`);e.style.opacity=1-k*k});
// llanta may-ago
const lx=1100-470*cl((t-.75)/.38)+ (t>1.13?Math.min(1,(t-1.13)/.6)*-0:0), out=ez((t-1.62)/.25);
const flat=ez((t-1.12)/.2);A('llanta',`translate(${lx+60},${636+18*flat+out*300}) scale(${1+.14*flat},${1-.26*flat})`);A('rueda',`rotate(${-cl((t-.75)/.38)*360})`);O('llanta',t>.7&&t<1.9?1:0);
A('pss',`translate(${600+flat*26},${500-flat*16}) rotate(-6)`);O('pss',t>1.12&&t<1.68?1:0);
// cuenta por pagar sep-nov
const bx=1120-390*ez((t-1.6)/.35), bo=ez((t-2.4)/.25);A('bill',`translate(${bx+bo*400},${430+Math.sin(t*8)*10-bo*160}) rotate(${10+Math.sin(t*9)*5+bo*60})`);O('bill',t>1.55&&t<2.72?1:0);
// hoja rota
$$('.tz').forEach((e,i)=>{const u=t-X,a=+e.dataset.a,v=+e.dataset.v;e.style.opacity=u>0&&u<1.1?1:0;if(u>0)e.setAttribute('transform',`translate(${500+Math.cos(a)*(150+v*u*1.1)},${400+Math.sin(a)*(130+v*u*.9)+560*u*u}) rotate(${u*500*(i%2?1:-1)})`)});
O('conf',ez((t-X-.05)/.2));
$$('.cf').forEach((e,i)=>{const y=(+e.dataset.y+ +e.dataset.v*Math.max(0,t-X))%820-30;e.setAttribute('transform',`translate(${+e.dataset.x+Math.sin(t*2+i)*18},${y}) rotate(${t*160+i*40})`)});
A('ray',`rotate(${t*14})`);A('ene',`rotate(${6+Math.sin(t*3)*4})`);
$('som').setAttribute('rx',130-60*air);
"""
html = serie.reel(LABEL, FRASE, stage, js, CTA, bg=BG, ac=AC)
def historia():
    return page(1080, 1920, BG, f'''<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;color:{AC}}}
.card{{position:absolute;top:360px;left:50%;width:640px;height:800px;margin-left:-320px;border-radius:36px;overflow:hidden;border:8px solid #2A1F1A;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg)}}
.card img{{width:100%;height:100%;object-fit:cover}}
.q{{position:absolute;top:1230px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}.q span{{color:{AC}}}
.op{{position:absolute;top:1455px;left:0;right:0;text-align:center;font:700 60px Cav,'Noto Color Emoji'}}
.dm{{position:absolute;top:1550px;left:0;right:0;text-align:center;font:900 40px Nu,'Noto Color Emoji';color:#C2413A}}</style>
<div class="lbl">{LABEL}</div><div class="card"><img src="file://{HERE}/threads.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">💛 A mi familia · 💪 A quien salió adelante</div><div class="dm">Cuéntame por mensaje 💬</div>''')
def threads():
    return page(1080, 1350, BG, f'''<style>
.lbl{{position:absolute;top:56px;left:0;right:0;text-align:center;font:900 36px Nu;letter-spacing:5px;color:{AC}}}
.f{{position:absolute;top:125px;height:290px;left:50px;right:50px;display:flex;align-items:center;justify-content:center;text-align:center;font:900 92px/1.06 Fr}}.hl{{color:{AC}}}
.sc{{position:absolute;top:450px;left:50px;width:980px;border-radius:40px;overflow:hidden;border:8px solid #2A1F1A}}.sc img{{width:100%;display:block}}</style>
<div class="lbl">{LABEL}</div><div class="f"><div>{serie.frase_html(FRASE)}</div></div><div class="sc"><img src="file://{HERE}/escena.jpg"></div>''')
if __name__ == "__main__":
    os.chdir(HERE); st = [float(a) for a in sys.argv[1:]]
    if st: asyncio.run(video(html, "", D, "romantic", stills=st)); sys.exit()
    asyncio.run(video(html, "", D, "romantic", stills=[4.6])); serie.escena("chk_0.jpg")
    serie.cover(LABEL, TITULO, "escena.jpg", "portada.jpg", bg=BG, ac=AC)
    asyncio.run(stills([threads()], ["threads.jpg"], 1080, 1350))
    asyncio.run(stills([historia()], ["historia_pregunta.jpg"], 1080, 1920))
    asyncio.run(video(html, "reel.mp4", D, "romantic", pops=(1.12, 1.95, 2.72, 2.85)))
    for f in os.listdir("."):
        if f.startswith("chk_") or f in ("tmp.html", "v_tmp.mp4", "a_tmp.wav"): os.remove(f)
