import asyncio, subprocess, sys, os
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/bitacora")
from playwright.async_api import async_playwright
from gen import BASE
import music, numpy as np
OUT = os.path.dirname(os.path.abspath(__file__)) + "/ficha10"
os.makedirs(OUT, exist_ok=True)
D, FPS = 13.2, 30
rows = "".join(f'<tr id="r{i}"><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for i, (a, b, c, d, e) in enumerate([
    ("Limpio", "45 °C", "26,3 bar", "9,3 kW", "27.800 kWh"),
    ("Sucio", "52 °C", "31,1 bar", "11,7 kW", "35.000 kWh"),
    ("Muy sucio", "58 °C", "35,8 bar", "14,1 kW", "42.300 kWh")]))
body = f'''<div class="num" style="font-size:40px">Ficha #10</div><span class="tag">FICHA DE CAMPO · HVAC</span>
<h1 style="font-size:47px;margin-top:16px">Condensador sucio: <span class="hl">¿cuánto cuesta?</span></h1>
<div style="font-family:Kalam;font-size:28px;margin-top:4px">El polvo sube la presión de alta… y la factura.</div>
<div style="position:relative;margin-top:10px;border:5px solid #FF6B2C;border-radius:14px;background:#FFFDF7;padding:6px">
<canvas id="c" width="866" height="400" style="display:block"></canvas></div>
<div class="card" style="margin-top:12px;padding:12px 22px"><div class="who">COP = Q frío ÷ P eléctrica</div>
<p style="font-size:30px;font-family:Inter;font-weight:700;line-height:1.3">Cada °C de más al condensar ≈ +3,7 % de consumo</p>
<p style="font-size:25px">35 kW de frío (10 TR): limpio 9,3 kW → muy sucio <b style="background:#FFE14D;padding:0 8px">14,1 kW (+52 %)</b></p></div>
<table style="width:100%;border-collapse:collapse;margin-top:12px;font-family:Kalam;font-size:24px;text-align:center;background:#FFFDF7">
<tr style="background:#1E1E1E;color:#FFE14D;font-family:Marker;font-size:21px"><td>Condensador</td><td>Condensa a</td><td>Alta (man.)</td><td>Compresor</td><td>3.000 h/año</td></tr>{rows}</table>
<style>table td{{border:3px solid #FF6B2C;padding:0}} tr.on td{{background:#FFE14D;font-weight:700}}</style>
<div style="font-family:Kalam;font-size:16px;margin-top:4px;color:#666">Supuestos: R-410A, evapora a 5 °C, recalent. 5 K, subenfr. 5 K, η isentrópica 70 %, misma carga de frío.</div>
<div style="font-family:Kalam;font-size:25px;margin-top:8px;line-height:1.25"><b style="color:#FF6B2C">Lección:</b> lavar el condensador es el mantenimiento más barato del equipo. La presión alta además calienta el compresor, acorta su vida y dispara el presostato en el día más caluroso. Multiplica los kWh por tu tarifa.</div>
<div class="card" style="margin-top:8px;padding:8px 22px;border-color:#2F6DB5"><div class="who">PROMPT IA (ChatGPT · Copilot · Gemini)</div>
<p style="font-size:22px;line-height:1.25">"Mi equipo usa [refrigerante], evapora a [°C], la presión de alta medida es [bar] y la capacidad es [kW]. Estima la temperatura de condensación, el COP y cuántos kWh al año me cuesta si el condensador está sucio."</p></div>
<div style="position:absolute;left:0;right:0;bottom:-36px;display:flex;justify-content:space-between;font-family:Kalam;font-weight:700;font-size:27px"><span>Samuel Sánchez · <span style="color:#FF6B2C">IA con Samuel</span></span><span>Guárdala para el taller 📌</span></div>'''
JS = r'''<script>
const c=document.getElementById('c'),x=c.getContext('2d');
const ST=[{d:0,tc:45,p:26.3,kw:9.28},{d:0.5,tc:52,p:31.1,kw:11.67},{d:1,tc:58,p:35.8,kw:14.11}];
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
const fmt=(v,d)=>v.toFixed(d).replace('.',',');
function rr(X,Y,W,H,r,f,s){x.beginPath();x.roundRect(X,Y,W,H,r);x.fillStyle=f;x.fill();if(s){x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke()}}
// 0-3 limpio, 3-3.8 ->sucio, 3.8-6.6 sucio, 6.6-7.4 ->muy, 7.4-10.4 muy sucio, 10.4-11.6 lavado, 11.6-13.2 limpio
function S(t){const L=(a,b,u)=>{const e=ez(u);return{d:a.d+(b.d-a.d)*e,tc:a.tc+(b.tc-a.tc)*e,p:a.p+(b.p-a.p)*e,kw:a.kw+(b.kw-a.kw)*e}};
 if(t<3)return{...ST[0],k:0};if(t<3.8)return{...L(ST[0],ST[1],(t-3)/0.8),k:1};if(t<6.6)return{...ST[1],k:1};
 if(t<7.4)return{...L(ST[1],ST[2],(t-6.6)/0.8),k:2};if(t<10.4)return{...ST[2],k:2};if(t<11.6)return{...L(ST[2],ST[0],(t-10.4)/1.2),k:3};return{...ST[0],k:0};}
let ang=0,lt=0;
window.draw=function(t){
 const s=S(t);ang+=(t-lt)*16;lt=t;
 x.clearRect(0,0,866,392);x.textAlign='center';
 // unidad condensadora
 rr(30,60,330,280,18,'#E6E9EE',1);
 // serpentin con aletas
 x.save();x.beginPath();x.roundRect(48,78,294,244,10);x.clip();
 for(let i=0;i<44;i++){x.fillStyle=i%2?'#C9D1DA':'#B5BEC9';x.fillRect(48+i*7,78,4,244)}
 x.fillStyle=`rgba(122,84,48,${0.85*s.d})`;x.fillRect(48,78,294,244);
 for(let i=0;i<60*s.d;i++){const px=48+((i*97)%290),py=80+((i*53)%240);x.fillStyle='rgba(90,60,30,.7)';x.beginPath();x.arc(px,py,3+(i%3),0,7);x.fill()}
 x.restore();x.lineWidth=4;x.strokeStyle='#1E1E1E';x.beginPath();x.roundRect(48,78,294,244,10);x.stroke();
 // ventilador
 x.beginPath();x.arc(195,200,92,0,7);x.fillStyle='rgba(255,255,255,.55)';x.fill();x.stroke();
 x.save();x.translate(195,200);x.rotate(ang);x.fillStyle='#2F6DB5';for(let k=0;k<3;k++){x.rotate(Math.PI*2/3);x.beginPath();x.ellipse(0,-42,20,42,0.3,0,7);x.fill();x.stroke()}x.restore();
 x.beginPath();x.arc(195,200,12,0,7);x.fillStyle='#1E1E1E';x.fill();
 // calor
 const hc=s.tc>48?'#E63946':'#FF6B2C';for(let k=0;k<3;k++){const u=((t*0.8+k/3)%1);x.globalAlpha=1-u;x.strokeStyle=hc;x.lineWidth=5;x.beginPath();const yy=50-u*40;x.moveTo(120+k*75,yy+20);x.quadraticCurveTo(132+k*75,yy+8,120+k*75,yy-4);x.quadraticCurveTo(108+k*75,yy-16,120+k*75,yy-28);x.stroke();x.globalAlpha=1}
 // lavado
 if(s.k==3){for(let i=0;i<30;i++){const u=((t*2+i/30)%1);x.fillStyle='rgba(79,163,224,.8)';x.beginPath();x.arc(60+(i*37)%280,80+u*240,4,0,7);x.fill()}
  x.fillStyle='#2F6DB5';x.font='700 26px Kalam';x.fillText('¡lavado!',195,368);}
 else{x.fillStyle='#1E1E1E';x.font='700 22px Kalam';x.fillText(['condensador limpio','con polvo','muy sucio'][s.k],195,368);}
 // manometro
 const gx=470,gy=120;x.beginPath();x.arc(gx,gy,72,0,7);x.fillStyle='#FFFDF7';x.fill();x.lineWidth=5;x.strokeStyle='#1E1E1E';x.stroke();
 for(let v=0;v<=45;v+=5){const a=Math.PI*0.75+v/45*Math.PI*1.5;x.lineWidth=v%15?2:4;x.beginPath();x.moveTo(gx+Math.cos(a)*58,gy+Math.sin(a)*58);x.lineTo(gx+Math.cos(a)*68,gy+Math.sin(a)*68);x.stroke();
  if(v%15==0){x.fillStyle='#555';x.font='600 14px Inter';x.fillText(v,gx+Math.cos(a)*44,gy+Math.sin(a)*44+5)}}
 const a0=Math.PI*0.75+(30/45)*Math.PI*1.5,a1=Math.PI*0.75+Math.PI*1.5;x.strokeStyle='rgba(230,57,70,.5)';x.lineWidth=8;x.beginPath();x.arc(gx,gy,63,a0+0.05,a1);x.stroke();
 const an=Math.PI*0.75+s.p/45*Math.PI*1.5;x.strokeStyle='#E63946';x.lineWidth=5;x.beginPath();x.moveTo(gx,gy);x.lineTo(gx+Math.cos(an)*56,gy+Math.sin(an)*56);x.stroke();
 x.beginPath();x.arc(gx,gy,7,0,7);x.fillStyle='#1E1E1E';x.fill();
 x.fillStyle='#1E1E1E';x.font='700 20px Kalam';x.fillText('alta: '+fmt(s.p,1)+' bar',gx,gy+100);x.fillText('condensa a '+Math.round(s.tc)+' °C',gx,gy+124);
 // vatimetro
 rr(400,272,140,66,8,'#2B2B2B',1);x.fillStyle=s.kw>10?'#FF8A80':'#7CFC9A';x.font='700 28px Inter';x.fillText(fmt(s.kw,1)+' kW',470,306);x.font='600 14px Inter';x.fillStyle='#ddd';x.fillText('compresor',470,328);
 // barras antes/despues
 const BX=600,BW=60,BB=330,BH=250,MX=16;
 x.strokeStyle='#1E1E1E';x.lineWidth=3;x.beginPath();x.moveTo(BX-10,BB);x.lineTo(BX+3*(BW+22),BB);x.stroke();
 const lab=['limpio','sucio','muy sucio'];
 ST.forEach((q,i)=>{const on=(s.k==i)||(s.k==3&&i==0);const h=q.kw/MX*BH;const X=BX+i*(BW+22);
  rr(X,BB-h,BW,h,6,on?['#2E9E5B','#F2B33D','#E63946'][i]:'rgba(0,0,0,.12)',on);
  x.fillStyle='#1E1E1E';x.font='700 17px Inter';x.fillText(fmt(q.kw,1),X+BW/2,BB-h-8);x.font='700 17px Kalam';x.fillText(lab[i],X+BW/2,BB+22)});
 x.fillStyle='#1E1E1E';x.font='700 19px Kalam';x.fillText('kW del compresor',BX+112,40);x.fillText('(mismo frío: 35 kW)',BX+112,62);
 for(let k=0;k<3;k++)document.getElementById('r'+k).className=(s.k==k||(s.k==3&&k==0))?'on':'';
};</script>'''
async def main(static=None):
    html = "/home/claude/bitacora/f10.html"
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
        await pg.evaluate("draw(8.5)"); await pg.screenshot(path=OUT+"/imagen_linkedin.jpg", type="jpeg", quality=92)
        await b.close(); ff.stdin.close(); ff.wait()
    SR = music.SR; s = np.zeros(int(D*SR))
    for k in (3.0, 6.6, 10.4):
        cl = music.clank(); i = int(k*SR); s[i:i+len(cl)] += cl[:len(s)-i]
    music.write(OUT+"/m.wav", music.mix(D, "corporate", sfx=s))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",OUT+"/v.mp4","-i",OUT+"/m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",OUT+"/video_linkedin.mp4"], check=True)
    for f in ("v.mp4", "m.wav"): os.remove(OUT+"/"+f)
asyncio.run(main(static=[float(a) for a in sys.argv[1:]] or None))
