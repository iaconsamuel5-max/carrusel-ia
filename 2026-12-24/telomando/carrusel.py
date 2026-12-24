"""Carrusel de pareja 2026-12-24 · estilo C (cuadrícula) · cosas que salvan una relación.
Base: plantillas/frases/carruseles_pareja.py (estilo_C), con textos y dibujitos nuevos.
Uso: python carrusel.py  -> carrusel/lamina_1..4.jpg
"""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.abspath(os.path.join(HERE, "..", "..", "plantillas", "frases")); sys.path.insert(0, FR)
from base import page
from render import stills
from carruseles_pareja import FONTS, INK, EL, ELLA, defs, sh, line, circ, heart, head, torso, svg, paper


def esc_salvavidas():
    """la pareja, de la mano, sostiene juntos un salvavidas con corazón"""
    s = torso(330, 430, 220, 300, EL["shirt"]) + head(330, 360, EL, "el", eyes="open", r=56)
    s += torso(750, 440, 200, 290, ELLA["shirt"]) + head(750, 370, ELLA, "ella", eyes="open", r=56)
    # salvavidas
    ring = sh(circ(540, 450, 150), "#FFFFFF", hatch=False)
    for a in ("M540,300 A150,150 0 0,1 646,344 L596,394 A80,80 0 0,0 540,370 Z",
              "M690,450 A150,150 0 0,1 646,556 L596,506 A80,80 0 0,0 620,450 Z",
              "M540,600 A150,150 0 0,1 434,556 L484,506 A80,80 0 0,0 540,530 Z",
              "M390,450 A150,150 0 0,1 434,344 L484,394 A80,80 0 0,0 460,450 Z"):
        ring += sh(a, "#E2574C", sw=3, hatch=False)
    ring += sh(circ(540, 450, 80), "#FFF4E3", hatch=False) + line(f"M{540-150},450 " + circ(540, 450, 150)[circ(540,450,150).index('a'):], 5)
    s += ring + heart(540, 455, 1.3)
    # manos sujetando el aro
    s += line("M400,560 Q420,520 405,480", 14, "#B97A52") + line("M680,560 Q660,520 676,480", 14, "#E3B48E")
    return s + line("M250,200 l-30,-25 M830,200 l30,-25", 6) + heart(260, 140, .7) + heart(830, 140, .7)


def icon(k):
    I = {
     # 1 perdón sin "pero"
     "perdon": sh("M30,30 L270,30 L270,140 L120,140 L80,185 L85,140 L30,140 Z", "#FFFFFF")
               + f'<text x="150" y="72" text-anchor="middle" font-family="Gae" font-weight="700" font-size="42" fill="{INK}">perdón</text>'
               + f'<text x="150" y="118" text-anchor="middle" font-family="Gae" font-weight="700" font-size="30" fill="#8A8A8A">pero…</text>' + line("M105,108 L195,106", 5, "#E2574C"),
     # 2 dormir con las paces hechas: luna y corazón
     "luna": sh("M150,20 A80,80 0 1,0 230,140 A62,62 0 1,1 150,20 Z", "#F2C230") + heart(215, 70, .9)
             + f'<text x="60" y="60" font-family="Gae" font-weight="700" font-size="40" fill="{INK}">z</text>' + f'<text x="35" y="100" font-family="Gae" font-weight="700" font-size="30" fill="{INK}">z</text>',
     # 3 reírse de lo que salió mal: torta caída y "jaja"
     "risa": sh(circ(130, 145, 48), "#2A1F1A", hatch=False) + line("M178,145 L275,135", 12, "#8A5A3C")
             + line("M105,90 Q95,75 108,62 M135,92 Q125,72 140,58 M162,90 Q152,75 165,62", 5, "#8A8A8A")
             + f'<text x="230" y="70" text-anchor="middle" font-family="Gae" font-weight="700" font-size="50" fill="#E2574C">¡jaja!</text>',
     # 4 escuchar sin celular: celular bocabajo y oreja con corazón
     "escuchar": sh("M40,150 L190,150 L198,180 L48,180 Z", "#2A1F1A") + line("M150,140 L170,130 M175,145 L195,140", 4)
                 + sh("M60,30 L270,30 L270,105 L130,105 L105,135 L108,105 L60,105 Z", "#FFD84D")
                 + f'<text x="165" y="80" text-anchor="middle" font-family="Gae" font-weight="700" font-size="36" fill="{INK}">te escucho</text>' + heart(255, 150, .8),
     # 5 preguntar y esperar: dos globos
     "pregunta": sh("M5,25 L230,25 L230,100 L80,100 L50,130 L55,100 L5,100 Z", "#FFFFFF")
                 + f'<text x="117" y="75" text-anchor="middle" font-family="Gae" font-weight="700" font-size="28" fill="{INK}">¿cómo estás?</text>'
                 + sh("M120,115 L280,115 L280,180 L120,180 Z", "#FFD84D") + f'<text x="200" y="160" text-anchor="middle" font-family="Gae" font-weight="700" font-size="34" fill="{INK}">de verdad</text>',
     # 6 celebrar lo pequeño: banderines y estrellita
     "celebrar": line("M20,40 Q150,90 280,40", 4) + sh("M40,50 L80,62 L55,110 Z", "#E2574C") + sh("M105,70 L145,76 L120,125 Z", "#F2C230")
                 + sh("M165,76 L205,70 L190,122 Z", "#4C8C6A") + sh("M225,62 L265,48 L255,100 Z", "#7FB7E0")
                 + sh("M150,125 L160,150 L187,150 L165,166 L173,192 L150,176 L127,192 L135,166 L113,150 L140,150 Z", "#FFD84D", hatch=False),
     # 7 un plan juntos: calendario 2027 con corazón
     "plan": sh("M60,40 L240,40 L240,185 L60,185 Z", "#FFFFFF") + sh("M60,40 L240,40 L240,85 L60,85 Z", "#E2574C")
             + f'<text x="150" y="76" text-anchor="middle" font-family="Fr" font-weight="900" font-size="34" fill="#FFFFFF">2027</text>'
             + line("M100,25 L100,55 M200,25 L200,55", 7) + heart(150, 135, 1),
     # 8 elegirse otra vez: dos corazones unidos
     "elegir": heart(115, 100, 1.9) + heart(185, 100, 1.9, "#F2C230"),
    }
    return f'<svg viewBox="0 0 300 200" style="width:300px;height:200px">{defs()}{I[k]}</svg>'


