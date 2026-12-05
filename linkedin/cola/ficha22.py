from fichalib import ficha
JS = r'''
const G=['12','10','8','8'],VD=[7.8,4.88,3.06,3.06],TH=[6,9,13,13];
const S=['1. 12 AWG aguanta 20 A... pero cae 6,5 %','2. 10 AWG: 4,1 %, todavía alto','3. 8 AWG: 2,6 %, dentro del 3 %','4. Se elige por corriente Y por distancia'];
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 const vd=VD[k],ok=vd/120<=0.03;
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 22px Kalam',ok?'#2E9E5B':'#E63946');
 rr(14,90,110,190,10,'#2B2B2B',1);T('TABLERO',69,120,'700 15px Inter','#FFE14D');T('120 V',69,180,'700 26px Inter','#fff');T('breaker 20 A',69,215,'600 14px Inter','#ddd');
 // cable
 const th=TH[k];x.strokeStyle='#1E1E1E';x.lineWidth=th+6;x.beginPath();x.moveTo(124,190);x.bezierCurveTo(300,120,420,260,600,190);x.stroke();
 x.strokeStyle='#B87333';x.lineWidth=th;x.stroke();
 for(let i=0;i<12;i++){const f=(t*0.6+i/12)%1;const X=124+476*f,Y=190+(-70*3*f*(1-f)*(1-2*f))*1.2;x.fillStyle='#FFE14D';x.beginPath();x.arc(X,Y,3,0,7);x.fill()}
 T(G[k]+' AWG · 30 m',250,110,'700 22px Inter');
 rr(600,90,110,165,10,'#FFFDF7',1);T('CARGA',655,118,'700 15px Inter');T('20 A',655,165,'700 26px Inter');T('motor / equipo',655,195,'600 14px Inter');x.fillStyle='#1E1E1E';x.beginPath();x.arc(640,232,7,0,7);x.arc(690,232,7,0,7);x.fill();
 pinza(362,182,'20,0','A',null,0.6);
 multimetro(735,70,fmt(120-vd,1),'V','VOLTÍMETRO',ok?'#1E1E1E':'#B00020',[[690,232],[640,232]]);
 rr(600,258,110,30,8,ok?'#2E9E5B':'#E63946',0);T('caída '+fmt(vd/120*100,1)+' %',655,280,'700 18px Inter','#fff');
 const SL={12:0.2167,10:0.1357,8:0.085},CC={12:'#E63946',10:'#F28C28',8:'#2E9E5B'};
 const ser=[];[12,10,8].forEach((g,i)=>{if(i>k&&k<3)return;const f=(i==k&&k<3)?ez(u*1.6):1;const L=50*f;
  ser.push({pts:[[0,0],[L,SL[g]*L]],col:CC[g],lab:f>0.95?g+' AWG':'',dot:false,w:3.5,lx:6,ly:i==0?2:(i==1?2:4)})});
 const g=chart({X:14,Y:298,W:836,H:118,xu:' m',title:'Caída de tensión vs. distancia (20 A, 120 V)',xmin:0,xmax:60,ymin:0,ymax:12,yt:[0,6,12],xt:[0,10,20,30,40,50],xlabel:'',ylabel:'%',
  hl:[{y:3,col:'#B00020',lab:'límite recomendado 3 %'}],series:ser});
 x.setLineDash([4,4]);x.strokeStyle='#555';x.lineWidth=1.5;x.beginPath();x.moveTo(g.sx(30),g.sy(0));x.lineTo(g.sx(30),g.sy(12));x.stroke();x.setLineDash([]);
 const cur=G[k];x.fillStyle=CC[cur];x.beginPath();x.arc(g.sx(30),g.sy(SL[cur]*30),7,0,7);x.fill();
 for(let i=0;i<3;i++){const el=document.getElementById('r'+i);if(el)el.className=(i==Math.min(k,2))?'on':''}
};'''
ficha(22, "CABLES Y CALIBRES",
 'Aguanta la corriente... <span class="hl">no la distancia</span>',
 'Un cable se elige por cuánta corriente y hasta dónde.',
 'CÓMO ELEGIR UN CABLE, EN 4 PREGUNTAS',
 '<b>1. Ampacidad</b> (con factores por temperatura y agrupamiento) · <b>2. Caída de tensión</b> · <b>3. Aislamiento:</b> THHN/THWN-2 en tubería, encauchetado si el equipo se mueve · <b>4. Protección:</b> el breaker cuida al cable.',
 ["Calibre (cobre, 75 °C)", "Ampacidad / breaker máx.", "Caída a 30 m con 20 A"],
 [["12 AWG (3,3 mm²)", "25 A / 20 A", "7,8 V = 6,5 %"], ["10 AWG (5,3 mm²)", "35 A / 30 A", "4,9 V = 4,1 %"], ["8 AWG (8,4 mm²)", "50 A", "3,1 V = 2,6 %"]],
 'Ampacidad: NEC/NTC 2050, tabla 310.16 a 75 °C (máx. 3 conductores, 30 °C) y límite de protección 240.4(D). Resistencias de la tabla 8, cap. 9 (cobre trenzado, 75 °C). El 3 % es recomendación, no obligación.',
 'primero escoge el calibre por corriente y luego verifica la caída por distancia: en recorridos largos casi siempre manda la caída. Un motor con baja tensión toma más corriente, se calienta y arranca peor.',
 'Tengo una carga de [A] a [V], a [m] del tablero, en tubería con [n] conductores a [°C]. ¿Qué calibre de cobre necesito por ampacidad y por caída de tensión (máx. 3 %)?',
 JS)
