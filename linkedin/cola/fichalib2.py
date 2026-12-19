"""Fichas de campo con los ESTILOS DE MARCA aprobados por Samuel (2026-12-19).
Misma firma que fichalib.ficha + estilo:
  ficha(num, tag, h1, sub, card_who, card_html, head, rows, note, leccion, prompt, js, still=9.0, h1size=44, estilo='A', out=None)
  estilo 'A' = Plano técnico -> Realidad + Industrial (equipos, planta, gas, energía)
  estilo 'B' = HUD de ingeniería + Metrología futurista (instrumentos, calibración)
El js de cada ficha es el mismo de fichalib (canvas #c de 866x420, window.draw(t)).
Cierra con el SONIDO ANCLA (3 notas + golpe grave)."""
import asyncio, subprocess, sys, os
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
from playwright.async_api import async_playwright
import music, numpy as np
import fichalib as F

FONTS = "/home/claude/bitacora/node_modules/@fontsource"
FF = "".join(f"@font-face{{font-family:{n};font-weight:{w};src:url({FONTS}/{d}/files/{d}-latin-{w}-normal.woff2)}}"
             for n, d, w in [("Raj","rajdhani",500),("Raj","rajdhani",600),("Raj","rajdhani",700),("Mono","jetbrains-mono",500),("Mono","jetbrains-mono",700),("Inter","inter",500),("Inter","inter",600),("Inter","inter",700),("Kalam","kalam",400),("Kalam","kalam",700),("Marker","permanent-marker",400)])

CSS = {
'A': """body{background:linear-gradient(#15181C,#2A3038);color:#F2F4F6}
 .haz{position:absolute;left:0;right:0;top:0;height:14px;background:repeating-linear-gradient(135deg,#FF9F1C 0 22px,#111 22px 44px)}
 .tag{border:2px solid #FF9F1C;color:#FF9F1C}.num{color:#fff}.hl{color:#FF9F1C}.sub{color:#A9B3BE}
 .scr{border:4px solid #FF9F1C;border-radius:10px;background:#FFFDF7}
 .card{background:#232930;border-left:7px solid #FF9F1C}.who{color:#FF9F1C}
 table td{border:2px solid #3A424C;color:#F2F4F6}.thd{background:#FF9F1C;color:#111}tr.on td{background:#FFD166!important;color:#111}
 .lec b{color:#FF9F1C}.prm{border-left-color:#FFD166}.prm .who{color:#FFD166}
 #bp{position:absolute;inset:0;background-image:linear-gradient(rgba(220,235,255,.35) 1px,transparent 1px),linear-gradient(90deg,rgba(220,235,255,.35) 1px,transparent 1px);background-size:30px 30px;pointer-events:none}""",
'B': """body{background:#020A0C;color:#E6FFF8;background-image:linear-gradient(rgba(0,255,198,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(0,255,198,.06) 1px,transparent 1px);background-size:40px 40px}
 .tag{border:2px solid #00FFC6;color:#00FFC6;font-family:Mono}.num{color:#00FFC6;text-shadow:0 0 14px #00FFC6}.hl{color:#00FFC6;text-shadow:0 0 16px #00FFC6}.sub{color:#7FC7B5}
 .scr{border:2px solid #00FFC6;border-radius:4px;background:#FFFDF7;box-shadow:0 0 24px rgba(0,255,198,.45)}
 .scr:before,.scr:after{content:'';position:absolute;width:40px;height:40px;border:4px solid #00FFC6}
 .scr:before{left:-14px;top:-14px;border-right:0;border-bottom:0}.scr:after{right:-14px;bottom:-14px;border-left:0;border-top:0}
 .card{background:rgba(0,40,34,.55);border:1px solid #00FFC6}.who{color:#00FFC6;font-family:Mono}
 table td{border:1px solid #1E6B5C;color:#E6FFF8;font-family:Mono!important;font-size:22px;padding:3px 0}.thd{background:#00FFC6;color:#001}tr.on td{background:rgba(0,255,198,.28)!important}
 .lec b{color:#00FFC6}.prm{border-color:#00B3FF}.prm .who{color:#00B3FF}
 #scan{position:absolute;inset:0;background:repeating-linear-gradient(rgba(0,0,0,.18) 0 2px,transparent 2px 4px);pointer-events:none}"""}

