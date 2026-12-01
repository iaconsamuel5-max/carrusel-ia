import asyncio, subprocess, sys, os
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/bitacora")
from playwright.async_api import async_playwright
from gen import BASE
import music, numpy as np
OUT = os.path.dirname(os.path.abspath(__file__)) + "/ficha13"
os.makedirs(OUT, exist_ok=True)
D, FPS = 13.2, 30
rows = "".join(f'<tr id="r{i}"><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for i, (a, b, c, d, e) in enumerate([
    ("pH 3", "0,001", "100 mol", "4 kg", "0,2 sacos"),
    ("pH 2", "0,01", "1.000 mol", "40 kg", "1,6 sacos"),
    ("pH 1", "0,1", "10.000 mol", "400 kg", "16 sacos")]))
body = f'''<div class="num" style="font-size:40px">Ficha #13</div><span class="tag">FICHA DE CAMPO · QUÍMICA</span>
<h1 style="font-size:44px;margin-top:16px">pH 2 no es <span class="hl">"un poquito"</span> más ácido</h1>
<div style="font-family:Kalam;font-size:27px;margin-top:4px">Cada punto de pH es ×10… y también la soda que pagas para neutralizar.</div>
<div style="position:relative;margin-top:10px;border:5px solid #FF6B2C;border-radius:14px;background:#FFFDF7;padding:6px">
<canvas id="c" width="866" height="400" style="display:block"></canvas></div>
<div class="card" style="margin-top:12px;padding:12px 22px"><div class="who">pH = −log[H⁺] · NaOH + HCl → NaCl + H₂O (1 mol : 1 mol)</div>
<p style="font-size:29px;font-family:Inter;font-weight:700;line-height:1.3">NaOH (kg) = 10<sup>−pH</sup> × V (L) × 40 ÷ 1.000</p>
<p style="font-size:24px">100 m³ a pH 2: 0,01 × 100.000 × 40 ÷ 1.000 = <b style="background:#FFE14D;padding:0 8px">40 kg de NaOH</b></p></div>
<table style="width:100%;border-collapse:collapse;margin-top:12px;font-family:Kalam;font-size:24px;text-align:center;background:#FFFDF7">
<tr style="background:#1E1E1E;color:#FFE14D;font-family:Marker;font-size:20px"><td>Efluente</td><td>[H⁺] mol/L</td><td>H⁺ en 100 m³</td><td>NaOH a pH 7</td><td>Sacos de 25 kg</td></tr>{rows}</table>
<style>table td{{border:3px solid #FF6B2C;padding:0}} tr.on td{{background:#FFE14D;font-weight:700}}</style>
<div style="font-family:Kalam;font-size:16px;margin-top:4px;color:#666">Supuesto: ácido fuerte (HCl) sin tampones, NaOH puro. Con ácidos débiles o sales tampón, haz la curva de titulación del efluente.</div>
<div style="font-family:Kalam;font-size:24px;margin-top:8px;line-height:1.25"><b style="color:#FF6B2C">Lección:</b> en un efluente, "un punto" de pH es un orden de magnitud. Dosificar a ojo te deja corto o te pasa a pH alto (también fuera de norma). Controla con medidor calibrado y dosificación proporcional, y agrega la soda despacio: la neutralización libera calor.</div>
<div class="card" style="margin-top:8px;padding:8px 22px;border-color:#2F6DB5"><div class="who">PROMPT IA (ChatGPT · Copilot · Gemini)</div>
<p style="font-size:22px;line-height:1.25">"Tengo [m³] de efluente a pH [__] con [ácido]. Calcula cuánta soda (o cal) necesito para llevarlo a pH [__], dime si debo hacer curva de titulación y qué cuidados de seguridad tener."</p></div>
<div style="position:absolute;left:0;right:0;bottom:-36px;display:flex;justify-content:space-between;font-family:Kalam;font-weight:700;font-size:27px"><span>Samuel Sánchez · <span style="color:#FF6B2C">IA con Samuel</span></span><span>Guárdala para el taller 📌</span></div>'''
JS = r'''<script>
const c=document.getElementById('c'),x=c.getContext('2d');
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
const fmt=(v,d)=>v.toFixed(d).replace('.',',');
function rr(X,Y,W,H,r,f,s){x.beginPath();x.roundRect(X,Y,W,H,r);x.fillStyle=f;x.fill();if(s){x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke()}}
const PH=[3,2,1],KG=[4,40,400],COLS=['#F2B33D','#FF6B2C','#E63946'];
let rnd=[];for(let i=0;i<400;i++)rnd.push([Math.random(),Math.random(),Math.random()*6.28]);
window.draw=function(t){
 const k=Math.min(2,Math.floor(t/4.4)),u=t-k*4.4,e=ez(u/1.0);
 const ph=k?PH[k-1]+(PH[k]-PH[k-1])*e:PH[0],kg=k?KG[k-1]+(KG[k]-KG[k-1])*e:KG[0];
 x.clearRect(0,0,866,392);x.textAlign='center';
 // vaso
 const VX=40,VY=60,VW=230,VH=280;
 const liq=x.createLinearGradient(0,VY,0,VY+VH);const cc=COLS[Math.min(2,Math.round(3-ph))]||COLS[0];liq.addColorStop(0,cc+'55');liq.addColorStop(1,cc+'aa');
 x.fillStyle=liq;x.fillRect(VX+6,VY+50,VW-12,VH-56);
 const n=Math.round(4*Math.pow(10,(3-ph)));const nd=Math.min(400,n);
 for(let i=0;i<nd;i++){const r=rnd[i];const px=VX+16+r[0]*(VW-32)+Math.sin(t*2+r[2])*4,py=VY+60+r[1]*(VH-76)+Math.cos(t*2+r[2])*4;
  x.fillStyle='#B3001B';x.font=(nd>100?'700 11px':'700 15px')+' Inter';x.fillText('H⁺',px,py)}
 x.lineWidth=5;x.strokeStyle='#1E1E1E';x.beginPath();x.moveTo(VX,VY);x.lineTo(VX,VY+VH);x.lineTo(VX+VW,VY+VH);x.lineTo(VX+VW,VY);x.stroke();
 x.fillStyle='#1E1E1E';x.font='700 19px Kalam';x.fillText('efluente · 100 m³',VX+VW/2,VY+VH+26);
 // pHmetro
 rr(VX+VW-90,14,120,70,10,'#2B2B2B',1);x.fillStyle='#7CFC9A';x.font='700 30px Inter';x.fillText('pH '+fmt(ph,1),VX+VW-30,52);x.font='600 13px Inter';x.fillStyle='#ddd';x.fillText('×'+Math.round(Math.pow(10,3-ph))+' H⁺ vs pH 3',VX+VW-30,73);
 x.strokeStyle='#1E1E1E';x.lineWidth=4;x.beginPath();x.moveTo(VX+VW-40,84);x.lineTo(VX+VW-60,200);x.stroke();
 // escala log
 const SX=310,SY=40,SW=90,SH=300;
 for(let p=1;p<=7;p++){const y=SY+(p-1)/6*SH;x.fillStyle=['#E63946','#FF6B2C','#F2B33D','#F7DC6F','#A9DFBF','#7FD8BE','#5DADE2'][p-1];x.fillRect(SX,y,SW/2,SH/6);
  x.fillStyle='#1E1E1E';x.font='700 16px Inter';x.textAlign='left';x.fillText('pH '+p,SX+SW/2+6,y+20);x.font='600 12px Inter';x.fillStyle='#555';x.fillText('10⁻'+'¹²³⁴⁵⁶⁷'[p-1]+' mol/L',SX+SW/2+6,y+36)}
 x.strokeStyle='#1E1E1E';x.lineWidth=3;x.strokeRect(SX,SY,SW/2,SH);
 const ay=SY+(ph-1)/6*SH+SH/12;x.beginPath();x.moveTo(SX-4,ay);x.lineTo(SX-20,ay-10);x.lineTo(SX-20,ay+10);x.closePath();x.fillStyle='#1E1E1E';x.fill();
 x.textAlign='center';x.fillStyle='#1E1E1E';x.font='700 17px Kalam';x.fillText('escala log',SX+40,SY-14);
 // sacos de soda
 const BX=520,BY=330;x.font='700 19px Kalam';x.fillText('soda (NaOH) para llevar a pH 7',BX+165,40);
 const bags=kg/25,full=Math.floor(bags),part=bags-full;
 let drawn=0;for(let i=0;i<Math.ceil(bags);i++){const col=i%6,row=Math.floor(i/6);const X=BX+col*54,Y=BY-50-row*52;const f=i<full?1:part;
  rr(X,Y,46,46,8,'rgba(0,0,0,.06)',0);rr(X,Y+46*(1-f),46,46*f,8,'#FFFDF7',1);if(f>0.4){x.fillStyle='#2F6DB5';x.font='700 12px Inter';x.fillText('NaOH',X+23,Y+28)}}
 rr(BX+40,BY+6,250,54,10,'#2B2B2B',1);x.fillStyle='#FFE14D';x.font='700 28px Inter';x.fillText(Math.round(kg)+' kg',BX+165,BY+43);
 for(let i=0;i<3;i++)document.getElementById('r'+i).className=i==k?'on':'';
};</script>'''

async def main(static=None):
    html = "/home/claude/bitacora/ficha13.html"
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
        await pg.evaluate("draw(11.5)"); await pg.screenshot(path=OUT+"/imagen_linkedin.jpg", type="jpeg", quality=92)
        await b.close(); ff.stdin.close(); ff.wait()
    SR = music.SR; s = np.zeros(int(D*SR))
    for k in (4.4, 8.8):
        cl = music.clank(); i = int(k*SR); s[i:i+len(cl)] += cl[:len(s)-i]
    music.write(OUT+"/m.wav", music.mix(D, "corporate", sfx=s))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",OUT+"/v.mp4","-i",OUT+"/m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",OUT+"/video_linkedin.mp4"], check=True)
    for f in ("v.mp4", "m.wav"): os.remove(OUT+"/"+f)
asyncio.run(main(static=[float(a) for a in sys.argv[1:]] or None))
