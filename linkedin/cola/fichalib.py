"""Plantilla común para fichas animadas de 18 s (estilo Bitácora).
Uso: from fichalib import ficha; ficha(num, tag, h1, sub, card_who, card_html, head, rows, note, leccion, prompt, js)
js debe definir window.draw(t) y usar el canvas #c (866x420). Las filas de la tabla tienen id r0..r2.
"""
import asyncio, subprocess, sys, os
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/bitacora")
from playwright.async_api import async_playwright
from gen import BASE
import music, numpy as np

COMMON_JS = r'''
const c=document.getElementById('c'),x=c.getContext('2d');
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
const fmt=(v,d)=>v.toFixed(d).replace('.',',');
function rr(X,Y,W,H,r,f,s){x.beginPath();x.roundRect(X,Y,W,H,r);x.fillStyle=f;x.fill();if(s){x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke()}}
function T(s,X,Y,f,col,al){x.font=f;x.fillStyle=col||'#1E1E1E';x.textAlign=al||'center';x.fillText(s,X,Y);x.textAlign='center'}
function phase(tt){const t=Math.min(tt,13.19);const k=Math.min(3,Math.floor(t/3.3));return [k,(t-k*3.3)/3.3,t]}
function rowsOn(k,tt,map){for(let i=0;i<3;i++){const e=document.getElementById('r'+i);if(e)e.className=(map[k]===i)?'on':''}}
'''

def ficha(num, tag, h1, sub, card_who, card_html, head, rows, note, leccion, prompt, js, still=9.0, h1size=44):
    out = os.path.dirname(os.path.abspath(__file__)) + f"/ficha{num}"
    os.makedirs(out, exist_ok=True)
    trs = "".join(f'<tr id="r{i}">' + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for i, r in enumerate(rows))
    ths = "".join(f"<td>{h}</td>" for h in head)
    body = f'''<div class="num" style="font-size:40px">Ficha #{num}</div><span class="tag">FICHA DE CAMPO · {tag}</span>
<h1 style="font-size:{h1size}px;margin-top:16px">{h1}</h1>
<div style="font-family:Kalam;font-size:26px;margin-top:4px">{sub}</div>
<div style="position:relative;margin-top:10px;border:5px solid #FF6B2C;border-radius:14px;background:#FFFDF7;padding:6px">
<canvas id="c" width="866" height="420" style="display:block"></canvas></div>
<div class="card" style="margin-top:12px;padding:12px 22px"><div class="who">{card_who}</div>
<p style="font-size:24px;line-height:1.3">{card_html}</p></div>
<table style="width:100%;border-collapse:collapse;margin-top:12px;font-family:Kalam;font-size:23px;text-align:center;background:#FFFDF7">
<tr style="background:#1E1E1E;color:#FFE14D;font-family:Marker;font-size:19px">{ths}</tr>{trs}</table>
<style>table td{{border:3px solid #FF6B2C;padding:0}} tr.on td{{background:#FFE14D;font-weight:700}}</style>
<div style="font-family:Kalam;font-size:16px;margin-top:4px;color:#666">{note}</div>
<div style="font-family:Kalam;font-size:24px;margin-top:8px;line-height:1.25"><b style="color:#FF6B2C">Lección:</b> {leccion}</div>
<div class="card" style="margin-top:8px;padding:8px 22px;border-color:#2F6DB5"><div class="who">PROMPT IA (ChatGPT · Copilot · Gemini)</div>
<p style="font-size:22px;line-height:1.25">"{prompt}"</p></div>
<div style="position:absolute;left:0;right:0;bottom:-36px;display:flex;justify-content:space-between;font-family:Kalam;font-weight:700;font-size:27px"><span>Samuel Sánchez · <span style="color:#FF6B2C">IA con Samuel</span></span><span>Guárdala para el taller 📌</span></div>'''
    JS = "<script>" + COMMON_JS + js + "</script>"
    static = [float(a) for a in sys.argv[1:]] or None
    asyncio.run(_render(num, out, body, JS, static, still))

async def _render(num, out, body, JS, static, still, D=18.0, FPS=30):
    html = f"/home/claude/bitacora/ficha{num}.html"
    open(html, "w").write(BASE.replace("BODY", body).replace("height:1350px", "height:1440px").replace("</body>", JS + "</body>"))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1440})
        await pg.goto("file://" + html); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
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
    SR = music.SR; s = np.zeros(int(D*SR))
    for k in (3.3, 6.6, 9.9):
        cl = music.clank(); i = int(k*SR); s[i:i+len(cl)] += cl[:len(s)-i]
    music.write(out+"/m.wav", music.mix(D, "corporate", sfx=s))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",tmp,"-i",out+"/m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out+"/video_linkedin.mp4"], check=True)
    for f in (tmp, out+"/m.wav"): os.remove(f)
