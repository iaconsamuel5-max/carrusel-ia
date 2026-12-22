"""Carrusel de pareja 2026-12-22 · estilo A (crayón) · "Estar con la persona correcta también es…".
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

def T(x, y, txt, fs=46, c=INK):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Gae" font-weight="700" font-size="{fs}" fill="{c}">{txt}</text>'

def esc_portada():  # los dos de pie, de la mano, con un corazón arriba
    s = sh("M120,640 L960,640 L960,740 L120,740 Z", "#4C8C6A")
    s += torso(430, 380, 240, 300, EL["shirt"]) + torso(650, 400, 230, 280, ELLA["shirt"])
    s += head(430, 300, EL, "el") + head(650, 320, ELLA, "ella")
    s += line("M500,560 Q540,590 580,560", 14, "#B97A52")
    return s + heart(540, 130, 1.4) + heart(380, 150, .6) + heart(720, 120, .7)

def esc_dia():  # ella cuenta algo, él escucha con atención (sin celular)
    s = torso(360, 430, 250, 300, EL["shirt"]) + torso(720, 430, 240, 300, ELLA["shirt"])
    s += head(360, 350, EL, "el", eyes="open") + head(720, 350, ELLA, "ella", eyes="open", mouth="laugh")
    s += sh("M520,90 Q520,30 600,30 L920,30 Q990,30 990,95 Q990,160 920,160 L760,160 L720,220 L725,160 L600,160 Q520,160 520,95Z", "#FFFFFF", sw=4, hatch=False)
    s += T(755, 112, "…y el bus otra vez", 42)
    s += sh("M110,140 Q110,90 170,90 L330,90 Q390,90 390,140 Q390,190 330,190 L300,190 L330,240 L270,190 L170,190 Q110,190 110,140Z", "#FFF3A8", sw=4, hatch=False)
    s += T(250, 157, "¿y luego?", 46)
    return s

def esc_pijama():  # en el sofá, en pijama de rayas y despeinados, con crispetas
    s = sh("M120,560 L960,560 L960,720 L120,720 Z", "#8A5A3C") + sh("M150,380 L930,380 L930,580 L150,580 Z", "#A66B45")
    s += torso(420, 410, 230, 260, "#7FB7E0") + torso(660, 420, 220, 250, "#F2A0B0")
    for x0 in (330, 370, 410, 450, 490): s += line(f"M{x0},{450} L{x0},{650}", 4, "#FFFFFF")
    for x0 in (580, 620, 660, 700, 740): s += line(f"M{x0},{460} L{x0},{650}", 4, "#FFFFFF")
    s += head(420, 340, EL, "el", mouth="laugh") + head(660, 350, ELLA, "ella", mouth="laugh")
    s += line("M395,270 l-10,-40 M420,265 l0,-44 M445,270 l12,-38", 6)  # pelos parados
    s += line("M630,282 l-16,-36 M690,282 l18,-34", 6)
    s += sh("M480,520 L600,520 L585,620 L495,620 Z", "#E2574C") + line("M515,520 L505,620 M545,520 L545,620 M575,520 L585,620", 4, "#FFFFFF")
    for x, y in ((500, 505), (530, 495), (560, 500), (585, 510), (545, 480)): s += sh(circ(x, y, 16), "#FFF6D8", sw=3, hatch=False)
    return s + heart(540, 170, 1.1)

def esc_noches():  # de noche, bravitos pero se dicen "que descanses"
    s = sh("M0,0 L1080,0 L1080,560 L0,560 Z", "#2E4A8A") + sh("M890,60 A60,60 0 1,0 950,160 A48,48 0 1,1 890,60 Z", "#FFD84D", hatch=False)
    for x, y in ((140, 90), (300, 60), (620, 80), (760, 200), (220, 230)): s += line(f"M{x-10},{y} l20,0 M{x},{y-10} l0,20", 5, "#FFF6EA")
    s += sh("M120,600 L960,600 L960,740 L120,740 Z", "#8A5A3C")
    s += torso(360, 450, 230, 280, EL["shirt"]) + torso(720, 450, 220, 280, ELLA["shirt"])
    s += head(360, 380, EL, "el") + head(720, 380, ELLA, "ella")
    s += sh("M410,190 Q410,140 470,140 L690,140 Q750,140 750,190 Q750,240 690,240 L600,240 L560,290 L560,240 L470,240 Q410,240 410,190Z", "#FFFFFF", sw=4, hatch=False)
    s += T(580, 205, "que descanses", 44)
    return s + heart(800, 300, .7)

def esc_sueno():  # ella muestra su cuaderno de planes; él celebra con los brazos arriba
    s = torso(360, 430, 250, 300, EL["shirt"]) + torso(720, 430, 240, 300, ELLA["shirt"])
    s += line("M260,520 L200,330", 16, "#B97A52") + line("M460,520 L520,330", 16, "#B97A52")
    s += head(360, 350, EL, "el", eyes="open", mouth="laugh") + head(720, 350, ELLA, "ella")
    s += f'<g transform="rotate(-6 720 160)">' + sh("M590,60 L850,60 L850,250 L590,250 Z", "#FFF3A8", sw=4, hatch=False)
    s += T(720, 120, "mi sueño:", 40) + line("M620,160 L820,160 M620,205 L780,205", 5) + "</g>"
    s += line("M150,290 l-30,-20 M175,250 l-10,-34 M545,250 l10,-34 M570,290 l30,-20", 6)
    return s + heart(880, 300, .8)

def esc_celular():  # un celular que vibra y en la pantalla un corazón: llegó su mensaje
    s = sh("M380,60 L700,60 Q740,60 740,100 L740,660 Q740,700 700,700 L380,700 Q340,700 340,660 L340,100 Q340,60 380,60Z", "#2A1F1A", hatch=False)
    s += sh("M370,120 L710,120 L710,620 L370,620 Z", "#FFF6EA", sw=3, hatch=False)
    s += sh("M395,170 L685,170 L685,330 L395,330 Z", "#FFFFFF", sw=4, hatch=False)
    s += T(540, 230, "Mi persona", 46) + T(540, 295, "¿ya saliste?", 42)
    s += heart(540, 470, 2.2)
    s += line("M290,200 q-30,40 0,80 M250,170 q-40,70 0,140 M790,200 q30,40 0,80 M830,170 q40,70 0,140", 6)
    return s

def build():
    TT = lambda txt, top=150, fs=78: f'<div style="position:absolute;top:{top}px;left:80px;right:80px;text-align:center;font:700 {fs}px/1.12 Gae;color:{INK}">{txt}</div>'
    S = [page(1080, 1350, "#FBF8F2", FONTS + paper() + TT("Estar con la<br>persona correcta<br>también es…", 120, 104)
              + svg(esc_portada(), 480, 690) + '<div style="position:absolute;top:1190px;left:0;right:0;text-align:center;font:400 40px Pat;opacity:.7">desliza →</div>')]
    frases = [("…que tu día le interese,<br>aunque haya sido aburrido.", esc_dia),
              ("…andar en pijama y despeinados<br>y sentirse igual de bonitos.", esc_pijama, 62),
              ("…estar bravos un rato<br>y aun así decirse<br>«que descanses».", esc_noches, 70, 500, 700),
              ("…que tus sueños le emocionen<br>como si fueran de los dos.", esc_sueno),
              ("…sentir paz, no nervios,<br>cuando te llega su mensaje.", esc_celular)]
    for i, it in enumerate(frases, 2):
        f, e, fs, y, h = (list(it) + [70, 420, 760][len(it)-2:])[:5]
        S.append(page(1080, 1350, "#FBF8F2", FONTS + paper() + TT(f, 170, fs) + svg(e(), y, h)
                      + f'<div style="position:absolute;top:60px;right:70px;font:400 36px Pat;opacity:.6">{i}/7</div>'))
    S.append(page(1080, 1350, "#D9622B", FONTS + TT('<span style="color:#FFF6EA">No tiene que<br>ser perfecto.<br>Tiene que<br>ser tranquilo.</span>', 150, 88)
             + '<div style="position:absolute;top:690px;left:80px;right:80px;text-align:center;font:400 58px/1.25 Pat;color:#FFE9C7">Envíaselo a tu persona correcta 💛<br>¿Cuántas de las 5 tienen ustedes?<br>Responde con un número.</div>'
             + '<div style="position:absolute;top:1080px;left:0;right:0;text-align:center;font:700 44px Gae;color:#FFF6EA">Sigue a @telomandoasi · una nueva cada día</div><style>.brand{color:#FFF6EA}.brand b{color:#FFD84D}</style>'))
    return S

if __name__ == "__main__":
    S = build()
    d = os.path.join(HERE, "carrusel"); os.makedirs(d, exist_ok=True)
    asyncio.run(stills(S, [f"{d}/lamina_{i+1}.jpg" for i in range(len(S))]))
    print(len(S))
