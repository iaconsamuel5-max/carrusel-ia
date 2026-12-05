from fichalib import ficha
JS = r'''
const S=['1. Las 3 fases iguales: todo normal','2. L2 floja: +6 °C sobre sus vecinas','3. Sigue floja: +19 °C, repara YA','4. Reapriete al torque del fabricante'];
const TT=[[38,39,38],[38,45,39],[38,58,39],[38,39,38]];
function col(t){const v=Math.max(0,Math.min(1,(t-30)/30));const r=Math.round(60+195*v),g=Math.round(80+120*(1-Math.abs(v-0.5)*2)),b=Math.round(200*(1-v));return `rgb(${r},${g},${b})`}
window.draw=function(tt){const [k,u]=phase(tt);x.clearRect(0,0,866,420);
 const p=k?TT[k-1]:TT[0],q=TT[k],e=ez(u*2),cur=[0,1,2].map(i=>p[i]+(q[i]-p[i])*e);
 rr(14,14,560,44,10,'#FFFDF7',1);T(S[k],294,44,'700 22px Kalam',k==1||k==2?'#E63946':'#2E9E5B');
 // camara termica
 rr(14,70,520,330,12,'#111',1);T('CÁMARA TÉRMICA',274,96,'700 15px Inter','#FFE14D');
 for(let i=0;i<3;i++){const X=90+i*150;
  const g=x.createRadialGradient(X,250,10,X,250,90);g.addColorStop(0,col(cur[i]));g.addColorStop(1,'#111');x.fillStyle=g;x.fillRect(X-75,110,150,280);
  rr(X-40,130,80,110,8,'#444',0);x.fillStyle=col(cur[i]);x.fillRect(X-12,240,24,140);
  rr(X-24,218,48,30,6,col(cur[i]),1);
  T('L'+(i+1),X,180,'700 22px Inter','#eee');T(fmt(cur[i],0)+' °C',X,395,'700 20px Inter','#fff')}
 // panel derecho
 const dT=cur[1]-Math.max(cur[0],cur[2]);
 const lvl=dT<1?['Normal','#2E9E5B']:dT<=3?['Investigar','#F2C230']:dT<=15?['Probable deficiencia','#F28C28']:['Reparar ya','#E63946'];
 rr(560,70,290,150,14,lvl[1],1);T('ΔT vs. fases vecinas',705,105,'700 18px Inter','#fff');T(fmt(Math.max(0,dT),0)+' °C',705,160,'700 44px Inter','#fff');T(lvl[0],705,200,'700 20px Inter','#fff');
 rr(560,240,290,160,14,'#FFFDF7',1);T('Calor en el borne',705,272,'700 18px Inter');
 T('P = I² × R',705,310,'700 26px Inter','#FF6B2C');
 const R=k==1||k==2?5:0;T('100 A, +'+R+' mΩ',705,345,'600 18px Inter');T('= '+(R?'50 W':'0 W')+' extra',705,380,'700 24px Inter',R?'#E63946':'#2E9E5B');
 for(let i=0;i<3;i++){const el=document.getElementById('r'+i);if(el)el.className=(i==({1:1,2:2})[k])?'on':''}
};'''
ficha(17, "TABLEROS ELÉCTRICOS",
 'Un borne flojo <span class="hl">es un bombillo encerrado</span>',
 'La termografía lo ve antes de que se queme la barra o salte el breaker.',
 'P = I² × R: EL CALOR CRECE CON EL CUADRADO DE LA CORRIENTE',
 'Con solo <b>5 mΩ</b> de más en un borne mal apretado, a <b>100 A</b> se disipan <b style="background:#FFE14D;padding:0 6px">50 W</b> en un punto, dentro del tablero. A 63 A son ≈ 20 W.',
 ["ΔT vs. componente similar", "Acción sugerida (NETA MTS)", "Prioridad"],
 [["1 a 3 °C", "Posible deficiencia: investigar", "Baja"], ["4 a 15 °C", "Probable deficiencia: reparar cuando se pueda", "Media"], ["Más de 15 °C", "Discrepancia mayor: reparar de inmediato", "Alta"]],
 'Criterio de ANSI/NETA MTS, tabla 100.18: comparar fases o componentes similares con carga similar. Temperaturas de la animación: ejemplo.',
 'termografía con el tablero cargado (idealmente más del 40 % de su carga), compara fase contra fase y reaprieta con torquímetro al valor del fabricante, nunca "a sentimiento". Registra el antes y el después.',
 'Tengo una termografía de un tablero: L1 [°C], L2 [°C], L3 [°C] con [A] de carga. Clasifica la severidad según NETA, dime causas probables y qué revisar primero.',
 JS)
