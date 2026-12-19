"""Carruseles de pareja para "Te lo mando así" (Instagram, 1080x1350).
3 estilos (referencias que mandó Samuel 2026-12-19, sin copiar textos ni dibujos):
  A = crayón de colores (frases que se leen como una historia)
  B = lápiz con lista numerada (consejo práctico)
  C = cuadrícula ilustrada de planes (lista para guardar)
Uso: python carruseles_pareja.py [A|B|C ...]  -> carpeta muestras_carruseles/<estilo>/lamina_N.jpg
"""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from base import page
from render import stills

F = "file://" + HERE + "/node_modules/@fontsource"
FONTS = f"""<style>
@font-face{{font-family:Gae;src:url({F}/gaegu/files/gaegu-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Pat;src:url({F}/patrick-hand/files/patrick-hand-latin-400-normal.woff2)}}
</style>"""
INK = "#2A1F1A"
ELLA = dict(skin="#E3B48E", hair="#6B3B22", shirt="#D9622B")
EL = dict(skin="#B97A52", hair="#2A1F1A", shirt="#4C8C6A")

def defs(gray=False):
    hatch = "#00000055" if not gray else "#00000040"
    return f"""<defs>
<filter id="wob"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="6"/></filter>
<filter id="cray"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7" result="d"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="2" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 -2.4 1.55" result="m"/><feComposite in="d" in2="m" operator="in"/></filter>
<pattern id="hat" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="14" stroke="{hatch}" stroke-width="3"/></pattern>
</defs>"""

GRAY = False
def col(c):
    if not GRAY or c in ("#E2574C", "#D93636"): return c
    return "#FFFFFF"

