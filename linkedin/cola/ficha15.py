import asyncio, subprocess, sys, os
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/bitacora")
from playwright.async_api import async_playwright
from gen import BASE
import music, numpy as np
OUT = os.path.dirname(os.path.abspath(__file__)) + "/ficha15"
os.makedirs(OUT, exist_ok=True)
D, FPS = 18.0, 30
rows = "".join(f'<tr id="r{i}"><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for i, (a, b, c) in enumerate([
    ("Ø32 · vástago 12", "483 N (≈ 49 kgf)", "415 N (≈ 42 kgf)"),
    ("Ø50 · vástago 20", "1.178 N (≈ 120 kgf)", "990 N (≈ 101 kgf)"),
    ("Ø63 · vástago 20", "1.870 N (≈ 191 kgf)", "1.682 N (≈ 171 kgf)")]))
body = f'''<div class="num" style="font-size:40px">Ficha #15</div><span class="tag">FICHA DE CAMPO · NEUMÁTICA + PLC</span>
<h1 style="font-size:44px;margin-top:16px">Se va la luz: <span class="hl">¿dónde queda el cilindro?</span></h1>
<div style="font-family:Kalam;font-size:27px;margin-top:4px">Cilindro de doble efecto, válvula 5/2 y finales de carrera A+ / A−.</div>
<div style="position:relative;margin-top:10px;border:5px solid #FF6B2C;border-radius:14px;background:#FFFDF7;padding:6px">
<canvas id="c" width="866" height="420" style="display:block"></canvas></div>
<div class="card" style="margin-top:12px;padding:12px 22px"><div class="who">LA VÁLVULA DECIDE, NO EL PLC</div>
<p style="font-size:24px;line-height:1.3"><b>5/2 doble solenoide (biestable):</b> tiene memoria; sin energía <b style="background:#FFE14D;padding:0 6px">se queda donde estaba</b>.<br><b>5/2 con resorte (monoestable):</b> sin energía <b style="background:#FFE14D;padding:0 6px">vuelve a reposo</b>.</p></div>
<table style="width:100%;border-collapse:collapse;margin-top:12px;font-family:Kalam;font-size:24px;text-align:center;background:#FFFDF7">
<tr style="background:#1E1E1E;color:#FFE14D;font-family:Marker;font-size:20px"><td>Cilindro a 6 bar</td><td>Avance F = P × A</td><td>Retorno (A − vástago)</td></tr>{rows}</table>
<style>table td{{border:3px solid #FF6B2C;padding:0}} tr.on td{{background:#FFE14D;font-weight:700}}</style>
<div style="font-family:Kalam;font-size:16px;margin-top:4px;color:#666">Fuerza teórica, sin fricción ni contrapresión; en la práctica se dimensiona con margen. 1 kgf = 9,81 N.</div>
<div style="font-family:Kalam;font-size:24px;margin-top:8px;line-height:1.25"><b style="color:#FF6B2C">Lección:</b> elige la válvula por lo que debe pasar en un corte: sujetar la pieza (biestable) o volver a una posición segura (monoestable). En el PLC, enclava Q0.0 y Q0.1 para que nunca estén activas a la vez.</div>
<div class="card" style="margin-top:8px;padding:8px 22px;border-color:#2F6DB5"><div class="who">PROMPT IA (ChatGPT · Copilot · Gemini)</div>
<p style="font-size:22px;line-height:1.25">"Tengo un cilindro de doble efecto Ø[mm], vástago [mm], a [bar]. Calcula la fuerza de avance y de retorno, y dime si me conviene una 5/2 biestable o monoestable si ante un corte necesito que [se quede / vuelva a reposo]."</p></div>
<div style="position:absolute;left:0;right:0;bottom:-36px;display:flex;justify-content:space-between;font-family:Kalam;font-weight:700;font-size:27px"><span>Samuel Sánchez · <span style="color:#FF6B2C">IA con Samuel</span></span><span>Guárdala para el taller 📌</span></div>'''
JS = r'''<script>
const c=document.getElementById('c'),x=c.getContext('2d');
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
function rr(X,Y,W,H,r,f,s){x.beginPath();x.roundRect(X,Y,W,H,r);x.fillStyle=f;x.fill();if(s){x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke()}}
function led(X,Y,on,lab,col){x.fillStyle=on?(col||'#2E9E5B'):'#555';x.beginPath();x.arc(X,Y,9,0,7);x.fill();x.fillStyle='#eee';x.font='600 15px Inter';x.textAlign='left';x.fillText(lab,X+16,Y+5);x.textAlign='center'}
// fases: 0 avance, 1 retorno, 2 corte con biestable, 3 corte con monoestable
const N=['1. Marcha: Q0.0 → Y1 → avanza','2. A+ (I0.2) → Q0.1 → Y2 → retorna','3. Corte a mitad: biestable','4. Corte a mitad: monoestable'];
window.draw=function(tt){
 const t=Math.min(tt,13.19),k=Math.min(3,Math.floor(t/3.3)),u=(t-k*3.3)/3.3;
 let pos,y1=0,y2=0,cut=false,spool,mono=k==3;
 if(k==0){y1=u<0.7;pos=ez(u/0.7);spool=1}
 else if(k==1){y2=u<0.7;pos=1-ez(u/0.7);spool=0}
 else{ // avanza hasta la mitad y se corta
  if(u<0.35){y1=1;pos=ez(u/0.35)*0.5;spool=1}
  else{cut=true;spool=mono?0:1;pos=mono?0.5*(1-ez((u-0.35)/0.4)):0.5}}
 const A1=pos>0.97,A0=pos<0.03;
 x.clearRect(0,0,866,420);x.textAlign='center';
 // PLC
 rr(14,70,230,250,12,'#2B2B2B',1);x.fillStyle='#FFE14D';x.font='700 18px Inter';x.fillText('PLC',129,98);
 const on=!cut;
 led(40,130,on&&k==0&&u<0.1,'I0.0 Marcha');led(40,160,on&&A1,'I0.2 A+');led(40,190,on&&A0,'I0.3 A−');
 led(40,235,on&&y1,'Q0.0 → Y1','#FF6B2C');led(40,265,on&&y2,mono?'Q0.1 (sin uso)':'Q0.1 → Y2','#FF6B2C');
 x.fillStyle=cut?'#FF8A80':'#7CFC9A';x.font='700 15px Inter';x.fillText(cut?'SIN ENERGÍA':'24 VCC OK',129,305);
 // cables
 x.strokeStyle='#FF6B2C';x.lineWidth=3;x.setLineDash([6,5]);x.beginPath();x.moveTo(244,235);x.lineTo(300,235);x.lineTo(300,170);if(!mono){x.moveTo(244,265);x.lineTo(470,265);x.lineTo(470,170)}x.stroke();x.setLineDash([]);
 // valvula
 const vx=310,vy=110,vw=150,vh=60;
 rr(vx-32,vy,32,vh,6,(y1&&!cut)?'#FF6B2C':'#ccc',1);x.fillStyle='#1E1E1E';x.font='700 15px Inter';x.fillText('Y1',vx-16,vy+36);
 if(mono){x.strokeStyle='#1E1E1E';x.lineWidth=3;x.beginPath();for(let i=0;i<8;i++){x.lineTo(vx+vw+4+i*4,vy+(i%2?12:48))}x.stroke()}
 else{rr(vx+vw,vy,32,vh,6,(y2&&!cut)?'#FF6B2C':'#ccc',1);x.fillStyle='#1E1E1E';x.fillText('Y2',vx+vw+16,vy+36)}
 rr(vx,vy,vw,vh,6,'#FFFDF7',1);const sx=vx+10+spool*70;rr(sx,vy+12,60,36,6,'#7FA7D9',1);
 x.fillStyle='#2F6DB5';x.font='700 19px Inter';x.fillText(mono?'Válvula 5/2 con resorte':'Válvula 5/2 doble solenoide',690,42);
 // aire
 x.strokeStyle='#4FA3E0';x.lineWidth=6;x.beginPath();x.moveTo(vx+vw/2,vy+vh);x.lineTo(vx+vw/2,vy+110);x.stroke();
 x.fillStyle='#1E1E1E';x.font='700 15px Kalam';x.fillText('aire 6 bar',vx+vw/2,vy+128);
 // cilindro
 const cx=500,cy=150,cw=250,ch=90;
 rr(cx,cy,cw,ch,10,'#D6DBE1',1);
 const px=cx+20+pos*(cw-60);
 x.fillStyle='rgba(79,163,224,.35)';if(spool==1)x.fillRect(cx+4,cy+4,px-cx-4,ch-8);else x.fillRect(px+20,cy+4,cx+cw-px-24,ch-8);
 rr(px,cy+6,20,ch-12,4,'#555',1);
 x.fillStyle='#999';x.fillRect(px+20,cy+ch/2-8,cx+cw-px-20+80*pos+10,16);x.strokeStyle='#1E1E1E';x.lineWidth=3;x.strokeRect(px+20,cy+ch/2-8,cx+cw-px-20+80*pos+10,16);
 // mangueras
 x.strokeStyle='#4FA3E0';x.lineWidth=6;x.beginPath();x.moveTo(vx+40,vy);x.lineTo(vx+40,70);x.lineTo(cx+30,70);x.lineTo(cx+30,cy);x.moveTo(vx+110,vy);x.lineTo(vx+110,85);x.lineTo(cx+cw-30,85);x.lineTo(cx+cw-30,cy);x.stroke();
 // finales de carrera
 function ls(X,act,l){rr(X-22,cy+ch+18,44,28,6,act?'#2E9E5B':'#FFFDF7',1);x.fillStyle=act?'#fff':'#1E1E1E';x.font='700 15px Inter';x.fillText(l,X,cy+ch+38)}
 ls(cx+30,A0&&!cut,'A−');ls(cx+cw-30,A1&&!cut,'A+');
 // mensaje
 rr(14,14,500,44,10,cut?'#FBE3E1':'#FFFDF7',1);x.fillStyle=cut?'#E63946':'#2E9E5B';x.font='700 23px Kalam';x.fillText(N[k],264,44);
 if(cut){rr(500,300,340,90,12,mono?'#2E9E5B':'#E63946',1);x.fillStyle='#fff';x.font='700 22px Inter';
  x.fillText(mono?'Vuelve a A− (reposo)':'Se queda a la mitad',670,335);x.font='600 16px Inter';x.fillText(mono?'el resorte regresa la corredera':'la corredera no se mueve: memoria',670,365)}
 for(let i=0;i<3;i++)document.getElementById('r'+i).className=(tt>13.2&&i==1)?'on':'';
};</script>'''

async def main(static=None):
    html = "/home/claude/bitacora/ficha15.html"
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
        await pg.evaluate("draw(9.0)"); await pg.screenshot(path=OUT+"/imagen_linkedin.jpg", type="jpeg", quality=92)
        await b.close(); ff.stdin.close(); ff.wait()
    SR = music.SR; s = np.zeros(int(D*SR))
    for k in (3.3, 6.6, 9.9):
        cl = music.clank(); i = int(k*SR); s[i:i+len(cl)] += cl[:len(s)-i]
    music.write(OUT+"/m.wav", music.mix(D, "corporate", sfx=s))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",OUT+"/v.mp4","-i",OUT+"/m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",OUT+"/video_linkedin.mp4"], check=True)
    for f in ("v.mp4", "m.wav"): os.remove(OUT+"/"+f)
asyncio.run(main(static=[float(a) for a in sys.argv[1:]] or None))
