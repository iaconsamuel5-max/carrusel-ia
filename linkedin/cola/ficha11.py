import asyncio, subprocess, sys, os
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/bitacora")
from playwright.async_api import async_playwright
from gen import BASE
import music, numpy as np
OUT = os.path.dirname(os.path.abspath(__file__)) + "/ficha11"
os.makedirs(OUT, exist_ok=True)
D, FPS = 13.2, 30
rows = "".join(f'<tr id="r{i}"><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for i, (a, b, c, d, e) in enumerate([
    ("Baja", "&lt; 0,025", "&lt; 1,0", "0,08 g", "182 años"),
    ("Moderada", "0,025–0,12", "1,0–4,9", "0,35 g", "42 años"),
    ("Alta", "0,13–0,25", "5,0–10", "0,90 g", "16 años"),
    ("Severa", "&gt; 0,25", "&gt; 10", "1,60 g", "9 años")]))
body = f'''<div class="num" style="font-size:40px">Ficha #11</div><span class="tag">FICHA DE CAMPO · CORROSIÓN</span>
<h1 style="font-size:40px;margin-top:16px">Cupón de corrosión: <span class="hl">¿cuánto le queda?</span></h1>
<div style="font-family:Kalam;font-size:27px;margin-top:4px">Lo que pierde un cupón en 3 meses, leído con NACE SP0775 (hoy AMPP).</div>
<div style="position:relative;margin-top:10px;border:5px solid #FF6B2C;border-radius:14px;background:#FFFDF7;padding:6px">
<canvas id="c" width="866" height="400" style="display:block"></canvas></div>
<div class="card" style="margin-top:12px;padding:12px 22px"><div class="who">NACE SP0775 · velocidad promedio por pérdida de masa</div>
<p style="font-size:30px;font-family:Inter;font-weight:700;line-height:1.3">CR (mm/año) = 3.650 × W ÷ (A × T × D)</p>
<p style="font-size:24px">W g · A cm² · T días · D 7,86 g/cm³ → 0,90 g en 90 días: 3.650×0,90÷(25,0×90×7,86) = <b style="background:#FFE14D;padding:0 8px">0,19 mm/año · ALTA</b></p></div>
<table style="width:100%;border-collapse:collapse;margin-top:12px;font-family:Kalam;font-size:23px;text-align:center;background:#FFFDF7">
<tr style="background:#1E1E1E;color:#FFE14D;font-family:Marker;font-size:20px"><td>SP0775 (promedio)</td><td>mm/año</td><td>mpy</td><td>Cupón pierde</td><td>Margen de 3 mm dura</td></tr>{rows}</table>
<style>table td{{border:3px solid #FF6B2C;padding:0}} tr.on td{{background:#FFE14D;font-weight:700}}</style>
<div style="font-family:Kalam;font-size:16px;margin-top:4px;color:#666">Ejemplo: cupón plano de acero al carbono, 25,0 cm², 90 días; margen = espesor que puede perder el tubo antes del mínimo.</div>
<div style="font-family:Kalam;font-size:23px;margin-top:8px;line-height:1.25"><b style="color:#FF6B2C">Lección:</b> el cupón mide qué tan agresivo es el fluido, no tu tubo: la misma norma advierte que rara vez iguala la corrosión real. Confírmalo con espesores (UT) y revisa picaduras: una picadura avanza más rápido que la corrosión pareja.</div>
<div class="card" style="margin-top:8px;padding:8px 22px;border-color:#2F6DB5"><div class="who">PROMPT IA (ChatGPT · Copilot · Gemini)</div>
<p style="font-size:22px;line-height:1.25">"Mi cupón de [material] pesaba [g] y ahora [g], área [cm²], [días] instalado. Calcula la velocidad con NACE SP0775, clasifícala y dime cuántos años dura un margen de [mm] y qué revisar."</p></div>
<div style="position:absolute;left:0;right:0;bottom:-36px;display:flex;justify-content:space-between;font-family:Kalam;font-weight:700;font-size:27px"><span>Samuel Sánchez · <span style="color:#FF6B2C">IA con Samuel</span></span><span>Guárdala para el taller 📌</span></div>'''
JS = r'''<script>
const c=document.getElementById('c'),x=c.getContext('2d');
const C=[{w:0.08,cr:0.0165,y:181.7},{w:0.35,cr:0.0722,y:41.5},{w:0.90,cr:0.1858,y:16.2},{w:1.60,cr:0.3302,y:9.1}];
const COL=['#2E9E5B','#F2B33D','#FF6B2C','#E63946'],NAM=['BAJA','MODERADA','ALTA','SEVERA'];
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
const fmt=(v,d)=>v.toFixed(d).replace('.',',');
const fmtk=v=>Math.round(v).toString();
function rr(X,Y,W,H,r,f,s){x.beginPath();x.roundRect(X,Y,W,H,r);x.fillStyle=f;x.fill();if(s){x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke()}}
// posicion en barra (tramos iguales)
const EDG=[0,0.025,0.125,0.25,0.45];
function bpos(cr){for(let i=0;i<4;i++){if(cr<=EDG[i+1]){return(i+(cr-EDG[i])/(EDG[i+1]-EDG[i]))/4}}return 1}
const P=3.3;
window.draw=function(t){
 const k=Math.min(3,Math.floor(t/P)),u=t-k*P,e=ez(u/1.2),q=C[k],pr=k?C[k-1]:{w:0,cr:0,y:0};
 const w=pr.w+(q.w-pr.w)*e,cr=pr.cr+(q.cr-pr.cr)*e,day=Math.min(90,Math.round(90*ez(u/1.2)));
 x.clearRect(0,0,866,392);x.textAlign='center';
 // calendario
 rr(20,14,120,92,10,'#FFFDF7',1);x.fillStyle='#E63946';x.fillRect(22,16,116,26);x.fillStyle='#fff';x.font='700 16px Inter';x.fillText('EXPUESTO',80,35);
 x.fillStyle='#1E1E1E';x.font='700 34px Inter';x.fillText(day,80,80);x.font='600 14px Inter';x.fillText('días',80,99);
 // cupon
 rr(160,30,140,60,6,'#9AA5B1',1);
 for(let i=0;i<Math.round(w*45);i++){const px=166+((i*53)%128),py=36+((i*37)%48);x.fillStyle=i%2?'rgba(166,84,30,.85)':'rgba(120,55,20,.8)';x.beginPath();x.arc(px,py,3+(i%4),0,7);x.fill()}
 x.beginPath();x.arc(178,60,7,0,7);x.fillStyle='#FFFDF7';x.fill();x.lineWidth=3;x.stroke();
 x.fillStyle='#1E1E1E';x.font='700 16px Kalam';x.fillText('cupón · 25,0 cm²',230,112);
 // balanza
 rr(40,140,240,40,8,'#C3CBD3',1);rr(60,180,200,80,10,'#2B2B2B',1);
 x.fillStyle='#7CFC9A';x.font='700 30px Inter';x.fillText('−'+fmt(w,2)+' g',160,224);x.font='600 14px Inter';x.fillStyle='#ddd';x.fillText('pérdida de masa (W)',160,248);
 // resultado CR
 rr(40,280,240,90,10,COL[Math.min(3,Math.floor(bpos(cr)*4-1e-9))]||COL[0],1);
 x.fillStyle='#1E1E1E';x.font='700 30px Inter';x.fillText(fmt(cr,3)+' mm/año',160,318);x.font='700 20px Kalam';x.fillText('= '+fmt(cr*39.37,1)+' mpy',160,352);
 // barra clasificacion
 const BX=330,BY=60,BW=510,BH=40;
 for(let i=0;i<4;i++){rr(BX+i*BW/4,BY,BW/4,BH,0,COL[i]);x.fillStyle='#1E1E1E';x.font='700 18px Marker';x.fillText(NAM[i],BX+i*BW/4+BW/8,BY+27)}
 x.lineWidth=4;x.strokeStyle='#1E1E1E';x.strokeRect(BX,BY,BW,BH);
 x.font='600 14px Inter';x.fillStyle='#555';['0','0,025','0,12','0,25'].forEach((v,i)=>x.fillText(v,BX+i*BW/4,BY+BH+18));
 x.fillStyle='#1E1E1E';x.font='700 18px Kalam';x.fillText('Clasificación NACE SP0775 (mm/año, promedio)',BX+BW/2,BY-30);
 const ax=BX+bpos(cr)*BW;x.beginPath();x.moveTo(ax,BY-4);x.lineTo(ax-12,BY-22);x.lineTo(ax+12,BY-22);x.closePath();x.fillStyle='#1E1E1E';x.fill();
 // pared del tubo
 const PX=340,PY=170,PW=490;
 x.fillStyle='#1E1E1E';x.font='700 19px Kalam';x.textAlign='left';x.fillText('Pared del tubo: margen de 3,0 mm antes del mínimo',PX,PY);
 const fr=ez((u-1.2)/1.8),yrs=q.y*fr,full=110,y0=PY+20;
 rr(PX,y0,PW,full,8,'#CFE6F7',1);
 const th=full*(0.55+0.45*(1-fr));x.fillStyle='#8C96A3';x.fillRect(PX+2,y0+2,PW-4,th-2);
 if(fr>0){for(let i=0;i<22;i++){x.fillStyle='rgba(166,84,30,.8)';x.beginPath();x.arc(PX+12+i*22,y0+th,4+(i%3),0,7);x.fill()}}
 x.lineWidth=4;x.strokeStyle='#1E1E1E';x.beginPath();x.roundRect(PX,y0,PW,full,8);x.stroke();
 x.setLineDash([8,6]);x.strokeStyle='#E63946';x.lineWidth=3;x.beginPath();x.moveTo(PX,y0+full*0.55);x.lineTo(PX+PW,y0+full*0.55);x.stroke();x.setLineDash([]);
 x.fillStyle='#E63946';x.font='700 16px Kalam';x.textAlign='left';x.fillText('espesor mínimo',PX+PW-130,y0+full*0.55-6);
 x.fillStyle='#1E1E1E';x.fillText('acero',PX+8,y0+22);x.fillStyle='#2F6DB5';x.fillText('fluido',PX+8,y0+full-8);
 x.textAlign='center';x.font='700 26px Inter';x.fillStyle=COL[k];
 x.fillText(fmtk(yrs)+' años',PX+PW/2,PY+full+64);
 x.fillStyle='#1E1E1E';x.font='700 20px Kalam';x.fillText(fr>=1?'¡margen agotado! revisa con UT':'consumiendo el margen…',PX+PW/2,PY+full+92);
 for(let i=0;i<4;i++)document.getElementById('r'+i).className=i==k?'on':'';
};</script>'''
async def main(static=None):
    html = "/home/claude/bitacora/f11.html"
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
        await pg.evaluate("draw(9.5)"); await pg.screenshot(path=OUT+"/imagen_linkedin.jpg", type="jpeg", quality=92)
        await b.close(); ff.stdin.close(); ff.wait()
    SR = music.SR; s = np.zeros(int(D*SR))
    for k in (3.3, 6.6, 9.9):
        cl = music.clank(); i = int(k*SR); s[i:i+len(cl)] += cl[:len(s)-i]
    music.write(OUT+"/m.wav", music.mix(D, "corporate", sfx=s))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",OUT+"/v.mp4","-i",OUT+"/m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",OUT+"/video_linkedin.mp4"], check=True)
    for f in ("v.mp4", "m.wav"): os.remove(OUT+"/"+f)
asyncio.run(main(static=[float(a) for a in sys.argv[1:]] or None))
