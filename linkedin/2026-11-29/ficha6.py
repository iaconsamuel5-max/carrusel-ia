import asyncio, subprocess, sys
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/bitacora")
from playwright.async_api import async_playwright
from gen import BASE
import music, numpy as np
D, FPS = 14.0, 30
rows="".join(f'<tr id="r{i}"><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for i,(a,b,c) in enumerate([
 ("2 hilos","+0,86 Ω → +2,3 °C","solo cables muy cortos"),
 ("3 hilos","≈ 0 (cables iguales)","el estándar en planta"),
 ("4 hilos","≈ 0","laboratorio y calibración")]))
body=f'''<div class="num" style="font-size:40px">Ficha #6</div><span class="tag">FICHA DE CAMPO · INSTRUMENTACIÓN</span>
<h1 style="font-size:62px;margin-top:16px;white-space:nowrap">La <span class="hl">Pt100</span> y sus cables</h1>
<div style="font-family:Kalam;font-size:29px;margin-top:2px">100 Ω a 0 °C… y cada ohmio de cable son ~2,6 °C de mentira.</div>
<div style="position:relative;margin-top:8px;border:5px solid #FF6B2C;border-radius:14px;background:#FFFDF7;padding:6px">
<canvas id="c" width="866" height="440" style="display:block"></canvas></div>
<div class="card" style="margin-top:10px;padding:10px 22px"><div class="who">PRINCIPIO · IEC 60751 (Callendar-Van Dusen, t ≥ 0 °C)</div>
<p style="font-size:30px;font-family:Inter;font-weight:700;line-height:1.3">R = 100 · (1 + A·t + B·t²) &nbsp;≈ 0,385 Ω/°C</p>
<p style="font-size:25px">A = 3,9083×10⁻³ · B = −5,775×10⁻⁷ → a 100 °C: R = 138,51 Ω<br>2 hilos × 25 m (Cu 1 mm², 0,43 Ω c/u): +0,86 Ω → lee <b style="background:#FFE14D;padding:0 8px">102,3 °C</b></p></div>
<table style="width:100%;border-collapse:collapse;margin-top:10px;font-family:Kalam;font-size:26px;text-align:center;background:#FFFDF7">
<tr style="background:#1E1E1E;color:#FFE14D;font-family:Marker;font-size:24px"><td>Conexión</td><td>Error con 25 m</td><td>¿Dónde?</td></tr>{rows}</table>
<style>table td{{border:3px solid #FF6B2C;padding:0}} tr.on td{{background:#FFE14D;font-weight:700}}</style>
<div style="font-family:Kalam;font-size:25px;margin-top:10px;line-height:1.22"><b style="color:#FF6B2C">Lección:</b> la tolerancia de una Pt100 clase B a 100 °C es ±0,8 °C (clase A: ±0,35 °C). Con 2 hilos y 25 m el cable solo ya mete +2,3 °C, casi el triple. Usa 3 hilos del mismo calibre y largo, o 4 hilos para calibrar.</div>
<div class="card" style="margin-top:8px;padding:8px 22px;border-color:#2F6DB5"><div class="who">PROMPT IA (ChatGPT · Copilot · Gemini)</div>
<p style="font-size:23px;line-height:1.25">"Tengo una Pt100 a [m] de cable de [mm²] en conexión de [2/3/4] hilos. Calcula el error por el cable a [°C] y compáralo con la tolerancia clase A y B de IEC 60751."</p></div>
<div style="position:absolute;left:0;right:0;bottom:-36px;display:flex;justify-content:space-between;font-family:Kalam;font-weight:700;font-size:27px"><span>Samuel Sánchez · <span style="color:#FF6B2C">IA con Samuel</span></span><span>Guárdala para el taller 📌</span></div>'''
JS = r'''<script>
const c=document.getElementById('c'),x=c.getContext('2d');
const A=3.9083e-3,B=-5.775e-7,RL=0.43;
const R=t=>100*(1+A*t+B*t*t), inv=r=>(-A+Math.sqrt(A*A-4*B*(1-r/100)))/(2*B);
const fmt=(v,d)=>v.toFixed(d).replace('.',',').replace('-','−');
function rr(X,Y,W,H,r,f,s){x.beginPath();x.roundRect(X,Y,W,H,r);x.fillStyle=f;x.fill();if(s){x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke()}}
function sm(e){e=Math.max(0,Math.min(1,e));return e*e*(3-2*e)}
function temp(t){return 20+80*sm(t/4.2);}            // 20 -> 100 °C y se queda
function hilos(t){return t<5.2?3:(t<9.0?2:(t<11.6?3:4));}
function tcol(T){const u=Math.max(0,Math.min(1,(T-20)/100));return `rgb(${Math.round(70+185*u)},${Math.round(140-60*u)},${Math.round(220-180*u)})`}
let flow=0,cur=0,lastT=0;
window.draw=function(t){
 const T=temp(t),n=hilos(t),Rs=R(T),Rm=Rs+(n==2?2*RL:0),Tl=inv(Rm);let err=Tl-T;if(Math.abs(err)<0.05)err=0;
 flow+=(t-lastT)*120;cur+=(t-lastT)*90;lastT=t;
 x.clearRect(0,0,866,440);x.textAlign='center';
 // tubería con fluido
 x.fillStyle=tcol(T);x.fillRect(20,120,240,90);
 for(let k=0;k<9;k++){const px=20+((flow+k*30)%240);x.beginPath();x.arc(px,140+((k*37)%55),6,0,7);x.fillStyle='rgba(255,255,255,.55)';x.fill();}
 x.lineWidth=6;x.strokeStyle='#1E1E1E';x.beginPath();x.moveTo(20,120);x.lineTo(260,120);x.moveTo(20,210);x.lineTo(260,210);x.stroke();
 x.fillStyle='#1E1E1E';x.font='700 22px Kalam';x.fillText('fluido → '+fmt(T,1)+' °C real',140,240);
 // termopozo y elemento
 rr(126,50,28,130,8,'#C9CED6',1);rr(108,10,64,58,8,'#8A939E',1);
 x.strokeStyle='#FF6B2C';x.lineWidth=4;x.beginPath();x.moveTo(140,120);for(let k=0;k<6;k++){x.lineTo(k%2?132:148,128+k*8);}x.stroke();
 x.fillStyle='#1E1E1E';x.font='700 22px Kalam';x.textAlign='left';x.fillText('Pt100',172,165);x.textAlign='center';
 // cables
 const cols=['#C0392B','#C0392B','#FFFFFF','#FFFFFF'],ys=[24,32,40,48].slice(0,n);
 const x0=168,x1=520,lab=n==2?'2 hilos':(n==3?'3 hilos':'4 hilos');
 const W=n==2?['#C0392B','#F4F4F4']:(n==3?['#C0392B','#C0392B','#F4F4F4']:['#C0392B','#C0392B','#F4F4F4','#F4F4F4']);
 const yy=k=>22+k*13;
 W.forEach((cl,k)=>{x.lineWidth=9;x.strokeStyle='#1E1E1E';x.beginPath();x.moveTo(168,yy(k));x.lineTo(530,yy(k));x.stroke();
   x.lineWidth=5;x.strokeStyle=cl;x.beginPath();x.moveTo(168,yy(k));x.lineTo(530,yy(k));x.stroke();});
 for(let k=0;k<6;k++){const f=((cur/360+k/6)%1);x.beginPath();x.arc(530-(530-168)*f,yy(0),5,0,7);x.fillStyle='#FF6B2C';x.fill();
   x.beginPath();x.arc(168+(530-168)*f,yy(W.length-1),5,0,7);x.fillStyle='#FF6B2C';x.fill();}
 rr(250,82,200,40,10,n==2?'#FFE0D6':'#E3F1E0',0);x.fillStyle=n==2?'#C0392B':'#2E7D32';x.font='700 24px Inter';x.fillText(lab+' · 25 m',350,110);
 x.font='700 21px Kalam';x.textAlign='left';
 if(n==2){x.fillStyle='#C0392B';x.fillText('0,43 + 0,43 =',285,152);x.fillText('0,86 Ω de más',285,176);}
 else{x.fillStyle='#2E7D32';if(n==3){x.fillText('el 3.er hilo',285,152);x.fillText('descuenta el cable',285,176);}else{x.fillText('2 llevan corriente,',285,152);x.fillText('2 miden tensión',285,176);}}
 x.textAlign='center';
 // transmisor / display
 rr(530,14,320,190,18,'#2B2B2B',1);rr(548,30,284,72,8,'#C8D8C0',1);
 x.fillStyle='#1E1E1E';x.font='700 44px Inter';x.fillText(fmt(Tl,1)+' °C',690,82);
 x.fillStyle='#FFE14D';x.font='700 22px Inter';x.fillText('R medida: '+fmt(Rm,2)+' Ω',690,134);
 const bad=Math.abs(err)>0.5;rr(560,150,260,40,10,bad?'#C0392B':'#2E7D32',0);
 x.fillStyle='#fff';x.font='700 22px Inter';x.fillText('error: '+(err>=0?'+':'')+fmt(err,1)+' °C'+(bad?'  ✗':'  ✓'),690,178);
 // curva R vs T
 const GX=112,GY=262,GW=718,GH=150,gx=v=>GX+v/200*GW,gy=r=>GY+GH-(r-90)/(180-90)*GH;
 x.strokeStyle='#1E1E1E';x.lineWidth=3;x.beginPath();x.moveTo(GX,GY);x.lineTo(GX,GY+GH);x.lineTo(GX+GW,GY+GH);x.stroke();
 x.font='600 18px Inter';x.fillStyle='#1E1E1E';[0,50,100,150,200].forEach(v=>x.fillText(v+' °C',gx(v),GY+GH+22));
 x.textAlign='right';[100,138.51,175.86].forEach(r=>{x.fillText(fmt(r,r==100?0:2)+' Ω',GX-6,gy(r)+6)});x.textAlign='center';
 x.strokeStyle='#FF6B2C';x.lineWidth=5;x.beginPath();for(let v=0;v<=200;v+=4){const p=[gx(v),gy(R(v))];v?x.lineTo(...p):x.moveTo(...p)}x.stroke();
 x.setLineDash([6,6]);x.lineWidth=2;x.strokeStyle='#888';x.beginPath();x.moveTo(gx(T),gy(Rs));x.lineTo(gx(T),GY+GH);x.moveTo(GX,gy(Rs));x.lineTo(gx(T),gy(Rs));x.stroke();x.setLineDash([]);
 x.beginPath();x.arc(gx(T),gy(Rs),10,0,7);x.fillStyle='#2E7D32';x.fill();
 if(n==2){x.beginPath();x.arc(gx(Tl),gy(Rm),10,0,7);x.fillStyle='#C0392B';x.fill();x.font='700 19px Kalam';x.textAlign='left';x.fillText('lo que lee: '+fmt(Tl,1)+' °C',gx(Tl)+16,gy(Rm)-8);x.textAlign='center';}
 x.font='700 19px Kalam';x.fillStyle='#2E7D32';x.textAlign='left';x.fillText('real',gx(T)+14,gy(Rs)+26);x.textAlign='center';
 x.fillStyle='#555';x.font='700 18px Kalam';x.fillText('≈ 0,385 Ω por °C',gx(38),gy(R(38))-18);
 for(let k=0;k<3;k++)document.getElementById('r'+k).className=(t>=5.2&&k==n-2)?'on':'';
};
</script>'''
async def main(static=None):
    open("/home/claude/bitacora/ficha_anim.html","w").write(BASE.replace("BODY",body).replace("height:1350px","height:1440px").replace("</body>",JS+"</body>"))
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await b.new_page(viewport={"width":1080,"height":1440})
        await pg.goto("file:///home/claude/bitacora/ficha_anim.html"); await pg.wait_for_timeout(800)
        if static is not None:
            for f in range(0,int(static*FPS)+1): await pg.evaluate(f"draw({f/FPS})")
            await pg.screenshot(path=f"/home/claude/bitacora/frame_{static}.jpg",type="jpeg",quality=90); await b.close(); return
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","/home/claude/bitacora/v.mp4"],stdin=subprocess.PIPE)
        for f in range(int(D*FPS)):
            await pg.evaluate(f"draw({f/FPS})"); ff.stdin.write(await pg.screenshot(type="jpeg",quality=92))
        await b.close(); ff.stdin.close(); ff.wait()
    SR=music.SR; s=np.zeros(int(D*SR))
    for tk in (5.2,9.0,11.6):
        cl=music.clank(); i=int(tk*SR); s[i:i+len(cl)]+=cl[:len(s)-i]
    music.write("/home/claude/bitacora/m.wav",music.mix(D,"corporate",sfx=s))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/home/claude/bitacora/v.mp4","-i","/home/claude/bitacora/m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","/home/claude/bitacora/video_linkedin.mp4"],check=True)
asyncio.run(main(static=float(sys.argv[1]) if len(sys.argv)>1 else None))
