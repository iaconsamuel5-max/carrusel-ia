from fichalib import ficha
JS = r'''
const SC=[0,0.35,1,0];
const S=['1. Tubo limpio: U = 1.000 W/m²·K','2. Ensuciamiento de diseño: −26 %','3. 1 mm de incrustación: −50 %','4. Después de la limpieza: recupera'];
const Uof=mm=>1/(0.001+mm/1000);
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 const s0=k?SC[k-1]:0,sc=s0+(SC[k]-s0)*ez(u*2),uu=Uof(sc),tout=30+5*uu/1000,dp=0.35+0.45*sc;
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 22px Kalam',k==1||k==2?'#E63946':'#2E9E5B');
 // intercambiador
 rr(14,90,430,170,34,'#D6DBE1',1);T('carcasa: proceso caliente',229,110,'700 13px Inter');
 for(let j=0;j<3;j++){const Y=122+j*42;rr(34,Y,390,30,15,'#B87333',1);const th=sc*8;x.fillStyle='#E8E1C9';x.fillRect(42,Y+4,374,th);x.fillRect(42,Y+26-th,374,th);
  for(let i=0;i<7;i++){const px=46+((t*140+i*55+j*20)%370);x.fillStyle='#4FA3E0';x.beginPath();x.arc(px,Y+15,4,0,7);x.fill()}}
 // tuberias agua y termometros
 x.strokeStyle='#2F6DB5';x.lineWidth=10;x.beginPath();x.moveTo(14,250);x.lineTo(14,280);x.moveTo(444,175);x.lineTo(470,175);x.stroke();
 multimetro(470,66,fmt(tout,1),'°C','AGUA SALE',tout<34.9?'#B00020':'#1E1E1E',null);
 T('entra a 30,0 °C',229,282,'700 14px Inter','#2F6DB5');
 manometro(650,185,48,dp,1,'bar','ΔP del haz',2);
 rr(720,70,130,205,14,'#2B2B2B',1);T('U',785,98,'700 16px Inter','#FFE14D');T(Math.round(uu).toLocaleString('es-CO'),785,150,'700 30px Inter',uu<990?'#FF8A80':'#7CFC9A');T('W/m²·K',785,175,'600 13px Inter','#ddd');
 T(Math.round(uu/10)+' %',785,225,'700 28px Inter','#fff');T('del calor',785,250,'600 13px Inter','#ddd');
 const pts=[];for(let m=0;m<=1.5;m+=0.05)pts.push([m,Uof(m)]);
 const g=chart({X:14,Y:290,W:836,H:126,title:'U vs. espesor de incrustación (caliza, k ≈ 1 W/m·K)',xmin:0,xmax:1.5,ymin:300,ymax:1050,yt:[400,600,800,1000],xt:[0,0.25,0.5,0.75,1,1.25,1.5],xu:' mm',ylabel:'W/m²K',series:[{pts,col:'#2F6DB5',w:3}]});
 x.fillStyle='#E63946';x.beginPath();x.arc(g.sx(sc),g.sy(uu),7,0,7);x.fill();T(Math.round(uu)+' W/m²·K',g.sx(sc)+10,g.sy(uu)-10,'700 14px Inter','#E63946','left');
 for(let i=0;i<3;i++){const el=document.getElementById('r'+i);if(el)el.className=(i==({0:0,1:1,2:2})[k])?'on':''}
};'''
ficha(20, "INTERCAMBIADORES",
 '1 mm de incrustación <span class="hl">te quita la mitad</span>',
 'Tubos y carcasa: el sucio es una capa aislante que el agua deja con el tiempo.',
 'EL SUCIO SE SUMA COMO UNA RESISTENCIA',
 'El calor pasa por el metal, por las películas de fluido y por cada capa de sucio. Con <b>U limpio = 1.000 W/m²·K</b>, una capa de 1 mm de caliza baja a <b style="background:#FFE14D;padding:0 6px">U ≈ 500</b>: mismo equipo, la mitad del calor.',
 ["Condición", "U (W/m²·K)", "Calor transferido*"],
 [["Limpio", "1.000", "100 %"], ["Ensuciamiento de diseño (agua de torre)", "741", "74 %"], ["1 mm de incrustación (caliza)", "500", "50 %"]],
 '*Con la misma diferencia de temperatura media (LMTD). Supuestos: U limpio 1.000 W/m²·K; R de diseño 0,00035 m²·K/W (valor típico TEMA para agua de torre); k de la caliza ≈ 1 W/m·K. Temperaturas y ΔP de la animación: ejemplo.',
 'registra las temperaturas de entrada y salida de ambos lados y la caída de presión: si el approach sube y la ΔP aumenta mes a mes, los tubos se están tapando. Programa la limpieza por tendencia, no cuando el proceso ya no da.',
 'Mi intercambiador tiene un área de [m²], el lado caliente entra a [°C] y sale a [°C], y el frío entra a [°C] y sale a [°C] con [m³/h]. Calcula el U actual y compáralo con el de diseño [W/m²·K].',
 JS)
