"""Muestras de la serie 'Frases para mandar' (4 estilos). Frases y dibujos 100 % originales."""
import asyncio, os
from playwright.async_api import async_playwright
from base import F
from personajes import persona

W, H = 1080, 1920
FONTS = f"""
@font-face{{font-family:Fr;src:url({F}/fraunces/files/fraunces-latin-900-normal.woff2);font-weight:900}}
@font-face{{font-family:Fr;src:url({F}/fraunces/files/fraunces-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Cav;src:url({F}/caveat/files/caveat-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Nu;src:url({F}/nunito/files/nunito-latin-900-normal.woff2);font-weight:900}}
body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}}
"""
def page(body, css=""):
    return f"<html><head><style>{FONTS}{css}</style></head><body>{body}</body></html>"

# 1) Dibujito tierno + frase
heart = lambda x, y, s, r=0: f'<path transform="translate({x},{y}) rotate({r}) scale({s})" d="M0,10 C-14,-6 -30,4 -18,20 L0,36 L18,20 C30,4 14,-6 0,10Z" fill="#E2574C"/>'
e1 = page(f'''
<div style="position:absolute;inset:0;background:#FBF6EE"></div>
<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">
 <g stroke="#2A1F1A" stroke-width="7" fill="#fff" stroke-linecap="round">
  <path d="M330,1000 Q300,760 430,700 Q540,660 560,780 Q575,900 520,1000"/>
  <path d="M750,1000 Q790,760 650,700 Q545,665 525,780 Q510,900 560,1000"/>
  <circle cx="455" cy="690" r="120"/><circle cx="625" cy="690" r="120"/>
  <path d="M410,690 Q425,672 440,690" fill="none"/><path d="M470,690 Q485,672 500,690" fill="none"/>
  <path d="M590,680 L615,692 L590,704" fill="none"/><path d="M670,680 L645,692 L670,704" fill="none"/>
  <path d="M440,735 Q455,748 470,735" fill="none"/><path d="M615,735 Q630,748 645,735" fill="none"/>
  <path d="M520,860 Q560,900 600,850" fill="none"/>
 </g>
 <ellipse cx="400" cy="725" rx="22" ry="12" fill="#E2574C" opacity=".35"/>
 <ellipse cx="690" cy="725" rx="22" ry="12" fill="#E2574C" opacity=".35"/>
 {heart(540,520,1.6)}{heart(300,600,1,-20)}{heart(780,600,1,18)}{heart(270,820,.8,-10)}{heart(820,850,.9,12)}
 <path d="M220,1010 L860,1010" stroke="#2A1F1A" stroke-width="5" stroke-linecap="round" opacity=".25"/>
</svg>
<div style="position:absolute;left:110px;right:110px;top:1080px;text-align:center;font:700 92px/1.15 Cav;color:#2A1F1A">
No necesito que el día sea perfecto.<br>Me basta con saber que me piensas.</div>
<div style="position:absolute;left:0;right:0;top:1560px;text-align:center;font:700 54px Cav;color:#2A1F1A;opacity:.75">te lo mando así ♥</div>''')

# 2) Frase motivacional sobre escena nocturna con lluvia
rain = "".join(f'<line x1="{(i*137)%1100}" y1="{(i*251)%1920}" x2="{(i*137)%1100-14}" y2="{(i*251)%1920+70}" stroke="#cfe3ff" stroke-width="2" opacity="{.15+(i%5)*.07}"/>' for i in range(170))
e2 = page(f'''
<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">
 <defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070d"/><stop offset=".55" stop-color="#16202e"/><stop offset="1" stop-color="#0b0f16"/></linearGradient>
  <radialGradient id="glow"><stop offset="0" stop-color="#ffe9b0" stop-opacity=".9"/><stop offset="1" stop-color="#ffe9b0" stop-opacity="0"/></radialGradient>
  <linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2230"/><stop offset="1" stop-color="#2b3444"/></linearGradient>
 </defs>
 <rect width="{W}" height="{H}" fill="url(#sky)"/>
 <path d="M0,1180 L1080,1180 L1080,1920 L0,1920Z" fill="url(#road)"/>
 <path d="M500,1180 L580,1180 L900,1920 L180,1920Z" fill="#ffe9b0" opacity=".08"/>
 <g fill="#0a0d13"><rect x="140" y="760" width="12" height="430"/><rect x="900" y="820" width="10" height="370"/>
  <path d="M0,1180 L0,1000 L80,980 L120,1060 L240,1040 L260,1180Z"/><path d="M1080,1180 L1080,980 L960,1000 L930,1080 L820,1070 L810,1180Z"/></g>
 <circle cx="160" cy="760" r="160" fill="url(#glow)"/><circle cx="905" cy="820" r="120" fill="url(#glow)"/>
 <circle cx="160" cy="760" r="14" fill="#fff6d8"/><circle cx="905" cy="820" r="11" fill="#fff6d8"/>
 <ellipse cx="160" cy="1500" rx="40" ry="260" fill="#ffe9b0" opacity=".12"/><ellipse cx="905" cy="1450" rx="30" ry="200" fill="#ffe9b0" opacity=".1"/>
 <g fill="#06080c" transform="translate(540,1330)">
  <circle cx="0" cy="-200" r="34"/><path d="M-48,-160 Q0,-175 48,-160 L58,-20 L30,-20 L24,110 L6,110 L0,-10 L-6,110 L-24,110 L-30,-20 L-58,-20Z"/>
 </g>
 <ellipse cx="540" cy="1450" rx="70" ry="10" fill="#000" opacity=".5"/>
 {rain}
</svg>
<div style="position:absolute;left:90px;right:90px;top:330px;text-align:center;font:900 82px/1.12 Nu;color:#FFD84A;
 text-shadow:0 5px 0 #000,0 0 30px rgba(0,0,0,.8);-webkit-text-stroke:3px #1b1400">
Lo que hoy te pesa,<br>mañana va a ser la historia de cómo saliste adelante.</div>
<div style="position:absolute;left:0;right:0;top:880px;text-align:center;font:900 64px Nu;color:#FFD84A;text-shadow:0 4px 0 #000;-webkit-text-stroke:2px #1b1400">
Atte: tu yo del futuro.</div>''')

