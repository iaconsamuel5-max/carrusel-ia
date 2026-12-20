"""Carrusel de pareja 2026-12-20 · estilo B (lápiz) · "5 detalles que valen más que un regalo".
Base: plantillas/frases/carruseles_pareja.py. Uso: python carrusel.py -> carrusel/lamina_N.jpg"""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "..", "..", "plantillas", "frases"); sys.path.insert(0, FR)
import carruseles_pareja as cp
from carruseles_pareja import sh, line, circ, head, torso, heart, paper, page, FONTS, INK, EL, ELLA
from render import stills

def svg(inner, y, h=760):
    """escena 1080x760 escalada para que quepa en h px de alto"""
    w = 1080 * h / 760
    return f'<svg viewBox="0 0 1080 760" style="position:absolute;left:{(1080-w)/2}px;top:{y}px;width:{w}px;height:{h}px">{cp.defs(cp.GRAY)}{inner}</svg>'

def T(x, y, txt, fs=46):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Gae" font-weight="700" font-size="{fs}" fill="{INK}">{txt}</text>'

def esc_regalo():  # pareja sentada; entre los dos, una cajita con moño rojo
    s = sh("M120,600 L960,600 L960,720 L120,720 Z", "#8A5A3C")
    s += torso(330, 400, 240, 260, EL["shirt"]) + torso(750, 400, 230, 260, ELLA["shirt"])
    s += head(330, 320, EL, "el") + head(750, 320, ELLA, "ella")
    s += sh("M460,470 L620,470 L620,600 L460,600 Z", "#FFFFFF")
    s += sh("M530,470 L550,470 L550,600 L530,600 Z", "#E2574C", sw=3, hatch=False)
    s += sh("M540,470 Q490,420 470,450 Q480,480 540,470 Z", "#E2574C", sw=3, hatch=False)
    s += sh("M540,470 Q590,420 610,450 Q600,480 540,470 Z", "#E2574C", sw=3, hatch=False)
    return s + line("M420,290 q-20,-40 0,-70 M660,290 q20,-40 0,-70", 5)

def esc_nota():  # lonchera abierta con un papelito doblado y un corazón
    s = sh("M160,600 L920,600 L920,700 L160,700 Z", "#A66B45")
    s += sh("M300,380 L780,380 L780,600 L300,600 Z", "#FFFFFF") + line("M440,380 Q540,300 640,380", 10)
    s += sh("M380,430 L520,430 L520,560 L380,560 Z", "#FFFFFF", sw=4)  # sanduche
    s += line("M395,470 L505,470 M395,510 L505,510", 4)
    s += f'<g transform="rotate(-8 680 300)">' + sh("M560,200 L820,200 L820,400 L560,400 Z", "#FFFFFF", sw=4, hatch=False)
    s += T(690, 285, "¡Tú puedes", 44) + T(690, 345, "con hoy!", 44) + "</g>"
    return s + heart(840, 170, .9)

def esc_pregunta():  # él pregunta, ella sonríe sorprendida
    s = torso(360, 430, 250, 300, EL["shirt"]) + torso(720, 430, 240, 300, ELLA["shirt"])
    s += head(360, 350, EL, "el", eyes="open") + head(720, 350, ELLA, "ella", eyes="open", mouth="laugh")
    s += sh("M130,110 Q130,40 220,40 L520,40 Q600,40 600,110 Q600,180 520,180 L400,180 L360,240 L360,180 L220,180 Q130,180 130,110Z", "#FFFFFF", sw=4, hatch=False)
    s += T(365, 130, "¿Y cómo salió eso?", 44)
    s += T(830, 150, "¡te acordaste!", 46)
    return s + heart(900, 230, .7)

def esc_luz():  # casa de noche con la luz de afuera prendida; alguien llega por el andén
    s = sh("M0,600 L1080,600 L1080,760 L0,760 Z", "#666666")
    s += sh("M300,300 L560,130 L820,300 Z", "#8A5A3C") + sh("M340,300 L780,300 L780,600 L340,600 Z", "#FFFFFF")
    s += sh("M500,430 L600,430 L600,600 L500,600 Z", "#A66B45") + sh("M380,360 L470,360 L470,440 L380,440 Z", "#FFD84D")
    s += line("M640,360 L640,390", 5) + sh(circ(640, 405, 18), "#FFD84D", hatch=False)
    s += line("M600,420 L560,470 M640,430 L640,480 M680,420 L720,470 M610,405 L570,400 M670,405 L710,400", 4)
    s += sh(circ(160, 120, 40), "#FFFFFF", hatch=False) + line("M880,100 l10,0 M940,160 l10,0 M990,80 l10,0", 6)
    s += torso(920, 500, 110, 140, EL["shirt"]) + head(920, 460, EL, "el", r=40, eyes="open")
    return s + heart(560, 80, .8)

