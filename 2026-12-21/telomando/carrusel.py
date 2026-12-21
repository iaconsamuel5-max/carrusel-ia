"""Carrusel de pareja 2026-12-21 · estilo C (cuadrícula) · lo que nadie te dice de convivir.
Base: plantillas/frases/carruseles_pareja.py (estilo_C), con textos y dibujitos nuevos.
Uso: python carrusel.py  -> carrusel/lamina_1..4.jpg
"""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.abspath(os.path.join(HERE, "..", "..", "plantillas", "frases")); sys.path.insert(0, FR)
from base import page
from render import stills
from carruseles_pareja import FONTS, INK, EL, ELLA, defs, sh, line, circ, heart, head, torso, svg, paper


def esc_casa():
    """la pareja entra junta a la casa, cargando cajas de trasteo"""
    s = sh("M200,300 L540,80 L880,300 L880,700 L200,700 Z", "#F2C98A") + sh("M170,310 L540,60 L910,310 L880,330 L540,110 L200,330 Z", "#E2574C")
    s += sh("M470,460 L610,460 L610,700 L470,700 Z", "#8A5A3C") + sh(circ(590, 590, 8), "#F2C230", hatch=False)
    s += sh("M260,380 L400,380 L400,480 L260,480 Z", "#7FB7E0") + sh("M680,380 L820,380 L820,480 L680,480 Z", "#7FB7E0")
    s += torso(330, 560, 170, 190, EL["shirt"]) + head(330, 500, EL, "el", eyes="open", r=52)
    s += torso(760, 560, 150, 160, ELLA["shirt"]) + head(760, 500, ELLA, "ella", eyes="open", r=52)
    s += sh("M250,610 L410,610 L410,700 L250,700 Z", "#C99A5B") + line("M250,640 L410,640", 4)
    s += sh("M675,610 L845,610 L845,700 L675,700 Z", "#C99A5B") + line("M675,640 L845,640", 4)
    return s + heart(540, 230, 1.1)


def icon(k):
    I = {
     # 1 la temperatura: ventilador vs cobija
     "temp": sh(circ(95, 95, 55), "#7FB7E0") + line("M95,95 L95,45 M95,95 L140,120 M95,95 L50,120", 7) + sh("M85,150 L105,150 L110,185 L80,185 Z", "#8A5A3C")
             + sh("M200,30 Q200,15 215,15 Q230,15 230,30 L230,140 L200,140 Z", "#FFFFFF") + sh(circ(215, 160, 28), "#E2574C", hatch=False) + sh("M207,80 L223,80 L223,145 L207,145 Z", "#E2574C", sw=2, hatch=False) + line("M240,50 L255,50 M240,80 L255,80 M240,110 L255,110", 4),
     # 2 el control remoto con corona
     "control": sh("M115,60 L185,60 L185,185 L115,185 Z", "#2A1F1A") + sh(circ(150, 90, 14), "#E2574C", hatch=False)
                + sh(circ(130, 130, 8), "#FFFFFF", hatch=False) + sh(circ(170, 130, 8), "#FFFFFF", hatch=False) + sh(circ(150, 160, 8), "#FFFFFF", hatch=False)
                + sh("M110,50 L120,15 L140,40 L150,10 L160,40 L180,15 L190,50 Z", "#FFD84D", hatch=False),
     # 3 torre de loza con turnos
     "loza": sh("M60,165 L240,165 L225,190 L75,190 Z", "#7FB7E0") + sh("M80,145 L220,145 L210,165 L90,165 Z", "#F4EDE4") + sh("M90,125 L210,125 L200,145 L100,145 Z", "#F4EDE4")
             + sh("M100,105 L200,105 L190,125 L110,125 Z", "#F4EDE4") + f'<text x="150" y="80" text-anchor="middle" font-family="Gae" font-weight="700" font-size="40" fill="{INK}">¿a quién?</text>',
     # 4 la almohada en la mitad: dos almohadas y "z z z"
     "dormir": sh("M30,140 L270,140 L270,185 L30,185 Z", "#2E4A8A") + sh("M45,100 Q90,80 135,100 L135,140 L45,140 Z", "#FFFFFF") + sh("M165,100 Q210,80 255,100 L255,140 L165,140 Z", "#FFFFFF")
               + f'<text x="150" y="70" text-anchor="middle" font-family="Gae" font-weight="700" font-size="46" fill="{INK}">z z z</text>',
     # 5 carrito de mercado
     "mercado": sh("M60,60 L250,60 L230,140 L85,140 Z", "#F2C230") + line("M30,40 L60,60", 7) + sh(circ(105, 170, 16), "#2A1F1A", hatch=False) + sh(circ(215, 170, 16), "#2A1F1A", hatch=False)
                + sh("M110,20 L140,20 L140,60 L110,60 Z", "#E2574C") + sh("M160,30 L200,30 L200,60 L160,60 Z", "#4C8C6A"),
     # 6 un buzo que ya es de los dos
     "buzo": sh("M100,40 L200,40 L260,90 L235,120 L215,105 L215,185 L85,185 L85,105 L65,120 L40,90 Z", "#4C8C6A") + line("M130,40 Q150,70 170,40", 5) + heart(150, 130, .8),
     # 7 ¿qué comemos? plato con signo
     "comer": sh("M50,140 Q150,195 250,140 Q230,115 150,115 Q70,115 50,140Z", "#F4EDE4") + line("M30,110 L30,180 M270,110 L270,180", 6)
              + f'<text x="150" y="95" text-anchor="middle" font-family="Fr" font-weight="900" font-size="80" fill="#E2574C">?</text>',
     # 8 casa con corazón
     "casa": sh("M70,100 L150,35 L230,100 L230,185 L70,185 Z", "#F2C98A") + sh("M55,105 L150,25 L245,105 L235,115 L150,45 L65,115 Z", "#E2574C") + sh("M130,135 L170,135 L170,185 L130,185 Z", "#8A5A3C") + heart(150, 85, .6),
    }
    return f'<svg viewBox="0 0 300 200" style="width:300px;height:200px">{defs()}{I[k]}</svg>'


