from fichalib import ficha
JS = r'''
const G=['12','10','8','8'],VD=[7.8,4.88,3.06,3.06],TH=[6,9,13,13];
const S=['1. 12 AWG aguanta 20 A... pero cae 6,5 %','2. 10 AWG: 4,1 %, todavía alto','3. 8 AWG: 2,6 %, dentro del 3 %','4. Se elige por corriente Y por distancia'];
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 const vd=VD[k],ok=vd/120<=0.03;
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 22px Kalam',ok?'#2E9E5B':'#E63946');
 rr(14,90,110,200,10,'#2B2B2B',1);T('TABLERO',69,120,'700 15px Inter','#FFE14D');T('120 V',69,180,'700 26px Inter','#fff');T('breaker 20 A',69,215,'600 14px Inter','#ddd');
 // cable
 const th=TH[k];x.strokeStyle='#1E1E1E';x.lineWidth=th+6;x.beginPath();x.moveTo(124,190);x.bezierCurveTo(300,120,420,260,600,190);x.stroke();
 x.strokeStyle='#B87333';x.lineWidth=th;x.stroke();
 for(let i=0;i<12;i++){const f=(t*0.6+i/12)%1;const X=124+476*f,Y=190+(-70*3*f*(1-f)*(1-2*f))*1.2;x.fillStyle='#FFE14D';x.beginPath();x.arc(X,Y,3,0,7);x.fill()}
 T(G[k]+' AWG · 30 m',360,265,'700 22px Inter');
 rr(600,90,110,200,10,'#FFFDF7',1);T('CARGA',655,120,'700 15px Inter');T('20 A',655,180,'700 26px Inter');T('motor / equipo',655,215,'600 14px Inter');
 rr(730,90,120,200,12,ok?'#2E9E5B':'#E63946',1);T('le llegan',790,130,'700 15px Inter','#fff');T(fmt(120-vd,1)+' V',790,180,'700 26px Inter','#fff');T('caída',790,220,'600 15px Inter','#fff');T(fmt(vd/120*100,1)+' %',790,255,'700 24px Inter','#fff');
 rr(14,310,836,95,12,'#FFFDF7',1);T('Caída de tensión ≈ 2 × L × I × R',432,345,'700 24px Inter','#FF6B2C');
 T('ida y vuelta · R del cobre a 75 °C (Ω/km) · recomendado ≤ 3 % en el circuito ramal',432,380,'600 16px Inter');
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
