import asyncio, subprocess, sys, os, json, numpy as np
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
import music
from playwright.async_api import async_playwright
D=json.load(open('/home/claude/taller3d/datos.json'))
F="file:///home/claude/taller3d/node_modules/@fontsource"
CSS=f"""
@font-face{{font-family:Inter;src:url({F}/inter/files/inter-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Inter;src:url({F}/inter/files/inter-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Inter;src:url({F}/inter/files/inter-latin-900-normal.woff2);font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1440px;overflow:hidden;background:#EEF2F7;font-family:Inter;color:#102A43;position:relative}}
.hdr{{position:absolute;left:0;right:0;top:0;height:300px;background:linear-gradient(135deg,#0B2545,#13315C);padding:46px 60px;color:#fff}}
.tag{{display:inline-block;font:700 22px Inter;letter-spacing:3px;color:#5CE1E6;border:2px solid #5CE1E6;border-radius:30px;padding:7px 18px}}
.num{{position:absolute;right:60px;top:52px;font:900 28px Inter;color:#8DA9C4}}
h1{{font:900 56px/1.05 Inter;margin-top:20px;letter-spacing:-1px}} h1 span{{color:#5CE1E6}}
.sub{{font:400 27px Inter;color:#C7D6E6;margin-top:10px}}
.card{{position:absolute;background:#fff;border-radius:22px;box-shadow:0 6px 24px rgba(16,42,67,.10)}}
#chart{{left:40px;right:40px;top:330px;height:600px;padding:22px 26px}}
.ct{{font:700 24px Inter;color:#486581}}
canvas{{display:block;margin-top:8px}}
.steps{{position:absolute;left:40px;right:40px;top:955px;display:flex;gap:14px}}
.st{{flex:1;background:#fff;border-radius:16px;padding:14px 12px;text-align:center;font:700 22px Inter;color:#829AB1;border:3px solid transparent;box-shadow:0 4px 14px rgba(16,42,67,.08)}}
.st b{{display:block;font:900 30px Inter;color:#BCCCDC}}
.st.on{{border-color:#2F80ED;color:#102A43}} .st.on b{{color:#2F80ED}}
#res{{left:40px;right:40px;top:1090px;height:200px;padding:22px 30px;display:flex;gap:26px;align-items:center}}
.kpi{{flex:1}} .kpi .l{{font:700 20px Inter;color:#829AB1;letter-spacing:1px}} .kpi .v{{font:900 46px Inter;margin-top:4px}} .kpi .d{{font:400 21px Inter;color:#486581;margin-top:2px}}
.prompt{{position:absolute;left:40px;right:40px;top:1306px;font:400 20px/1.3 Inter;color:#486581}} .prompt b{{color:#2F80ED}}
.foot{{position:absolute;left:40px;right:40px;bottom:22px;display:flex;justify-content:space-between;font:700 22px Inter;color:#829AB1}} .foot b{{color:#FF6B2C}}
.sim{{position:absolute;right:66px;top:350px;font:700 17px Inter;color:#829AB1;background:#EEF2F7;border-radius:14px;padding:5px 12px}}
"""
def page(tag,num,h1,sub,ctitle,kpis,prompt,js):
    k="".join(f'<div class="kpi" id="k{i}"><div class="l">{a}</div><div class="v" style="color:{c}">{b}</div><div class="d">{d}</div></div>' for i,(a,b,c,d) in enumerate(kpis))
    st="".join(f'<div class="st" id="s{i}"><b>{i+1}</b>{s}</div>' for i,s in enumerate(["Medir","Graficar","Analizar","Decidir"]))
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>
<div class="hdr"><span class="tag">{tag}</span><span class="num">{num}</span><h1>{h1}</h1><div class="sub">{sub}</div></div>
<div class="card" id="chart"><div class="ct">{ctitle}</div><canvas id="c" width="948" height="520"></canvas></div><div class="sim">Datos simulados para el ejemplo</div>
<div class="steps">{st}</div><div class="card" id="res">{k}</div>
<div class="prompt"><b>PROMPT IA:</b> {prompt}</div>
<div class="foot"><span>Samuel Sánchez · <b>IA con Samuel</b></span><span>Guárdalo para el taller 📌</span></div>
<script>const D={json.dumps(D)};const c=document.getElementById('c'),x=c.getContext('2d');
const ez=v=>{{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)}};const fmt=(v,d)=>v.toFixed(d).replace('.',',');
function axes(X0,Y0,W,H,xt,yt,xl,yl,px,py){{x.strokeStyle='#D9E2EC';x.lineWidth=1;x.font='600 17px Inter';x.fillStyle='#829AB1';
 yt.forEach(v=>{{x.beginPath();x.moveTo(X0,py(v));x.lineTo(X0+W,py(v));x.stroke();x.textAlign='right';x.fillText(String(v).replace('.',','),X0-8,py(v)+6)}});
 xt.forEach(v=>{{x.textAlign='center';x.fillText(v,px(v),Y0+H+24)}});x.fillStyle='#486581';x.font='700 18px Inter';x.textAlign='center';x.fillText(xl,X0+W/2,Y0+H+50);x.save();x.translate(X0-56,Y0+H/2);x.rotate(-Math.PI/2);x.fillText(yl,0,0);x.restore()}}
