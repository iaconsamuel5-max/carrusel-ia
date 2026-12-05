from fichalib import ficha
JS = r'''
const S=['1. Mira y huele: abombados, quemados, soldaduras','2. Mide la fuente: ¿están los voltajes?','3. Condensadores: ESR, no solo capacidad','4. Semiconductores en modo diodo'];
const PT=[[190,105],[295,150],[190,180],[80,190]];
function board(k){
 rr(14,14,0,0,0,'#fff',0);
 x.save();x.translate(14,70);x.scale(0.62,0.62);x.translate(-14,-70);
 rr(14,70,520,330,12,'#1F6B45',1);
 x.strokeStyle='#C9A227';x.lineWidth=3;for(let i=0;i<7;i++){x.beginPath();x.moveTo(30,110+i*42);x.lineTo(515,110+i*42);x.stroke()}
 rr(40,90,70,30,6,'#ddd',1);T('F1',75,111,'700 16px Inter');
 rr(40,150,80,80,8,'#222',1);T('BR1',80,197,'700 16px Inter','#fff');
 const bad=k==0||k==2;
 x.fillStyle='#2F4F8F';x.beginPath();x.roundRect(150,110,80,150,10);x.fill();x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke();
 if(bad){x.fillStyle='#E63946';x.beginPath();x.ellipse(190,108,42,12,0,0,7);x.fill()}
 T('C1',190,195,'700 18px Inter','#fff');
 rr(260,120,70,60,6,'#333',1);T('U2',295,157,'700 16px Inter','#fff');
 for(let i=0;i<3;i++){x.fillStyle='#2F4F8F';x.beginPath();x.roundRect(260+i*36,210,26,46,6);x.fill();x.lineWidth=3;x.strokeStyle='#1E1E1E';x.stroke()}
 rr(380,110,60,70,6,'#222',1);T('Q1',410,152,'700 16px Inter','#fff');
 rr(370,230,140,100,8,'#111',1);T('MCU',440,287,'700 18px Inter','#ddd');
 if(k==0){x.strokeStyle='#E63946';x.lineWidth=4;x.beginPath();x.arc(410,190,14,0,7);x.stroke();T('fisura',410,222,'700 14px Kalam','#FFE14D')}
 const hl=[[150,100,80,165],[255,115,80,70],[150,100,80,165],[35,145,90,90]][k];
 x.strokeStyle='#FFE14D';x.lineWidth=5;x.setLineDash([8,6]);x.strokeRect(hl[0]-6,hl[1]-6,hl[2]+12,hl[3]+12);x.setLineDash([]);
 x.restore()}
function mp(p){return [14+(p[0]-14)*0.62,70+(p[1]-70)*0.62]}
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 22px Kalam','#2E9E5B');
 board(k);
 let v='- - - -',un='',mode='INSPECCIÓN',lab='C1 abombado · soldadura fisurada',ok=false;
 if(k==1){v=u<0.5?'5,02':'3,10';un='V';mode='V ⎓';lab=u<0.5?'riel de 5 V: correcto':'riel de 3,3 V: bajo';ok=u<0.5}
 if(k==2){v='2,40';un='Ω';mode='ESR';lab='C1: capacidad OK, ESR muy alta';ok=false}
 if(k==3){v=u<0.5?'0,552':'0,000';un='V';mode='DIODO ▶|';lab=u<0.5?'diodo bueno (0,5–0,7 V)':'en corto: reemplazar';ok=u<0.5}
 const tp=mp(PT[k]);multimetro(370,66,v,un,mode,ok?'#1E1E1E':'#B00020',k?[tp,[tp[0]+16,tp[1]+10]]:null);
 rr(500,70,350,92,12,ok?'#E3F4E8':'#FBE3E1',1);T(lab,675,110,'700 18px Inter',ok?'#2E9E5B':'#B00020');T('lectura de ejemplo',675,140,'600 13px Inter','#666');
 rr(500,172,350,40,10,'#FBE3E1',1);T('⚠ Descarga el bus DC antes de medir',675,198,'700 15px Inter','#B00020');
 // grafica vida vs temperatura
 const pts=[];for(let T0=65;T0<=105;T0+=1)pts.push([T0,2*Math.pow(2,(105-T0)/10)]);
 const Tc=105-40*ez(Math.min(1,t/13));
 const g=chart({X:14,Y:290,W:836,H:126,title:'Vida del condensador vs. temperatura (regla de los 10 °C)',xmin:60,xmax:110,ymin:0,ymax:34,yt:[0,8,16,24,32],xt:[65,75,85,95,105],xu:' °C',ylabel:'miles h',
  series:[{pts,col:'#2F6DB5',w:3}]});
 const L=2*Math.pow(2,(105-Tc)/10);x.fillStyle='#E63946';x.beginPath();x.arc(g.sx(Tc),g.sy(L),7,0,7);x.fill();
 T(fmt(Tc,0)+' °C → '+(Math.round(L*10)*100).toLocaleString('es-CO')+' h',g.sx(Tc)+(Tc>90?-10:10),g.sy(L)-12,'700 14px Inter','#E63946',Tc>90?'right':'left');
 for(let i=0;i<3;i++){const e=document.getElementById('r'+i);if(e)e.className=(tt>13.2&&i==2)?'on':''}
};'''
ficha(16, "ELECTRÓNICA",
 '¿Tarjeta dañada? <span class="hl">Revisa en este orden</span>',
 'Casi siempre falla la fuente: condensadores, fusibles y semiconductores.',
 'EL ENEMIGO Nº 1: EL CALOR',
 'Un condensador electrolítico pierde vida a la mitad <b>por cada 10 °C</b> más de temperatura (regla de Arrhenius). Un <b style="background:#FFE14D;padding:0 6px">2.000 h a 105 °C</b> dura mucho más si trabaja frío.',
 ["Temperatura del condensador", "Vida estimada", "≈ Años continuos"],
 [["105 °C (su máximo)", "2.000 h", "0,2"], ["85 °C", "8.000 h", "0,9"], ["65 °C", "32.000 h", "3,7"]],
 'Estimación con la regla de los 10 °C para la vida nominal del fabricante; la hoja de datos de cada referencia manda. Medidas de la animación: ejemplos.',
 'repara en orden: inspección visual → voltajes de la fuente → ESR de condensadores → semiconductores en modo diodo. Y busca la causa: ventilador muerto, filtro tapado o tablero caliente acaban con la tarjeta nueva también.',
 'Tengo una tarjeta [equipo] que no enciende. Dame un plan de diagnóstico paso a paso, qué medir en la fuente, qué valores esperar y qué precauciones de seguridad tomar.',
 JS)
