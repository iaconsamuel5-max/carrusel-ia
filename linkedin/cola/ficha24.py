from fichalib import ficha
JS = r"""
const A=Math.PI*1.5*1.5,CP=0.35,RS=1.225,RM=1.001;
const P=(r,v)=>0.5*r*A*Math.pow(v,3)*CP;
const SEQ=[3,6,9,9],RH=[RM,RM,RM,RS];
const S=['1. 3 m/s: casi nada (33 W)','2. 6 m/s: el doble de viento, 8 veces la potencia','3. 9 m/s: 27 veces lo de 3 m/s','4. Al nivel del mar: +22 % por aire más denso'];
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 const v0=k?SEQ[k-1]:SEQ[0],v=v0+(SEQ[k]-v0)*ez(u*2),r=k==3?(RM+(RS-RM)*ez(u*2)):RM,p=P(r,v);
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 21px Kalam','#2E9E5B');
 // torre y rotor
 x.fillStyle='#ccc';x.beginPath();x.moveTo(190,280);x.lineTo(200,120);x.lineTo(210,280);x.fill();x.strokeStyle='#1E1E1E';x.lineWidth=2;x.stroke();
 rr(185,108,40,22,6,'#eee',1);
 x.save();x.translate(200,118);x.rotate(t*v*0.9);for(let i=0;i<3;i++){x.rotate(2*Math.PI/3);x.fillStyle='#fff';x.beginPath();x.ellipse(0,-42,8,44,0,0,7);x.fill();x.strokeStyle='#1E1E1E';x.lineWidth=2;x.stroke()}x.restore();
 x.fillStyle='#1E1E1E';x.beginPath();x.arc(200,118,6,0,7);x.fill();
 // lineas de viento
 x.strokeStyle='rgba(47,109,181,.55)';x.lineWidth=2.5;for(let i=0;i<8;i++){const Y=80+i*24,X=((t*v*25+i*47)%150)+14;x.beginPath();x.moveTo(X,Y);x.lineTo(X+30,Y);x.stroke()}
 T('rotor Ø 3 m',200,300,'700 14px Inter');
 // anemometro
 x.strokeStyle='#555';x.lineWidth=3;x.beginPath();x.moveTo(290,280);x.lineTo(290,130);x.stroke();
 x.save();x.translate(290,124);x.rotate(t*v*1.5);for(let i=0;i<3;i++){x.rotate(2*Math.PI/3);x.strokeStyle='#555';x.beginPath();x.moveTo(0,0);x.lineTo(22,0);x.stroke();x.fillStyle='#E63946';x.beginPath();x.arc(24,0,6,0,7);x.fill()}x.restore();
 multimetro(320,70,fmt(v,1),'m/s','ANEMÓMETRO','#1E1E1E',null);
 // panel
 rr(450,70,400,205,14,'#2B2B2B',1);T('POTENCIA DEL GENERADOR',650,96,'700 15px Inter','#FFE14D');
 lcd(470,108,360,64,Math.round(p).toLocaleString('es-CO'),'W',p<100?'#555':'#1E6B3A');
 T('P = ½ · ρ · A · v³ · Cp',650,200,'700 20px Inter','#FF8A80');
 T('ρ = '+fmt(r,3)+' kg/m³ ('+(k==3&&u>0.5?'nivel del mar':'Medellín ≈ 1.500 m')+')',650,232,'600 14px Inter','#ddd');
 T('Cp = 0,35 · límite de Betz 0,593',650,256,'600 14px Inter','#ddd');
 const pm=[],ps=[];for(let q=0;q<=12.01;q+=0.25){pm.push([q,P(RM,q)]);ps.push([q,P(RS,q)])}
 const g=chart({X:14,Y:290,W:836,H:126,title:'Potencia vs. velocidad del viento (rotor de 3 m)',xmin:0,xmax:12,ymin:0,ymax:2800,yt:[0,1000,2000],xt:[0,3,6,9,12],xu:' m/s',ylabel:'W',
  series:[{pts:pm,col:'#2E9E5B',w:3,lab:'Medellín',lx:-70,ly:16},{pts:ps,col:'#2F6DB5',w:3,lab:'nivel del mar',lx:-100,ly:-6}]});
 x.fillStyle='#E63946';x.beginPath();x.arc(g.sx(v),g.sy(p),7,0,7);x.fill();
 for(let q=0;q<3;q++){const el=document.getElementById('r'+q);if(el)el.className=(q==Math.min(k,2))?'on':''}
};"""
ficha(24, "ENERGÍA EÓLICA",
 'Doble viento = <span class="hl">8 veces la energía</span>',
 'La potencia del viento crece con el cubo de la velocidad: el sitio lo es todo.',
 'LA FÓRMULA DEL VIENTO',
 '<b>P = ½ · ρ · A · v³ · Cp</b>. Si el viento pasa de 3 a 6 m/s, la potencia se multiplica por 2³ = <b style="background:#FFE14D;padding:0 6px">8</b>. Ninguna turbina saca más del <b>59,3 %</b> (límite de Betz).',
 ["Viento", "Potencia en Medellín*", "Con Cp ideal de Betz"],
 [["3 m/s", "33 W", "57 W"], ["6 m/s", "267 W", "453 W"], ["9 m/s", "903 W", "1.530 W"]],
 '*Rotor de 3 m de diámetro, Cp = 0,35 (supuesto para una turbina pequeña), aire a ≈ 1.500 m y 22 °C: ρ ≈ 1,0 kg/m³ (al nivel del mar 1,225). Valores de la animación: ejemplo.',
 'antes de comprar una turbina, mide el viento del sitio al menos varios meses, a la altura del buje. Un error de 1 m/s en el promedio cambia muchísimo la energía. Y en altura el aire pesa menos: también produce menos.',
 'Quiero instalar una turbina de [m] de diámetro en [ciudad, altura] con viento promedio de [m/s]. Estima la potencia y la energía al año, y dime qué datos de viento debería medir antes de comprarla.',
 JS)
