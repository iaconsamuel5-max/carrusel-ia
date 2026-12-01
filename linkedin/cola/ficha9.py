import asyncio, subprocess, sys, os
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/bitacora")
from playwright.async_api import async_playwright
from gen import BASE
import music, numpy as np
OUT = os.path.dirname(os.path.abspath(__file__)) + "/ficha9"
os.makedirs(OUT, exist_ok=True)
D, FPS = 13.2, 30
rows = "".join(f'<tr id="r{i}"><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for i, (a, b, c) in enumerate([
    ("Bomba centrífuga, ventilador", "bajo, crece con n²", "✅ Sí"),
    ("Compresor de tornillo en vacío", "bajo", "✅ Sí"),
    ("Banda transportadora cargada", "alto y constante", "❌ No → variador"),
    ("Molino o trituradora", "muy alto", "❌ No → variador")]))
body = f'''<div class="num" style="font-size:40px">Ficha #9</div><span class="tag">FICHA DE CAMPO · ELÉCTRICA</span>
<h1 style="font-size:49px;margin-top:16px">Estrella-triángulo: <span class="hl">¿cuándo no?</span></h1>
<div style="font-family:Kalam;font-size:28px;margin-top:4px">Me lo preguntaron en la Ficha #5: la respuesta está en la curva de par.</div>
<div style="position:relative;margin-top:10px;border:5px solid #FF6B2C;border-radius:14px;background:#FFFDF7;padding:6px">
<canvas id="c" width="866" height="400" style="display:block"></canvas></div>
<div class="card" style="margin-top:12px;padding:12px 22px"><div class="who">REGLA · en Y cada bobina recibe V ÷ √3 → el par cae a 1/3</div>
<p style="font-size:31px;font-family:Inter;font-weight:700;line-height:1.3">Sirve si T<sub>carga</sub> &lt; T<sub>Δ</sub> ÷ 3 en todo el arranque</p>
<p style="font-size:25px">Bomba: en Y llega al 91 % y pasa a Δ suave · Banda cargada pide 1,0 Tn y la Y da máx. <b style="background:#FFE14D;padding:0 8px">0,85 Tn → no arranca</b></p></div>
<table style="width:100%;border-collapse:collapse;margin-top:12px;font-family:Kalam;font-size:22px;text-align:center;background:#FFFDF7">
<tr style="background:#1E1E1E;color:#FFE14D;font-family:Marker;font-size:21px"><td>Carga</td><td>Par al arrancar</td><td>¿Estrella-triángulo?</td></tr>{rows}</table>
<style>table td{{border:3px solid #FF6B2C;padding:0 6px}} tr.on td{{background:#FFE14D;font-weight:700}}</style>
<div style="font-family:Kalam;font-size:25px;margin-top:12px;line-height:1.25"><b style="color:#FF6B2C">Lección:</b> mira el par, no solo la corriente. Si en Y el motor no le gana a la carga, se queda a media velocidad (o no arranca) y al pasar a Δ llega el pico que querías evitar. Cambia a Δ cerca del 90 %. (Curvas típicas: usa las de tu motor.)</div>
<div class="card" style="margin-top:8px;padding:8px 22px;border-color:#2F6DB5"><div class="who">PROMPT IA (ChatGPT · Copilot · Gemini)</div>
<p style="font-size:22px;line-height:1.25">"Con la placa de mi motor (Ta/Tn, Tmáx/Tn, kW, rpm) y mi carga [bomba, banda, molino…], dime si sirve estrella-triángulo, a qué velocidad cambiar a triángulo y qué alternativa usar si no."</p></div>
<div style="position:absolute;left:0;right:0;bottom:-36px;display:flex;justify-content:space-between;font-family:Kalam;font-weight:700;font-size:27px"><span>Samuel Sánchez · <span style="color:#FF6B2C">IA con Samuel</span></span><span>Guárdala para el taller 📌</span></div>'''
JS = r'''<script>
const c=document.getElementById('c'),x=c.getContext('2d');
const NP=[0,.1,.2,.3,.4,.5,.6,.7,.75,.8,.85,.9,.93,.95,.97,.99,1],TP=[2.0,1.9,1.82,1.76,1.72,1.72,1.8,1.98,2.12,2.32,2.55,2.5,2.1,1.6,1.0,0.35,0];
function TD(n){n=Math.max(0,Math.min(1,n));for(let i=0;i<NP.length-1;i++){if(n<=NP[i+1]){const f=(n-NP[i])/(NP[i+1]-NP[i]);return TP[i]+(TP[i+1]-TP[i])*f}}return 0}
const LA=n=>0.15+0.8*n*n, LB=n=>n<0.02?1.2:1.0;
const fmt=(v,d)=>v.toFixed(d).replace('.',',');
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
function rr(X,Y,W,H,r,f,s){x.beginPath();x.roundRect(X,Y,W,H,r);x.fillStyle=f;x.fill();if(s){x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke()}}
const GX=505,GY=40,GW=335,GH=300,TM=3;
const px=n=>GX+n*GW,py=T=>GY+GH-T/TM*GH;
function state(t){
 if(t<6.6){ // escenario A: bomba
  if(t<0.3)return{sc:'A',d:false,n:0};
  if(t<3.6)return{sc:'A',d:false,n:0.906*ez((t-0.3)/3.3)};
  return{sc:'A',d:true,n:0.906+(0.973-0.906)*ez((t-3.6)/1.2)};
 }
 return{sc:'B',d:false,n:0};
}
let ang=0,lastT=0;
window.draw=function(t){
 const S=state(t),n=S.n,load=S.sc=='A'?LA:LB,Tm=S.d?TD(n):TD(n)/3,Tl=load(n);
 ang+=(t-lastT)*30*n;lastT=t;
 x.clearRect(0,0,866,392);x.textAlign='center';
 // titulo del escenario
 rr(14,8,470,44,10,S.sc=='A'?'#E3F1E6':'#FBE3E1',1);x.fillStyle='#1E1E1E';x.font='700 24px Kalam';
 x.fillText(S.sc=='A'?'Caso 1 · Bomba centrífuga':'Caso 2 · Banda transportadora cargada',249,38);
 // motor
 rr(40,140,150,110,14,'#7FA7D9',1);for(let k=0;k<6;k++){x.fillStyle='#1E1E1E';x.fillRect(52+k*23,132,10,8)}
 x.save();x.translate(115,195);x.rotate(ang);x.strokeStyle='#1E1E1E';x.lineWidth=6;for(let k=0;k<4;k++){x.rotate(Math.PI/2);x.beginPath();x.moveTo(0,0);x.lineTo(34,0);x.stroke()}x.restore();
 x.beginPath();x.arc(115,195,7,0,7);x.fillStyle='#FF6B2C';x.fill();
 x.fillStyle='#1E1E1E';x.fillRect(190,186,60,18);
 // conexion Y / Δ
 x.font='700 44px Inter';x.fillStyle=S.d?'#FF6B2C':'#2F6DB5';x.fillText(S.d?'Δ':'Y',115,110);
 x.font='700 18px Kalam';x.fillStyle='#1E1E1E';x.fillText(S.d?'triángulo':'estrella',115,128);
 // carga
 if(S.sc=='A'){x.beginPath();x.arc(305,195,52,0,7);x.fillStyle='#FF6B2C';x.fill();x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke();
  x.save();x.translate(305,195);x.rotate(ang);x.lineWidth=5;for(let k=0;k<5;k++){x.rotate(Math.PI*2/5);x.beginPath();x.moveTo(6,0);x.quadraticCurveTo(24,12,38,5);x.stroke()}x.restore();
  x.fillStyle='#1E1E1E';x.font='700 20px Kalam';x.fillText('bomba',305,272);}
 else{const off=(ang*6)%40;rr(250,215,220,34,17,'#555',1);x.save();x.beginPath();x.rect(250,150,220,64);x.clip();
  for(let k=-1;k<6;k++){rr(262+k*44+off,170,34,44,4,'#C8A97E',1)}x.restore();
  x.beginPath();x.arc(267,232,13,0,7);x.arc(453,232,13,0,7);x.fillStyle='#999';x.fill();
  x.fillStyle='#1E1E1E';x.font='700 20px Kalam';x.fillText('banda llena',360,272);
  if(t>7.2&&Math.floor(t*2.5)%2==0){x.fillStyle='#C0392B';x.font='700 30px Marker';x.fillText('NO ARRANCA',345,330);}
  const sh=Math.sin(t*60)*2;x.save();x.translate(sh,0);x.restore();}
 // tacometro
 rr(40,290,150,56,8,'#2B2B2B',1);x.fillStyle='#FFE14D';x.font='700 26px Inter';x.fillText(Math.round(n*100)+' %',115,318);x.font='600 13px Inter';x.fillStyle='#ddd';x.fillText('velocidad',115,337);
 if(S.sc=='A'&&t>3.4&&t<4.2){x.fillStyle='#FF6B2C';x.font='700 22px Kalam';x.fillText('KT: cambio a Δ',305,320);}
 if(S.sc=='A'&&t>5.0){x.fillStyle='#2E9E5B';x.font='700 24px Kalam';x.fillText('✔ arranque suave',305,320);}
 // grafica
 x.strokeStyle='#1E1E1E';x.lineWidth=3;x.beginPath();x.moveTo(GX,GY-10);x.lineTo(GX,GY+GH);x.lineTo(GX+GW+10,GY+GH);x.stroke();
 x.font='600 16px Inter';x.fillStyle='#555';x.textAlign='center';[0,50,100].forEach(v=>x.fillText(v,px(v/100),GY+GH+20));
 x.textAlign='right';[0,1,2,3].forEach(v=>x.fillText(v,GX-8,py(v)+6));
 x.fillStyle='#1E1E1E';x.font='700 19px Kalam';x.textAlign='center';x.fillText('velocidad (%)',GX+GW/2,GY+GH+42);x.textAlign='left';x.fillText('par (× Tn)',GX+8,GY-14);
 function curve(f,col,w,dash){x.lineWidth=w;x.strokeStyle=col;x.setLineDash(dash||[]);x.beginPath();for(let i=0;i<=200;i++){const v=i/200,T=f(v);i?x.lineTo(px(v),py(T)):x.moveTo(px(v),py(T))}x.stroke();x.setLineDash([])}
 curve(TD,S.d?'#FF6B2C':'rgba(255,107,44,.35)',S.d?5:3);
 curve(v=>TD(v)/3,S.d?'rgba(47,109,181,.35)':'#2F6DB5',S.d?3:5);
 curve(load,'#1E1E1E',4,[9,7]);
 x.font='700 19px Kalam';x.fillStyle='#FF6B2C';x.fillText('motor en Δ',px(0.03),py(2.2));
 x.fillStyle='#2F6DB5';x.fillText('motor en Y (÷3)',px(0.12),py(0.76));
 x.fillStyle='#1E1E1E';x.textAlign='right';x.fillText(S.sc=='A'?'carga: bomba':'carga: banda',px(1)-4,S.sc=='A'?py(1.0)-10:py(1.0)-14);x.textAlign='left';
 // zona de aceleracion
 if(Tm>Tl&&n>0.01){x.strokeStyle='rgba(46,158,91,.9)';x.lineWidth=6;x.beginPath();x.moveTo(px(n),py(Tm));x.lineTo(px(n),py(Tl));x.stroke();}
 if(S.sc=='B'&&t>7.0){x.fillStyle='rgba(192,57,43,.18)';x.fillRect(px(0),py(1.0),GW,py(0.85)-py(1.0));x.fillStyle='#C0392B';x.font='700 17px Kalam';x.fillText('la Y nunca supera la carga',px(0.25),py(1.0)-34);}
 const pu=1+0.15*Math.sin(t*6);x.beginPath();x.arc(px(n),py(Tm),12*pu,0,7);x.fillStyle='rgba(255,225,77,.85)';x.fill();x.beginPath();x.arc(px(n),py(Tm),6,0,7);x.fillStyle='#1E1E1E';x.fill();
 for(let k=0;k<4;k++)document.getElementById('r'+k).className=(S.sc=='A'?k==0:k==2)?'on':'';
};</script>'''
async def main(static=None):
    html = "/home/claude/bitacora/f9.html"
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
        await pg.evaluate("draw(5.6)"); await pg.screenshot(path=OUT+"/imagen_linkedin.jpg", type="jpeg", quality=92)
        await b.close(); ff.stdin.close(); ff.wait()
    SR = music.SR; s = np.zeros(int(D*SR))
    for k in (3.6, 6.6):
        cl = music.clank(); i = int(k*SR); s[i:i+len(cl)] += cl[:len(s)-i]
    music.write(OUT+"/m.wav", music.mix(D, "corporate", sfx=s))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",OUT+"/v.mp4","-i",OUT+"/m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",OUT+"/video_linkedin.mp4"], check=True)
    for f in ("v.mp4", "m.wav"): os.remove(OUT+"/"+f)
asyncio.run(main(static=[float(a) for a in sys.argv[1:]] or None))
