import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import page
from render import stills
CSS = """<style>
.n{position:absolute;top:110px;left:90px;font:900 220px/1 Fr;color:#E2574C;opacity:.9}
.t{position:absolute;top:400px;left:90px;right:90px;font:900 84px/1.1 Fr}
.s{position:absolute;top:880px;left:90px;right:420px;font:700 58px/1.1 Cav;color:#3B5B8C}
.ic{position:absolute;right:80px;bottom:170px;width:320px;height:320px}
.pg{position:absolute;top:120px;right:90px;font:700 34px Nu;opacity:.6}
</style>"""
ICON = {
 "olla": '<svg viewBox="0 0 200 200" class="ic"><g stroke="#2A1F1A" stroke-width="7" stroke-linejoin="round"><rect x="30" y="80" width="140" height="90" rx="18" fill="#E2574C"/><rect x="20" y="66" width="160" height="22" rx="11" fill="#F2B33D"/><rect x="85" y="46" width="30" height="20" rx="8" fill="#2A1F1A"/><path d="M30 105H8M170 105h22" fill="none"/></g><text x="150" y="40" font-size="44">✨</text></svg>',
 "ojos": '<svg viewBox="0 0 200 200" class="ic"><circle cx="100" cy="110" r="80" fill="#2E3E66" stroke="#2A1F1A" stroke-width="7"/><path d="M55 110q15 14 30 0M115 110q15 14 30 0" stroke="#F4EDE4" stroke-width="8" fill="none" stroke-linecap="round"/><text x="120" y="60" font-family="Fr" font-weight="900" font-size="46" fill="#FFD84D">z</text><text x="150" y="35" font-family="Fr" font-weight="900" font-size="34" fill="#FFD84D">z</text><path d="M48 52a40 40 0 1 0 32 -30a32 32 0 1 1 -32 30z" fill="#FFD84D" stroke="#2A1F1A" stroke-width="5"/></svg>',
 "foco": '<svg viewBox="0 0 200 200" class="ic"><g stroke="#2A1F1A" stroke-width="7"><path d="M100 20a55 55 0 0 0 -32 100v22h64v-22a55 55 0 0 0 -32 -100z" fill="#FFD84D"/><rect x="72" y="142" width="56" height="34" rx="8" fill="#C9C4C0"/></g><text x="74" y="104" font-family="Fr" font-weight="900" font-size="64" fill="#E2574C">$</text><text x="138" y="70" font-size="38">😬</text></svg>',
 "tinto": '<svg viewBox="0 0 200 200" class="ic"><g stroke="#2A1F1A" stroke-width="7"><path d="M40 80h100v60a35 35 0 0 1 -35 35h-30a35 35 0 0 1 -35 -35z" fill="#F4EDE4"/><path d="M140 95h14a20 20 0 0 1 0 40h-16" fill="none"/><rect x="50" y="88" width="80" height="14" rx="7" fill="#7A4A2E" stroke="none"/></g><path d="M70 65q-10 -15 0 -30M100 65q-10 -15 0 -30" stroke="#2A1F1A" stroke-width="6" fill="none" stroke-linecap="round"/><text x="128" y="50" font-size="40">📵</text></svg>',
}
def slide(bg, inner): return page(1080, 1350, bg, CSS + inner)
S = []
S.append(slide("#FFE3D1", """
<div style="position:absolute;top:210px;left:80px;right:80px;text-align:center;font:900 124px/1.03 Fr">Señales de que <span style="color:#E2574C">ya eres adulto</span></div>
<div style="position:absolute;top:690px;left:0;right:0;text-align:center;font:700 88px Cav;color:#3B5B8C">(y nadie te avisó)</div>
<div style="position:absolute;top:900px;left:0;right:0;text-align:center;font:900 46px Nu">Desliza y cuenta cuántas te pasan →</div>
<div style="position:absolute;top:1010px;left:0;right:0;text-align:center;font-size:110px">🧾🍲😴</div>"""))
items = [
 ("#FFF6EA", "olla", "Te emociona más una olla nueva que una fiesta.", "Y la estrenas con orgullo."),
 ("#DDE7F5", "ojos", "«Voy a descansar los ojos un ratico»…", "…y te despiertas al otro día."),
 ("#FFF3C4", "foco", "Abres el recibo de la luz antes que el WhatsApp.", "Con miedo, pero lo abres."),
 ("#E3F1E6", "tinto", "Tu plan perfecto del viernes: pijama, tinto y que nadie escriba.", "Y lo defiendes."),
]
for i, (bg, ic, t, s) in enumerate(items, 1):
    S.append(slide(bg, f'<div class="n">{i}</div><div class="pg">{i+1}/6</div><div class="t">{t}</div><div class="s">{s}</div>{ICON[ic]}'))
S.append(slide("#E2574C", """
<div style="position:absolute;top:260px;left:80px;right:80px;text-align:center;font:900 112px/1.05 Fr;color:#FFF6EA">¿Cuántas te pasaron?</div>
<div style="position:absolute;top:560px;left:90px;right:90px;text-align:center;font:700 80px/1.1 Cav;color:#FFD84D">Cuéntame en comentarios: ¿1, 2, 3 o todas?</div>
<div style="position:absolute;top:880px;left:90px;right:90px;text-align:center;font:900 52px/1.2 Nu;color:#FFF6EA">Y envíaselo al adulto que más quieres 💛</div>
<style>.brand{color:#FFF6EA;opacity:.9}.brand b{color:#FFD84D}</style>"""))
asyncio.run(stills(S, [f"ejemplo3_carrusel_{i+1}.jpg" for i in range(len(S))]))
