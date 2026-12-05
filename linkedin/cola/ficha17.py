from fichalib import ficha
JS = r'''
const S=['1. Las 3 fases iguales: todo normal','2. L2 floja: +6 °C sobre sus vecinas','3. Sigue floja: +19 °C, repara YA','4. Reapriete al torque del fabricante'];
const TT=[[38,38,38],[38,45,39],[38,58,39],[38,38,38]];
function col(t){const v=Math.max(0,Math.min(1,(t-30)/30));const r=Math.round(60+195*v),g=Math.round(80+120*(1-Math.abs(v-0.5)*2)),b=Math.round(200*(1-v));return `rgb(${r},${g},${b})`}
window.draw=function(tt){const [k,u]=phase(tt);x.clearRect(0,0,866,420);
 const p=k?TT[k-1]:TT[0],q=TT[k],e=ez(u*2),cur=[0,1,2].map(i=>p[i]+(q[i]-p[i])*e);
 rr(14,14,560,44,10,'#FFFDF7',1);T(S[k],294,44,'700 22px Kalam',k==1||k==2?'#E63946':'#2E9E5B');
 // camara termica (compacta)
 rr(14,70,520,200,12,'#111',1);T('CÁMARA TÉRMICA',274,92,'700 14px Inter','#FFE14D');
 for(let i=0;i<3;i++){const X=90+i*150;
  const g=x.createRadialGradient(X,190,8,X,190,70);g.addColorStop(0,col(cur[i]));g.addColorStop(1,'#111');x.fillStyle=g;x.fillRect(X-70,100,140,165);
  rr(X-34,104,68,62,8,'#444',0);x.fillStyle=col(cur[i]);x.fillRect(X-10,180,20,62);rr(X-20,164,40,22,6,col(cur[i]),1);
  T('L'+(i+1),X,142,'700 20px Inter','#eee');T(fmt(cur[i],0)+' °C',X,262,'700 18px Inter','#fff')}
 // tendencia
 function at(tq){const [kk,uu]=phase(tq);const pp=kk?TT[kk-1]:TT[0],qq=TT[kk],ee=ez(uu*2);return [0,1,2].map(i=>pp[i]+(qq[i]-pp[i])*ee)}
 const tm=Math.min(tt,13.19),pts=[[],[],[]];for(let s=0;s<=tm;s+=0.15){const v=at(s);for(let i=0;i<3;i++)pts[i].push([s,v[i]])}
 chart({X:14,Y:278,W:520,H:136,title:'Tendencia de temperatura por fase',xmin:0,xmax:13.2,ymin:30,ymax:65,yt:[30,40,50,60],xt:[],xlabel:'tiempo de operación',ylabel:'°C',
  bands:[{y1:42,y2:53,col:'rgba(242,140,40,.15)'},{y1:53,y2:65,col:'rgba(230,57,70,.15)'}],
  hl:[{y:53,col:'#E63946',lab:'+15 °C vs. vecinas: reparar ya'},{y:42,col:'#F28C28',lab:'+4 °C: probable deficiencia'}],
  series:[{pts:pts[0],col:'#2F6DB5',w:3},{pts:pts[2],col:'#2E9E5B',w:3},{pts:pts[1],col:'#E63946',w:4,dot:true,lab:'L2',lx:-26,ly:-10}]});
 // panel derecho
 const dT=cur[1]-Math.max(cur[0],cur[2]);
 const lvl=dT<1?['Normal','#2E9E5B']:dT<=3?['Investigar','#F2C230']:dT<=15?['Probable deficiencia','#F28C28']:['Reparar ya','#E63946'];
 rr(560,70,290,150,14,lvl[1],1);T('ΔT vs. fases vecinas',705,105,'700 18px Inter','#fff');T(fmt(Math.max(0,dT),0)+' °C',705,160,'700 44px Inter','#fff');T(lvl[0],705,200,'700 20px Inter','#fff');
 rr(560,240,290,160,14,'#FFFDF7',1);
 x.strokeStyle='#1E1E1E';x.lineWidth=12;x.beginPath();x.moveTo(612,250);x.lineTo(612,290);x.stroke();
 pinza(612,278,'100,0','A',null,0.66);
 T('pinza en L2',612,266-0,'700 1px Inter');
 T('Calor en el borne',760,272,'700 17px Inter');T('P = I² × R',760,308,'700 24px Inter','#FF6B2C');
 const R=k==1||k==2?5:0;T('100 A, +'+R+' mΩ',760,342,'600 17px Inter');T('= '+(R?'50 W':'0 W')+' extra',760,376,'700 22px Inter',R?'#E63946':'#2E9E5B');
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
