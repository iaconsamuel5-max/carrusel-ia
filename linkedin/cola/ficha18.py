from fichalib import ficha
JS = r'''
const C=[2,3,5,5],S=['1. 2 ciclos: purgas tanto como evaporas','2. 3 ciclos: la purga baja a la mitad','3. 5 ciclos: purga 4 veces menor','4. Ahorro: 3,15 m³/h de agua'];
const E=4.21;
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 const coc=C[k],B=E/(coc-1),M=E+B;
 rr(14,14,560,44,10,'#FFFDF7',1);T(S[k],294,44,'700 22px Kalam','#2E9E5B');
 // torre
 x.fillStyle='#D6DBE1';x.beginPath();x.moveTo(120,110);x.lineTo(380,110);x.lineTo(420,360);x.lineTo(80,360);x.closePath();x.fill();x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke();
 rr(170,80,160,34,6,'#888',1);
 x.save();x.translate(250,92);x.scale(1,0.25);x.rotate(t*8);x.fillStyle='#333';for(let i=0;i<4;i++){x.rotate(Math.PI/2);x.fillRect(0,-8,70,16)}x.restore();
 // vapor
 for(let i=0;i<6;i++){const yy=70-((t*40+i*20)%60);x.fillStyle='rgba(150,170,190,'+(0.6-(70-yy)/120)+')';x.beginPath();x.arc(200+i*22,yy,10,0,7);x.fill()}
 T('evaporación '+fmt(E,1)+' m³/h',100,100,'700 15px Inter','#2F6DB5');
 // lluvia
 x.strokeStyle='#4FA3E0';x.lineWidth=3;for(let i=0;i<30;i++){const X=110+(i*37)%300,Y=130+((t*160+i*53)%200);x.beginPath();x.moveTo(X,Y);x.lineTo(X,Y+10);x.stroke()}
 // balsa
 x.fillStyle='#7FB8E0';x.fillRect(80,330,340,30);
 // reposicion
 x.strokeStyle='#2E9E5B';x.lineWidth=10;x.beginPath();x.moveTo(20,345);x.lineTo(80,345);x.stroke();T('reposición',50,385,'700 15px Inter','#2E9E5B');
 // purga
 x.strokeStyle='#E63946';x.lineWidth=4+B*2;x.beginPath();x.moveTo(420,345);x.lineTo(480,345);x.lineTo(480,400);x.stroke();T('purga',480,415,'700 15px Inter','#E63946');
 // panel
 rr(530,70,320,330,14,'#2B2B2B',1);T('CICLOS DE CONCENTRACIÓN',690,100,'700 17px Inter','#FFE14D');
 T(String(coc),690,160,'700 54px Inter','#7CFC9A');
 T('Purga = E ÷ (ciclos − 1)',690,200,'700 18px Inter','#ddd');
 T('Purga: '+fmt(B,2)+' m³/h',690,245,'700 24px Inter','#FF8A80');
 T('Reposición: '+fmt(M,2)+' m³/h',690,285,'700 24px Inter','#7CFC9A');
 if(k==3){rr(550,310,280,74,10,'#2E9E5B',1);T('≈ 25.200 m³/año',690,345,'700 26px Inter','#fff');T('menos agua (8.000 h)',690,372,'600 15px Inter','#fff')}
 for(let i=0;i<3;i++){const el=document.getElementById('r'+i);if(el)el.className=(i==Math.min(k,2))?'on':''}
};'''
ficha(18, "TORRES",
 'Tu torre <span class="hl">bota agua por la purga</span>',
 'Subir los ciclos ahorra agua y químicos, si el tratamiento lo permite.',
 'EL BALANCE DE AGUA DE LA TORRE',
 'Evaporación ≈ <b>0,00153 × caudal × rango (°C)</b>. Con 500 m³/h y 5,5 °C de rango se evaporan <b>4,2 m³/h</b>. Eso no se puede evitar; la <b style="background:#FFE14D;padding:0 6px">purga sí se puede bajar</b>.',
 ["Ciclos de concentración", "Purga", "Reposición total"],
 [["2", "4,21 m³/h", "8,41 m³/h"], ["3", "2,10 m³/h", "6,31 m³/h"], ["5", "1,05 m³/h", "5,26 m³/h"]],
 'Regla práctica de evaporación (≈ 1 % del caudal por cada 5,6 °C de rango); arrastre y fugas no incluidos. Ciclos = conductividad del agua de la torre ÷ conductividad del agua de reposición.',
 'mide la conductividad de la torre y de la reposición cada semana: esa relación son tus ciclos. Subirlos ahorra agua, pero sin un buen tratamiento químico llegan la incrustación y la corrosión. El límite lo pone la química del agua.',
 'Mi torre circula [m³/h] con un rango de [°C] y opera a [ciclos]. Calcula evaporación, purga y reposición, y cuánta agua ahorro al año si subo a [ciclos].',
 JS)
