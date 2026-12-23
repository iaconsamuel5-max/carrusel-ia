"""Carrusel de pareja 2026-12-23 · estilo B (lápiz) · "5 planes en pareja para esta Navidad (y ninguno cuesta plata)".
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

def bombillos(y0, x0=60, x1=1020, red_every=3):
    """guirnalda de lucecitas colgando en curva"""
    s = line(f"M{x0},{y0} Q{(x0+x1)/2},{y0+90} {x1},{y0}", 4)
    n = 11
    for k in range(n):
        t = (k + .5) / n
        x = (1-t)**2*x0 + 2*(1-t)*t*(x0+x1)/2 + t**2*x1
        y = (1-t)**2*y0 + 2*(1-t)*t*(y0+90) + t**2*y0
        c = RED if k % red_every == 0 else "#FFFFFF"
        s += sh(f"M{x-10},{y+6} Q{x},{y+44} {x+10},{y+6} Z", c, sw=3, hatch=False)
    return s

def esc_portada():  # pareja sentada en un muro, cobija en los hombros, lucecitas arriba
    s = bombillos(60)
    s += sh("M140,600 L940,600 L940,720 L140,720 Z", "#8A5A3C")
    s += torso(400, 400, 240, 260, EL["shirt"]) + torso(680, 400, 230, 260, ELLA["shirt"])
    s += sh("M270,470 Q540,380 810,470 L830,600 L250,600 Z", "#FFFFFF")  # cobija compartida
    s += head(400, 320, EL, "el") + head(680, 320, ELLA, "ella")
    return s + heart(540, 230, .9)

def esc_alumbrado():  # caminando de la mano bajo las lucecitas
    s = bombillos(40) + bombillos(150, 120, 960, 4)
    s += sh("M0,640 L1080,640 L1080,760 L0,760 Z", "#666666")
    s += torso(420, 420, 200, 230, EL["shirt"]) + torso(640, 420, 190, 230, ELLA["shirt"])
    s += line("M420,650 L400,720 M440,650 L460,720 M630,650 L610,720 M650,650 L670,720", 8)
    s += head(420, 350, EL, "el", eyes="open") + head(640, 350, ELLA, "ella", eyes="open", mouth="laugh")
    s += line("M505,520 Q530,545 555,520", 10)  # manos agarradas
    s += sh(circ(530, 530, 14), RED, sw=3, hatch=False)
    return s

def esc_olla():  # estufa con olla humeante; ella prueba con la cuchara, él mira
    s = sh("M380,520 L700,520 L700,700 L380,700 Z", "#FFFFFF")  # estufa
    s += line("M420,540 L470,540 M610,540 L660,540", 6)
    s += sh("M430,400 L650,400 L630,520 L450,520 Z", "#A66B45")  # olla
    s += line("M410,410 L430,410 M650,410 L670,410", 8)
    s += line("M480,380 q-20,-40 0,-80 M540,370 q20,-40 0,-90 M600,380 q-20,-40 0,-80", 5)
    s += torso(230, 400, 200, 300, EL["shirt"]) + head(230, 320, EL, "el", eyes="open")
    s += torso(850, 400, 200, 300, ELLA["shirt"]) + head(850, 320, ELLA, "ella")
    s += line("M780,470 Q720,440 680,380", 8)  # cuchara
    s += sh(circ(676, 372, 14), "#FFFFFF", sw=3, hatch=False)
    s += T(200, 150, "¿Y eso qué es?", 44) + T(880, 150, "¡receta de la casa!", 44)
    return s + heart(540, 210, .7)

def esc_atardecer():  # de espaldas en la terraza, sol bajando entre montañas, dos tintos
    s = sh(circ(540, 380, 120), RED, hatch=False)
    s += sh("M0,470 L220,300 L420,440 L620,280 L860,450 L1080,330 L1080,520 L0,520 Z", "#8A5A3C")
    s += sh("M0,520 L1080,520 L1080,560 L0,560 Z", "#FFFFFF")  # baranda
    s += line("M100,560 L100,760 M300,560 L300,760 M780,560 L780,760 M980,560 L980,760", 6)
    s += torso(450, 560, 200, 200, EL["shirt"]) + head(450, 490, EL, "el", back=True)
    s += torso(640, 560, 190, 200, ELLA["shirt"]) + head(640, 490, ELLA, "ella", back=True)
    for x in (230, 860):
        s += sh(f"M{x-30},480 L{x+30},480 L{x+24},540 L{x-24},540 Z", "#FFFFFF", sw=4, hatch=False)
        s += line(f"M{x-8},470 q-10,-20 0,-40 M{x+10},470 q10,-20 0,-40", 4)
    return s

def esc_fotos():  # mirando el celular, ella se ríe, burbuja con una foto vieja
    s = torso(400, 430, 240, 300, EL["shirt"]) + torso(680, 430, 230, 300, ELLA["shirt"])
    s += head(400, 350, EL, "el", eyes="open", mouth="laugh") + head(680, 350, ELLA, "ella", mouth="laugh")
    s += sh("M500,470 L580,470 L580,600 L500,600 Z", "#FFFFFF", sw=4, hatch=False)  # celular
    s += sh("M300,40 L780,40 L780,220 L300,220 Z", "#FFFFFF", sw=4, hatch=False)
    s += line("M520,220 L540,280", 4)
    s += sh("M320,60 L760,60 L760,200 L320,200 Z", "#FFFFFF", sw=3, hatch=False)  # foto vieja
    s += head(470, 125, EL, "el", eyes="open", mouth="laugh", r=34) + head(610, 125, ELLA, "ella", eyes="open", r=34)
    s += T(700, 190, "2016", 30)
    s += T(880, 300, "¡jajaja!", 48)
    return s

def esc_peli():  # sofá con cobija, crispetas, tele encendida
    s = sh("M760,150 L1040,150 L1040,330 L760,330 Z", "#FFFFFF") + line("M900,330 L900,380 M850,380 L950,380", 6)
    s += sh("M820,200 L980,200 L980,290 L820,290 Z", "#FFFFFF", sw=3, hatch=False)
    s += sh("M80,420 L700,420 L700,660 L80,660 Z", "#8A5A3C")  # sofá
    s += head(270, 360, EL, "el") + head(470, 360, ELLA, "ella")
    s += sh("M140,420 Q390,380 640,420 L660,620 L120,620 Z", "#FFFFFF")  # cobija
    s += sh("M330,470 L420,470 L405,560 L345,560 Z", RED, sw=4, hatch=False)  # balde de crispetas
    for x, y in ((345, 462), (370, 450), (398, 462), (360, 440), (385, 438)):
        s += sh(circ(x, y, 14), "#FFFFFF", sw=3, hatch=False)
    return s + heart(370, 250, .7)

def lamina(i, titulo, cuerpo, esc, n=7):
    return page(1080, 1350, "#FFFFFF", FONTS + cp.paper("#FFFFFF")
        + f'<div style="position:absolute;top:110px;left:70px;right:70px;text-align:center;color:{INK}">'
        + f'<div style="font:700 88px/1 Gae">{i}. {titulo}</div>'
        + f'<div style="margin-top:44px;padding:0 20px;font:400 54px/1.18 Pat">{cuerpo}</div></div>'
        + svg(esc(), 520, 710) + f'<div style="position:absolute;top:40px;right:60px;font:400 34px Pat;opacity:.6">{i+1}/{n}</div>')

def build():
    cp.GRAY = True
    S = [page(1080, 1350, "#FFFFFF", FONTS + cp.paper("#FFFFFF")
        + '<div style="position:absolute;top:100px;left:60px;right:60px;text-align:center;font:700 96px/1.02 Gae;text-transform:uppercase">5 planes en pareja para esta Navidad</div>'
        + '<div style="position:absolute;top:470px;left:0;right:0;text-align:center;font:400 62px Pat">(y ninguno cuesta plata)</div>'
        + '<div style="position:absolute;top:1190px;right:90px;font:400 44px Pat;opacity:.75">desliza →</div>'
        + svg(esc_portada(), 560, 640))]
    items = [("Salir a ver el alumbrado", "A pie, de la mano y sin afán. Parando en cada lucecita para la foto.", esc_alumbrado),
             ("Cocinar con lo que haya", "Lo que esté en la nevera. Lo que salga se llama «receta de la casa».", esc_olla),
             ("Ver el atardecer", "Dos tintos, la terraza y el sol bajando. No hacer nada también es un plan.", esc_atardecer),
             ("Ver fotos viejas", "Las de hace años, en el celular. Reírse de cómo estaban y de todo lo que han vivido.", esc_fotos),
             ("Película con cobija", "Crispetas hechas en olla, la luz apagada y una sola cobija para los dos.", esc_peli)]
    for i, (t, b, e) in enumerate(items, 1):
        S.append(lamina(i, t, b, e))
    S.append(page(1080, 1350, "#FFFFFF", FONTS + cp.paper("#FFFFFF")
        + '<div style="position:absolute;top:130px;left:60px;right:60px;text-align:center;font:700 104px Gae;text-transform:uppercase">¿Cuál hacen primero?</div>'
        + '<div style="position:absolute;top:400px;left:90px;right:90px;text-align:center;font:400 58px/1.2 Pat">Responde con el número en los comentarios.<br><b style="font-family:Gae;font-size:68px">Envíaselo</b> a quien quieres invitar.</div>'
        + svg(heart(540, 380, 4, RED), 640, 520)
        + '<div style="position:absolute;top:1170px;left:0;right:0;text-align:center;font:700 44px Gae">Sigue a @telomandoasi · uno nuevo cada día</div>'))
    cp.GRAY = False
    return S

if __name__ == "__main__":
    S = build()
    d = os.path.join(HERE, "carrusel"); os.makedirs(d, exist_ok=True)
    asyncio.run(stills(S, [f"{d}/lamina_{i+1}.jpg" for i in range(len(S))]))
    print(len(S))