def sh(d, fill, sw=5, hatch=True):
    """forma con relleno de crayón + rayado + contorno tembloroso"""
    f = col(fill)
    out = f'<path d="{d}" fill="{f}" filter="url(#wob)"/>'
    out += f'<path d="{d}" fill="#FFFFFF" opacity=".28" filter="url(#cray)"/>'  # grano de crayón
    if hatch: out += f'<path d="{d}" fill="url(#hat)" opacity="{0.5 if GRAY else 0.3}" filter="url(#cray)"/>'
    return out + f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" filter="url(#wob)"/>'

def line(d, sw=5, c=INK):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" filter="url(#wob)"/>'

def circ(cx, cy, r): return f"M{cx-r},{cy} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0"

def head(cx, cy, p, kind, eyes="closed", mouth="smile", r=62, back=False):
    s = ""
    if kind == "ella":
        s += sh(f"M{cx-r-14},{cy+10} Q{cx-r-20},{cy-r-30} {cx},{cy-r-18} Q{cx+r+20},{cy-r-30} {cx+r+14},{cy+10} L{cx+r+22},{cy+r+70} Q{cx},{cy+r+90} {cx-r-22},{cy+r+70} Z", p["hair"])
    if back:  # de espaldas: solo pelo
        if kind == "el": s += sh(circ(cx, cy, r), p["hair"])
        return s
    s += sh(circ(cx, cy, r), p["skin"], hatch=False)
    if kind == "el":
        s += sh(f"M{cx-r},{cy-8} Q{cx-r-6},{cy-r-14} {cx},{cy-r-10} Q{cx+r+8},{cy-r-14} {cx+r},{cy-8} Q{cx+r-16},{cy-r+18} {cx+10},{cy-r+26} L{cx-6},{cy-r+10} L{cx-20},{cy-r+28} Q{cx-r+10},{cy-r+20} {cx-r},{cy-8}Z", p["hair"])
    else:
        s += sh(f"M{cx-r+2},{cy-6} Q{cx-r+4},{cy-r-6} {cx},{cy-r-4} Q{cx+r},{cy-r} {cx+r-2},{cy-14} Q{cx+16},{cy-r+20} {cx-22},{cy-r+26} Q{cx-r+12},{cy-26} {cx-r+2},{cy-6}Z", p["hair"])
    ex = 22
    if eyes == "closed":
        s += line(f"M{cx-ex-12},{cy+6} q12,10 24,0") + line(f"M{cx+ex-12},{cy+6} q12,10 24,0")
    else:
        s += f'<circle cx="{cx-ex}" cy="{cy+4}" r="7" fill="{INK}"/><circle cx="{cx+ex}" cy="{cy+4}" r="7" fill="{INK}"/>'
    if not GRAY:
        s += f'<ellipse cx="{cx-ex-10}" cy="{cy+24}" rx="12" ry="7" fill="#E2574C" opacity=".35"/><ellipse cx="{cx+ex+10}" cy="{cy+24}" rx="12" ry="7" fill="#E2574C" opacity=".35"/>'
    if mouth == "laugh":
        s += sh(f"M{cx-18},{cy+28} Q{cx},{cy+60} {cx+18},{cy+28} Z", "#B23A3A", sw=4, hatch=False)
    else:
        s += line(f"M{cx-14},{cy+32} q14,12 28,0", 4)
    return s

def torso(cx, top, w, h, color):
    return sh(f"M{cx-w/2},{top+h} Q{cx-w/2},{top+20} {cx},{top} Q{cx+w/2},{top+20} {cx+w/2},{top+h} Z", color)

def heart(x, y, s=1, c="#E2574C"):
    return f'<g transform="translate({x},{y}) scale({s})">' + sh("M0,18 C-40,-14 -22,-46 0,-26 C22,-46 40,-14 0,18Z", c, sw=4, hatch=False) + "</g>"

# ---------------- escenas (svg 1080 x 760) ----------------
def esc_sofa():
    s = sh("M120,560 L960,560 L960,720 L120,720 Z", "#8A5A3C") + sh("M150,380 L930,380 L930,580 L150,580 Z", "#A66B45")
    s += torso(440, 400, 230, 260, EL["shirt"]) + torso(640, 420, 210, 240, ELLA["shirt"])
    s += head(440, 330, EL, "el") + head(610, 360, ELLA, "ella")
    s += sh("M230,520 Q540,430 860,520 L880,700 L210,700 Z", "#F2C230")
    return s + heart(540, 210, 1.3)

def esc_ventana():
    s = sh("M260,60 L820,60 L820,520 L260,520 Z", "#2E4A8A") + sh(circ(660, 170, 55), "#FFD84D", hatch=False)
    s += line("M540,60 L540,520", 8) + line("M260,300 L820,300", 8)
    s += sh("M140,600 L940,600 L940,740 L140,740 Z", "#4C8C6A")
    s += torso(450, 470, 220, 230, EL["shirt"]) + torso(630, 480, 210, 220, ELLA["shirt"])
    s += head(450, 410, EL, "el", back=True) + head(630, 420, ELLA, "ella", back=True)
    return s

def esc_plato():
    s = sh("M160,520 L920,520 L920,600 L160,600 Z", "#A66B45")
    s += sh("M290,470 Q540,560 790,470 Q760,430 540,430 Q320,430 290,470Z", "#F4EDE4")
    s += sh(circ(540, 400, 120), "#F2C98A") + line("M470,350 L610,450", 4) + line("M470,450 L610,350", 4)
    s += sh("M640,190 L860,190 L860,320 L640,320 Z", "#FFF3A8", sw=4)
    s += f'<text x="750" y="270" text-anchor="middle" font-family="Gae" font-weight="700" font-size="46" fill="{INK}">para ti</text>'
    return s + heart(820, 160, .9)

def esc_abrazo():
    s = torso(470, 380, 260, 360, EL["shirt"]) + torso(600, 400, 240, 340, ELLA["shirt"])
    s += head(470, 300, EL, "el") + head(600, 330, ELLA, "ella")
    s += line("M380,520 Q520,600 690,500", 14, "#B97A52") + line("M700,520 Q560,610 400,510", 14, "#E3B48E")
    return s + heart(330, 170) + heart(760, 150, .8)

def esc_risa():
    s = torso(380, 430, 250, 300, EL["shirt"]) + torso(700, 430, 240, 300, ELLA["shirt"])
    s += head(380, 350, EL, "el", mouth="laugh") + head(700, 350, ELLA, "ella", mouth="laugh")
    s += f'<text x="540" y="190" text-anchor="middle" font-family="Gae" font-weight="700" font-size="70" fill="{col("#E2574C") if not GRAY else INK}">¡jajaja!</text>'
    return s + line("M250,190 l-40,-30 M250,230 l-50,0 M830,190 l40,-30 M830,230 l50,0", 6)

def esc_tazas():
    s = sh("M140,560 L940,560 L940,640 L140,640 Z", "#A66B45")
    for x, c in ((400, "#4C8C6A"), (680, "#D9622B")):
        s += sh(f"M{x-90},{380} L{x+90},{380} L{x+70},{560} L{x-70},{560} Z", c) + line(f"M{x+88},{420} q60,10 40,70 q-10,30 -50,30", 8)
    s += line("M400,340 q-30,-60 10,-120 q30,-50 -10,-100", 6) + line("M680,340 q30,-60 -10,-120 q-30,-50 10,-100", 6)
    return s + heart(540, 150, 1.4)

def esc_flor():
    s = torso(380, 430, 250, 300, EL["shirt"]) + torso(720, 430, 240, 300, ELLA["shirt"])
    s += head(380, 350, EL, "el", eyes="open") + head(720, 350, ELLA, "ella")
    s += line("M450,520 Q520,500 570,470", 14, "#B97A52") + line("M575,470 L585,380", 6, "#4C8C6A")
    s += sh(circ(585, 360, 24), "#E2574C", hatch=False) + sh(circ(560, 340, 16), "#E2574C", hatch=False) + sh(circ(610, 340, 16), "#E2574C", hatch=False)
    return s + heart(720, 180, .9)

def esc_charla():
    s = esc_tazas_small = ""
    s += torso(360, 430, 250, 300, EL["shirt"]) + torso(720, 430, 240, 300, ELLA["shirt"])
    s += head(360, 350, EL, "el", eyes="open") + head(720, 350, ELLA, "ella", eyes="open")
    s += sh("M560,120 Q560,60 650,60 L900,60 Q980,60 980,130 Q980,200 900,200 L700,200 L640,250 L660,200 Q560,200 560,130Z", "#FFFFFF", sw=4, hatch=False)
    s += f'<text x="770" y="150" text-anchor="middle" font-family="Gae" font-weight="700" font-size="44" fill="{INK}">¿y cómo te fue?</text>'
    return s

def svg(inner, y=470, h=760):
    return f'<svg viewBox="0 0 1080 {h}" style="position:absolute;left:0;top:{y}px;width:1080px;height:{h}px">{defs(GRAY)}{inner}</svg>'

def paper(bg="#FBF8F2"):
    return f'<div style="position:absolute;inset:0;background:{bg};background-image:radial-gradient(#00000008 1px,transparent 1px);background-size:6px 6px"></div>'

# ---------------- A: crayón ----------------
def estilo_A():
    T = lambda txt, top=150, fs=78: f'<div style="position:absolute;top:{top}px;left:80px;right:80px;text-align:center;font:700 {fs}px/1.12 Gae;color:{INK}">{txt}</div>'
    S = []
    S.append(page(1080, 1350, "#FBF8F2", FONTS + paper() + T("Intimidad<br>también es…", 150, 112) + svg(esc_sofa(), 440) + '<div style="position:absolute;top:1200px;left:0;right:0;text-align:center;font:400 40px Pat;opacity:.7">desliza →</div>'))
    frases = [("…quedarse callados un rato<br>y que no incomode.", esc_ventana),
              ("…que te guarde el último pedazo<br>sin que tú se lo pidas.", esc_plato),
              ("…llegar los dos cansados<br>y abrazarse sin decir nada.", esc_abrazo),
              ("…reírse de la misma bobada<br>por tercera vez en el día.", esc_risa),
              ("…saber cómo le gusta el café<br>sin tener que preguntar.", esc_tazas)]
    for i, (f, e) in enumerate(frases, 2):
        S.append(page(1080, 1350, "#FBF8F2", FONTS + paper() + T(f, 170, 70) + svg(e(), 450) + f'<div style="position:absolute;top:60px;right:70px;font:400 36px Pat;opacity:.6">{i}/7</div>'))
    S.append(page(1080, 1350, "#D9622B", FONTS + T('<span style="color:#FFF6EA">No es lo que se ve.<br>Es lo que se siente<br>cuando no hay nadie mirando.</span>', 260, 80)
             + '<div style="position:absolute;top:760px;left:80px;right:80px;text-align:center;font:400 58px/1.2 Pat;color:#FFE9C7">Envíaselo a quien te da esa paz 💛<br>¿Cuál de todas es la de ustedes?</div>'
             + '<div style="position:absolute;top:1080px;left:0;right:0;text-align:center;font:700 44px Gae;color:#FFF6EA">Sigue a @telomandoasi · una nueva cada día</div><style>.brand{color:#FFF6EA}.brand b{color:#FFD84D}</style>'))
    return S

# ---------------- B: lápiz + lista numerada ----------------
def estilo_B():
    global GRAY; GRAY = True
    TT = lambda n, t, b: (f'<div style="position:absolute;top:120px;left:70px;right:70px;text-align:center;font:700 92px/1 Gae;color:{INK}">{n}. {t}</div>'
                          f'<div style="position:absolute;top:{330 if len(t)<16 else 420}px;left:90px;right:90px;text-align:center;font:400 54px/1.18 Pat;color:{INK}">{b}</div>')
    S = []
    S.append(page(1080, 1350, "#FFFFFF", FONTS + paper("#FFFFFF") + '<div style="position:absolute;top:120px;left:60px;right:60px;text-align:center;font:700 104px/1.02 Gae;text-transform:uppercase">5 cosas que salvan una relación</div><div style="position:absolute;top:470px;left:0;right:0;text-align:center;font:400 62px Pat">(y ninguna cuesta plata)</div><div style="position:absolute;top:560px;right:110px;font:400 50px Pat">desliza →</div>' + svg(esc_abrazo(), 560, 700)))
    items = [("Preguntar de verdad", "«¿Cómo te fue?» y escuchar la respuesta completa, sin el celular en la mano.", esc_charla),
             ("Perdón sin «pero»", "Un perdón con «pero» es una defensa disfrazada. Dilo completo y ya.", esc_flor),
             ("Celebrar lo pequeño", "El ascenso no llega todos los días. Lo bueno de hoy, sí.", esc_risa),
             ("Discutir el problema", "No a la persona. Se pelea contra lo que pasó, no contra quien amas.", esc_tazas),
             ("Seguir soñando juntos", "Las parejas que hacen planes tienen algo que las espera.", esc_ventana)]
    for i, (t, b, e) in enumerate(items, 1):
        S.append(page(1080, 1350, "#FFFFFF", FONTS + paper("#FFFFFF") + TT(i, t, b) + svg(e(), 560, 700) + f'<div style="position:absolute;top:40px;right:60px;font:400 34px Pat;opacity:.6">{i+1}/7</div>'))
    S.append(page(1080, 1350, "#FFFFFF", FONTS + paper("#FFFFFF") + '<div style="position:absolute;top:130px;left:60px;right:60px;text-align:center;font:700 110px Gae;text-transform:uppercase">¿Cuál les falta?</div><div style="position:absolute;top:320px;left:90px;right:90px;text-align:center;font:400 60px/1.2 Pat">Escríbelo con un número en los comentarios.<br><b style="font-family:Gae;font-size:70px">Compártelo</b> con quien lo tiene que leer.</div>' + svg(heart(540, 300, 4, "#E2574C") , 560, 700) + '<div style="position:absolute;top:1160px;left:0;right:0;text-align:center;font:700 44px Gae">Sigue a @telomandoasi</div>'))
    GRAY = False
    return S

# ---------------- C: cuadrícula de planes ----------------
def icon(k):
    I = {
     "parque": sh("M150,170 L150,90", "#8A5A3C") + sh(circ(150, 80, 55), "#4C8C6A") + sh(circ(70, 50, 28), "#FFD84D", hatch=False) + line("M30,175 L270,175", 5),
     "olla": sh("M70,90 L230,90 L220,175 L80,175 Z", "#E2574C") + sh("M55,78 L245,78 L245,98 L55,98 Z", "#F2C230") + line("M120,60 q-15,-25 0,-45 M170,60 q15,-25 0,-45", 5),
     "tele": sh("M50,40 L250,40 L250,160 L50,160 Z", "#2E4A8A") + line("M120,175 L180,175 M150,160 L150,175", 6) + f'<text x="150" y="115" text-anchor="middle" font-size="44">🍿</text>',
     "rompe": sh("M70,60 L130,60 Q130,30 155,30 Q180,30 180,60 L240,60 L240,170 L70,170 Z", "#7FB7E0"),
     "picnic": sh("M40,120 L260,120 L280,180 L20,180 Z", "#E2574C") + sh("M110,70 L190,70 L180,125 L120,125 Z", "#C99A5B") + line("M120,72 Q150,30 180,72", 6),
     "lista": sh("M80,30 L220,30 L220,180 L80,180 Z", "#FFF3A8") + line("M105,70 L195,70 M105,105 L195,105 M105,140 L170,140", 5) + heart(230, 40, .7),
     "baile": f'<text x="80" y="110" font-size="90" font-family="Gae" fill="{INK}">♪</text><text x="170" y="150" font-size="90" font-family="Gae" fill="#E2574C">♫</text>' + line("M60,175 Q150,145 240,175", 5),
     "atardecer": sh("M30,175 L270,175 L270,120 L30,120 Z", "#2E4A8A") + sh("M80,120 A70,70 0 0,1 220,120 Z", "#F28C28", hatch=False) + line("M150,30 L150,10 M80,55 L66,40 M220,55 L234,40", 5)}
    return f'<svg viewBox="0 0 300 200" style="width:300px;height:200px">{defs()}{I[k]}</svg>'

def estilo_C():
    S = []
    S.append(page(1080, 1350, "#FFF4E3", FONTS + paper("#FFF4E3") + '<div style="position:absolute;top:120px;left:60px;right:60px;text-align:center;font:900 96px/1.04 Fr">8 planes de pareja para un <span style="color:#E2574C">domingo sin plata</span></div><div style="position:absolute;top:520px;left:0;right:0;text-align:center;font:700 60px Gae">guárdalo para este fin de semana</div>' + svg(esc_sofa(), 520, 700)))
    P = [("parque", "Caminar al parque con tinto en termo"), ("olla", "Cocinar juntos lo que haya en la nevera"),
         ("tele", "Maratón de su serie, con crispetas hechas en casa"), ("rompe", "Armar un rompecabezas sin mirar el celular"),
         ("picnic", "Picnic en la sala, con sábana en el piso"), ("lista", "Escribir la lista de sueños del próximo año"),
         ("baile", "Bailar en la cocina la canción de ustedes"), ("atardecer", "Ver el atardecer desde la terraza o la ventana")]
    for pg in range(2):
        cells = ""
        for j in range(4):
            n = pg*4+j; k, t = P[n]
            cells += f'<div style="background:#FFFDF8;border:4px solid {INK};border-radius:28px;padding:18px;display:flex;flex-direction:column;align-items:center;box-shadow:6px 6px 0 #00000014"><div style="align-self:flex-start;font:900 70px Fr;color:#E2574C;line-height:1">{n+1}.</div><div style="transform:scale(1.2);margin:26px 0 30px">{icon(k)}</div><div style="font:700 44px/1.05 Gae;text-align:center">{t}</div></div>'
        S.append(page(1080, 1350, "#FFF4E3", FONTS + paper("#FFF4E3") + f'<div style="position:absolute;top:56px;left:0;right:0;text-align:center;font:900 56px Fr">Domingo sin plata, <span style="color:#E2574C">plan con amor</span></div><div style="position:absolute;top:160px;left:50px;right:50px;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:510px;gap:28px">{cells}</div><div style="position:absolute;bottom:100px;right:60px;font:400 34px Pat;opacity:.6">{pg+2}/4</div>'))
    S.append(page(1080, 1350, "#4C8C6A", FONTS + '<div style="position:absolute;top:220px;left:80px;right:80px;text-align:center;font:900 100px/1.05 Fr;color:#FFF6EA">¿Cuál hacen este domingo?</div><div style="position:absolute;top:620px;left:90px;right:90px;text-align:center;font:700 64px/1.15 Gae;color:#FFE9C7">Responde con el número 👇<br>y envíaselo a tu persona favorita</div><div style="position:absolute;top:1060px;left:0;right:0;text-align:center;font:700 46px Gae;color:#FFF6EA">Sigue a @telomandoasi</div><style>.brand{color:#FFF6EA}.brand b{color:#FFD84D}</style>'))
    return S

if __name__ == "__main__":
    pedir = sys.argv[1:] or ["A", "B", "C"]
    for k in pedir:
        S = {"A": estilo_A, "B": estilo_B, "C": estilo_C}[k]()
        d = os.path.join(HERE, "muestras_carruseles", k); os.makedirs(d, exist_ok=True)
        asyncio.run(stills(S, [f"{d}/lamina_{i+1}.jpg" for i in range(len(S))]))
        print(k, len(S))