function steps(k){{for(let i=0;i<4;i++)document.getElementById('s'+i).className='st'+(i<=k?' on':'')}}
function kp(i,o){{const e=document.getElementById('k'+i);e.style.opacity=o;e.style.transform=`translateY(${{(1-o)*20}}px)`}}
{js}</script></body></html>"""

J1=r"""
const X0=80,Y0=20,W=840,H=430,px=w=>X0+(w-0)/34*W,py=v=>Y0+H-(v-0)/8*H;
window.draw=function(t){x.clearRect(0,0,948,520);
 axes(X0,Y0,W,H,[0,5,10,15,20,25,30],[0,2,4,6,8],'semana','vibración (mm/s RMS)',px,py);
 // zonas
 x.fillStyle='rgba(235,87,87,.10)';x.fillRect(X0,py(8),W,py(7.1)-py(8));
 x.strokeStyle='#EB5757';x.lineWidth=3;x.setLineDash([10,7]);x.beginPath();x.moveTo(X0,py(7.1));x.lineTo(X0+W,py(7.1));x.stroke();x.setLineDash([]);
 x.fillStyle='#EB5757';x.font='700 19px Inter';x.textAlign='left';x.fillText('alarma: 7,1 mm/s',X0+10,py(7.1)-10);
 const n=Math.min(20,Math.floor(t/3.4*20));
 x.strokeStyle='#2F80ED';x.lineWidth=3;x.beginPath();for(let i=0;i<n;i++){const X=px(i+1),Y=py(D.v[i]);i?x.lineTo(X,Y):x.moveTo(X,Y)}x.stroke();
 for(let i=0;i<n;i++){x.beginPath();x.arc(px(i+1),py(D.v[i]),7,0,7);x.fillStyle=i>=11?'#F2994A':'#2F80ED';x.fill()}
 const r=ez((t-4.6)/2.2);if(r>0){const x1=15,x2=15+(D.cross-15)*r;x.strokeStyle='#9B51E0';x.lineWidth=4;x.setLineDash([4,6]);x.beginPath();x.moveTo(px(x1),py(D.m*x1+D.b));x.lineTo(px(x2),py(D.m*x2+D.b));x.stroke();x.setLineDash([]);
  x.fillStyle='#9B51E0';x.font='700 19px Inter';x.textAlign='left';x.fillText('tendencia (regresión lineal)',px(20.5),py(D.m*21+D.b)+36)}
 if(t>7){const a=ez((t-7)/0.6);x.globalAlpha=a;x.fillStyle='rgba(155,81,224,.12)';x.fillRect(px(20),Y0,px(D.cross)-px(20),H);
  x.beginPath();x.arc(px(D.cross),py(7.1),11,0,7);x.fillStyle='#9B51E0';x.fill();x.fillStyle='#4A2373';x.font='900 24px Inter';x.textAlign='center';x.fillText('≈ 11 semanas',(px(20)+px(D.cross))/2,py(6.35));x.font='600 18px Inter';x.fillText('para planear el cambio',(px(20)+px(D.cross))/2,py(6.35)+26);x.globalAlpha=1}
 if(n>12){x.fillStyle='#C25E00';x.font='700 18px Inter';x.textAlign='left';x.fillText('empieza a subir (sem. 12)',px(8.5),py(2.95))}
 steps(t<3.4?0:t<4.6?1:t<7?2:3);kp(0,ez((t-7.3)/0.5));kp(1,ez((t-8.3)/0.5));kp(2,ez((t-9.3)/0.5));};"""
K1=[("SIN DATOS (ejemplo)","48 h","#EB5757","falla en marcha: rodamiento, sello y parada"),("CON DATOS (ejemplo)","4 h","#27AE60","cambio de rodamiento en parada programada"),("HERRAMIENTA","Excel","#2F80ED","o Power BI / Python: una línea de tendencia")]
P1="\"Te paso el histórico semanal de vibración de mi bomba [semana, mm/s]. Ajusta la tendencia, dime en cuántas semanas cruzaría [umbral] y qué tan confiable es.\""
J2=r"""
const X0=80,Y0=20,W=840,H=430,px=v=>X0+(v-21)/13*W,py=v=>Y0+H-(v-100)/250*H;
window.draw=function(t){x.clearRect(0,0,948,520);
 axes(X0,Y0,W,H,[22,24,26,28,30,32,34],[100,150,200,250,300,350],'temperatura exterior (°C)','energía del chiller (kWh/día)',px,py);
 const n1=Math.min(40,Math.floor(t/3.0*40));
 for(let i=0;i<n1;i++){x.beginPath();x.arc(px(D.T[i]),py(D.k[i]),7,0,7);x.fillStyle='#2F80ED';x.globalAlpha=.85;x.fill();x.globalAlpha=1}
 const r=ez((t-3.2)/1.4);if(r>0){const a=22,b=22+11*r;x.fillStyle='rgba(39,174,96,.13)';x.beginPath();x.moveTo(px(a),py(D.m2*a+D.b2+2*D.sd));x.lineTo(px(b),py(D.m2*b+D.b2+2*D.sd));x.lineTo(px(b),py(D.m2*b+D.b2-2*D.sd));x.lineTo(px(a),py(D.m2*a+D.b2-2*D.sd));x.fill();
  x.strokeStyle='#27AE60';x.lineWidth=4;x.beginPath();x.moveTo(px(a),py(D.m2*a+D.b2));x.lineTo(px(b),py(D.m2*b+D.b2));x.stroke();
  x.fillStyle='#1E8449';x.font='700 19px Inter';x.textAlign='left';x.fillText('lo normal: modelo de los primeros 40 días',px(22.2),py(330))}
 const n2=Math.max(0,Math.min(20,Math.floor((t-5.0)/2.2*20)));
 for(let i=40;i<40+n2;i++){const e=D.k[i]-(D.m2*D.T[i]+D.b2)>2*D.sd;x.beginPath();x.arc(px(D.T[i]),py(D.k[i]),8,0,7);x.fillStyle=e?'#EB5757':'#F2994A';x.fill();if(e){x.strokeStyle='#fff';x.lineWidth=2;x.stroke()}}
 if(t>7.4){const a=ez((t-7.4)/0.6);x.globalAlpha=a;x.fillStyle='#fff';x.strokeStyle='#EB5757';x.lineWidth=3;x.beginPath();x.roundRect(px(22.3),py(300)-6,500,92,12);x.fill();x.stroke();
  x.fillStyle='#B42318';x.font='900 25px Inter';x.textAlign='left';x.fillText('19 de 20 días nuevos fuera de lo normal',px(22.3)+16,py(300)+26);x.fillStyle='#486581';x.font='600 19px Inter';x.fillText('+17 % de consumo a igual temperatura',px(22.3)+16,py(300)+56);x.globalAlpha=1}
 steps(t<3.2?0:t<5.0?1:t<7.4?2:3);kp(0,ez((t-7.8)/0.5));kp(1,ez((t-8.8)/0.5));kp(2,ez((t-9.8)/0.5));};"""
K2=[("SE DETECTÓ","+17 %","#EB5757","+30 kWh/día ≈ 11.000 kWh/año si nadie lo ve"),("CAUSA","Condensador","#F2994A","sucio: se lavó en sitio (Ficha #10)"),("HERRAMIENTA","Regresión","#2F80ED","Excel, Power BI o Python")]
P2="\"Te paso mi consumo diario de energía y la temperatura exterior [fecha, kWh, °C]. Arma la línea base, márcame los días anormales y estima cuánto me cuestan al año.\""
PAGES={
 'datos1':page('DATOS EN CAMPO · MANTENIMIENTO','#1','La bomba avisó… <span>11 semanas antes</span>','Tendencia de vibración: de apagar incendios a planear.','Vibración semanal de una bomba (mm/s RMS)',K1,P1,J1),
 'datos2':page('DATOS EN CAMPO · ENERGÍA','#2','El dato que <span>delató la falla</span>','Línea base de consumo: lo que se sale, se investiga.','Consumo diario vs. temperatura exterior',K2,P2,J2)}
async def run(name,Dur,stills):
    open(f'{name}.html','w').write(PAGES[name])
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=await b.new_page(viewport={"width":1080,"height":1440})
        await pg.goto("file://"+os.path.abspath(f'{name}.html'));await pg.evaluate("document.fonts.ready");await pg.wait_for_timeout(600)
        if stills:
            for s in stills: await pg.evaluate(f"draw({s})");await pg.screenshot(path=f"{name}_f{s}.jpg",type="jpeg",quality=88)
            await b.close();return
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",name+"_v.mp4"],stdin=subprocess.PIPE)
        for f in range(int(Dur*30)):
            await pg.evaluate(f"draw({f/30})");ff.stdin.write(await pg.screenshot(type="jpeg",quality=92))
        await pg.evaluate(f"draw({Dur-0.5})");await pg.screenshot(path=name+"_portada.jpg",type="jpeg",quality=92)
        await b.close();ff.stdin.close();ff.wait()
    sfx=np.zeros(int(Dur*music.SR))
    for k in (4.6,7.2):
        cl=music.clank();i=int(k*music.SR);sfx[i:i+len(cl)]+=cl[:len(sfx)-i]
    music.write(name+"_a.wav",music.mix(Dur,"corporate",sfx=sfx))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",name+"_v.mp4","-i",name+"_a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",name+".mp4"],check=True)
    os.remove(name+"_v.mp4");os.remove(name+"_a.wav")
asyncio.run(run(sys.argv[1],12.0,[float(a) for a in sys.argv[2:]]))
