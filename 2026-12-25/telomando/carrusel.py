"""Carrusel de pareja 2026-12-25 · estilo A (crayón) · "La Navidad en pareja también es…".
Base: plantillas/frases/carruseles_pareja.py. Uso: python carrusel.py -> carrusel/lamina_N.jpg"""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "..", "..", "plantillas", "frases"); sys.path.insert(0, FR)
import carruseles_pareja as cp
from carruseles_pareja import sh, line, circ, head, torso, heart, paper, page, FONTS, INK, EL, ELLA
from render import stills

def svg(inner, y, h=760):
    w = 1080 * h / 760
    return f'<svg viewBox="0 0 1080 760" style="position:absolute;left:{(1080-w)/2}px;top:{y}px;width:{w}px;height:{h}px">{cp.defs(False)}{inner}</svg>'

def T(x, y, txt, fs=46, c=INK):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Gae" font-weight="700" font-size="{fs}" fill="{c}">{txt}</text>'

LUCES = ("#E2574C", "#FFD84D", "#4FA3E0", "#F2A0B0", "#FFFFFF")

def star(x, y, r=40):
    import math
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * .45
        a = -math.pi / 2 + k * math.pi / 5
        pts.append(f"{x + rr*math.cos(a):.0f},{y + rr*math.sin(a):.0f}")
    return sh("M" + " L".join(pts) + " Z", "#FFD84D", sw=4, hatch=False)

def tree(cx, top, bot, w, with_star=True):
    s = sh(f"M{cx-30},{bot} L{cx+30},{bot} L{cx+30},{bot+60} L{cx-30},{bot+60} Z", "#8A5A3C")
    s += sh(f"M{cx},{top} L{cx+w/2},{bot} L{cx-w/2},{bot} Z", "#3E8E5A")
    # guirnalda de bombillitos
    for j, f in enumerate((.35, .6, .85)):
        y = top + (bot - top) * f; half = w / 2 * f
        s += line(f"M{cx-half+10},{y-20} Q{cx},{y+30} {cx+half-10},{y-20}", 3, "#2A1F1A")
        for k in range(5):
            t = (k + .5) / 5; x = cx - half + 10 + t * (2 * half - 20)
            yy = y - 20 + 4 * 25 * t * (1 - t)
            s += sh(circ(x, yy + 8, 9), LUCES[(k + j) % 5], sw=3, hatch=False)
    if with_star: s += star(cx, top - 10, 42)
    return s

def garland(y=40):
    s = line(f"M0,{y} Q270,{y+60} 540,{y} Q810,{y+60} 1080,{y}", 3)
    for k in range(12):
        x = 45 + k * 90; yy = y + 30 * (1 - ((x % 540) / 270 - 1) ** 2)
        s += sh(circ(x, yy + 12, 11), LUCES[k % 5], sw=3, hatch=False)
    return s

def esc_portada():  # de la mano junto al arbolito
    s = sh("M80,650 L1000,650 L1000,740 L80,740 Z", "#A66B45")
    s += tree(820, 130, 580, 300)
    s += torso(300, 390, 230, 280, EL["shirt"]) + torso(510, 410, 220, 260, ELLA["shirt"])
    s += head(300, 310, EL, "el") + head(510, 330, ELLA, "ella")
    s += line("M370,560 Q405,590 440,560", 14, "#B97A52")
    return s + heart(405, 150, 1.3) + heart(250, 170, .6) + heart(560, 140, .6)

def esc_estrella():  # él le pasa la estrella y ella la pone arriba
    s = sh("M80,660 L1000,660 L1000,740 L80,740 Z", "#A66B45")
    s += tree(760, 150, 600, 320, with_star=False)
    s += torso(250, 420, 220, 260, EL["shirt"]) + torso(500, 410, 220, 270, ELLA["shirt"])
    s += head(250, 340, EL, "el", eyes="open", mouth="laugh") + head(500, 330, ELLA, "ella", eyes="open")
    s += line("M560,470 L700,170", 15, "#E3B48E") + star(712, 140, 44)
    s += sh("M150,560 L330,560 L320,660 L160,660 Z", "#E2574C") + line("M150,560 L330,560", 6)
    for x, c in ((190, "#FFD84D"), (240, "#4FA3E0"), (290, "#FFFFFF")): s += sh(circ(x, 545, 20), c, sw=3, hatch=False)
    return s + line("M650,90 l-20,-26 M712,72 l0,-32 M775,90 l20,-26", 6)

