"""Te lo mando así · 2026-12-06 · imagen estilo1 (tierno)
Frase (opción 1 elegida por Samuel): "Las luces del árbol salen enredadas todos los años… y aun así terminan alumbrando."
Escena: arbolito de líneas; sus luces salen de un nudo enredado con carita feliz y aun así lo iluminan."""
import asyncio, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "../../plantillas/frases")
sys.path.insert(0, FR)
from playwright.async_api import async_playwright
from base import F

W = 1080
INK = "#2A1F1A"
FONTS = f"""
@font-face{{font-family:Cav;src:url({F}/caveat/files/caveat-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Nu;src:url({F}/nunito/files/nunito-latin-900-normal.woff2);font-weight:900}}
@font-face{{font-family:Fr;src:url({F}/fraunces/files/fraunces-latin-900-normal.woff2);font-weight:900}}
"""
COLS = ["#E2574C", "#FFC93C", "#4A90D9", "#5DBB63", "#F08BC0"]

def qpt(p0, p1, p2, t):
    return tuple((1-t)**2*a + 2*(1-t)*t*b + t*t*c for a, b, c in zip(p0, p1, p2))

def bulb(x, y, col, ang=0, s=1.0):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{46*s:.0f}" fill="url(#glow_{col[1:]})"/>'
            f'<g transform="translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s})">'
            f'<rect x="-9" y="-8" width="18" height="14" rx="3" fill="#7d6f66" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-13,6 Q-17,34 0,42 Q17,34 13,6Z" fill="{col}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-5,14 Q-7,24 -3,30" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/></g>')

def drawing():
    """Dibujo en caja ~1080×800 (y de 40 a 820)."""
    o = []
    defs = "".join(f'<radialGradient id="glow_{c[1:]}"><stop offset="0" stop-color="{c}" stop-opacity=".55"/>'
                   f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for c in COLS)
    defs += '<radialGradient id="halo"><stop offset="0" stop-color="#FFE7A3" stop-opacity=".75"/><stop offset="1" stop-color="#FFE7A3" stop-opacity="0"/></radialGradient>'
    o.append(f"<defs>{defs}</defs>")
    cx = 640
    # halo cálido detrás del árbol
    o.append(f'<ellipse cx="{cx}" cy="430" rx="400" ry="420" fill="url(#halo)"/>')
    # árbol: 3 pisos
    st = f'stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
    o.append(f'<rect x="{cx-38}" y="700" width="76" height="92" rx="8" fill="#C79A6B" {st}/>')
    for top, half, base in [(380, 250, 720), (230, 195, 530), (120, 135, 350)]:
        o.append(f'<path d="M{cx},{top} L{cx+half},{base} Q{cx},{base+40} {cx-half},{base} Z" fill="#CFE8CF" {st}/>')
    # estrella
    pts = " ".join(f"{cx+ (52 if i%2==0 else 22)*math.sin(i*math.pi/5):.0f},{108-(52 if i%2==0 else 22)*math.cos(i*math.pi/5):.0f}" for i in range(10))
    o.append(f'<circle cx="{cx}" cy="108" r="80" fill="url(#glow_FFC93C)"/>')
    o.append(f'<polygon points="{pts}" fill="#FFD84A" {st}/>')
    # guirnaldas (curvas que cuelgan)
    swoops = [((cx-105, 300), (cx, 350), (cx+105, 300)),
              ((cx-165, 470), (cx, 545), (cx+170, 470)),
              ((cx-225, 665), (cx, 760), (cx+230, 660))]
    k = 0
    for p0, p1, p2 in swoops:
        o.append(f'<path d="M{p0[0]},{p0[1]} Q{p1[0]},{p1[1]} {p2[0]},{p2[1]}" fill="none" stroke="{INK}" stroke-width="5"/>')
    for p0, p1, p2 in swoops:
        n = 4 if p0[1] < 400 else (5 if p0[1] < 600 else 6)
        for i in range(n):
            t = (i + .5) / n
            x, y = qpt(p0, p1, p2, t)
            o.append(bulb(x, y, COLS[k % len(COLS)], ang=(-14 + 28*t)))
            k += 1
    # cable desde el nudo hasta la guirnalda de abajo
    kx, ky = 215, 700
    o.append(f'<path d="M{kx+70},{ky-10} Q{kx+150},{ky-120} {cx-225},665" fill="none" stroke="{INK}" stroke-width="5"/>')
    # el nudo enredado (con carita)
    loops = [(0, 0, 105, 62, 15), (5, -5, 92, 70, -35), (-8, 6, 100, 58, 70), (10, 4, 80, 76, 110),
             (-4, -8, 110, 50, -70), (6, 8, 88, 64, 40)]
    o.append(f'<ellipse cx="{kx}" cy="{ky}" rx="98" ry="78" fill="#FFF8EC"/>')
    for dx, dy, rx, ry, r in loops:
        o.append(f'<ellipse cx="{kx+dx}" cy="{ky+dy}" rx="{rx}" ry="{ry}" transform="rotate({r} {kx+dx} {ky+dy})" fill="none" stroke="{INK}" stroke-width="5" opacity=".9"/>')
    for (bx, by, a, c) in [(kx-95, ky-55, -40, COLS[0]), (kx+90, ky-60, 35, COLS[2]), (kx-105, ky+40, -140, COLS[3]),
                           (kx+80, ky+55, 140, COLS[1]), (kx-10, ky-95, 0, COLS[4])]:
        o.append(bulb(bx, by, c, ang=a, s=.85))
    # carita (sonriente, ojos cerrados felices, cachetes)
    o.append(f'<path d="M{kx-38},{ky-6} Q{kx-24},{ky-24} {kx-10},{ky-6}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<path d="M{kx+10},{ky-6} Q{kx+24},{ky-24} {kx+38},{ky-6}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<path d="M{kx-20},{ky+18} Q{kx},{ky+38} {kx+20},{ky+18}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{kx-50}" cy="{ky+16}" rx="16" ry="9" fill="#E2574C" opacity=".35"/>')
    o.append(f'<ellipse cx="{kx+50}" cy="{ky+16}" rx="16" ry="9" fill="#E2574C" opacity=".35"/>')
    # destellos
    def spark(x, y, s):
        return (f'<path transform="translate({x},{y}) scale({s})" d="M0,-22 Q3,-3 22,0 Q3,3 0,22 Q-3,3 -22,0 Q-3,-3 0,-22Z" fill="#FFC93C" stroke="{INK}" stroke-width="3"/>')
    o += [spark(360, 220, 1.1), spark(930, 300, 1.3), spark(120, 560, .9), spark(960, 620, .9), spark(420, 560, .7)]
    # suelo
    o.append(f'<path d="M80,795 L1000,795" stroke="{INK}" stroke-width="5" stroke-linecap="round" opacity=".25"/>')
    return "".join(o)

