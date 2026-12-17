"""Historia-pregunta y threads.jpg de "Cosas de mi mamá #1" (el Reel viene de plantillas/frases/listos/serie_mama_01)."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from render import stills
from base import page
import serie
from serie_mama_01 import LABEL, FRASE
BG, AC = serie.BG, serie.AC
threads = page(1080, 1350, BG, f'''<style>
.lbl{{position:absolute;top:56px;left:0;right:0;text-align:center;font:900 36px Nu;letter-spacing:5px;color:{AC}}}
.f{{position:absolute;top:125px;height:290px;left:50px;right:50px;display:flex;align-items:center;justify-content:center;text-align:center;font:900 92px/1.06 Fr}}.hl{{color:{AC}}}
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
<div class="q">¿A quién se lo <span>mandarías</span>?</div><div class="op">💛 A mi mamá · ☕ A mi tía</div><div class="dm">Cuéntame por mensaje 💬</div>''')
os.chdir(HERE)
asyncio.run(stills([threads], ["threads.jpg"], 1080, 1350))
asyncio.run(stills([historia], ["historia_pregunta.jpg"], 1080, 1920))
os.path.exists("tmp.html") and os.remove("tmp.html")
