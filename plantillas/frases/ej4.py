import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))), sys
from base import page
from render import video, stills
# (etiqueta, fondo, color acento, frase con *palabra destacada*, emoji doodle)
F = [
 ("Para ellas", "#F9D9D3", "#C2413A", "Ella no pedía mucho. Pedía que te *acordaras* sin que ella te lo recordara.", "🌷"),
 ("Para ellos", "#D5E2EE", "#2F5D8A", "Él también se cansa. Solo que lo dice *arreglando cosas* en silencio.", "🔧"),
 ("Para la pareja", "#FFE9C7", "#D9622B", "Amor es que te guarden el último pedazo… y que tú lo *partas en dos*.", "🍰"),
]
def html(lbl, bg, ac, frase, emo, w, h, top):
    words = frase.split()
    out, on = [], False
    for i, wd in enumerate(words):
        st = wd.startswith("*"); en = wd.endswith("*") or wd.rstrip(".…,").endswith("*")
        if st: on = True
        clean = wd.replace("*", "")
        cls = "w hl" if on else "w"
        out.append(f'<span class="{cls}" id="w{i}">{clean}</span>')
        if en: on = False
    body = f"""<style>
.lbl{{position:absolute;top:{top-150}px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;text-transform:uppercase;color:{ac}}}
.f{{position:absolute;top:{top}px;left:90px;right:90px;text-align:center;font:900 {96 if h>1500 else 88}px/1.12 Fr}}
.w{{display:inline-block;padding:0 9px}} .hl{{color:{ac};background:linear-gradient(transparent 62%,#FFFFFFAA 62%)}}
.emo{{position:absolute;left:0;right:0;bottom:{230 if h>1500 else 150}px;text-align:center;font-size:120px}}
.q{{position:absolute;left:0;right:0;bottom:{150 if h>1500 else 105}px;text-align:center;font:700 36px Nu;opacity:.7}}
</style><div class="lbl">{lbl}</div><div class="f">{''.join(out)}</div><div class="emo" id="emo">{emo}</div>"""
    js = f"""<script>const n={len(words)};const cl=v=>Math.max(0,Math.min(1,v)),ez=v=>{{v=cl(v);return v*v*(3-2*v)}};
window.draw=function(t){{for(let i=0;i<n;i++){{const e=ez((t-0.1-i*0.16)/0.3),el=document.getElementById('w'+i);el.style.opacity=e;el.style.transform=`translateY(${{(1-e)*30}}px)`;}}
const m=ez((t-0.2-n*0.16)/0.5),em=document.getElementById('emo');em.style.opacity=m;em.style.transform=`scale(${{.6+.4*m}}) rotate(${{Math.sin(t*2.5)*8}}deg)`;}};
if(!window.anim)window.addEventListener('load',()=>draw(99));</script>"""
    return page(w, h, bg, body, js)

async def main():
    # pareja: Reel animado
    lbl, bg, ac, fr, emo = F[2]
    await video(html(lbl, bg, ac, fr, emo, 1080, 1920, 760).replace("<script>", "<script>window.anim=1;"),
                "ejemplo4_frase_pareja.mp4", 7.0, "romantic", pops=(0.1,))
    # ellas / ellos: imagen fija 1080x1350
    await stills([html(*F[i], 1080, 1350, 380) for i in (0, 1)], ["ejemplo4_frase_ellas.jpg", "ejemplo4_frase_ellos.jpg"])
asyncio.run(main())