FRASE = ('Las luces del <span style="color:#D9622B">árbol</span> salen enredadas todos los años…'
         '<br>y aun así terminan alumbrando.')

def pieza(H, dy, ty, fy, fs=80):
    return f'''<html><head><style>{FONTS}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}}</style></head><body>
<div style="position:absolute;inset:0;background:#FBF6EE"></div>
<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0"><g transform="translate(0,{dy})">{drawing()}</g></svg>
<div style="position:absolute;left:90px;right:90px;top:{ty}px;text-align:center;font:700 {fs}px/1.13 Cav;color:{INK}">{FRASE}</div>
<div style="position:absolute;left:0;right:0;top:{fy}px;text-align:center;font:700 50px Cav;color:{INK};opacity:.72">te lo mando así ♥</div>
</body></html>'''

def pregunta():
    H = 1920
    return f'''<html><head><style>{FONTS}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}}</style></head><body>
<div style="position:absolute;inset:0;background:#FBF6EE"></div>
<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0"><g transform="translate(205,290) scale(.62)">{drawing()}</g></svg>
<div style="position:absolute;left:120px;right:120px;top:820px;text-align:center;font:700 62px/1.15 Cav;color:{INK};opacity:.85">
“Las luces salen enredadas… y aun así terminan alumbrando.”</div>
<div style="position:absolute;left:70px;right:70px;top:1060px;text-align:center;font:900 100px/1.08 Fr;color:{INK}">¿A quién se lo <span style="color:#D9622B">mandarías?</span></div>
<div style="position:absolute;left:0;right:0;top:1340px;display:flex;justify-content:center;gap:36px;font:900 50px Nu;color:{INK}">
 <span style="background:#FFE3A3;border:5px solid {INK};border-radius:60px;padding:16px 38px">Mi familia</span>
 <span style="background:#CFE8CF;border:5px solid {INK};border-radius:60px;padding:16px 38px">Mi mejor amig@</span></div>
<div style="position:absolute;left:0;right:0;top:1520px;text-align:center;font:700 60px Cav;color:{INK}">Respóndeme por mensaje 💬</div>
</body></html>'''

async def main():
    out = HERE
    jobs = [("imagen.jpg", 1350, pieza(1350, 30, 870, 1250, 78)),
            ("historia.jpg", 1920, pieza(1920, 300, 1160, 1560, 86)),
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