def laminas():
    S = []
    S.append(page(1080, 1350, "#FFF4E3", FONTS + paper("#FFF4E3")
         + '<div style="position:absolute;top:110px;left:60px;right:60px;text-align:center;font:900 96px/1.04 Fr">8 cosas que nadie te dice de <span style="color:#E2574C">vivir juntos</span></div>'
         + '<div style="position:absolute;top:470px;left:0;right:0;text-align:center;font:700 60px Gae">(y que igual valen la pena)</div>'
         + svg(esc_casa(), 540, 700)))
    P = [("temp", "Van a negociar la temperatura del cuarto"), ("control", "El control de la tele tendrá un solo dueño"),
         ("loza", "La loza no se lava sola: toca turnarse"), ("dormir", "Aprendes a dormir con sus ruiditos"),
         ("mercado", "Mercar juntos se vuelve una cita"), ("buzo", "Su buzo favorito ahora es de los dos"),
         ("comer", "«¿Qué comemos hoy?» es la pregunta más difícil"), ("casa", "Y llegar a casa es llegar a esa persona")]
    for pg in range(2):
        cells = ""
        for j in range(4):
            n = pg * 4 + j; k, t = P[n]
            cells += (f'<div style="background:#FFFDF8;border:4px solid {INK};border-radius:28px;padding:18px;display:flex;flex-direction:column;align-items:center;box-shadow:6px 6px 0 #00000014">'
                      f'<div style="align-self:flex-start;font:900 70px Fr;color:#E2574C;line-height:1">{n+1}.</div>'
                      f'<div style="transform:scale(1.2);margin:26px 0 30px">{icon(k)}</div>'
                      f'<div style="font:700 44px/1.05 Gae;text-align:center">{t}</div></div>')
        S.append(page(1080, 1350, "#FFF4E3", FONTS + paper("#FFF4E3")
             + f'<div style="position:absolute;top:56px;left:0;right:0;text-align:center;font:900 56px Fr">Vivir juntos, <span style="color:#E2574C">versión real</span></div>'
             + f'<div style="position:absolute;top:160px;left:50px;right:50px;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:510px;gap:28px">{cells}</div>'
             + f'<div style="position:absolute;top:1214px;right:60px;font:400 34px Pat;opacity:.6">{pg+2}/4</div>'))
    S.append(page(1080, 1350, "#4C8C6A", FONTS
         + '<div style="position:absolute;top:200px;left:80px;right:80px;text-align:center;font:900 96px/1.05 Fr;color:#FFF6EA">¿Cuál ya les pasó?</div>'
         + '<div style="position:absolute;top:470px;left:90px;right:90px;text-align:center;font:700 64px/1.15 Gae;color:#FFE9C7">Responde con el número 👇<br>y envíaselo a la persona con la que vives (o vas a vivir) 💛</div>'
         + svg(heart(540, 120, 2.4), 860, 260)
         + '<div style="position:absolute;top:1130px;left:0;right:0;text-align:center;font:700 46px Gae;color:#FFF6EA">Sigue a @telomandoasi</div><style>.brand{color:#FFF6EA}.brand b{color:#FFD84D}</style>'))
    return S


if __name__ == "__main__":
    S = laminas()
    d = os.path.join(HERE, "carrusel"); os.makedirs(d, exist_ok=True)
    asyncio.run(stills(S, [f"{d}/lamina_{i+1}.jpg" for i in range(len(S))]))
    print(len(S))
