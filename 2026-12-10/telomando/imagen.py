"""Te lo mando así · 2026-12-10 · imagen estilo3 (página de libro)
Frase (opción 2 elegida por Samuel): "Al final del año no cuentas los días buenos… cuentas quién se quedó en los malos."
Escena: página de libro con textura de papel, ramita de pino y cinta roja en la esquina, "— @telomandoasi"."""
import asyncio, os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "../../plantillas/frases")
sys.path.insert(0, FR)
from playwright.async_api import async_playwright
from base import F

W = 1080
FONTS = f"""
@font-face{{font-family:Fr;src:url({F}/fraunces/files/fraunces-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Fr;src:url({F}/fraunces/files/fraunces-latin-900-normal.woff2);font-weight:900}}
@font-face{{font-family:Cav;src:url({F}/caveat/files/caveat-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Nu;src:url({F}/nunito/files/nunito-latin-900-normal.woff2);font-weight:900}}
"""
RED = "#B8322A"


def pino(x, y, s, r):
    """Ramita de pino con cinta roja (esquina superior derecha)."""
    agujas = []
    for i in range(16):
        t = i / 15
        cx, cy = -170 + 340 * t, -40 * (t - .5) ** 2 * 4 + 20
        for sgn in (-1, 1):
            agujas.append(f'<line x1="{cx:.0f}" y1="{cy:.0f}" x2="{cx-26:.0f}" y2="{cy+sgn*42:.0f}" '
                          f'stroke="{"#2F5D3A" if i % 2 else "#3E7A4A"}" stroke-width="7" stroke-linecap="round"/>')
    for i in range(8):
        t = i / 7
        cx, cy = -60 + 200 * t, 60 + 20 * t
        for sgn in (-1, 1):
            agujas.append(f'<line x1="{cx:.0f}" y1="{cy:.0f}" x2="{cx-22:.0f}" y2="{cy+sgn*34:.0f}" '
                          f'stroke="{"#2F5D3A" if i % 2 else "#4A8A55"}" stroke-width="6" stroke-linecap="round"/>')
    return f'''<g transform="translate({x},{y}) rotate({r}) scale({s})">
  <path d="M-180,30 Q0,0 180,20" stroke="#5A3B22" stroke-width="8" fill="none"/>
  <path d="M-70,22 Q40,50 150,85" stroke="#5A3B22" stroke-width="6" fill="none"/>
  {"".join(agujas)}
  <circle cx="-20" cy="40" r="16" fill="{RED}"/><circle cx="-14" cy="34" r="5" fill="#fff" opacity=".5"/>
  <circle cx="14" cy="58" r="13" fill="{RED}"/><circle cx="18" cy="53" r="4" fill="#fff" opacity=".5"/>
  <!-- moño de cinta -->
  <g transform="translate(-40,22)">
   <path d="M0,0 C-70,-60 -90,10 -10,8 Z" fill="{RED}" stroke="#7d1d17" stroke-width="4"/>
   <path d="M0,0 C70,-60 90,10 10,8 Z" fill="{RED}" stroke="#7d1d17" stroke-width="4"/>
   <path d="M-6,8 L-40,110 L-22,100 L-14,118 L4,10 Z" fill="{RED}" stroke="#7d1d17" stroke-width="4"/>
   <path d="M6,8 L34,104 L16,96 L6,112 L-2,10 Z" fill="#d03d33" stroke="#7d1d17" stroke-width="4"/>
   <circle cx="0" cy="4" r="14" fill="#d03d33" stroke="#7d1d17" stroke-width="4"/>
  </g>
</g>'''


def papel(H):
    return f'''<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">
 <defs><filter id="paper"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="4"/>
  <feColorMatrix values="0 0 0 0 .55  0 0 0 0 .47  0 0 0 0 .38  0 0 0 .10 0"/></filter>
  <linearGradient id="fold" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".35"/><stop offset=".08" stop-color="#000" stop-opacity="0"/></linearGradient>
  <radialGradient id="vig" cx=".55" cy=".45" r=".8"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient></defs>
 <rect width="{W}" height="{H}" fill="#E9DDC9"/>
 <rect width="{W}" height="{H}" filter="url(#paper)"/>
 <rect width="{W}" height="{H}" fill="url(#fold)"/>
 <rect width="{W}" height="{H}" fill="url(#vig)"/>
</svg>'''


FRASE = (f'"Al final del año no cuentas los días buenos… cuentas quién '
         f'<span style="color:{RED};font-style:italic;white-space:nowrap">se quedó</span> en los malos."')


def pieza(H, ty, fs, py, pagina):
    return f'''<html><head><style>{FONTS}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}}</style></head><body>
{papel(H)}
<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">{pino(870, py, 1.05, 28)}</svg>
<div style="position:absolute;left:150px;right:120px;top:{ty}px;font:400 {fs}px/1.5 Fr;color:#2f2721;text-align:left;letter-spacing:.5px">{FRASE}
<div style="margin-top:70px;text-align:center;font:400 40px Fr;color:#5b4d42;opacity:.85">— @telomandoasi</div></div>
<div style="position:absolute;left:0;right:0;bottom:{60 if H < 1500 else 250}px;text-align:center;font:400 34px Fr;color:#5b4d42;opacity:.6">{pagina}</div>
</body></html>'''


def pregunta():
    H = 1920
    return f'''<html><head><style>{FONTS}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}}
 .op{{background:#fff8ec;border:4px solid #2f2721;border-radius:60px;padding:16px 36px}}</style></head><body>
{papel(H)}
<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">{pino(880, 280, .95, 28)}</svg>
<div style="position:absolute;left:130px;right:130px;top:560px;text-align:center;font:400 46px/1.45 Fr;color:#5b4d42">
"…cuentas quién <span style="color:{RED};font-style:italic">se quedó</span> en los malos."</div>
<div style="position:absolute;left:80px;right:80px;top:780px;text-align:center;font:900 100px/1.1 Fr;color:#2f2721">¿A quién se lo <span style="color:{RED}">mandarías?</span></div>
<div style="position:absolute;left:0;right:0;top:1080px;display:flex;justify-content:center;gap:28px;font:900 46px Nu;color:#2f2721">
 <span class="op">Mi mejor amig@</span><span class="op">Mi familia</span></div>
<div style="position:absolute;left:0;right:0;top:1270px;text-align:center;font:700 64px Cav;color:#2f2721">Respóndeme por mensaje 💬</div>
<div style="position:absolute;left:0;right:0;top:1560px;text-align:center;font:400 38px Fr;color:#5b4d42;opacity:.8">— @telomandoasi</div>
</body></html>'''


async def main():
    jobs = [("imagen.jpg", 1350, pieza(1350, 400, 64, 170, "365")),
            ("historia.jpg", 1920, pieza(1920, 640, 66, 380, "365")),
            ("historia_pregunta.jpg", 1920, pregunta())]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for name, H, html in jobs:
            pg = await b.new_page(viewport={"width": W, "height": H})
            tmp = os.path.join(HERE, "_tmp.html")
            open(tmp, "w").write(html)
            await pg.goto("file://" + tmp); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(HERE, name), type="jpeg", quality=92)
            await pg.close()
        os.remove(os.path.join(HERE, "_tmp.html"))
        await b.close()
    shutil.copy(os.path.join(HERE, "imagen.jpg"), os.path.join(HERE, "threads.jpg"))
asyncio.run(main())
