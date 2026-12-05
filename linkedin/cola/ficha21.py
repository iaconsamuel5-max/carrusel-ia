from fichalib import ficha
JS = r'''
const V=[115,230,500,500];
const S=['1. 100 MW a 115 kV: 502 A','2. Duplica la tensión: corriente a la mitad','3. A 500 kV: 115 A y pérdidas de 0,4 %','4. Por eso se transmite en alta tensión'];
const Iof=v=>100e6/(1.732*v*1e3),Pof=v=>3*Math.pow(Iof(v),2)*10/1e6;
function tower(X){x.strokeStyle='#555';x.lineWidth=4;x.beginPath();x.moveTo(X-24,270);x.lineTo(X,100);x.lineTo(X+24,270);x.moveTo(X-32,122);x.lineTo(X+32,122);x.moveTo(X-24,152);x.lineTo(X+24,152);x.stroke()}
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 const v0=k?V[k-1]:V[0],v=v0+(V[k]-v0)*ez(u*2),I=Iof(v),P=Pof(v),heat=Math.min(1,P/7.56);
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 22px Kalam','#2E9E5B');
 rr(14,70,56,200,8,'#2B2B2B',1);T('GEN',42,175,'700 13px Inter','#FFE14D');rr(370,70,56,200,8,'#2B2B2B',1);T('S/E',398,175,'700 13px Inter','#FFE14D');
 [130,220,310].forEach(tower);
 for(const yy of [122,152]){x.strokeStyle=`rgb(${Math.round(60+195*heat)},${Math.round(60+40*(1-heat))},60)`;x.lineWidth=3+5*heat;x.beginPath();x.moveTo(70,yy+14);x.quadraticCurveTo(220,yy+50,370,yy+14);x.stroke();
  const n=Math.round(I/25);for(let i=0;i<n;i++){const f=((t*0.5+i/n)%1),X=70+300*f,Y=yy+14+36*4*f*(1-f)*0.9;x.fillStyle='#FFE14D';x.beginPath();x.arc(X,Y,3.5,0,7);x.fill()}}
 T('100 km · R = 10 Ω por fase',220,290,'700 14px Inter');
 // medidores de la subestacion
 rr(440,70,410,210,14,'#2B2B2B',1);T('MEDIDORES EN LA SUBESTACIÓN',645,94,'700 15px Inter','#FFE14D');
 lcd(460,108,180,54,fmt(v,0),'kV');T('tensión',550,180,'600 13px Inter','#ddd');
 lcd(650,108,180,54,fmt(I,0),'A');T('corriente',740,180,'600 13px Inter','#ddd');
 lcd(460,196,370,58,fmt(P,2),'MW',heat>0.5?'#B00020':heat>0.1?'#8A5A00':'#1E6B3A');T('pérdidas = 3 × I² × R  ·  '+fmt(P,1)+' % de lo enviado',645,272,'600 13px Inter','#ddd');
 const pts=[];for(let q=100;q<=520;q+=5)pts.push([q,Pof(q)]);
 const g=chart({X:14,Y:298,W:836,H:118,title:'Pérdidas en la línea vs. tensión (100 MW)',xmin:100,xmax:520,ymin:0,ymax:10,yt:[0,5,10],xt:[115,230,345,500],xu:' kV',ylabel:'MW',series:[{pts,col:'#E63946',w:3}]});
 x.fillStyle='#E63946';x.beginPath();x.arc(g.sx(v),g.sy(P),7,0,7);x.fill();T(fmt(P,2)+' MW',g.sx(v)+10,g.sy(P)-10,'700 14px Inter','#E63946','left');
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
