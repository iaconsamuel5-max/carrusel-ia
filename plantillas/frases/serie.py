"""FORMATO NUEVO (prueba 16–29 dic 2026) para los Reels de "Te lo mando así".
- Frase corta (máx. 12 palabras) COMPLETA y grande desde el cuadro 0.
- Todo lo importante entre y=250 y y=1480 (lo de abajo lo tapa la interfaz de Instagram).
- "Envíaselo a…" + "Sigue a @telomandoasi" entran a los 3,3 s (CTA_T), no al final.
- cover(): portada 1080x1920 con título grande, legible también en la cuadrícula (recorte central).
Ejemplo completo: serie_mama_01.py"""
import asyncio, os, re
from base import page
from personajes import JS_BASE, HEADCSS

BG, AC = "#BFE3E0", "#D6453B"
CTA_T = 3.3
MAX_PALABRAS = 12

def frase_html(frase):
    n = len(frase.replace("*", "").split())
    assert n <= MAX_PALABRAS, f"La frase tiene {n} palabras; el máximo es {MAX_PALABRAS}"
    return re.sub(r"\*(.+?)\*", r'<span class="hl">\1</span>', frase)

def reel(label, frase, stage, js, cta, css="", bg=BG, ac=AC, stage_bg="#FFF1D6"):
    """stage = HTML dentro de un cuadro de 1000x760 px. js = cuerpo de draw(t)."""
    body = f"""<style>{HEADCSS}
.lbl{{position:absolute;top:250px;left:0;right:0;text-align:center}}
.lbl span{{display:inline-block;background:{ac};color:#fff;border-radius:40px;padding:8px 34px;font:900 38px Nu;letter-spacing:2px}}
.f{{position:absolute;top:330px;height:235px;left:40px;right:40px;display:flex;align-items:center;justify-content:center;text-align:center;font:900 84px/1.06 Fr}}
.hl{{color:{ac};background:linear-gradient(transparent 62%,#FFD84D 62%)}}
.stage{{position:absolute;left:40px;top:590px;width:1000px;height:760px;overflow:hidden;border-radius:44px;border:8px solid #2A1F1A;background:{stage_bg}}}
#cta{{position:absolute;top:1368px;left:40px;right:40px;text-align:center;font:900 46px Nu;opacity:0}}
#cta2{{position:absolute;top:1428px;left:40px;right:40px;text-align:center;font:900 42px Nu;color:{ac};opacity:0}}
.brand{{bottom:auto!important;top:1508px}}
{css}</style><div class="lbl"><span>{label}</span></div><div class="f"><div>{frase_html(frase)}</div></div>
<div class="stage">{stage}</div><div id="cta">{cta}</div><div id="cta2">Sigue a @telomandoasi · uno nuevo cada día</div>"""
    return page(1080, 1920, bg, body, f"""<script>{JS_BASE}window.draw=function(t){{{js}
O('cta',ez((t-{CTA_T})/.3));O('cta2',ez((t-{CTA_T}-.2)/.3));}};</script>""")

def cover(label, titulo, escena_jpg, out, bg=BG, ac=AC):
    """Portada. titulo: 3-6 palabras, *destacada*. escena_jpg: cuadro del remate (recorte del stage, 1000x760)."""
    from playwright.async_api import async_playwright
    from PIL import Image
    t = re.sub(r"\*(.+?)\*", r'<span class="hl">\1</span>', titulo)
    w, h = Image.open(escena_jpg).size
    pie = 830 + 16 + round(924 * h / w) + 24  # la marca va justo debajo de la escena, sin encimarse
    html = page(1080, 1920, bg, f"""<style>
.lbl{{position:absolute;top:330px;left:0;right:0;text-align:center}}
.lbl span{{display:inline-block;background:{ac};color:#fff;border-radius:44px;padding:10px 38px;font:900 46px Nu;letter-spacing:2px}}
.f{{position:absolute;top:430px;height:370px;left:60px;right:60px;display:flex;align-items:center;justify-content:center;text-align:center;font:900 136px/1 Fr}}
.hl{{color:{ac}}}
.sc{{position:absolute;top:830px;left:70px;width:940px;border-radius:40px;overflow:hidden;border:8px solid #2A1F1A}}
.sc img{{width:100%;display:block}} .brand{{bottom:auto!important;top:{pie}px}}</style>
<div class="lbl"><span>{label}</span></div><div class="f"><div>{t}</div></div>
<div class="sc"><img src="file://{os.path.abspath(escena_jpg)}"></div>""")
    async def go():
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
            pg = await b.new_page(viewport={"width": 1080, "height": 1920})
            tmp = os.path.abspath("tmp_cover.html"); open(tmp, "w").write(html)
            await pg.goto("file://" + tmp); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
            await pg.screenshot(path=out, type="jpeg", quality=90); await b.close(); os.remove(tmp)
    asyncio.run(go())

def escena(chk_jpg, out="escena.jpg"):
    """Recorta el stage de un cuadro fijo de 1080x1920 para la portada y para threads.jpg."""
    from PIL import Image
    Image.open(chk_jpg).crop((48, 598, 1032, 1342)).save(out, quality=92)
