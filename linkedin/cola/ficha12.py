import asyncio, subprocess, sys, os
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/bitacora")
from playwright.async_api import async_playwright
from gen import BASE
import music, numpy as np
OUT = os.path.dirname(os.path.abspath(__file__)) + "/ficha12"
os.makedirs(OUT, exist_ok=True)
D, FPS = 13.2, 30
rows = "".join(f'<tr id="r{i}"><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for i, (a, b, c) in enumerate([
    ("Sensor de temperatura +1 °C", "−0,34 %", "≈ 600.000 m³"),
    ("Transmisor de presión +0,1 bar", "+0,50 %", "≈ 876.000 m³"),
    ("No corregir el factor Z", "−3,4 %", "≈ 6 millones de m³")]))
body = f'''<div class="num" style="font-size:40px">Ficha #12</div><span class="tag">FICHA DE CAMPO · MEDICIÓN DE GAS</span>
<h1 style="font-size:44px;margin-top:16px">1 °C de error <span class="hl">que se factura</span></h1>
<div style="font-family:Kalam;font-size:27px;margin-top:4px">El medidor cuenta m³ a condiciones de línea; se cobra a condiciones base.</div>
<div style="position:relative;margin-top:10px;border:5px solid #FF6B2C;border-radius:14px;background:#FFFDF7;padding:6px">
<canvas id="c" width="866" height="400" style="display:block"></canvas></div>
<div class="card" style="margin-top:12px;padding:12px 22px"><div class="who">CORRECCIÓN DE VOLUMEN · lo hace el computador de flujo</div>
<p style="font-size:29px;font-family:Inter;font-weight:700;line-height:1.3">V<sub>base</sub> = V<sub>línea</sub> × (P ÷ P<sub>b</sub>) × (T<sub>b</sub> ÷ T) × (Z<sub>b</sub> ÷ Z)</p>
<p style="font-size:23px">20 bar abs y 20 °C → base 1,01325 bar y 15 °C (metano, Z = 0,964): <b style="background:#FFE14D;padding:0 8px">1 m³ de línea = 20,09 m³ base</b></p></div>
<table style="width:100%;border-collapse:collapse;margin-top:12px;font-family:Kalam;font-size:24px;text-align:center;background:#FFFDF7">
<tr style="background:#1E1E1E;color:#FFE14D;font-family:Marker;font-size:20px"><td>Error en la medición</td><td>Volumen facturado</td><td>Al año (20.000 m³/h base)</td></tr>{rows}</table>
<style>table td{{border:3px solid #FF6B2C;padding:0}} tr.on td{{background:#FFE14D;font-weight:700}}</style>
<div style="font-family:Kalam;font-size:16px;margin-top:4px;color:#666">Supuestos: metano a 20 bar absolutos y 20 °C, operación 8.760 h/año. Las condiciones base reales son las del contrato o la regulación que aplique.</div>
<div style="font-family:Kalam;font-size:24px;margin-top:8px;line-height:1.25"><b style="color:#FF6B2C">Lección:</b> en una estación de medición, el sensor más barato puede ser el que más plata mueve. Verifica temperatura y presión contra patrones trazables en cada calibración y revisa que el computador use la composición y el método de Z correctos.</div>
<div class="card" style="margin-top:8px;padding:8px 22px;border-color:#2F6DB5"><div class="who">PROMPT IA (ChatGPT · Copilot · Gemini)</div>
<p style="font-size:22px;line-height:1.25">"Mi estación mide [m³/h] a [bar abs] y [°C]. Si el sensor de temperatura tiene un error de [°C] y el de presión de [bar], ¿cuánto volumen base se factura de más o de menos al año?"</p></div>
<div style="position:absolute;left:0;right:0;bottom:-36px;display:flex;justify-content:space-between;font-family:Kalam;font-weight:700;font-size:27px"><span>Samuel Sánchez · <span style="color:#FF6B2C">IA con Samuel</span></span><span>Guárdala para el taller 📌</span></div>'''
JS = r'''<script>
const c=document.getElementById('c'),x=c.getContext('2d');
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
const fmt=(v,d)=>v.toFixed(d).replace('.',',');
function rr(X,Y,W,H,r,f,s){x.beginPath();x.roundRect(X,Y,W,H,r);x.fillStyle=f;x.fill();if(s){x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke()}}
const C=[{t:20,p:20,z:true,e:0,n:'medición correcta'},{t:21,p:20,z:true,e:-0.34,n:'sensor T marca +1 °C'},{t:20,p:20.1,z:true,e:0.50,n:'transmisor P marca +0,1 bar'},{t:20,p:20,z:false,e:-3.44,n:'computador sin factor Z'}];
let ang=0,lt=0;
window.draw=function(t){
 const k=Math.min(3,Math.floor(t/3.3)),u=t-k*3.3,s=C[k];ang+=(t-lt)*12;lt=t;
 x.clearRect(0,0,866,392);x.textAlign='center';
 // tuberia y medidor
 x.lineWidth=40;x.strokeStyle='#1E1E1E';x.beginPath();x.moveTo(10,300);x.lineTo(430,300);x.stroke();x.lineWidth=30;x.strokeStyle='#D6DBE1';x.stroke();
 for(let i=0;i<14;i++){const px=((i*31+t*90)%420)+10;x.fillStyle='#E67E22';x.beginPath();x.arc(px,300,4,0,7);x.fill()}
 rr(170,262,90,76,10,'#7FA7D9',1);x.save();x.translate(215,300);x.rotate(ang);x.strokeStyle='#1E1E1E';x.lineWidth=4;for(let i=0;i<6;i++){x.rotate(Math.PI/3);x.beginPath();x.moveTo(0,0);x.lineTo(24,0);x.stroke()}x.restore();
 x.fillStyle='#1E1E1E';x.font='700 17px Kalam';x.fillText('medidor (turbina)',215,365);
 // sensores
 const badT=k==1,badP=k==2;
 x.strokeStyle='#1E1E1E';x.lineWidth=4;x.beginPath();x.moveTo(320,282);x.lineTo(320,230);x.moveTo(380,282);x.lineTo(380,230);x.stroke();
 rr(272,170,96,60,8,badT?'#FBE3E1':'#FFFDF7',1);x.fillStyle=badT?'#E63946':'#1E1E1E';x.font='700 20px Inter';x.fillText(fmt(s.t,1)+' °C',320,206);x.font='700 14px Kalam';x.fillText('TT',320,224);
 rr(345,110,110,60,8,badP?'#FBE3E1':'#FFFDF7',1);x.fillStyle=badP?'#E63946':'#1E1E1E';x.font='700 20px Inter';x.fillText(fmt(s.p,1),400,140);x.font='700 14px Kalam';x.fillText('PT · bar abs',400,160);
 x.strokeStyle='#1E1E1E';x.lineWidth=4;x.beginPath();x.moveTo(380,230);x.lineTo(380,170);x.stroke();
 // cables al computador
 x.setLineDash([6,6]);x.strokeStyle='#555';x.lineWidth=3;x.beginPath();x.moveTo(358,200);x.lineTo(470,200);x.moveTo(438,140);x.lineTo(470,140);x.moveTo(260,300);x.lineTo(470,300);x.stroke();x.setLineDash([]);
 // computador de flujo
 rr(470,40,370,300,14,'#2B2B2B',1);x.fillStyle='#FFE14D';x.font='700 18px Inter';x.fillText('COMPUTADOR DE FLUJO',655,72);
 x.fillStyle=k==3?'#FF8A80':'#7CFC9A';x.font='600 17px Inter';x.fillText(k==3?'Z = 1 (no corrige) ✗':'Z = 0,964 ✓',655,104);
 const base=20000,fac=1+s.e/100,shown=base*fac;
 x.fillStyle='#ddd';x.font='600 15px Inter';x.fillText('volumen base facturado',655,150);
 x.fillStyle=s.e==0?'#7CFC9A':'#FF8A80';x.font='700 40px Inter';x.fillText(Math.round(shown).toLocaleString('es-CO')+' m³/h',655,195);
 x.fillStyle='#ddd';x.font='600 15px Inter';x.fillText('real: 20.000 m³/h',655,222);
 const yr=Math.abs(base*8760*s.e/100);
 rr(500,240,310,80,10,s.e==0?'#2E9E5B':'#E63946',1);x.fillStyle='#fff';x.font='700 26px Inter';
 x.fillText(s.e==0?'0 m³ de error':(s.e>0?'+':'−')+fmt(Math.abs(s.e),2)+' %',655,272);x.font='700 17px Inter';
 x.fillText(s.e==0?'todo cuadra':(s.e>0?'se cobran ':'se dejan de cobrar ')+(yr>1e6?fmt(yr/1e6,1)+' millones m³/año':Math.round(yr/1000)+' mil m³/año'),655,302);
 rr(14,14,440,44,10,'#FFFDF7',1);x.fillStyle=k?'#E63946':'#2E9E5B';x.font='700 24px Kalam';x.fillText((k?'Caso: ':'')+s.n,234,44);
 for(let i=0;i<3;i++)document.getElementById('r'+i).className=i==k-1?'on':'';
};</script>'''

