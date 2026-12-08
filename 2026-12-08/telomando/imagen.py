"""Te lo mando así · 2026-12-08 · imagen estilo2 (noche con lluvia / motivación)
Frase (opción 1 elegida por Samuel): "Nadie aplaude los días que te levantaste sin ganas… pero fueron esos
los que te trajeron hasta aquí." Firma: "Atte: la alarma de las 5 a. m."
Escena: calle de madrugada con lluvia y faroles; una casa con la ventana prendida (despertador 5:00 en la
ventana) y alguien saliendo por la puerta con paraguas y morral."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "../../plantillas/frases")
sys.path.insert(0, FR)
from playwright.async_api import async_playwright
from base import F

W = 1080
FONTS = f"""
@font-face{{font-family:Nu;src:url({F}/nunito/files/nunito-latin-900-normal.woff2);font-weight:900}}
@font-face{{font-family:Fr;src:url({F}/fraunces/files/fraunces-latin-900-normal.woff2);font-weight:900}}
@font-face{{font-family:Cav;src:url({F}/caveat/files/caveat-latin-700-normal.woff2);font-weight:700}}
"""
YEL = "#FFD84A"


def scene(H, top):
    """Fondo completo W×H; la calle (piso) empieza en y = top + 520."""
    g = top + 520  # línea del andén
    rain = "".join(
        f'<line x1="{(i*137) % 1100}" y1="{(i*251) % H}" x2="{(i*137) % 1100-14}" y2="{(i*251) % H+70}" '
        f'stroke="#cfe3ff" stroke-width="2" opacity="{.14+(i % 5)*.06:.2f}"/>' for i in range(int(170*H/1920)+60))
    drops = "".join(f'<ellipse cx="{(i*211) % 1080}" cy="{g+60+(i*97) % (H-g-60)}" rx="{14+(i % 3)*8}" ry="3" '
                    f'fill="none" stroke="#cfe3ff" stroke-width="2" opacity=".18"/>' for i in range(26))
    # edificios del fondo con algunas ventanas
    blds, wins = [], []
    for x, w, h in [(0, 170, 300), (160, 140, 220), (300, 120, 340), (420, 150, 260), (560, 120, 380),
                    (680, 160, 240), (830, 110, 320), (940, 140, 270)]:
        blds.append(f'<rect x="{x}" y="{g-h}" width="{w}" height="{h}" fill="#0d1420"/>')
        for r in range(3, h // 50):
            for c in range(w // 40):
                k = x + r*7 + c*13
                if k % 11 == 0:
                    wins.append(f'<rect x="{x+12+c*40}" y="{g-h+20+r*50-120}" width="18" height="24" fill="#ffd98a" opacity=".55"/>')
    hx, hy = 600, g - 330  # casa del frente
    return f'''
<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">
 <defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04060b"/><stop offset=".7" stop-color="#121c2b"/><stop offset="1" stop-color="#1c2a3e"/></linearGradient>
  <radialGradient id="glow"><stop offset="0" stop-color="#ffe9b0" stop-opacity=".9"/><stop offset="1" stop-color="#ffe9b0" stop-opacity="0"/></radialGradient>
  <radialGradient id="warm"><stop offset="0" stop-color="#ffc36b" stop-opacity=".75"/><stop offset="1" stop-color="#ffc36b" stop-opacity="0"/></radialGradient>
  <linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2230"/><stop offset="1" stop-color="#0e131b"/></linearGradient>
 </defs>
 <rect width="{W}" height="{H}" fill="url(#sky)"/>
 {"".join(blds)}{"".join(wins)}
 <rect x="0" y="{g}" width="{W}" height="{H-g}" fill="url(#road)"/>
 <rect x="0" y="{g}" width="{W}" height="14" fill="#2a3446"/>
 <!-- casa del frente -->
 <path d="M{hx-20},{hy} L{hx+190},{hy-110} L{hx+400},{hy} Z" fill="#0a0e15"/>
 <rect x="{hx}" y="{hy}" width="380" height="330" fill="#0f1520"/>
 <circle cx="{hx+95}" cy="{hy+110}" r="150" fill="url(#warm)"/>
 <rect x="{hx+35}" y="{hy+55}" width="120" height="110" fill="#ffcf7a" stroke="#05070b" stroke-width="10"/>
 <line x1="{hx+95}" y1="{hy+55}" x2="{hx+95}" y2="{hy+165}" stroke="#05070b" stroke-width="7"/>
 <!-- despertador en la ventana -->
 <g transform="translate({hx+95},{hy+140}) scale(1.6)">
  <circle cx="-11" cy="-27" r="8" fill="#E2574C"/><circle cx="11" cy="-27" r="8" fill="#E2574C"/>
  <rect x="-24" y="-22" width="48" height="26" rx="6" fill="#E2574C"/>
  <text x="0" y="-3" text-anchor="middle" font-family="Nu" font-weight="900" font-size="17" fill="#fff">5:00</text>
 </g>
 <!-- puerta abierta con luz -->
 <path d="M{hx+230},{g} L{hx+230},{hy+90} L{hx+320},{hy+90} L{hx+320},{g} Z" fill="#ffcf7a"/>
 <path d="M{hx+320},{hy+90} L{hx+355},{hy+80} L{hx+355},{g+8} L{hx+320},{g} Z" fill="#1a2232"/>
 <path d="M{hx+230},{g+14} L{hx+320},{g+14} L{hx+380},{g+190} L{hx+150},{g+190} Z" fill="#ffcf7a" opacity=".16"/>
 <!-- persona con paraguas y morral saliendo -->
 <g transform="translate({hx+262},{g})" fill="#05070b">
  <path d="M-95,-200 Q0,-290 95,-200 Q72,-212 48,-200 Q24,-212 0,-200 Q-24,-212 -48,-200 Q-72,-212 -95,-200Z" fill="#E2574C" stroke="#05070b" stroke-width="5"/>
  <line x1="0" y1="-250" x2="0" y2="-120" stroke="#05070b" stroke-width="6"/>
  <circle cx="-8" cy="-160" r="24"/>
  <path d="M-40,-130 Q-8,-142 26,-130 L32,-30 L12,-30 L8,0 L-8,0 L-10,-30 L-24,-30 L-26,0 L-42,0 L-44,-30Z"/>
  <rect x="-66" y="-122" width="30" height="62" rx="10"/>
 </g>
 <ellipse cx="{hx+262}" cy="{g+6}" rx="70" ry="9" fill="#000" opacity=".5"/>
 <!-- faroles -->
 <g fill="#070a10"><rect x="150" y="{g-410}" width="12" height="420"/><rect x="132" y="{g-424}" width="48" height="18" rx="6"/></g>
 <circle cx="156" cy="{g-400}" r="170" fill="url(#glow)"/><circle cx="156" cy="{g-400}" r="13" fill="#fff6d8"/>
 <ellipse cx="156" cy="{g+200}" rx="40" ry="190" fill="#ffe9b0" opacity=".12"/>
 <ellipse cx="{hx+275}" cy="{g+230}" rx="36" ry="150" fill="#ffcf7a" opacity=".1"/>
 {drops}{rain}
</svg>'''


FRASE = ('Nadie aplaude los días<br>que te levantaste <span style="color:#fff;white-space:nowrap">sin ganas…</span>'
         '<br>pero fueron esos los que<br>te trajeron hasta aquí.')
TXT = f"font:900 {{fs}}px/1.12 Nu;color:{YEL};text-shadow:0 5px 0 #000,0 0 30px rgba(0,0,0,.85);-webkit-text-stroke:3px #1b1400"


def pieza(H, top, ty, fs, fy):
    return f'''<html><head><style>{FONTS}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}}</style></head><body>
{scene(H, top)}
<div style="position:absolute;left:50px;right:50px;top:{ty}px;text-align:center;{TXT.format(fs=fs)}">{FRASE}
<div style="margin-top:34px;{TXT.format(fs=round(fs*.7))}">Atte: la alarma de las 5 a. m.</div></div>
<div style="position:absolute;left:0;right:0;bottom:{36 if H < 1500 else 270}px;text-align:center;font:700 40px Cav;color:#fff;opacity:.6">te lo mando así · @telomandoasi</div>
</body></html>'''


def pregunta():
    H = 1920
    return f'''<html><head><style>{FONTS}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}}
 .op{{background:{YEL};border:5px solid #000;border-radius:60px;padding:16px 38px}}</style></head><body>
{scene(H, 1050)}
<div style="position:absolute;left:110px;right:110px;top:300px;text-align:center;font:700 58px/1.18 Cav;color:#fff;opacity:.9">
“Nadie aplaude los días que te levantaste sin ganas…”</div>
<div style="position:absolute;left:70px;right:70px;top:520px;text-align:center;{TXT.format(fs=104)}">¿A quién se lo <span style="color:#fff">mandarías?</span></div>
<div style="position:absolute;left:0;right:0;top:820px;display:flex;justify-content:center;gap:30px;font:900 48px Nu;color:#111">
 <span class="op">Al que madruga</span><span class="op">A mí mism@</span></div>
<div style="position:absolute;left:0;right:0;top:1000px;text-align:center;font:700 62px Cav;color:#fff">Respóndeme por mensaje 💬</div>
</body></html>'''


async def main():
    out = HERE
    jobs = [("imagen.jpg", 1350, pieza(1350, 660, 110, 72, 0)),
            ("historia.jpg", 1920, pieza(1920, 1080, 300, 80, 0)),
            ("historia_pregunta.jpg", 1920, pregunta())]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for name, H, html in jobs:
            pg = await b.new_page(viewport={"width": W, "height": H})
            tmp = os.path.join(out, "_tmp.html")
            open(tmp, "w").write(html)
            await pg.goto("file://" + tmp); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(out, name), type="jpeg", quality=92)
            await pg.close()
        os.remove(os.path.join(out, "_tmp.html"))
        await b.close()
    import shutil; shutil.copy(os.path.join(out, "imagen.jpg"), os.path.join(out, "threads.jpg"))
asyncio.run(main())
