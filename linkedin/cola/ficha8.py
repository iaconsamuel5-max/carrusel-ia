import asyncio, subprocess, sys, os
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/bitacora")
from playwright.async_api import async_playwright
from gen import BASE
import music, numpy as np
OUT = os.path.dirname(os.path.abspath(__file__)) + "/ficha8"
os.makedirs(OUT, exist_ok=True)
D, FPS = 12.6, 30
rows = "".join(f'<tr id="r{i}"><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for i, (a, b, c, d, e) in enumerate([
    ("Válvula a medias", "60 Hz · 100 %", "36,7 m", "7,4 kW", "44.200 kWh"),
    ("Variador, válvula abierta", "49,5 Hz · 82 %", "20,7 m", "4,1 kW", "24.900 kWh")]))
body = f'''<div class="num" style="font-size:40px">Ficha #8</div><span class="tag">FICHA DE CAMPO · BOMBAS</span>
<h1 style="font-size:62px;margin-top:16px">¿Válvula o <span class="hl">variador</span>?</h1>
<div style="font-family:Kalam;font-size:29px;margin-top:4px">Mismo caudal, 44 % menos energía. <i>(Sigue de la Ficha #4.)</i></div>
<div style="position:relative;margin-top:10px;border:5px solid #FF6B2C;border-radius:14px;background:#FFFDF7;padding:6px">
<canvas id="c" width="866" height="400" style="display:block"></canvas></div>
<div class="card" style="margin-top:12px;padding:12px 22px"><div class="who">LEYES DE AFINIDAD · Q ∝ n · H ∝ n² · P ∝ n³</div>
<p style="font-size:31px;font-family:Inter;font-weight:700;line-height:1.3">P = ρ · g · Q · H ÷ η</p>
<p style="font-size:26px">51,6 m³/h: 36,7 m → 20,7 m (η = 70 % supuesto) = <b style="background:#FFE14D;padding:0 8px">7,4 kW → 4,1 kW</b></p></div>
<table style="width:100%;border-collapse:collapse;margin-top:12px;font-family:Kalam;font-size:24px;text-align:center;background:#FFFDF7">
<tr style="background:#1E1E1E;color:#FFE14D;font-family:Marker;font-size:21px"><td>Cómo regulas</td><td>Velocidad</td><td>Altura</td><td>Potencia eje</td><td>6.000 h/año</td></tr>{rows}
<tr style="background:#FFF3E8"><td colspan="4" style="font-weight:700">Ahorro con el mismo caudal</td><td style="font-weight:700;color:#C0392B">19.300 kWh</td></tr></table>
<style>table td{{border:3px solid #FF6B2C;padding:0}} tr.on td{{background:#FFE14D;font-weight:700}}</style>
<div style="font-family:Kalam;font-size:26px;margin-top:12px;line-height:1.25"><b style="color:#FF6B2C">Lección:</b> la válvula quema la presión que sobra; el variador ni siquiera la produce. El ahorro es grande cuando casi toda la altura es fricción. Si casi todo es altura estática (subir a un tanque alto), se ahorra menos y no se puede bajar tanto la velocidad. Multiplica los kWh por tu tarifa.</div>
<div class="card" style="margin-top:8px;padding:8px 22px;border-color:#2F6DB5"><div class="who">PROMPT IA (ChatGPT · Copilot · Gemini)</div>
<p style="font-size:23px;line-height:1.25">"Con la curva de mi bomba [Q, H], la altura estática [m], el caudal que necesito y las horas al año, dime a qué frecuencia debe ir el variador y cuántos kWh ahorro frente a estrangular con la válvula."</p></div>
<div style="position:absolute;left:0;right:0;bottom:-36px;display:flex;justify-content:space-between;font-family:Kalam;font-weight:700;font-size:27px"><span>Samuel Sánchez · <span style="color:#FF6B2C">IA con Samuel</span></span><span>Guárdala para el taller 📌</span></div>'''
JS = r'''<script>
const c=document.getElementById('c'),x=c.getContext('2d');
const HD=4.2,TR=2.1;
function M(t){const P=HD+TR,u=t%(2*P);let m;if(u<HD)m=0;else if(u<P)m=(u-HD)/TR;else if(u<P+HD)m=1;else m=1-(u-P-HD)/TR;return m*m*(3-2*m);}
const fmt=(v,d)=>v.toFixed(d).replace('.',',');
function rr(X,Y,W,H,r,f,s){x.beginPath();x.roundRect(X,Y,W,H,r);x.fillStyle=f;x.fill();if(s){x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke()}}
const PATH=[[60,300],[120,300],[150,300],[300,300],[300,190],[300,90],[372,90]];let L=[],tot=0;
for(let i=0;i<PATH.length-1;i++){const l=Math.hypot(PATH[i+1][0]-PATH[i][0],PATH[i+1][1]-PATH[i][1]);L.push(l);tot+=l;}
function at(d){d=((d%tot)+tot)%tot;for(let i=0;i<L.length;i++){if(d<=L[i]){const a=PATH[i],b=PATH[i+1],f=d/L[i];return[a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f]}d-=L[i]}}
const GX=530,GY=40,GW=305,GH=300,QM=90,HM=60,Q=51.6;
const px=q=>GX+q/QM*GW,py=h=>GY+GH-h/HM*GH;
let dist=0,lastT=0,ang=0;
window.draw=function(t){
 const m=M(t),n=1-(1-0.82417)*m,r=0.010-(0.006)*m,H=50*n*n-0.005*Q*Q,kw=1000*9.81*(Q/3600)*H/0.7/1000,hz=60*n,loss=(r-0.004)*Q*Q;
 const dt=t-lastT;dist+=dt*Q*2.6;ang+=dt*14*n;lastT=t;
 x.clearRect(0,0,866,390);x.textAlign='center';
 rr(10,250,90,110,6,'#DCEBF7',1);x.fillStyle='#7FB3E0';x.fillRect(12,285,86,73);
 rr(345,30,110,110,6,'#DCEBF7',1);x.fillStyle='#7FB3E0';x.fillRect(347,62,106,76);
 x.fillStyle='#1E1E1E';x.font='700 20px Kalam';x.fillText('succión',55,245);x.fillText('descarga',400,25);
 x.lineCap='round';x.lineJoin='round';x.lineWidth=20;x.strokeStyle='#1E1E1E';x.beginPath();x.moveTo(...PATH[0]);PATH.slice(1).forEach(q=>x.lineTo(...q));x.stroke();
 x.lineWidth=13;x.strokeStyle='#CFE6F7';x.stroke();
 for(let k=0;k<22;k++){const q=at(dist+k*tot/22);x.beginPath();x.arc(q[0],q[1],5,0,7);x.fillStyle='#2F6DB5';x.fill();}
 x.beginPath();x.arc(150,300,40,0,7);x.fillStyle='#FF6B2C';x.fill();x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke();
 x.save();x.translate(150,300);x.rotate(ang);x.strokeStyle='#1E1E1E';x.lineWidth=5;for(let k=0;k<5;k++){x.rotate(Math.PI*2/5);x.beginPath();x.moveTo(5,0);x.quadraticCurveTo(18,10,28,4);x.stroke();}x.restore();
 x.fillStyle='#1E1E1E';x.font='700 22px Kalam';x.fillText('bomba',150,365);
 // variador
 rr(120,150,118,74,8,'#2B2B2B',1);x.fillStyle='#7CFC9A';x.font='700 26px Inter';x.fillText(fmt(hz,1)+' Hz',179,183);
 x.font='600 15px Inter';x.fillStyle='#FFE14D';x.fillText(m>0.5?'VARIADOR':'red directa',179,208);
 x.strokeStyle='#1E1E1E';x.lineWidth=4;x.setLineDash([7,6]);x.beginPath();x.moveTo(150,224);x.lineTo(150,258);x.stroke();x.setLineDash([]);
 // valvula
 const vy=190,op=(0.025-r)/0.021;
 x.fillStyle='#FFFDF7';x.strokeStyle='#1E1E1E';x.lineWidth=4;
 x.beginPath();x.moveTo(278,vy-26);x.lineTo(322,vy-26);x.lineTo(278,vy+26);x.lineTo(322,vy+26);x.closePath();x.fill();x.stroke();
 x.beginPath();x.moveTo(300,vy);x.lineTo(340,vy);x.stroke();x.fillStyle='#C0392B';x.beginPath();x.arc(352,vy,14,0,7);x.fill();
 x.fillStyle='#1E1E1E';x.textAlign='left';x.font='700 21px Kalam';x.fillText('válvula',372,vy-6);
 x.fillStyle='#C0392B';x.fillText(op>0.9?'abierta':'a medias',372,vy+20);
 // vatimetro
 rr(345,228,140,66,8,'#2B2B2B',1);x.textAlign='center';x.fillStyle='#FFE14D';x.font='700 28px Inter';x.fillText(fmt(kw,1)+' kW',415,262);
 x.font='600 14px Inter';x.fillStyle='#ddd';x.fillText('potencia en el eje',415,284);
 x.fillStyle='#1E1E1E';x.font='700 18px Kalam';x.fillText('caudal: 51,6 m³/h',179,135);
 // grafica
 x.strokeStyle='#1E1E1E';x.lineWidth=3;x.beginPath();x.moveTo(GX,GY-10);x.lineTo(GX,GY+GH);x.lineTo(GX+GW+10,GY+GH);x.stroke();
 x.font='600 16px Inter';x.fillStyle='#555';x.textAlign='center';[0,30,60,90].forEach(q=>x.fillText(q,px(q),GY+GH+20));
 x.textAlign='right';[0,20,40,60].forEach(h=>x.fillText(h,GX-8,py(h)+6));
 x.fillStyle='#1E1E1E';x.font='700 19px Kalam';x.textAlign='center';x.fillText('Q (m³/h)',GX+GW/2,GY+GH+42);x.textAlign='left';x.fillText('H (m)',GX+10,GY-14);
 // bomba a 100% tenue
 if(m>0.02){x.lineWidth=3;x.strokeStyle='rgba(255,107,44,.3)';x.beginPath();for(let q=0;q<=QM;q++){const h=50-0.005*q*q;q?x.lineTo(px(q),py(h)):x.moveTo(px(q),py(h));}x.stroke();}
 x.lineWidth=5;x.strokeStyle='#FF6B2C';x.beginPath();let ql=0,hl=0;for(let q=0;q<=QM;q++){const h=50*n*n-0.005*q*q;if(h<0)break;ql=q;hl=h;q?x.lineTo(px(q),py(h)):x.moveTo(px(q),py(h));}x.stroke();
 x.fillStyle='#FF6B2C';x.font='700 20px Kalam';x.textAlign='left';x.fillText('bomba '+Math.round(n*100)+' %',px(2),py(50*n*n)-10);
 x.strokeStyle='#2F6DB5';x.lineWidth=5;let qe=0,he=10;x.beginPath();for(let q=0;q<=QM;q++){const h=10+r*q*q;if(h>HM)break;qe=q;he=h;q?x.lineTo(px(q),py(h)):x.moveTo(px(q),py(h));}x.stroke();
 x.fillStyle='#2F6DB5';x.textAlign='right';x.fillText('sistema',px(qe)-6,py(he)+4);
 if(loss>0.5){const h0=10+0.004*Q*Q;x.strokeStyle='#C0392B';x.lineWidth=3;x.setLineDash([6,5]);x.beginPath();x.moveTo(px(Q),py(H));x.lineTo(px(Q),py(h0));x.stroke();x.setLineDash([]);
  x.fillStyle='#C0392B';x.font='700 18px Kalam';x.textAlign='left';x.fillText('se quema: '+fmt(loss,1)+' m',px(Q)+8,py(h0)+22);}
 const pu=1+0.15*Math.sin(t*6);x.beginPath();x.arc(px(Q),py(H),13*pu,0,7);x.fillStyle='rgba(255,225,77,.8)';x.fill();
 x.beginPath();x.arc(px(Q),py(H),7,0,7);x.fillStyle='#1E1E1E';x.fill();
 x.font='700 18px Inter';const lab=fmt(Q,1)+' m³/h · '+fmt(H,1)+' m';const w=x.measureText(lab).width;const bx=Math.max(GX+6,Math.min(px(Q)-w/2,GX+GW-w));
 rr(bx-8,py(H)-50,w+16,30,6,'#FFFDF7',1);x.fillStyle='#1E1E1E';x.textAlign='left';x.fillText(lab,bx,py(H)-29);
 document.getElementById('r0').className=m<0.15?'on':'';document.getElementById('r1').className=m>0.85?'on':'';
};</script>'''
async def main(static=None):
    html = "/home/claude/bitacora/f8.html"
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
        await pg.evaluate("draw(10.5)"); await pg.screenshot(path=OUT+"/imagen_linkedin.jpg", type="jpeg", quality=92)
        await b.close(); ff.stdin.close(); ff.wait()
    SR = music.SR; s = np.zeros(int(D*SR))
    for k in (4.2, 10.5):
        cl = music.clank(); i = int(k*SR); s[i:i+len(cl)] += cl[:len(s)-i]
    music.write(OUT+"/m.wav", music.mix(D, "corporate", sfx=s))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",OUT+"/v.mp4","-i",OUT+"/m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",OUT+"/video_linkedin.mp4"], check=True)
    for f in ("v.mp4", "m.wav"): os.remove(OUT+"/"+f)
asyncio.run(main(static=[float(a) for a in sys.argv[1:]] or None))
