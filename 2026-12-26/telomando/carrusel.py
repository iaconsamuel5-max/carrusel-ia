"""Carrusel de pareja 2026-12-26 · estilo B (lápiz) · "5 cosas que ayudan a hacer las paces (y ninguna cuesta plata)".
Base: plantillas/frases/carruseles_pareja.py. Uso: python carrusel.py -> carrusel/lamina_N.jpg"""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "..", "..", "plantillas", "frases"); sys.path.insert(0, FR)
import carruseles_pareja as cp
from carruseles_pareja import sh, line, circ, head, torso, heart, paper, page, FONTS, INK, EL, ELLA
from render import stills

RED = "#E2574C"

def svg(inner, y, h=760):
    w = 1080 * h / 760
    return f'<svg viewBox="0 0 1080 760" style="position:absolute;left:{(1080-w)/2}px;top:{y}px;width:{w}px;height:{h}px">{cp.defs(cp.GRAY)}{inner}</svg>'

def T(x, y, txt, fs=46):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Gae" font-weight="700" font-size="{fs}" fill="{INK}">{txt}</text>'


def esc_portada():  # sentados espalda con espalda; entre ellos un corazón con curita
    s = sh("M120,600 L960,600 L960,720 L120,720 Z", "#8A5A3C")
    s += torso(380, 380, 230, 260, EL["shirt"]) + torso(700, 380, 220, 260, ELLA["shirt"])
    s += head(380, 300, EL, "el", eyes="open") + head(700, 300, ELLA, "ella", eyes="open")
    s += line("M300,480 L460,500 M620,500 L780,480", 10)  # brazos cruzados
    s += heart(540, 210, 2.2, RED)
    s += sh("M500,170 L580,226 L566,244 L486,188 Z", "#FFFFFF", sw=3, hatch=False)  # curita
    s += line("M520,196 l2,2 M536,206 l2,2 M552,216 l2,2", 4)
    return s

def parlante(x, y, n, s=1):
    out = sh(f"M{x},{y-22} L{x+26},{y-22} L{x+56},{y-50} L{x+56},{y+50} L{x+26},{y+22} L{x},{y+22} Z", "#FFFFFF", sw=4, hatch=False)
    for k in range(n):
        r = 40 + 26 * k
        out += line(f"M{x+60+r*0.5},{y-r*0.8} Q{x+60+r},{y} {x+60+r*0.5},{y+r*0.8}", 5)
    return out

def esc_voz():  # frente a frente; arriba, parlante grande tachado -> parlante bajito
    s = torso(300, 420, 230, 300, EL["shirt"]) + head(300, 340, EL, "el", eyes="open")
    s += torso(780, 420, 220, 300, ELLA["shirt"]) + head(780, 340, ELLA, "ella", eyes="open")
    s += parlante(230, 130, 3) + line("M220,50 L420,210", 8, RED)
    s += T(540, 150, "→", 80) + parlante(650, 130, 1)
    s += T(540, 560, "shhh…", 48)
    return s + heart(540, 450, .7)

def esc_pausa():  # ella en la ventana con un reloj de 10 min; él al fondo con un vaso de agua
    s = sh("M80,120 L440,120 L440,460 L80,460 Z", "#FFFFFF") + line("M260,120 L260,460 M80,290 L440,290", 5)
    s += torso(300, 470, 220, 290, ELLA["shirt"]) + head(300, 410, ELLA, "ella", back=True)
    s += sh(circ(760, 220, 120), "#FFFFFF", hatch=False)
    s += f'<path d="M760,220 L760,100 A120,120 0 0,1 864,160 Z" fill="{RED}" opacity=".85" filter="url(#wob)"/>'
    s += line("M760,220 L760,130 M760,220 L830,220", 7)
    s += T(760, 400, "10 min", 52)
    s += torso(780, 520, 170, 240, EL["shirt"]) + head(780, 470, EL, "el", r=50)
    s += sh("M850,560 L890,560 L884,630 L856,630 Z", "#FFFFFF", sw=4, hatch=False)
    return s

def esc_caminar():  # caminando lado a lado por la cuadra, árboles y casas
    s = sh("M0,650 L1080,650 L1080,760 L0,760 Z", "#666666")
    for x in (60, 860):
        s += sh(f"M{x},300 L{x+160},300 L{x+160},640 L{x},640 Z", "#FFFFFF") + sh(f"M{x-10},300 L{x+80},220 L{x+170},300 Z", "#8A5A3C")
    s += line("M330,640 L330,420", 10) + sh(circ(330, 380, 70), "#FFFFFF")
    s += torso(500, 430, 190, 220, EL["shirt"]) + torso(680, 430, 180, 220, ELLA["shirt"])
    s += line("M490,650 L470,720 M510,650 L530,720 M670,650 L650,720 M690,650 L710,720", 8)
    s += head(500, 360, EL, "el", eyes="open") + head(680, 360, ELLA, "ella", eyes="open")
    s += sh("M540,120 L800,120 L800,220 L600,220 L570,260 L580,220 L540,220 Z", "#FFFFFF", sw=4, hatch=False)
    s += T(670, 185, "…y yo sentí…", 38)
    return s

