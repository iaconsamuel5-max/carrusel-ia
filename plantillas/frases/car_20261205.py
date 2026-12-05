import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import page
from render import stills
OUT = sys.argv[1]
CSS = """<style>
.n{position:absolute;top:110px;left:90px;font:900 220px/1 Fr;color:#E2574C;opacity:.9}
.t{position:absolute;top:390px;left:90px;right:90px;font:900 92px/1.08 Fr}
.m{position:absolute;top:640px;left:90px;font:900 40px Nu;letter-spacing:3px;color:#E2574C}
.s{position:absolute;top:710px;left:90px;right:430px;font:700 64px/1.08 Cav;color:#3B5B8C}
.ic{position:absolute;right:80px;bottom:170px;width:320px;height:320px}
.pg{position:absolute;top:120px;right:90px;font:700 34px Nu;opacity:.6}
</style>"""
K = 'stroke="#2A1F1A" stroke-width="7" stroke-linejoin="round"'
ICON = {
 # plato con arroz y huevo; moto de domicilio tachada
 "plato": f'<svg viewBox="0 0 200 200" class="ic"><g {K}><ellipse cx="100" cy="130" rx="88" ry="40" fill="#F4EDE4"/><ellipse cx="100" cy="120" rx="58" ry="22" fill="#FFFFFF"/><ellipse cx="80" cy="116" rx="22" ry="12" fill="#FFD84D"/><circle cx="80" cy="116" r="7" fill="#F2A33D" stroke-width="4"/><ellipse cx="124" cy="118" rx="20" ry="11" fill="#7A4A2E"/></g><g transform="translate(118 8)"><circle cx="38" cy="38" r="34" fill="#FFF" stroke="#E2574C" stroke-width="8"/><text x="38" y="52" text-anchor="middle" font-size="38">🛵</text><path d="M14 14L62 62" stroke="#E2574C" stroke-width="8"/></g></svg>',
 # reloj con flecha de "+1 h"
 "reloj": f'<svg viewBox="0 0 200 200" class="ic"><g {K}><circle cx="95" cy="110" r="78" fill="#FFF6EA"/><path d="M95 110V58M95 110l36 22" fill="none" stroke-linecap="round"/><circle cx="95" cy="110" r="8" fill="#2A1F1A"/></g><text x="196" y="40" text-anchor="end" font-family="Fr" font-weight="900" font-size="40" fill="#E2574C">+1 h</text></svg>',
 # globo de diálogo con NO
 "no": f'<svg viewBox="0 0 200 200" class="ic"><g {K}><path d="M20 40h160a14 14 0 0 1 14 14v76a14 14 0 0 1 -14 14H90l-40 34v-34H20a14 14 0 0 1 -14 -14V54a14 14 0 0 1 14 -14z" fill="#FFF6EA"/></g><text x="100" y="118" text-anchor="middle" font-family="Fr" font-weight="900" font-size="72" fill="#E2574C">NO</text><text x="160" y="34" font-size="36">🤫</text></svg>',
 # nube con rayo
 "nube": f'<svg viewBox="0 0 200 200" class="ic"><g {K}><path d="M50 120a32 32 0 0 1 6 -63a42 42 0 0 1 80 -6a34 34 0 0 1 14 69z" fill="#9AA7BD"/><path d="M104 118l-22 40h24l-14 36 40 -52h-24l14 -24z" fill="#FFD84D"/></g><text x="200" y="192" text-anchor="end" font-family="Fr" font-weight="900" font-size="27" fill="#2A1F1A">3 días</text></svg>',
}
def slide(bg, inner): return page(1080, 1350, bg, CSS + inner)
S = []
S.append(slide("#FFE3D1", """
<div style="position:absolute;top:200px;left:60px;right:60px;text-align:center;font:900 110px/1.04 Fr">Lo que de verdad significa cuando <span style="color:#E2574C">tu mamá</span> dice…</div>
<div style="position:absolute;top:600px;left:0;right:0;text-align:center;font:700 90px Cav;color:#3B5B8C">(traducción oficial)</div>
<div style="position:absolute;top:780px;left:0;right:0;text-align:center;font:900 48px Nu">Desliza y dime cuál te ha dicho →</div>
<div style="position:absolute;top:900px;left:0;right:0;text-align:center;font-size:150px">🍲⏰💬</div>"""))
items = [
 ("#FFF6EA", "plato", "«Hay comida en la casa.»", "Ni se te ocurra pedir domicilio."),
 ("#DDE7F5", "reloj", "«Ya mismo voy.»", "Siéntate. Eso es mínimo una hora."),
 ("#FFF3C4", "no", "«Pregúntale a tu papá.»", "Ya decidió. Y es que no."),
 ("#E3F1E6", "nube", "«Yo no estoy brava.»", "Lo está. Y te enteras del porqué en 3 días."),
]
for i, (bg, ic, t, s) in enumerate(items, 1):
    S.append(slide(bg, f'<div class="n">{i}</div><div class="pg">{i+1}/6</div><div class="t">{t}</div><div class="m">TRADUCCIÓN:</div><div class="s">{s}</div>{ICON[ic]}'))
S.append(slide("#E2574C", """
<div style="position:absolute;top:240px;left:80px;right:80px;text-align:center;font:900 108px/1.05 Fr;color:#FFF6EA">¿Cuál te dice más tu mamá?</div>
<div style="position:absolute;top:580px;left:90px;right:90px;text-align:center;font:700 80px/1.1 Cav;color:#FFD84D">Cuéntame en comentarios: ¿1, 2, 3 o 4?</div>
<div style="position:absolute;top:880px;left:90px;right:90px;text-align:center;font:900 52px/1.2 Nu;color:#FFF6EA">Y envíaselo a tu hermano o tu prima, que la conocen igual 💛</div>
<style>.brand{color:#FFF6EA;opacity:.9}.brand b{color:#FFD84D}</style>"""))
os.makedirs(OUT, exist_ok=True)
asyncio.run(stills(S, [f"{OUT}/carrusel_{i+1:02d}.jpg" for i in range(len(S))]))