# 3) Página de libro
e3 = page('''
<svg width="1080" height="1920" style="position:absolute;left:0;top:0">
 <defs><filter id="paper"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="4"/>
  <feColorMatrix values="0 0 0 0 .55  0 0 0 0 .47  0 0 0 0 .38  0 0 0 .10 0"/></filter>
  <linearGradient id="fold" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".35"/><stop offset=".08" stop-color="#000" stop-opacity="0"/></linearGradient>
  <radialGradient id="vig" cx=".55" cy=".45" r=".8"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient></defs>
 <rect width="1080" height="1920" fill="#E9DDC9"/>
 <rect width="1080" height="1920" filter="url(#paper)"/>
 <rect width="1080" height="1920" fill="url(#fold)"/>
 <rect width="1080" height="1920" fill="url(#vig)"/>
</svg>
<div style="position:absolute;left:150px;right:120px;top:560px;font:400 60px/1.55 Fr;color:#2f2721;text-align:left;letter-spacing:.5px">
"Hay personas que no llegan a arreglarte la vida. Llegan a recordarte que sí sabías reír, y con eso ya hicieron bastante."</div>
<div style="position:absolute;left:0;right:0;top:1180px;text-align:center;font:400 40px Fr;color:#5b4d42;opacity:.85">— @telomandoasi</div>
<div style="position:absolute;left:0;right:0;top:1780px;text-align:center;font:400 34px Fr;color:#5b4d42;opacity:.6">47</div>''')

# 4) Ilustración romántica + frase
ella = persona("ella", 540, 760, "#F2C29B", "#3B2418", "#C0392B", "mujer", 1.9)
import re
ella = re.sub(r'<path d="M-98,-5 Q-104,-118[^>]*/>', '', ella, count=1)
curls = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3B2418" stroke="#2A1F1A" stroke-width="6"/>' for x,y,r in
  [(-92,-40,44),(92,-40,44),(-104,20,40),(104,20,40),(-98,78,36),(98,78,36),(-70,-96,46),(70,-96,46),(0,-112,50)])
ella = ella.replace('<g id="ella_head">', '<g id="ella_head">'+curls, 1)
bow = '<g transform="translate(540,760) scale(1.9)"><path d="M40,-120 l50,-30 l0,60 z M40,-120 l-10,-40 l40,10 z" fill="#E2574C" stroke="#2A1F1A" stroke-width="6" stroke-linejoin="round"/><circle cx="40" cy="-120" r="12" fill="#E2574C" stroke="#2A1F1A" stroke-width="6"/></g>'
ella += bow
e4 = page(f'''
<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">
 <defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1208"/><stop offset=".45" stop-color="#b2461c"/><stop offset="1" stop-color="#1a0b05"/></linearGradient>
 <radialGradient id="sun" cx=".5" cy=".38" r=".45"><stop offset="0" stop-color="#ffd38a" stop-opacity=".8"/><stop offset="1" stop-color="#ffd38a" stop-opacity="0"/></radialGradient></defs>
 <rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#sun)"/>
 {"".join(f'<circle cx="{(i*173)%1080}" cy="{200+(i*97)%900}" r="{6+(i%4)*5}" fill="#ffcf7a" opacity="{.12+(i%3)*.08}"/>' for i in range(40))}
 {ella}
 <path d="M720,520 l14,-30 m10,40 l30,-14 m-30,44 l30,6" stroke="#ffe3a8" stroke-width="6" stroke-linecap="round"/>
 <rect x="0" y="1280" width="{W}" height="640" fill="#120704" opacity=".55"/>
</svg>
<div style="position:absolute;left:80px;right:80px;top:1320px;text-align:center;font:900 78px/1.12 Fr;color:#fff;text-shadow:0 4px 14px #000">
Ella no es perfecta.<br>Es de verdad.</div>
<div style="position:absolute;left:60px;right:60px;top:1530px;text-align:center;font:900 70px/1.12 Fr;color:#FF5A4E;text-shadow:0 4px 14px #000">
Y eso, hoy en día,<br>vale más que todo.</div>''')

async def main():
    os.makedirs("muestras_reflexivas", exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        for i, h in enumerate([e1, e2, e3, e4], 1):
            open("tmp.html", "w").write(h)
            await pg.goto("file://" + os.path.abspath("tmp.html")); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"muestras_reflexivas/estilo{i}.jpg", type="jpeg", quality=90)
        await b.close()
asyncio.run(main())