def esc_puerta():  # puerta que se abre con luz; él asoma la mano con el corazón
    s = sh("M380,80 L700,80 L700,700 L380,700 Z", "#8A5A3C")
    s += f'<path d="M420,120 L660,120 L660,700 L420,700 Z" fill="#FFF3B0" filter="url(#wob)"/>'
    s += sh("M420,120 L540,160 L540,740 L420,700 Z", "#FFFFFF")  # hoja de la puerta entreabierta
    s += line("M600,250 L640,220 M600,330 L650,330 M600,410 L640,440", 5)
    s += torso(220, 420, 200, 300, EL["shirt"]) + head(220, 340, EL, "el", eyes="open")
    s += torso(860, 420, 200, 300, ELLA["shirt"]) + head(860, 340, ELLA, "ella", mouth="laugh")
    s += T(220, 200, "En esto,", 46) + T(220, 250, "tienes razón.", 46)
    return s + heart(540, 400, 1.2, RED)

def esc_espejo():  # espejo del baño con nota escrita y corazón rojo; ella se ríe con el cepillo
    s = sh("M260,40 L820,40 L820,440 L260,440 Z", "#FFFFFF", hatch=False)
    s += line("M300,80 L340,60 M300,130 L380,70", 4)
    s += T(540, 200, "¿Hacemos", 64) + T(540, 280, "las paces?", 64)
    s += heart(740, 380, 1.1, RED)
    s += sh("M200,560 L880,560 L880,620 L200,620 Z", "#FFFFFF")  # lavamanos
    s += torso(540, 520, 230, 240, ELLA["shirt"]) + head(540, 470, ELLA, "ella", back=True)
    s += line("M720,520 L800,470", 8) + sh("M796,456 L830,450 L834,474 L800,480 Z", "#FFFFFF", sw=3, hatch=False)
    s += T(930, 520, "¡jaja!", 44)
    return s

def lamina(i, titulo, cuerpo, esc, n=7):
    return page(1080, 1350, "#FFFFFF", FONTS + cp.paper("#FFFFFF")
        + f'<div style="position:absolute;top:110px;left:70px;right:70px;text-align:center;color:{INK}">'
        + f'<div style="font:700 88px/1 Gae">{i}. {titulo}</div>'
        + f'<div style="margin-top:44px;padding:0 20px;font:400 54px/1.18 Pat">{cuerpo}</div></div>'
        + svg(esc(), 520, 710) + f'<div style="position:absolute;top:40px;right:60px;font:400 34px Pat;opacity:.6">{i+1}/{n}</div>')

def build():
    cp.GRAY = True
    S = [page(1080, 1350, "#FFFFFF", FONTS + cp.paper("#FFFFFF")
        + '<div style="position:absolute;top:100px;left:60px;right:60px;text-align:center;font:700 96px/1.02 Gae;text-transform:uppercase">5 cosas que ayudan a hacer las paces</div>'
        + '<div style="position:absolute;top:340px;left:0;right:0;text-align:center;font:400 62px Pat">(y ninguna cuesta plata)</div>'
        + '<div style="position:absolute;top:1190px;right:90px;font:400 44px Pat;opacity:.75">desliza →</div>'
        + svg(esc_portada(), 560, 640))]
    items = [("Bajar la voz primero", "El que baja la voz no pierde la discusión. Gana la conversación.", esc_voz),
             ("Pedir diez minutos", "«Ya vuelvo, quiero hablarlo bien.» Y volver de verdad.", esc_pausa),
             ("Hablar caminando", "Una vuelta a la cuadra. Lado a lado es más fácil que frente a frente.", esc_caminar),
             ("«En esto, tienes razón»", "No en todo: en esto. Esa sola frase ya abre la puerta.", esc_puerta),
             ("Una nota en el espejo", "Con marcador, en el espejo del baño. Pocas palabras y un corazón.", esc_espejo)]
    for i, (t, b, e) in enumerate(items, 1):
        S.append(lamina(i, t, b, e))
    S.append(page(1080, 1350, "#FFFFFF", FONTS + cp.paper("#FFFFFF")
        + '<div style="position:absolute;top:130px;left:60px;right:60px;text-align:center;font:700 104px Gae;text-transform:uppercase">¿Cuál les falta?</div>'
        + '<div style="position:absolute;top:400px;left:90px;right:90px;text-align:center;font:400 58px/1.2 Pat">Responde con el número en los comentarios.<br><b style="font-family:Gae;font-size:68px">Envíaselo</b> a tu persona (sí, aunque estén bravos).</div>'
        + svg(heart(540, 380, 4, RED), 640, 520)
        + '<div style="position:absolute;top:1170px;left:0;right:0;text-align:center;font:700 44px Gae">Sigue a @telomandoasi · uno nuevo cada día</div>'))
    cp.GRAY = False
    return S

if __name__ == "__main__":
    S = build()
    d = os.path.join(HERE, "carrusel"); os.makedirs(d, exist_ok=True)
    asyncio.run(stills(S, [f"{d}/lamina_{i+1}.jpg" for i in range(len(S))]))
    print(len(S))