def laminas():
    S = []
    S.append(page(1080, 1350, "#FFF4E3", FONTS + paper("#FFF4E3")
         + '<div style="position:absolute;top:110px;left:60px;right:60px;text-align:center;font:900 92px/1.04 Fr">8 cosas pequeñas que <span style="color:#E2574C">salvan una relación</span></div>'
         + '<div style="position:absolute;top:470px;left:0;right:0;text-align:center;font:700 60px Gae">(y casi nadie las cuenta)</div>'
         + svg(esc_salvavidas(), 530, 700)))
    P = [("perdon", "Pedir perdón sin el «pero…»"), ("luna", "No irse a dormir sin hacer las paces"),
         ("risa", "Reírse juntos de lo que salió mal"), ("escuchar", "Escuchar con el celular bocabajo"),
         ("pregunta", "Preguntar «¿cómo estás?» y esperar la respuesta"), ("celebrar", "Celebrar lo pequeño, no solo lo grande"),
         ("plan", "Tener un plan juntos para el año que viene"), ("elegir", "Elegirse otra vez, sobre todo un día difícil")]
    for pg in range(2):
        cells = ""
        for j in range(4):
            n = pg * 4 + j; k, t = P[n]
            cells += (f'<div style="background:#FFFDF8;border:4px solid {INK};border-radius:28px;padding:18px;display:flex;flex-direction:column;align-items:center;box-shadow:6px 6px 0 #00000014">'
                      f'<div style="align-self:flex-start;font:900 70px Fr;color:#E2574C;line-height:1">{n+1}.</div>'
                      f'<div style="transform:scale(1.2);margin:26px 0 30px">{icon(k)}</div>'
                      f'<div style="font:700 44px/1.05 Gae;text-align:center">{t}</div></div>')
        S.append(page(1080, 1350, "#FFF4E3", FONTS + paper("#FFF4E3")
             + f'<div style="position:absolute;top:56px;left:0;right:0;text-align:center;font:900 56px Fr">Lo que sí <span style="color:#E2574C">salva una relación</span></div>'
             + f'<div style="position:absolute;top:160px;left:50px;right:50px;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:510px;gap:28px">{cells}</div>'
             + f'<div style="position:absolute;top:1214px;right:60px;font:400 34px Pat;opacity:.6">{pg+2}/4</div>'))
    S.append(page(1080, 1350, "#4C8C6A", FONTS
         + '<div style="position:absolute;top:200px;left:80px;right:80px;text-align:center;font:900 96px/1.05 Fr;color:#FFF6EA">¿Cuál practican más?</div>'
         + '<div style="position:absolute;top:470px;left:90px;right:90px;text-align:center;font:700 64px/1.15 Gae;color:#FFE9C7">Responde con el número 👇<br>y envíaselo a tu persona favorita esta Nochebuena 💛</div>'
         + svg(heart(540, 120, 2.4), 860, 260)
         + '<div style="position:absolute;top:1130px;left:0;right:0;text-align:center;font:700 46px Gae;color:#FFF6EA">Sigue a @telomandoasi</div><style>.brand{color:#FFF6EA}.brand b{color:#FFD84D}</style>'))
    return S


if __name__ == "__main__":
    S = laminas()
    d = os.path.join(HERE, "carrusel"); os.makedirs(d, exist_ok=True)
    asyncio.run(stills(S, [f"{d}/lamina_{i+1}.jpg" for i in range(len(S))]))
    print(len(S))
