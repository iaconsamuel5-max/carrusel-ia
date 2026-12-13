import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import page
from render import stills
OUT = sys.argv[1]
CSS = """<style>
.n{position:absolute;top:110px;left:90px;font:900 220px/1 Fr;color:#C8312B;opacity:.9}
.t{position:absolute;top:390px;left:90px;right:90px;font:900 86px/1.08 Fr}
.s{position:absolute;top:860px;left:90px;right:440px;font:700 62px/1.08 Cav;color:#2E6B4A}
.ic{position:absolute;right:80px;bottom:160px;width:330px;height:330px}
.pg{position:absolute;top:120px;right:90px;font:700 34px Nu;opacity:.6}
.brand b{color:#C8312B}
</style>"""
K = 'stroke="#2A1F1A" stroke-width="7" stroke-linejoin="round"'
ICON = {
 # olla grande con mecedor de palo y vapor
 "natilla": f'<svg viewBox="0 0 200 200" class="ic"><g {K}><path d="M120 20L92 110" stroke-width="10" stroke-linecap="round" stroke="#8B5A2B"/><path d="M120 20L92 110" stroke-width="3" stroke="#2A1F1A" fill="none"/><path d="M24 92h152v58a28 28 0 0 1 -28 28H52a28 28 0 0 1 -28 -28z" fill="#9AA7BD"/><ellipse cx="100" cy="92" rx="76" ry="14" fill="#C98A4B"/><path d="M24 112H6M176 112h18" fill="none"/></g><path d="M50 70q-10 -14 0 -28M150 70q-10 -14 0 -28" stroke="#2A1F1A" stroke-width="6" fill="none" stroke-linecap="round"/><text x="100" y="150" text-anchor="middle" font-family="Cav" font-weight="700" font-size="30" fill="#FFF6EA">NO TOCAR</text></svg>',
 # caja abierta con signo de pregunta
 "caja": f'<svg viewBox="0 0 200 200" class="ic"><g {K}><path d="M30 90h140v86H30z" fill="#D9A066"/><path d="M30 90L12 60h70l18 30zM170 90l18 -30h-70l-18 30z" fill="#E8B87F"/></g><text x="100" y="158" text-anchor="middle" font-family="Fr" font-weight="900" font-size="66" fill="#C8312B">?</text><text x="150" y="44" font-size="40">⭐</text><text x="18" y="44" font-size="34">🐑</text></svg>',
 # parlante con notas
 "musica": f'<svg viewBox="0 0 200 200" class="ic"><g {K}><rect x="40" y="40" width="96" height="140" rx="14" fill="#2E3E66"/><circle cx="88" cy="132" r="30" fill="#9AA7BD"/><circle cx="88" cy="132" r="10" fill="#2A1F1A"/><circle cx="88" cy="76" r="14" fill="#9AA7BD"/></g><text x="144" y="110" font-size="44">🎶</text><text x="88" y="30" text-anchor="middle" font-family="Fr" font-weight="900" font-size="36" fill="#C8312B">6:00 a. m.</text></svg>',
 # billetera abierta con billetes volando y calendario
 "plata": f'<svg viewBox="0 0 200 200" class="ic"><g {K}><rect x="20" y="96" width="150" height="86" rx="14" fill="#2E6B4A"/><path d="M120 124h56v34h-56a17 17 0 0 1 0 -34z" fill="#3E8A60"/><circle cx="134" cy="141" r="6" fill="#FFD84D"/><rect x="52" y="34" width="70" height="38" rx="6" fill="#B9E3B0" transform="rotate(-18 87 53)"/><rect x="104" y="12" width="70" height="38" rx="6" fill="#B9E3B0" transform="rotate(14 139 31)"/></g><text x="80" y="62" font-family="Fr" font-weight="900" font-size="26" fill="#2E6B4A" transform="rotate(-18 87 53)">$</text><text x="132" y="40" font-family="Fr" font-weight="900" font-size="26" fill="#2E6B4A" transform="rotate(14 139 31)">$</text></svg>',
}
def slide(bg, inner): return page(1080, 1350, bg, CSS + inner)
S = []
S.append(slide("#FBE3DC", """
<div style="position:absolute;top:190px;left:70px;right:70px;text-align:center;font:900 118px/1.04 Fr">Señales de que en tu casa <span style="color:#C8312B">ya llegó diciembre</span></div>
<div style="position:absolute;top:660px;left:0;right:0;text-align:center;font:700 88px Cav;color:#2E6B4A">(y no hay vuelta atrás)</div>
<div style="position:absolute;top:840px;left:0;right:0;text-align:center;font:900 46px Nu">Desliza y cuenta cuántas te pasan →</div>
<div style="position:absolute;top:960px;left:0;right:0;text-align:center;font-size:140px">🎄🍮🎶</div>"""))
items = [
 ("#FFF6EA", "natilla", "La olla de la natilla ya tiene dueña.", "Tú solo la puedes mirar de lejos."),
 ("#E3F1E6", "caja", "Sacan la caja del pesebre… y nadie sabe dónde quedó el Niño Dios.", "Lo guardaron «en un lugar seguro»."),
 ("#DDE7F5", "musica", "La música de diciembre arranca a las 6 a. m.", "Y el que se queje, lava la loza."),
 ("#FFF3C4", "plata", "Tu papá: «Este año sí no gastamos tanto.»", "Lo dijo el año pasado. Y el antepasado."),
]
for i, (bg, ic, t, s) in enumerate(items, 1):
    S.append(slide(bg, f'<div class="n">{i}</div><div class="pg">{i+1}/6</div><div class="t">{t}</div><div class="s">{s}</div>{ICON[ic]}'))
S.append(slide("#2E6B4A", """
<div style="position:absolute;top:230px;left:80px;right:80px;text-align:center;font:900 108px/1.05 Fr;color:#FFF6EA">¿Cuántas pasan en tu casa?</div>
<div style="position:absolute;top:570px;left:90px;right:90px;text-align:center;font:700 80px/1.1 Cav;color:#FFD84D">Cuéntame en comentarios: ¿1, 2, 3 o las 4?</div>
<div style="position:absolute;top:860px;left:90px;right:90px;text-align:center;font:900 52px/1.2 Nu;color:#FFF6EA">Y envíaselo a tu mamá o al grupo de la familia 🎄💛</div>
<style>.brand{color:#FFF6EA;opacity:.9}.brand b{color:#FFD84D}</style>"""))
os.makedirs(OUT, exist_ok=True)
asyncio.run(stills(S, [f"{OUT}/carrusel_{i+1:02d}.jpg" for i in range(len(S))]))
