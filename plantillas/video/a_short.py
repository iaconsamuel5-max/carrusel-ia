"""Convierte el video 3:4 de LinkedIn (1080x1440) en Short 9:16 (1080x1920) sin recortar nada.
Arriba: gancho en letra grande (visible en la cuadrícula del canal). Abajo: invitación a suscribirse.
Uso: python plantillas/video/a_short.py entrada.mp4 salida.mp4 "Gancho con *palabra* destacada" """
import re, subprocess, sys, os, tempfile
from playwright.sync_api import sync_playwright
src, out, hook = sys.argv[1:4]
assert len(hook.replace("*", "").split()) <= 8, "Gancho de máximo 8 palabras"
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "frases", "node_modules", "@fontsource", "nunito", "files", "nunito-latin-900-normal.woff2")
assert os.path.exists(FONT), "Falta: cd plantillas/frases && npm i"
import base64
f64 = base64.b64encode(open(FONT, "rb").read()).decode()
h = re.sub(r"\*(.+?)\*", r"<b>\1</b>", hook)
html = f"""<style>@font-face{{font-family:Nu;font-weight:900;src:url(data:font/woff2;base64,{f64})}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;background:#0B0F16;color:#fff;font-family:Nu;font-weight:900;text-align:center}}
#h{{position:absolute;top:30px;left:130px;right:130px;height:220px;display:flex;align-items:center;justify-content:center;font-size:78px;line-height:1.05}}
b{{color:#FFD84D}}#c{{position:absolute;top:1716px;left:60px;right:60px;font-size:40px;color:#C9D6E6}}</style>
<div id=h><div>{h}</div></div><div id=c>Suscríbete: mantenimiento explicado en 3D</div>"""
with tempfile.TemporaryDirectory() as d:
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920}); pg.set_content(html)
        pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        assert pg.evaluate("document.querySelector('#h div').offsetHeight") <= 220, "El gancho no cabe: acórtalo"
        pg.screenshot(path=d + "/bg.png"); b.close()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-i", d + "/bg.png", "-i", src, "-filter_complex",
        "[1:v]scale=1080:1440[v];[0:v][v]overlay=0:260:shortest=1,format=yuv420p[o]", "-map", "[o]", "-map", "1:a?",
        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "copy", "-movflags", "+faststart", out], check=True)