def casa(cx, base, label, roof):
    s = sh(f"M{cx-150},{base} L{cx+150},{base} L{cx+150},{base-200} L{cx-150},{base-200} Z", "#FFE9C7")
    s += sh(f"M{cx-180},{base-195} L{cx},{base-330} L{cx+180},{base-195} Z", roof)
    s += sh(f"M{cx-30},{base} L{cx+30},{base} L{cx+30},{base-100} L{cx-30},{base-100} Z", "#8A5A3C", hatch=False)
    s += sh(f"M{cx-125},{base-160} L{cx-60},{base-160} L{cx-60},{base-100} L{cx-125},{base-100} Z", "#FFD84D", sw=4, hatch=False)
    s += sh(f"M{cx+60},{base-160} L{cx+125},{base-160} L{cx+125},{base-100} L{cx+60},{base-100} Z", "#FFD84D", sw=4, hatch=False)
    for k in range(6): s += sh(circ(cx - 150 + k * 60, base - 200, 8), LUCES[k % 5], sw=3, hatch=False)
    return s + T(cx, base + 60, label, 44)

def esc_casas():  # dos casas y ellos en el camino de la una a la otra
    s = casa(190, 560, "tu familia", "#E2574C") + casa(890, 560, "mi familia", "#4C8C6A")
    s += line("M340,620 Q540,690 740,620", 5, "#8A5A3C")
    s += torso(480, 440, 160, 200, EL["shirt"]) + torso(600, 450, 150, 190, ELLA["shirt"])
    s += head(480, 385, EL, "el", r=50) + head(600, 395, ELLA, "ella", r=50)
    s += line("M530,590 Q540,610 552,590", 12, "#B97A52")
    return s + heart(540, 240, 1.1)

def esc_baile():  # bailando en la sala, mal y felices
    s = garland(30) + sh("M80,670 L1000,670 L1000,740 L80,740 Z", "#A66B45")
    s += f'<g transform="rotate(-10 400 520)">' + torso(400, 380, 230, 290, EL["shirt"]) + head(400, 300, EL, "el", mouth="laugh") + "</g>"
    s += f'<g transform="rotate(10 680 520)">' + torso(680, 400, 220, 270, ELLA["shirt"]) + head(680, 320, ELLA, "ella", mouth="laugh") + "</g>"
    s += line("M480,480 Q540,420 600,480", 14, "#B97A52") + line("M300,470 L220,330", 14, "#B97A52") + line("M780,480 L860,340", 14, "#E3B48E")
    for x, y, fs in ((150, 230, 80), (930, 220, 70), (540, 200, 60), (230, 560, 60), (880, 560, 64)):
        s += T(x, y, "♪", fs, "#D9622B")
    s += line("M330,700 l-30,20 M470,700 l30,20 M620,700 l-30,20 M760,700 l30,20", 5)
    return s

def esc_doce():  # reloj en las 12 y abrazo con papelitos
    s = sh(circ(540, 140, 105), "#FFFFFF", sw=6, hatch=False)
    for k in range(12):
        import math; a = k * math.pi / 6
        s += line(f"M{540+85*math.sin(a):.0f},{140-85*math.cos(a):.0f} L{540+95*math.sin(a):.0f},{140-95*math.cos(a):.0f}", 5)
    s += line("M540,140 L546,58", 9) + line("M540,140 L534,82", 13) + sh(circ(540, 140, 10), INK, sw=2, hatch=False)
    s += T(800, 175, "12:00", 64, "#D9622B")
    s += torso(470, 430, 260, 330, EL["shirt"]) + torso(600, 450, 240, 310, ELLA["shirt"])
    s += head(470, 355, EL, "el") + head(600, 380, ELLA, "ella")
    s += line("M380,560 Q520,640 690,540", 14, "#B97A52") + line("M700,560 Q560,650 400,550", 14, "#E3B48E")
    for x, y, c, r in ((150, 120, "#E2574C", 20), (230, 260, "#FFD84D", 25), (120, 420, "#4FA3E0", -30), (960, 90, "#F2A0B0", 30),
                       (930, 250, "#4C8C6A", -15), (880, 420, "#FFD84D", 20), (300, 600, "#F2A0B0", 10), (790, 620, "#E2574C", -20)):
        s += f'<g transform="rotate({r} {x} {y})">' + sh(f"M{x-18},{y-8} L{x+18},{y-8} L{x+18},{y+8} L{x-18},{y+8} Z", c, sw=3, hatch=False) + "</g>"
    return s + heart(330, 330, .7) + heart(760, 330, .7)