async def main(static=None):
    html = "/home/claude/bitacora/ficha12.html"
    open(html, "w").write(BASE.replace("BODY", body).replace("height:1350px", "height:1440px").replace("</body>", JS + "</body>"))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1440})
        await pg.goto("file://" + html); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
        if static is not None:
            for s in static:
                await pg.evaluate(f"draw({s})"); await pg.screenshot(path=f"{OUT}/frame_{s}.jpg", type="jpeg", quality=90)
            await b.close(); return
        ff = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",OUT+"/v.mp4"], stdin=subprocess.PIPE)
        for f in range(int(D*FPS)):
            await pg.evaluate(f"draw({f/FPS})"); ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
        await pg.evaluate("draw(5.0)"); await pg.screenshot(path=OUT+"/imagen_linkedin.jpg", type="jpeg", quality=92)
        await b.close(); ff.stdin.close(); ff.wait()
    SR = music.SR; s = np.zeros(int(D*SR))
    for k in (3.3, 6.6, 9.9):
        cl = music.clank(); i = int(k*SR); s[i:i+len(cl)] += cl[:len(s)-i]
    music.write(OUT+"/m.wav", music.mix(D, "corporate", sfx=s))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",OUT+"/v.mp4","-i",OUT+"/m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",OUT+"/video_linkedin.mp4"], check=True)
    for f in ("v.mp4", "m.wav"): os.remove(OUT+"/"+f)
asyncio.run(main(static=[float(a) for a in sys.argv[1:]] or None))
