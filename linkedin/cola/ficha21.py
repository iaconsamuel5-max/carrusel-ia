from fichalib import ficha
JS = r'''
const V=[115,230,500,500],I=[502,251,115.5,115.5],P=[7.56,1.89,0.40,0.40];
const S=['1. 100 MW a 115 kV: 502 A','2. Duplica la tensión: corriente a la mitad','3. A 500 kV: 115 A y pérdidas de 0,4 %','4. Por eso se transmite en alta tensión'];
function tower(X){x.strokeStyle='#555';x.lineWidth=4;x.beginPath();x.moveTo(X-30,330);x.lineTo(X,120);x.lineTo(X+30,330);x.moveTo(X-40,150);x.lineTo(X+40,150);x.moveTo(X-30,190);x.lineTo(X+30,190);x.stroke()}
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 22px Kalam','#2E9E5B');
 rr(14,80,70,250,8,'#2B2B2B',1);T('GEN',49,210,'700 16px Inter','#FFE14D');
 rr(450,80,70,250,8,'#2B2B2B',1);T('S/E',485,210,'700 16px Inter','#FFE14D');
 [150,265,380].forEach(tower);
 const heat=P[k]/7.56;
 for(const yy of [150,190]){x.strokeStyle=`rgb(${Math.round(60+195*heat)},${Math.round(60+40*(1-heat))},60)`;x.lineWidth=3+5*heat;x.beginPath();x.moveTo(84,yy+20);x.quadraticCurveTo(267,yy+60,450,yy+20);x.stroke();
  const n=Math.round(I[k]/25);for(let i=0;i<n;i++){const f=((t*0.5+i/n)%1),X=84+366*f,Y=yy+20+40*4*f*(1-f);x.fillStyle='#FFE14D';x.beginPath();x.arc(X,Y,3.5,0,7);x.fill()}}
 T('100 km · R = 10 Ω por fase',267,380,'700 16px Inter');
 rr(550,80,300,320,14,'#2B2B2B',1);T('TENSIÓN DE LA LÍNEA',700,110,'700 16px Inter','#FFE14D');
 T(V[k]+' kV',700,165,'700 46px Inter','#fff');
 T('I = '+fmt(I[k],0)+' A',700,215,'700 26px Inter','#7FB8E0');
 T('Pérdidas = 3 × I² × R',700,255,'600 17px Inter','#ddd');
 T(fmt(P[k],2)+' MW',700,305,'700 40px Inter',heat>0.5?'#FF8A80':heat>0.1?'#F2C230':'#7CFC9A');
 T(fmt(P[k],1)+' % de lo enviado',700,345,'600 18px Inter','#ddd');
 for(let i=0;i<3;i++){const el=document.getElementById('r'+i);if(el)el.className=(i==Math.min(k,2))?'on':''}
};'''
ficha(21, "TRANSMISIÓN",
 '¿Por qué 500 kV? <span class="hl">Por las pérdidas</span>',
 'Más tensión = menos corriente, y el calor va con I².',
 'DUPLICAR LA TENSIÓN DIVIDE LAS PÉRDIDAS ENTRE 4',
 'Potencia: <b>P = √3 × V × I</b>. Pérdidas: <b>3 × I² × R</b>. Si subes V, baja I, y como las pérdidas van con el cuadrado, pasar de 115 a 230 kV <b style="background:#FFE14D;padding:0 6px">las divide entre 4</b>.',
 ["Tensión (100 MW)", "Corriente", "Pérdidas en la línea"],
 [["115 kV", "502 A", "7,56 MW (7,6 %)"], ["230 kV", "251 A", "1,89 MW (1,9 %)"], ["500 kV", "115 A", "0,40 MW (0,4 %)"]],
 'Ejemplo didáctico: mismo conductor (R = 10 Ω por fase, ≈ 100 km), factor de potencia 1, solo pérdidas resistivas. En la realidad cada nivel usa conductores distintos y hay pérdidas por efecto corona.',
 'la tensión alta no es capricho: es lo que hace rentable mover energía cientos de kilómetros. Por eso en Colombia el sistema de transmisión nacional trabaja en 230 y 500 kV, y se baja la tensión cerca de donde se consume.',
 'Si transporto [MW] a [kV] por una línea de [km] con un conductor de [Ω/km], ¿cuánta corriente circula, cuántas pérdidas tengo y cuánto cambian si subo la tensión a [kV]?',
 JS)