PAGE = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>FONTFACES
*{box-sizing:border-box;margin:0}body{width:1080px;height:1440px;position:relative;overflow:hidden;padding:46px 60px 0;font-family:Raj}
.top{display:flex;justify-content:space-between;align-items:center}.tag{font:700 22px Raj;letter-spacing:3px;padding:6px 18px;border-radius:30px}
.num{font:700 40px Raj}h1{font:700 HSIZEpx/1.05 Raj;margin-top:14px}.sub{font:500 27px Raj;margin-top:6px}
.scr{position:relative;margin-top:14px;padding:6px}canvas{display:block}
.card{margin-top:14px;padding:12px 22px;border-radius:10px}.who{font:700 19px Raj;letter-spacing:2px}.card p{font:500 28px/1.28 Raj;margin-top:4px}.card b[style]{color:#111}
table{width:100%;border-collapse:collapse;margin-top:14px;font:600 27px Raj;text-align:center}.thd td{font:700 20px Raj;letter-spacing:1px}
.note{font:500 18px Raj;margin-top:4px;opacity:.7}.lec{font:500 28px/1.25 Raj;margin-top:12px;padding:0 6px;border-radius:8px}
.prm{border-left:7px solid}.prm{margin-top:12px}.prm p{font:500 23px/1.3 Mono}
.foot{position:absolute;left:60px;right:60px;bottom:22px;display:flex;justify-content:space-between;font:700 27px Raj}
STYLECSS</style></head><body>BODY</body></html>"""

ANCHOR_AT = 17.0
def anchor(D):
    SR = music.SR; s = np.zeros(int(D*SR))
    for k in (3.3, 6.6, 9.9):
        cl = music.clank(); i = int(k*SR); s[i:i+len(cl)] += cl[:len(s)-i]
    for n, dt in [(76,0),(81,.16),(88,.32)]:
        p = music.pluck(music.nf(n),1.0); i = int((ANCHOR_AT+dt)*SR); p = p[:len(s)-i]; s[i:i+len(p)] += .5*p
    h = music._sub(55,.9); k = music.kick(); h[:len(k)] += .6*k; i = int((ANCHOR_AT+.48)*SR); h = h[:len(s)-i]; s[i:i+len(h)] += h
    return s

def ficha(num, tag, h1, sub, card_who, card_html, head, rows, note, leccion, prompt, js, still=9.0, h1size=44, estilo='A', out=None):
    out = out or os.path.dirname(os.path.abspath(__file__)) + f"/ficha{num}_{estilo}"
    os.makedirs(out, exist_ok=True)
    trs = "".join(f'<tr id="r{i}">' + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for i, r in enumerate(rows))
    ths = "".join(f"<td>{h}</td>" for h in head)
    extra = '<div class="haz"></div>' if estilo == 'A' else '<div id="scan"></div>'
    body = f'''{extra}<div class="top"><span class="tag">FICHA DE CAMPO · {tag}</span><span class="num">Ficha #{num}</span></div>
<h1>{h1}</h1><div class="sub">{sub}</div>
<div class="scr" id="scr"><canvas id="c" width="866" height="420"></canvas>{'<div id="bp"></div>' if estilo=='A' else ''}</div>
<div id="tcard" class="card"><div class="who">{card_who}</div><p>{card_html}</p></div>
<table id="ttab"><tr class="thd">{ths}</tr>{trs}</table><div class="note">{note}</div>
<div id="tlec" class="lec"><b>Lección:</b> {leccion}</div>
<div id="tprm" class="card prm"><div class="who">PROMPT IA (ChatGPT · Copilot · Gemini · Claude)</div><p>"{prompt}"</p></div>
<div class="foot"><span>Samuel Sánchez · <span class="hl">IA con Samuel</span></span><span id="tsave" style="display:inline-block">Guárdala para el taller</span></div>'''
    cj = F.COMMON_JS.replace("font-family:Marker;font-size:34px", "font-family:Raj;font-weight:700;font-size:34px").replace("'#FFF6C7'", "'rgba(255,209,102,.18)'")
    style_js = {
     'A': "function sty(t){const f=Math.max(0,Math.min(1,(t-1.2)/1.3));const cv=document.getElementById('c');cv.style.filter=f<1?`invert(${1-f}) sepia(${1-f}) saturate(${1+5*(1-f)}) hue-rotate(${175*(1-f)}deg) brightness(${1-.15*(1-f)})`:'none';document.getElementById('bp').style.opacity=1-f;const a=[11,59,140],b=[255,253,247];document.getElementById('scr').style.background='rgb('+a.map((v,i)=>Math.round(v+(b[i]-v)*f)).join(',')+')';}",
     'B': "function sty(t){const f=Math.max(0,Math.min(1,t/1.2));document.getElementById('c').style.filter=f<1?`blur(${6*(1-f)}px)`:'none';}"}[estilo]
    JS = "<script>" + cj + js + "\n" + style_js + "\nconst _d=window.draw;window.draw=function(t){_d(t);tour(t);sty(t)};</script>"
    html = PAGE.replace("FONTFACES", FF).replace("HSIZE", str(int(h1size*1.3))).replace("STYLECSS", CSS[estilo]).replace("BODY", body).replace("</body>", JS + "</body>")
    static = [float(a) for a in sys.argv[1:]] or None
    asyncio.run(_render(num, out, html, static, still))

async def _render(num, out, html, static, still, D=18.0, FPS=30):
    hp = out + "/ficha.html"; open(hp, "w").write(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1440})
        await pg.goto("file://" + hp)
        await pg.evaluate("Promise.all(['700 20px Raj','500 20px Raj','600 20px Raj','500 20px Mono','700 20px Mono','700 20px Inter','500 20px Inter','600 20px Inter','400 20px Kalam','700 20px Kalam','400 20px Marker'].map(f=>document.fonts.load(f)))"); await pg.wait_for_timeout(500)
        await pg.evaluate("""(()=>{const sel=['.card p','table','.lec','.prm p','.sub'];for(let k=0;k<10;k++){const b=document.getElementById('tprm').getBoundingClientRect().bottom;if(b<=1325)break;
          sel.forEach(q=>document.querySelectorAll(q).forEach(e=>{const f=parseFloat(getComputedStyle(e).fontSize);e.style.fontSize=(f-1)+'px'}))}})()""")
        if static is not None:
            for s in static:
                await pg.evaluate(f"draw({s})"); await pg.screenshot(path=f"{out}/frame_{s}.jpg", type="jpeg", quality=90)
            await b.close(); return
        tmp = out + "/v_tmp.mp4"
        ff = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",tmp], stdin=subprocess.PIPE)
        for f in range(int(D*FPS)):
            await pg.evaluate(f"draw({f/FPS})"); ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
        await pg.evaluate(f"draw({still})"); await pg.screenshot(path=out+"/imagen_linkedin.jpg", type="jpeg", quality=92)
        await b.close(); ff.stdin.close(); ff.wait()
    music.write(out+"/m.wav", music.mix(D, os.environ.get("MUSIC") or music.style_for(int(num)), sfx=anchor(D)))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",tmp,"-i",out+"/m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out+"/video_linkedin.mp4"], check=True)
    for f in (tmp, out+"/m.wav"): os.remove(f)
    flag = out + "/con_logo.txt"
    if os.path.exists(flag): os.remove(flag)
    if os.path.exists(hp): os.remove(hp)
    subprocess.run([sys.executable, "/home/claude/carrusel-ia/plantillas/marca/poner_logo.py", out], check=True)

def rehacer(py_path, estilo, out):
    """Re-renderiza una ficha existente (fichaN.py hecho con fichalib) en el estilo nuevo, sin tocar la original."""
    import types
    shim = types.ModuleType("fichalib")
    shim.ficha = lambda *a, **k: ficha(*a, **{**k, "estilo": estilo, "out": out})
    sys.modules["fichalib"] = shim
    src = open(py_path).read()
    exec(compile(src, py_path, "exec"), {"__name__": "__main__"})
    sys.modules["fichalib"] = F
