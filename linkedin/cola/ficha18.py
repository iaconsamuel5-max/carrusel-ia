from fichalib import ficha
JS = r'''
const C=[2,3,5,5],S=['1. 2 ciclos: purgas tanto como evaporas','2. 3 ciclos: la purga baja a la mitad','3. 5 ciclos: purga 4 veces menor','4. Ahorro: 3,15 m³/h de agua'];
const E=4.21,MU=400;
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 const c0=k?C[k-1]:C[0],coc=c0+(C[k]-c0)*ez(u*2),B=E/(coc-1),M=E+B;
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 22px Kalam','#2E9E5B');
 x.save();x.translate(14,70);x.scale(0.6,0.6);x.translate(-14,-70);
 x.fillStyle='#D6DBE1';x.beginPath();x.moveTo(120,110);x.lineTo(380,110);x.lineTo(420,360);x.lineTo(80,360);x.closePath();x.fill();x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke();
 rr(170,80,160,34,6,'#888',1);
 x.save();x.translate(250,92);x.scale(1,0.25);x.rotate(t*8);x.fillStyle='#333';for(let i=0;i<4;i++){x.rotate(Math.PI/2);x.fillRect(0,-8,70,16)}x.restore();
 for(let i=0;i<6;i++){const yy=70-((t*40+i*20)%60);x.fillStyle='rgba(150,170,190,'+(0.6-(70-yy)/120)+')';x.beginPath();x.arc(200+i*22,yy,10,0,7);x.fill()}
 x.strokeStyle='#4FA3E0';x.lineWidth=3;for(let i=0;i<30;i++){const X=110+(i*37)%300,Y=130+((t*160+i*53)%200);x.beginPath();x.moveTo(X,Y);x.lineTo(X,Y+10);x.stroke()}
 x.fillStyle='#7FB8E0';x.fillRect(80,330,340,30);
 x.strokeStyle='#2E9E5B';x.lineWidth=10;x.beginPath();x.moveTo(20,345);x.lineTo(80,345);x.stroke();
 x.strokeStyle='#E63946';x.lineWidth=4+B*2;x.beginPath();x.moveTo(420,345);x.lineTo(480,345);x.lineTo(480,400);x.stroke();
 x.restore();
 // conductivimetro en la balsa
 x.strokeStyle='#1E1E1E';x.lineWidth=3;x.beginPath();x.moveTo(220,272);x.quadraticCurveTo(260,240,300,200);x.stroke();
 multimetro(300,66,String(Math.round(coc*MU)),'µS','µS/cm','#1E1E1E',null);
 rr(425,70,425,205,14,'#2B2B2B',1);T('CICLOS = '+Math.round(coc*MU)+' ÷ '+MU+' µS/cm',637,100,'700 17px Inter','#FFE14D');
 T(fmt(coc,1)+' ciclos',637,150,'700 40px Inter','#7CFC9A');
 T('Purga = E ÷ (ciclos − 1) = '+fmt(B,2)+' m³/h',637,195,'700 17px Inter','#FF8A80');
 T('Reposición = '+fmt(M,2)+' m³/h',637,228,'700 20px Inter','#7CFC9A');
 T('evaporación fija: '+fmt(E,2)+' m³/h',637,260,'600 15px Inter','#ddd');
 const pm=[],pb=[];for(let c=1.5;c<=8.01;c+=0.1){pm.push([c,E+E/(c-1)]);pb.push([c,E/(c-1)])}
 const g=chart({X:14,Y:288,W:836,H:128,title:'Agua de reposición y purga vs. ciclos de concentración',xmin:1.5,xmax:8,ymin:0,ymax:13,yt:[0,4,8,12],xt:[2,3,4,5,6,7,8],ylabel:'m³/h',
  series:[{pts:pm,col:'#2E9E5B',w:3,lab:'reposición',lx:-80,ly:-8},{pts:pb,col:'#E63946',w:3,lab:'purga',lx:-50,ly:-8}],hl:[{y:E,col:'#2F6DB5',lab:'evaporación'}]});
 x.fillStyle='#2E9E5B';x.beginPath();x.arc(g.sx(coc),g.sy(M),7,0,7);x.fill();x.fillStyle='#E63946';x.beginPath();x.arc(g.sx(coc),g.sy(B),7,0,7);x.fill();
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
