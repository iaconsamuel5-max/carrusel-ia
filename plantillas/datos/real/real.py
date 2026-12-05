import asyncio, subprocess, sys, os, json, numpy as np
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
import music
from playwright.async_api import async_playwright
HV=json.load(open('/home/claude/realdata/hvac_case.json'));PU=json.load(open('/home/claude/realdata/pump_case.json'))
F="file:///home/claude/taller3d/node_modules/@fontsource"
CSS=f"""
@font-face{{font-family:Inter;src:url({F}/inter/files/inter-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Inter;src:url({F}/inter/files/inter-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Inter;src:url({F}/inter/files/inter-latin-900-normal.woff2);font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1440px;overflow:hidden;background:#EEF2F7;font-family:Inter;color:#102A43;position:relative}}
.hdr{{position:absolute;left:0;right:0;top:0;height:330px;background:linear-gradient(135deg,#0B2545,#13315C);padding:40px 56px;color:#fff}}
.tag{{display:inline-block;font:700 21px Inter;letter-spacing:3px;color:#5CE1E6;border:2px solid #5CE1E6;border-radius:30px;padding:7px 18px}}
.num{{position:absolute;right:56px;top:46px;display:none;font:900 26px Inter;color:#8DA9C4}}
h1{{max-width:700px;font:900 47px/1.06 Inter;margin-top:18px;letter-spacing:-1px}} h1 span{{color:#5CE1E6}}
.rib{{display:flex;gap:14px;margin-top:16px;max-width:700px}}
.rib div{{flex:1;background:rgba(255,255,255,.08);border-radius:14px;padding:10px 16px;font:400 18px/1.22 Inter;color:#DCE6F2}}
.rib b{{display:block;font:700 17px Inter;letter-spacing:2px;color:#FFD34D;margin-bottom:2px}}
.card{{position:absolute;background:#fff;border-radius:22px;box-shadow:0 6px 24px rgba(16,42,67,.10)}}
#chart{{left:36px;right:36px;top:352px;height:560px;padding:18px 22px}}
.ct{{font:700 22px Inter;color:#486581;max-width:640px}}
#tv{{position:absolute;right:44px;top:62px;width:250px;height:250px}}
.steps{{position:absolute;left:36px;right:36px;top:930px;display:flex;gap:12px}}
.st{{flex:1;background:#fff;border-radius:14px;padding:10px 8px;text-align:center;font:700 20px Inter;color:#829AB1;border:3px solid transparent;box-shadow:0 4px 14px rgba(16,42,67,.08)}}
.st b{{display:block;font:900 26px Inter;color:#BCCCDC}} .st.on{{border-color:#2F80ED;color:#102A43}} .st.on b{{color:#2F80ED}}
#res{{left:36px;right:36px;top:1050px;height:200px;padding:20px 26px;display:flex;gap:22px;align-items:center}}
.kpi{{flex:1}} .kpi .l{{font:700 18px Inter;color:#829AB1;letter-spacing:1px}} .kpi .v{{font:900 44px Inter;margin-top:4px}} .kpi .d{{font:400 20px/1.25 Inter;color:#486581;margin-top:2px}}
.src{{position:absolute;left:40px;right:40px;top:1264px;font:400 18px/1.3 Inter;color:#627D98}} .src b{{color:#2F80ED}}
.prompt{{position:absolute;left:40px;right:40px;top:1316px;font:400 19px/1.3 Inter;color:#486581}} .prompt b{{color:#2F80ED}}
#ov{{position:absolute;left:36px;right:36px;top:352px;height:560px;background:#0B2545;border-radius:22px;padding:30px 34px;color:#fff;opacity:0}}
#ov h2{{font:900 34px Inter;color:#5CE1E6;margin-bottom:14px}}
.row{{display:flex;gap:18px;align-items:flex-start;margin-top:16px;opacity:0}}
.row .i{{width:62px;height:62px;border-radius:16px;display:flex;align-items:center;justify-content:center;font-size:34px;flex:none}}
.row .tx b{{display:block;font:700 18px Inter;letter-spacing:2px}} .row .tx span{{font:700 27px/1.25 Inter;color:#F0F4F8}}
.badge{{position:absolute;font:900 17px Inter;letter-spacing:1px;color:#fff;border-radius:10px;padding:5px 12px;opacity:0}}
.foot{{position:absolute;left:40px;right:40px;bottom:16px;display:flex;justify-content:space-between;font:700 21px Inter;color:#829AB1}} .foot b{{color:#FF6B2C}}
"""
def page(tag,num,h1,aplica,ahorra,ctitle,kpis,src,prompt,js,rows,badges):
    k="".join(f'<div class="kpi" id="k{i}"><div class="l">{a}</div><div class="v" style="color:{c}">{b}</div><div class="d">{d}</div></div>' for i,(a,b,c,d) in enumerate(kpis))
    st="".join(f'<div class="st" id="s{i}"><b>{i+1}</b>{s}</div>' for i,s in enumerate(["Medir","Graficar","Analizar","Decidir"]))
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>
<div class="hdr"><span class="tag">{tag}</span><span class="num">{num}</span><h1>{h1}</h1>
<div class="rib"><div><b>APLICA EN</b>{aplica}</div><div><b>AHORRA</b>{ahorra}</div></div></div>
<div class="card" id="chart"><div class="ct">{ctitle}</div><canvas id="c" width="996" height="500"></canvas></div>
<canvas id="tv" width="250" height="250"></canvas>
<div id="ov"><h2>¿Para qué sirvieron los datos?</h2>{"".join(f'<div class="row" id="r{i}"><div class="i" style="background:{c}">{ic}</div><div class="tx"><b style="color:{c}">{t}</b><span>{d}</span></div></div>' for i,(ic,c,t,d) in enumerate(rows))}</div>
{"".join(f'<div class="badge" id="b{i}" style="left:{bx}px;top:{by}px;background:{bc}">{bt}</div>' for i,(bt,bc,bx,by) in enumerate(badges))}
<div class="steps">{st}</div><div class="card" id="res">{k}</div><canvas id="ins" width="1008" height="200" style="position:absolute;left:36px;top:1050px"></canvas>
<div class="src"><b>DATOS REALES:</b> {src}</div>
<div class="prompt"><b>PROMPT IA:</b> {prompt}</div>
<div class="foot"><span>Samuel Sánchez · <b>IA con Samuel</b></span><span id="sv" style="display:inline-block">Guárdalo para el taller 📌</span></div>
<script>const HV={json.dumps(HV)},PU={json.dumps(PU)};const c=document.getElementById('c'),x=c.getContext('2d');const tv=document.getElementById('tv'),y=tv.getContext('2d');
const ez=v=>{{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)}};const fmt=(v,d)=>v.toFixed(d).replace('.',',');
function steps(k){{for(let i=0;i<4;i++)document.getElementById('s'+i).className='st'+(i<=k?' on':'')}}
function ov(t){{const o=ez((t-11.2)/0.6);document.getElementById('ov').style.opacity=o;for(let i=0;i<4;i++){{const e=document.getElementById('r'+i);if(e){{const a=ez((t-11.8-i*0.9)/0.5);e.style.opacity=a;e.style.transform=`translateX(${{(1-a)*30}}px)`}}}}}}
const ic=document.getElementById('ins'),z=ic.getContext('2d');
function zr(X,Y,W,H,r,f,s){{z.beginPath();z.roundRect(X,Y,W,H,r);z.fillStyle=f;z.fill();if(s){{z.lineWidth=3;z.strokeStyle=s;z.stroke()}}}}
function zl(X,Y,W,H,val,unit,col){{zr(X,Y,W,H,6,'#C9D6C3','#1E1E1E');z.font='700 '+Math.round(H*0.62)+'px Inter';z.fillStyle=col||'#1E1E1E';z.textAlign='right';z.fillText(val,X+W-12-(unit?52:0),Y+H*0.74);if(unit){{z.font='700 '+Math.round(H*0.32)+'px Inter';z.fillText(unit,X+W-8,Y+H*0.74)}}}}
function inst(t,items,title){{z.clearRect(0,0,1008,200);const o=1-ez((t-6.2)/0.4);ic.style.opacity=o;if(o<0.01)return;
 zr(0,0,1008,200,22,'#fff');z.fillStyle='#486581';z.font='700 18px Inter';z.textAlign='left';z.fillText(title,26,34);
 items.forEach((it,i)=>{{const X=26+i*490;zr(X,48,460,140,16,'#F2C230','#1E1E1E');zr(X+8,56,444,124,10,'#2B2B2B');zl(X+20,66,300,72,it.v,it.u,it.c);
  z.fillStyle=it.led;z.beginPath();z.arc(X+380,100,16,0,7);z.fill();z.fillStyle='#FFE14D';z.font='700 16px Inter';z.textAlign='left';z.fillText(it.l,X+20,165);z.textAlign='center'}})}}
