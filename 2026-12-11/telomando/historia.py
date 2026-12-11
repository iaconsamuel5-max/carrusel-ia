"""Historia con pregunta + imagen para Threads del Reel 2026-12-11 (El grupo de la novena) (Te lo mando así)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from base import page
from playwright.async_api import async_playwright
AC = "#D6453B"
hist = f"""<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.card{{position:absolute;top:350px;left:50%;width:470px;height:836px;margin-left:-235px;border-radius:36px;overflow:hidden;
  border:8px solid #2A1F1A;box-shadow:16px 16px 0 {AC};transform:rotate(-3deg);background:#fff}}
.card img{{width:100%;height:100%;object-fit:cover}}
.q{{position:absolute;top:1250px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}
.q span{{color:{AC}}}
.op{{position:absolute;top:1470px;left:0;right:0;text-align:center;font:700 58px Cav;color:#2A1F1A}}
.dm{{position:absolute;top:1565px;left:0;right:0;text-align:center;font:900 40px Nu;color:#C2413A}}
</style>
<div class="lbl">Diciembre en familia</div>
<div class="card"><img src="file://{HERE}/final.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div>
<div class="op">🎄 Al grupo de la familia · 👀 A mi prima</div>
<div class="dm">Cuéntame por mensaje 💬</div>"""
thr = f"""<style>
.lbl{{position:absolute;top:60px;left:0;right:0;text-align:center;font:900 34px Nu;letter-spacing:6px;text-transform:uppercase;color:{AC}}}
.f{{position:absolute;top:118px;left:60px;right:60px;text-align:center;font:900 58px/1.08 Fr}}
.f span{{color:{AC};background:linear-gradient(transparent 62%,#FFFFFFAA 62%)}}
.sc{{position:absolute;top:470px;left:50%;width:740px;margin-left:-370px;border-radius:28px;overflow:hidden;border:6px solid #2A1F1A}}
.sc img{{width:100%;display:block}}
.brand{{bottom:34px!important}}
</style>
<div class="lbl">Diciembre en familia</div>
<div class="f">Grupo de la familia: “ya organicemos la <span>novena</span>”… 248 mensajes después, nadie sabe en qué casa toca.</div>
<div class="sc"><img src="file://{HERE}/escena.jpg"></div>"""
async def shot(pg, html, w, h, out):
    await pg.set_viewport_size({"width": w, "height": h})
    open(os.path.join(HERE, "tmp.html"), "w").write(html)
    await pg.goto("file://" + os.path.join(HERE, "tmp.html"))
    await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
    await pg.screenshot(path=os.path.join(HERE, out), type="jpeg", quality=90)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page()
        await shot(pg, page(1080, 1920, "#BFE3E0", hist), 1080, 1920, "historia_pregunta.jpg")
        await shot(pg, page(1080, 1350, "#BFE3E0", thr), 1080, 1350, "threads.jpg")
        await b.close()
    os.remove(os.path.join(HERE, "tmp.html"))
asyncio.run(main())