def esc_sombrilla():  # una sombrilla roja inclinada hacia ella; él con el hombro mojado
    s = torso(430, 430, 240, 300, EL["shirt"]) + torso(660, 440, 230, 290, ELLA["shirt"])
    s += head(430, 350, EL, "el") + head(660, 360, ELLA, "ella")
    s += line("M470,560 L560,150", 8)
    s += f'<g transform="rotate(14 600 170)">' + sh("M330,200 Q600,-60 870,200 Q800,170 735,200 Q670,170 600,200 Q530,170 465,200 Q400,170 330,200 Z", "#E2574C", hatch=False) + "</g>"
    for x, y in ((120, 120), (180, 260), (240, 400), (150, 520), (300, 210), (90, 340), (220, 560), (930, 330), (990, 480), (960, 600), (880, 560)):
        s += line(f"M{x},{y} l-12,36", 5)
    s += line("M300,470 l-6,18 M318,500 l-6,18 M296,530 l-6,18", 4)  # gotas en el hombro
    return s

def esc_gracias():  # ella le entrega una flor a él, que lavó la loza
    s = sh("M80,560 L360,560 L360,700 L80,700 Z", "#FFFFFF") + sh("M110,520 L330,520 L330,560 L110,560 Z", "#FFFFFF")
    s += sh("M140,480 L300,480 L300,520 L140,520 Z", "#FFFFFF", sw=4)
    s += torso(420, 430, 230, 300, EL["shirt"]) + torso(740, 430, 230, 300, ELLA["shirt"])
    s += head(420, 350, EL, "el", eyes="open") + head(740, 350, ELLA, "ella")
    s += line("M640,520 Q600,500 560,470", 14, "#E3B48E") + line("M555,470 L545,380", 6)
    s += sh(circ(545, 360, 24), "#E2574C", hatch=False) + sh(circ(520, 340, 16), "#E2574C", hatch=False) + sh(circ(570, 340, 16), "#E2574C", hatch=False)
    s += T(740, 170, "gracias", 64)
    return s

def lamina(i, titulo, cuerpo, esc, n=7):
    return page(1080, 1350, "#FFFFFF", FONTS + paper("#FFFFFF")
        + f'<div style="position:absolute;top:110px;left:70px;right:70px;text-align:center;color:{INK}">'
        + f'<div style="font:700 92px/1 Gae">{i}. {titulo}</div>'
        + f'<div style="margin-top:44px;padding:0 20px;font:400 54px/1.18 Pat">{cuerpo}</div></div>'
        + svg(esc(), 520, 710) + f'<div style="position:absolute;top:40px;right:60px;font:400 34px Pat;opacity:.6">{i+1}/{n}</div>')

def build():
    cp.GRAY = True
    S = [page(1080, 1350, "#FFFFFF", FONTS + paper("#FFFFFF")
        + '<div style="position:absolute;top:110px;left:60px;right:60px;text-align:center;font:700 100px/1.02 Gae;text-transform:uppercase">5 detalles que valen más que un regalo</div>'
        + '<div style="position:absolute;top:470px;left:0;right:0;text-align:center;font:400 62px Pat">(y ninguno cuesta plata)</div>'
        + '<div style="position:absolute;top:1190px;right:90px;font:400 44px Pat;opacity:.75">desliza →</div>'
        + svg(esc_regalo(), 560, 640))]
    items = [("Una nota escondida", "Dos líneas en un papelito, dentro de la lonchera. Se las lee a escondidas a mediodía.", esc_nota),
             ("Acordarse de lo que te contó", "Que te pregunte cómo salió eso que le dijiste de pasada hace una semana.", esc_pregunta),
             ("Dejar la luz prendida", "La de afuera, hasta que llegue. Aunque sea tarde. Aunque ya tengas sueño.", esc_luz),
             ("Inclinar la sombrilla", "Hacia el lado del otro. Llegar con un hombro mojado y ni mencionarlo.", esc_sombrilla),
             ("Dar las gracias", "Por la comida, por la loza, por estar. Lo de siempre también se agradece.", esc_gracias)]
    for i, (t, b, e) in enumerate(items, 1):
        S.append(lamina(i, t, b, e))
    S.append(page(1080, 1350, "#FFFFFF", FONTS + paper("#FFFFFF")
        + '<div style="position:absolute;top:130px;left:60px;right:60px;text-align:center;font:700 110px Gae;text-transform:uppercase">¿Cuál les falta?</div>'
        + '<div style="position:absolute;top:320px;left:90px;right:90px;text-align:center;font:400 58px/1.2 Pat">Responde con el número en los comentarios.<br><b style="font-family:Gae;font-size:68px">Envíaselo</b> a quien te hace sentir así.</div>'
        + svg(heart(540, 380, 4, "#E2574C"), 560, 580)
        + '<div style="position:absolute;top:1170px;left:0;right:0;text-align:center;font:700 44px Gae">Sigue a @telomandoasi · uno nuevo cada día</div>'))
    cp.GRAY = False
    return S

if __name__ == "__main__":
    S = build()
    d = os.path.join(HERE, "carrusel"); os.makedirs(d, exist_ok=True)
    asyncio.run(stills(S, [f"{d}/lamina_{i+1}.jpg" for i in range(len(S))]))
    print(len(S))