def esc_recalentado():  # el 25, sentados a la mesa comiendo lo que sobró
    s = torso(330, 380, 230, 260, EL["shirt"]) + torso(750, 380, 220, 260, ELLA["shirt"])
    s += head(330, 300, EL, "el", mouth="laugh") + head(750, 300, ELLA, "ella")
    s += sh("M100,560 L980,560 L980,640 L100,640 Z", "#A66B45") + sh("M140,640 L180,640 L180,740 L140,740 Z M900,640 L940,640 L940,740 L900,740 Z", "#8A5A3C")
    s += sh("M440,420 L640,420 L625,560 L455,560 Z", "#9A9A9A") + line("M420,430 L660,430", 10) + line("M430,470 q-30,10 0,40 M650,470 q30,10 0,40", 6)
    s += line("M505,395 q-25,-25 0,-50 q25,-25 0,-50 M575,395 q-25,-25 0,-50 q25,-25 0,-50", 6) + T(540, 505, "recalentado", 32)
    s += sh("M240,545 Q330,580 420,545 Q400,520 330,520 Q260,520 240,545Z", "#FFFFFF", sw=4, hatch=False)
    s += sh("M660,545 Q750,580 840,545 Q820,520 750,520 Q680,520 660,545Z", "#FFFFFF", sw=4, hatch=False)
    s += sh(circ(300, 530, 18), "#F2C230", sw=3, hatch=False) + sh(circ(345, 528, 16), "#B85C3A", sw=3, hatch=False)
    s += sh(circ(730, 530, 18), "#F2C230", sw=3, hatch=False) + sh(circ(775, 528, 16), "#B85C3A", sw=3, hatch=False)
    s += sh("M600,60 Q600,10 670,10 L930,10 Q1000,10 1000,70 Q1000,130 930,130 L820,130 L790,190 L780,130 L670,130 Q600,130 600,70Z", "#FFFFFF", sw=4, hatch=False)
    s += T(800, 88, "¡qué bonita estuvo!", 42)
    return s + heart(540, 200, .9)

def build():
    TT = lambda txt, top=150, fs=78: f'<div style="position:absolute;top:{top}px;left:80px;right:80px;text-align:center;font:700 {fs}px/1.12 Gae;color:{INK}">{txt}</div>'
    S = [page(1080, 1350, "#FBF8F2", FONTS + paper() + TT("La Navidad<br>en pareja<br>también es…", 120, 112)
              + svg(esc_portada(), 480, 690) + '<div style="position:absolute;top:1190px;left:0;right:0;text-align:center;font:400 40px Pat;opacity:.7">desliza →</div>')]
    frases = [("…armar el árbol juntos<br>y dejar que el otro<br>ponga la estrella.", esc_estrella, 70, 500, 700),
              ("…repartir el 24 entre<br>las dos familias y sentirse<br>en casa en las dos.", esc_casas, 68, 500, 700),
              ("…bailar mal en la sala<br>y que a nadie le importe.", esc_baile),
              ("…buscarse a las doce<br>entre todo el mundo<br>para el primer abrazo.", esc_doce, 70, 500, 700),
              ("…comer recalentado el 25<br>y decir: «qué bonita estuvo».", esc_recalentado, 66)]
    for i, it in enumerate(frases, 2):
        f, e, fs, y, h = (list(it) + [70, 420, 760][len(it)-2:])[:5]
        S.append(page(1080, 1350, "#FBF8F2", FONTS + paper() + TT(f, 170, fs) + svg(e(), y, h)
                      + f'<div style="position:absolute;top:60px;right:70px;font:400 36px Pat;opacity:.6">{i}/7</div>'))
    S.append(page(1080, 1350, "#D9622B", FONTS + TT('<span style="color:#FFF6EA">El mejor regalo<br>de este año<br>no venía en caja:<br>era tenernos.</span>', 140, 86)
             + '<div style="position:absolute;top:690px;left:80px;right:80px;text-align:center;font:400 58px/1.25 Pat;color:#FFE9C7">Envíaselo a tu persona 🎄💛<br>¿Cuántas de las 5 hicieron este año?<br>Responde con un número.</div>'
             + '<div style="position:absolute;top:1080px;left:0;right:0;text-align:center;font:700 44px Gae;color:#FFF6EA">Sigue a @telomandoasi · una nueva cada día</div><style>.brand{color:#FFF6EA}.brand b{color:#FFD84D}</style>'))
    return S

if __name__ == "__main__":
    S = build()
    d = os.path.join(HERE, "carrusel"); os.makedirs(d, exist_ok=True)
    asyncio.run(stills(S, [f"{d}/lamina_{i+1}.jpg" for i in range(len(S))]))
    print(len(S))