function savePulse(t){{const e=document.getElementById('sv');const p=t>16.4?1+0.07*Math.abs(Math.sin((t-16.4)*6)):1;e.style.transform='scale('+p+')';e.style.color=t>16.4?'#FF6B2C':''}}
function bd(i,t0,t1,t){{const e=document.getElementById('b'+i);if(e)e.style.opacity=ez((t-t0)/0.4)*(1-ez((t-t1)/0.4))}}
function kp(i,o){{const e=document.getElementById('k'+i);e.style.opacity=o;e.style.transform=`translateY(${{(1-o)*20}}px)`}}
function tvFrame(draw,label,col){{y.clearRect(0,0,250,250);y.save();y.beginPath();y.arc(125,125,108,0,7);y.clip();y.fillStyle='#0B1A2E';y.fillRect(0,0,250,250);draw();y.restore();
 y.lineWidth=14;y.strokeStyle='#1F2937';y.beginPath();y.arc(125,125,114,0,7);y.stroke();y.lineWidth=3;y.strokeStyle='#5CE1E6';y.beginPath();y.arc(125,125,122,0,7);y.stroke();
 y.fillStyle=col;y.beginPath();y.arc(68,40,7,0,7);y.fill();y.fillStyle='#fff';y.font='700 15px Inter';y.textAlign='left';y.fillText(label,80,46)}}
{js}</script></body></html>"""

JH=r"""
const X0=70,Y0=10,W=900,H=420,N=168,px=i=>X0+i/(N-1)*W,py=v=>Y0+H-v/100*H;const A=HV['Hog_office_Terry'].w,B=HV['Hog_office_Nancie'].w;
const days=['Lun','Mar','Mié','Jue','Vie','Sáb','Dom'];
window.draw=function(t){x.clearRect(0,0,996,500);
 for(let d=0;d<7;d++){for(const [a,b] of [[0,7],[19,24]]){x.fillStyle='rgba(16,42,67,.06)';x.fillRect(px(d*24+a),Y0,px(d*24+b)-px(d*24+a),H)}if(d>=5){x.fillStyle='rgba(16,42,67,.06)';x.fillRect(px(d*24+7),Y0,px(d*24+19)-px(d*24+7),H)}
  x.fillStyle='#829AB1';x.font='600 17px Inter';x.textAlign='center';x.fillText(days[d],px(d*24+12),Y0+H+24)}
 x.strokeStyle='#D9E2EC';x.lineWidth=1;x.textAlign='right';[0,25,50,75,100].forEach(v=>{x.beginPath();x.moveTo(X0,py(v));x.lineTo(X0+W,py(v));x.stroke();x.fillStyle='#829AB1';x.fillText(v+' %',X0-8,py(v)+6)});
 x.fillStyle='#486581';x.font='700 17px Inter';x.textAlign='center';x.fillText('semana real del 22 al 28 de agosto de 2016 · zonas grises = edificio vacío',X0+W/2,Y0+H+50);
 const n=Math.min(N,Math.floor(t/5.0*N));
 for(const [S,col] of [[A,'#EB5757'],[B,'#27AE60']]){x.strokeStyle=col;x.lineWidth=3.5;x.beginPath();for(let i=0;i<n;i++){i?x.lineTo(px(i),py(S[i])):x.moveTo(px(i),py(S[i]))}x.stroke()}
 x.font='700 18px Inter';x.textAlign='left';x.fillStyle='#EB5757';x.fillRect(X0+W-330,Y0-2,26,5);x.fillText('Edificio A',X0+W-296,Y0+6);x.fillStyle='#27AE60';x.fillRect(X0+W-170,Y0-2,26,5);x.fillText('Edificio B',X0+W-136,Y0+6);
 if(t>5.4){const a=ez((t-5.4)/0.6);x.globalAlpha=a;x.fillStyle='rgba(235,87,87,.18)';x.beginPath();x.moveTo(px(19),py(0));for(let i=19;i<31;i++)x.lineTo(px(i),py(A[i]));x.lineTo(px(30),py(0));x.fill();
  x.fillStyle='#B42318';x.font='900 22px Inter';x.textAlign='center';x.fillText('frío que nadie usa',px(25),py(18));x.globalAlpha=1}
 const cur=Math.min(N-1,Math.floor(((t%5.0)/5.0)*N)),hr=cur%24,day=Math.floor(cur/24),occ=day<5&&hr>=7&&hr<19;
 if(t<5){x.strokeStyle='#102A43';x.lineWidth=2;x.setLineDash([4,4]);x.beginPath();x.moveTo(px(cur),Y0);x.lineTo(px(cur),Y0+H);x.stroke();x.setLineDash([])}
 const tt=t<5?cur:((Math.floor(t*12))%24)+48;const h2=tt%24,o2=h2>=7&&h2<19;
 tvFrame(()=>{y.fillStyle=o2?'#87CEEB':'#0B1A2E';y.fillRect(0,0,250,250);
  if(!o2){for(let i=0;i<20;i++){y.fillStyle='rgba(255,255,255,.7)';y.fillRect((i*53)%240,(i*37)%90,2,2)}}
  y.fillStyle='#5B6B7C';y.fillRect(55,80,90,130);for(let r=0;r<5;r++)for(let k=0;k<3;k++){y.fillStyle=o2?'#FFE08A':'#1E2A38';y.fillRect(64+k*27,92+r*23,18,14)}
  y.fillStyle='#8896A6';y.fillRect(150,165,60,45);y.save();y.translate(180,165);y.fillStyle='#D0D7DE';y.beginPath();y.ellipse(0,0,24,6,0,0,7);y.fill();
  const spin=Math.sin(t*25);y.strokeStyle='#2F3B48';y.lineWidth=4;y.beginPath();y.moveTo(-20*spin,0);y.lineTo(20*spin,0);y.stroke();y.restore();
  y.fillStyle='#fff';y.font='700 15px Inter';y.textAlign='center';y.fillText(o2?'día · ocupado':'noche · vacío',125,214);
  y.fillStyle='#FFD34D';y.font='700 14px Inter';y.fillText('chiller A: ON',176,150)},'EN VIVO','#EB5757');
 const ci=Math.min(N-1,cur);inst(t,[{v:fmt(A[ci],0),u:'%',c:(!occ&&A[ci]>20)?'#B00020':'#1E1E1E',led:(!occ&&A[ci]>20)?'#EB5757':'#27AE60',l:'MEDIDOR DE ENERGÍA TÉRMICA · EDIFICIO A'},{v:fmt(B[ci],0),u:'%',c:'#1E1E1E',led:'#27AE60',l:'MEDIDOR DE ENERGÍA TÉRMICA · EDIFICIO B'}],'Lectura en vivo de los medidores de agua helada · '+days[day]+' '+String(hr).padStart(2,'0')+':00 · '+(occ?'edificio ocupado':'edificio vacío'));savePulse(t);
 steps(t<2?0:t<5?1:t<8?2:3);kp(0,ez((t-6.6)/0.5));kp(1,ez((t-7.6)/0.5));kp(2,ez((t-8.6)/0.5));bd(0,5.6,11.2,t);bd(1,6.6,11.2,t);bd(2,7.6,11.2,t);ov(t);};"""
KH=[("EDIFICIO A","64 %","#EB5757","de su agua helada del año, con el edificio vacío"),("EDIFICIO B","28 %","#27AE60","mismo sitio y clima: horario bien programado"),("POTENCIAL EN A","≈ −49 %","#2F80ED","si operara como B (estimación sobre el año 2016)")]
SH="Building Data Genome Project 2 (Miller et al., 2020), medidores horarios de agua helada de 2 oficinas del mismo sitio en EE. UU., 2016. Curvas en % del máximo de la semana."
PH="\"Te paso el consumo horario de mi chiller [fecha-hora, kWh]. Dime qué porcentaje se produce fuera de horario, en qué horas y cuánto ahorraría con un horario de apagado.\""
JP=r"""
const T=PU.t.map(s=>new Date(s.replace(' ','T')).getTime()),V=PU.v,t0=T[0],t1=T[T.length-1];const X0=70,Y0=10,W=900,H=420;
const px=ms=>X0+(ms-t0)/(t1-t0)*W,py=v=>Y0+H-(v-0)/460*H;const tf=new Date(PU.first.replace(' ','T')).getTime(),tb=new Date(PU.fail.replace(' ','T')).getTime();
window.draw=function(t){x.clearRect(0,0,996,500);
 x.strokeStyle='#D9E2EC';x.lineWidth=1;x.textAlign='right';x.font='600 17px Inter';[0,100,200,300,400].forEach(v=>{x.beginPath();x.moveTo(X0,py(v));x.lineTo(X0+W,py(v));x.stroke();x.fillStyle='#829AB1';x.fillText(v,X0-8,py(v)+6)});
 for(let d=0;d<=6;d++){const ms=t0+d*86400000;x.fillStyle='#829AB1';x.textAlign='center';const dt=new Date(ms);x.fillText(dt.getDate()+'-jun',px(ms),Y0+H+24)}
 x.fillStyle='#486581';x.font='700 17px Inter';x.textAlign='center';x.fillText('sensor 14 (anónimo), promedio horario · banda verde = rango normal de las 2 semanas previas',X0+W/2,Y0+H+50);
 x.fillStyle='rgba(39,174,96,.15)';x.fillRect(X0,py(PU.hi),W,py(PU.lo)-py(PU.hi));
 const n=Math.min(V.length,Math.floor(t/5.0*V.length));x.strokeStyle='#2F80ED';x.lineWidth=3.5;x.beginPath();let st=false;
 for(let i=0;i<n;i++){if(V[i]==null){st=false;continue}const X=px(T[i]),Y=py(V[i]);st?x.lineTo(X,Y):x.moveTo(X,Y);st=true}x.stroke();
 const now=t0+(t1-t0)*Math.min(1,t/5.0);
 if(now>tf){x.strokeStyle='#F2994A';x.lineWidth=3;x.setLineDash([6,5]);x.beginPath();x.moveTo(px(tf),Y0);x.lineTo(px(tf),Y0+H);x.stroke();x.setLineDash([]);x.fillStyle='#C25E00';x.font='700 18px Inter';x.textAlign='right';x.fillText('se sale de lo normal: 26-jun 09:42',px(tf)-8,py(80))}
 if(now>tb){x.strokeStyle='#EB5757';x.lineWidth=4;x.beginPath();x.moveTo(px(tb),Y0);x.lineTo(px(tb),Y0+H);x.stroke();x.fillStyle='#B42318';x.font='700 18px Inter';x.textAlign='right';x.fillText('FALLA: 28-jun 22:01',px(tb)-8,py(40))}
 if(t>5.4){const a=ez((t-5.4)/0.6);x.globalAlpha=a;const yy=py(165);x.strokeStyle='#9B51E0';x.lineWidth=4;x.beginPath();x.moveTo(px(tf),yy);x.lineTo(px(tb),yy);x.stroke();
  for(const X of[px(tf),px(tb)]){x.beginPath();x.moveTo(X,yy-12);x.lineTo(X,yy+12);x.stroke()}x.fillStyle='#4A2373';x.font='900 30px Inter';x.textAlign='center';x.fillText('60 h de aviso',(px(tf)+px(tb))/2,yy-18);x.globalAlpha=1}
 const ph=now<tf?0:now<tb?1:2;const rot=t*(ph==2?0:22);const shake=ph==1?Math.sin(t*70)*3:0;
 tvFrame(()=>{y.fillStyle='#16324F';y.fillRect(0,170,250,80);
  y.save();y.translate(shake,0);y.fillStyle='#3E7CB1';y.fillRect(30,110,90,60);for(let i=0;i<6;i++){y.fillStyle='#2C5A82';y.fillRect(35+i*14,108,8,64)}
  y.fillStyle='#555';y.fillRect(120,134,26,12);y.beginPath();y.arc(175,140,34,0,7);y.fillStyle=ph==2?'#7A3B3B':'#E07B39';y.fill();
  y.save();y.translate(175,140);y.rotate(rot);y.strokeStyle='#2B1A10';y.lineWidth=5;for(let k=0;k<5;k++){y.rotate(Math.PI*2/5);y.beginPath();y.moveTo(4,0);y.lineTo(24,6);y.stroke()}y.restore();
  y.fillStyle='#8896A6';y.fillRect(195,90,16,30);y.restore();
  if(ph==1&&Math.floor(t*4)%2==0){y.fillStyle='#F2C94C';y.beginPath();y.moveTo(125,40);y.lineTo(150,84);y.lineTo(100,84);y.closePath();y.fill();y.fillStyle='#102A43';y.font='900 30px Inter';y.textAlign='center';y.fillText('!',125,78)}
  if(ph==2){y.strokeStyle='#EB5757';y.lineWidth=10;y.beginPath();y.moveTo(95,60);y.lineTo(155,120);y.moveTo(155,60);y.lineTo(95,120);y.stroke()}
  y.fillStyle='#fff';y.font='700 15px Inter';y.textAlign='center';y.fillText(['operación normal','señal anormal','bomba fuera'][ph],125,212)},'EN VIVO',['#27AE60','#F2994A','#EB5757'][ph]);
 let vi=0;for(let i=0;i<T.length;i++){if(T[i]<=now&&V[i]!=null)vi=i}const vv=V[vi]||0,out=vv>PU.hi||vv<PU.lo;inst(t,[{v:ph==2?'- - -':fmt(vv,1),u:'',c:out?'#B00020':'#1E1E1E',led:ph==2?'#555':out?'#F2994A':'#27AE60',l:'TRANSMISOR · SENSOR 14'},{v:['NORMAL','ALERTA','PARADA'][ph],u:'',c:['#1E6B3A','#8A5A00','#B00020'][ph],led:['#27AE60','#F2994A','#EB5757'][ph],l:'ESTADO DE LA BOMBA'}],'Lectura en vivo del sensor · banda normal '+fmt(PU.lo,0)+' a '+fmt(PU.hi,0));savePulse(t);
 steps(t<2?0:t<5?1:t<8?2:3);kp(0,ez((t-6.6)/0.5));kp(1,ez((t-7.6)/0.5));kp(2,ez((t-8.6)/0.5));bd(0,5.6,11.2,t);bd(1,6.6,11.2,t);bd(2,7.6,11.2,t);ov(t);};"""
KP=[("AVISO","60 h","#9B51E0","antes de la falla del 28 de junio de 2018"),("EN 5 MESES","7 fallas","#EB5757","y 241 h de bomba fuera de servicio"),("OJO","+ sensores","#F2994A","en otras fallas este sensor no avisó igual: se combinan varios")]
SP="Kaggle “pump sensor data”: bomba industrial con 51 sensores cada minuto, abr–ago 2018, 7 fallas registradas. Sensores sin nombre: el 14 se usa como ejemplo."
PP="\"Te paso el histórico de sensores de mi bomba [fecha-hora, sensores, estado]. Calcula el rango normal de cada sensor y dime cuáles se salieron antes de cada falla y con cuántas horas de anticipación.\""
RH=[("📊","#5CE1E6","LOS DATOS DIJERON","El 64 % del frío del edificio A se produce cuando no hay nadie."),("✅","#27AE60","DECISIÓN","Programar apagado o reducción del chiller de 19:00 a 7:00 y fines de semana."),("💰","#FFD34D","AHORRO","Hasta ≈ 49 % menos agua helada (estimado): energía, horas de compresor y desgaste."),("🤖","#9B51E0","CON IA","Un prompt y tu archivo de consumo: el análisis sale en minutos, no en semanas.")]
BH=[("KPI: % de frío fuera de horario","#2F80ED",70,452),("TENDENCIA: A no baja de noche","#EB5757",420,520),("ALERTA: frío con el edificio vacío","#B42318",120,800)]
RP=[("📊","#5CE1E6","LOS DATOS DIJERON","Un sensor se salió de su rango normal 60 horas antes de la falla."),("✅","#27AE60","DECISIÓN","Alarma automática cuando salga de la banda → inspección y cambio programado."),("💰","#FFD34D","AHORRO","Menos paradas de emergencia: esta bomba sumó 241 h fuera de servicio en 5 meses."),("🤖","#9B51E0","CON IA","Un modelo vigila los 51 sensores a la vez, 24/7, y avisa antes que el oído.")]
BP=[("KPI: banda normal del sensor","#27AE60",90,440),("TENDENCIA: se sale y oscila","#F2994A",560,560),("ALERTA: 60 h antes de la falla","#9B51E0",520,700)]
PAGES={
 'real_hvac':page('DATOS EN CAMPO · HVAC / CLIMATIZACIÓN','#3','Chiller encendido de noche: <span>frío que nadie usa</span>','chillers, aire acondicionado central, edificios y plantas con horario','energía del compresor, horas de operación y desgaste del equipo','Agua helada por hora · 2 oficinas reales (% del máximo semanal)',KH,SH,PH,JH,RH,BH),
 'real_bomba':page('DATOS EN CAMPO · BOMBAS / PROCESO','#4','La bomba avisó <span>60 horas antes</span> de fallar','bombas de agua, crudo, químicos; compresores y motores con sensores','horas de parada, reparaciones de emergencia y repuestos urgentes','Sensor de la bomba, 6 días antes de la falla del 28-jun-2018',KP,SP,PP,JP,RP,BP)}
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
    for k in (5.0,5.6,11.2):
        cl=music.clank();i=int(k*music.SR);sfx[i:i+len(cl)]+=cl[:len(sfx)-i]
    music.write(name+"_a.wav",music.mix(Dur,"corporate",sfx=sfx))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",name+"_v.mp4","-i",name+"_a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",name+".mp4"],check=True)
    os.remove(name+"_v.mp4");os.remove(name+"_a.wav")
asyncio.run(run(sys.argv[1],18.0,[float(a) for a in sys.argv[2:]]))
