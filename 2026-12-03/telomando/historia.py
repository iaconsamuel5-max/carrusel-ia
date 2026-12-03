"""Historia con pregunta para el Reel de humor del 2026-12-03 (La reunión rapidita) (Te lo mando así)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "..", "..", "plantillas", "frases")
sys.path.insert(0, FR)
from base import page
from playwright.async_api import async_playwright

body = f"""<style>
.lbl{{position:absolute;top:270px;left:0;right:0;text-align:center;font:900 40px Nu;letter-spacing:6px;text-transform:uppercase;color:#1F7A72}}
.card{{position:absolute;top:350px;left:50%;width:470px;height:836px;margin-left:-235px;border-radius:36px;overflow:hidden;
  border:8px solid #2A1F1A;box-shadow:16px 16px 0 #1F7A72;transform:rotate(-3deg);background:#fff}}
.card img{{width:100%;height:100%;object-fit:cover}}
.q{{position:absolute;top:1250px;left:70px;right:70px;text-align:center;font:900 86px/1.08 Fr}}
.q span{{color:#1F7A72}}
.op{{position:absolute;top:1470px;left:0;right:0;text-align:center;font:700 58px Cav;color:#2A1F1A}}
.dm{{position:absolute;top:1565px;left:0;right:0;text-align:center;font:900 40px Nu;color:#2F5D8A}}
</style>
<div class="lbl">Humor de oficina</div>
<div class="card"><img src="file://{HERE}/final.jpg"></div>
<div class="q">¿A quién se lo <span>mandarías</span>?</div>
<div class="op">💼 Mi compañero · 😂 Mi grupo del trabajo</div>
<div class="dm">Cuéntame por mensaje 💬</div>"""

async def main():
    open(os.path.join(HERE, "tmp.html"), "w").write(page(1080, 1920, "#BFE3E0", body))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto("file://" + os.path.join(HERE, "tmp.html"))
        await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
        await pg.screenshot(path=os.path.join(HERE, "historia_pregunta.jpg"), type="jpeg", quality=90)
        await b.close()
    os.remove(os.path.join(HERE, "tmp.html"))
asyncio.run(main())
