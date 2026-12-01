import asyncio, subprocess, sys, os
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/bitacora")
from playwright.async_api import async_playwright
from gen import BASE
import music, numpy as np
OUT = os.path.dirname(os.path.abspath(__file__)) + "/ficha14"
os.makedirs(OUT, exist_ok=True)
D, FPS = 13.2, 30
rows = "".join(f'<tr id="r{i}"><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for i, (a, b, c, d) in enumerate([
    ("Sin precalentar", "70 bar · 20,0 °C", "20 bar · −2,7 °C", "hielo e hidratos"),
    ("Con precalentador", "70 bar · 26,6 °C", "20 bar · 5,0 °C", "controlado")]))
body = f'''<div class="num" style="font-size:40px">Ficha #14</div><span class="tag">FICHA DE CAMPO · GAS Y PETRÓLEO</span>
<h1 style="font-size:46px;margin-top:16px">La reguladora que <span class="hl">se congela</span></h1>
<div style="font-family:Kalam;font-size:27px;margin-top:4px">Efecto Joule-Thomson: el gas se enfría cuando le bajas la presión.</div>
<div style="position:relative;margin-top:10px;border:5px solid #FF6B2C;border-radius:14px;background:#FFFDF7;padding:6px">
<canvas id="c" width="866" height="400" style="display:block"></canvas></div>
<div class="card" style="margin-top:12px;padding:12px 22px"><div class="who">JOULE-THOMSON · expansión a entalpía constante en la válvula</div>
<p style="font-size:29px;font-family:Inter;font-weight:700;line-height:1.3">ΔT ≈ μ<sub>JT</sub> × ΔP · gas natural ≈ 0,5 °C por bar</p>
<p style="font-size:24px">70 → 20 bar desde 20 °C: 50 bar × 0,45 = <b style="background:#FFE14D;padding:0 8px">−22,7 °C → sale a −2,7 °C</b></p></div>
<table style="width:100%;border-collapse:collapse;margin-top:12px;font-family:Kalam;font-size:24px;text-align:center;background:#FFFDF7">
<tr style="background:#1E1E1E;color:#FFE14D;font-family:Marker;font-size:20px"><td>Estación</td><td>Entra</td><td>Sale</td><td>Riesgo</td></tr>{rows}
<tr style="background:#FFF3E8"><td colspan="3" style="font-weight:700">Precalentador para 20.000 Sm³/h</td><td style="font-weight:700;color:#C0392B">≈ 68 kW</td></tr></table>
<style>table td{{border:3px solid #FF6B2C;padding:0}} tr.on td{{background:#FFE14D;font-weight:700}}</style>
<div style="font-family:Kalam;font-size:16px;margin-top:4px;color:#666">Cálculo con propiedades reales del metano. El gas real (con etano y propano) suele enfriarse un poco más. Regla de campo: 7 °F por cada 100 psi.</div>
<div style="font-family:Kalam;font-size:24px;margin-top:8px;line-height:1.25"><b style="color:#FF6B2C">Lección:</b> el hielo por fuera de la reguladora es el aviso. Si el gas trae agua, los hidratos (sólidos de agua y gas) se forman incluso por encima de 0 °C y tapan pilotos, sensores y líneas. Mantén la salida por encima del punto de hidratos y de rocío, con margen.</div>
<div class="card" style="margin-top:8px;padding:8px 22px;border-color:#2F6DB5"><div class="who">PROMPT IA (ChatGPT · Copilot · Gemini)</div>
<p style="font-size:22px;line-height:1.25">"Mi estación reduce de [bar] a [bar], el gas entra a [°C], caudal [Sm³/h], composición [%]. Estima la temperatura de salida por Joule-Thomson, el riesgo de hidratos y los kW de precalentamiento."</p></div>
<div style="position:absolute;left:0;right:0;bottom:-36px;display:flex;justify-content:space-between;font-family:Kalam;font-weight:700;font-size:27px"><span>Samuel Sánchez · <span style="color:#FF6B2C">IA con Samuel</span></span><span>Guárdala para el taller 📌</span></div>'''
JS = r'''<script>
const c=document.getElementById('c'),x=c.getContext('2d');
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
const fmt=(v,d)=>v.toFixed(d).replace('.',',');
function rr(X,Y,W,H,r,f,s){x.beginPath();x.roundRect(X,Y,W,H,r);x.fillStyle=f;x.fill();if(s){x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke()}}
function thermo(X,Y,T,lab){rr(X-14,Y,28,130,14,'#FFFDF7',1);const f=Math.max(0.05,Math.min(1,(T+10)/40));const col=T<1?'#2F6DB5':T<10?'#5DADE2':'#E63946';
 x.fillStyle=col;x.fillRect(X-6,Y+120-f*110,12,f*110);x.beginPath();x.arc(X,Y+136,18,0,7);x.fill();x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke();
 x.fillStyle='#1E1E1E';x.font='700 22px Inter';x.textAlign='center';x.fillText(fmt(T,1)+' °C',X,Y-12);x.font='700 16px Kalam';x.fillText(lab,X,Y-36)}
let dist=0,lt=0;
window.draw=function(t){
 const H=ez((t-6.2)/1.2);const Tin=20+6.6*H,Tout=Math.max(-2.7,Math.min(20,20-22.7*ez(t/2.5)))+7.7*H;
 const ice=Math.max(0,Math.min(1,(t-1.5)/3))*(1-ez((t-7.2)/2));
 dist+=(t-lt)*120;lt=t;x.clearRect(0,0,866,392);x.textAlign='center';
 // tuberia
 x.lineCap='butt';x.lineWidth=46;x.strokeStyle='#1E1E1E';x.beginPath();x.moveTo(10,250);x.lineTo(856,250);x.stroke();
 x.lineWidth=36;x.strokeStyle='#D6DBE1';x.beginPath();x.moveTo(10,250);x.lineTo(856,250);x.stroke();
 const dn=(xx)=>xx<430;for(let i=0;i<46;i++){let px=((i*37+dist*(i%2?1:1.6))%850)+10;const hi=px<430;x.fillStyle=hi?'#E67E22':'#5DADE2';x.beginPath();x.arc(px,240+((i*13)%22),hi?6:4,0,7);x.fill()}
 // precalentador
 rr(110,200,150,100,10,H>0.05?'#FF6B2C':'#C3CBD3',1);x.fillStyle='#1E1E1E';x.font='700 18px Kalam';x.fillText('precalentador',185,320+0);
 if(H>0.05){for(let k=0;k<3;k++){x.strokeStyle='#E63946';x.lineWidth=4;const yy=196-((t*30+k*12)%30);x.beginPath();x.moveTo(150+k*35,yy);x.quadraticCurveTo(160+k*35,yy-10,150+k*35,yy-20);x.stroke()}
  x.fillStyle='#fff';x.font='700 20px Inter';x.fillText('68 kW',185,256)} else {x.fillStyle='#555';x.font='700 18px Inter';x.fillText('apagado',185,256)}
 // valvula reguladora
 const VX=450;x.fillStyle='#FFFDF7';x.strokeStyle='#1E1E1E';x.lineWidth=5;x.beginPath();x.moveTo(VX-40,215);x.lineTo(VX+40,285);x.lineTo(VX+40,215);x.lineTo(VX-40,285);x.closePath();x.fill();x.stroke();
 x.beginPath();x.moveTo(VX,250);x.lineTo(VX,170);x.stroke();rr(VX-45,120,90,50,22,'#7FA7D9',1);x.fillStyle='#1E1E1E';x.font='700 18px Kalam';x.fillText('reguladora',VX,108);
 // hielo
 if(ice>0.02){x.globalAlpha=ice;for(let i=0;i<70;i++){const px=VX-20+((i*41)%330),py=222+((i*29)%56);x.fillStyle=i%3?'#EAF6FF':'#FFFFFF';x.beginPath();x.arc(px,py,4+(i%4),0,7);x.fill()}
  x.strokeStyle='#5DADE2';x.lineWidth=3;for(let i=0;i<6;i++){const px=VX+30+i*50,py=210;x.beginPath();for(let a=0;a<6;a++){const an=a*Math.PI/3;x.moveTo(px,py);x.lineTo(px+Math.cos(an)*12,py+Math.sin(an)*12)}x.stroke()}
  x.globalAlpha=1;x.fillStyle='#2F6DB5';x.font='700 30px Marker';if(Math.floor(t*2.5)%2==0&&t<6.2)x.fillText('¡HIELO!',VX+190,352)}
 // presiones
 x.fillStyle='#1E1E1E';x.font='700 22px Inter';x.fillText('70 bar',330,330);x.fillText('20 bar',640,330);
 thermo(330,64,Tin,'entra');thermo(760,64,Tout,'sale');
 if(H>0.5){x.fillStyle='#2E9E5B';x.font='700 24px Kalam';x.fillText('✔ salida a 5 °C',640,375)}
 document.getElementById('r0').className=H<0.5?'on':'';document.getElementById('r1').className=H>=0.5?'on':'';
};</script>'''

async def main(static=None):
    html = "/home/claude/bitacora/ficha14.html"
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
        await pg.evaluate("draw(11.0)"); await pg.screenshot(path=OUT+"/imagen_linkedin.jpg", type="jpeg", quality=92)
        await b.close(); ff.stdin.close(); ff.wait()
    SR = music.SR; s = np.zeros(int(D*SR))
    for k in (6.2,):
        cl = music.clank(); i = int(k*SR); s[i:i+len(cl)] += cl[:len(s)-i]
    music.write(OUT+"/m.wav", music.mix(D, "corporate", sfx=s))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",OUT+"/v.mp4","-i",OUT+"/m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",OUT+"/video_linkedin.mp4"], check=True)
    for f in ("v.mp4", "m.wav"): os.remove(OUT+"/"+f)
asyncio.run(main(static=[float(a) for a in sys.argv[1:]] or None))
