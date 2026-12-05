from fichalib import ficha
JS = r'''
const U=[1000,741,500,1000],SC=[0,0.35,1,0];
const S=['1. Tubo limpio: U = 1.000 W/m²·K','2. Ensuciamiento de diseño: −26 %','3. 1 mm de incrustación: −50 %','4. Después de la limpieza: recupera'];
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 const p=k?U[k-1]:U[0],e=ez(u*2),uu=p+(U[k]-p)*e,s0=k?SC[k-1]:0,sc=s0+(SC[k]-s0)*e;
 rr(14,14,560,44,10,'#FFFDF7',1);T(S[k],294,44,'700 22px Kalam',k==1||k==2?'#E63946':'#2E9E5B');
 // carcasa
 rr(14,80,520,230,40,'#D6DBE1',1);T('lado carcasa: proceso caliente',274,105,'700 15px Inter');
 // tubos
 for(let j=0;j<3;j++){const Y=135+j*55;
  rr(40,Y,470,36,18,'#B87333',1);
  const th=sc*9;x.fillStyle='#E8E1C9';x.fillRect(48,Y+4,454,th);x.fillRect(48,Y+32-th,454,th);
  for(let i=0;i<8;i++){const px=50+((t*140+i*60+j*20)%450);x.fillStyle='#4FA3E0';x.beginPath();x.arc(px,Y+18,4,0,7);x.fill()}}
 T('dentro de los tubos: agua de torre',274,300,'700 15px Inter','#2F6DB5');
 // calor
 for(let i=0;i<5;i++){x.fillStyle='rgba(230,57,70,'+(0.25+0.5*uu/1000)+')';x.beginPath();x.arc(80+i*100,122,6+4*uu/1000,0,7);x.fill()}
 // panel
 rr(560,80,290,230,14,'#2B2B2B',1);T('COEFICIENTE GLOBAL U',705,110,'700 16px Inter','#FFE14D');
 T(Math.round(uu).toLocaleString('es-CO'),705,170,'700 48px Inter',uu<990?'#FF8A80':'#7CFC9A');T('W/m²·K',705,198,'600 16px Inter','#ddd');
 x.fillStyle='#444';x.fillRect(590,225,230,24);x.fillStyle=uu<990?'#E63946':'#2E9E5B';x.fillRect(590,225,230*uu/1000,24);
 T('calor transferido: '+Math.round(uu/10)+' %',705,282,'700 18px Inter','#fff');
 rr(14,325,836,80,12,'#FFFDF7',1);T('1/U = 1/U limpio + R ensuciamiento',432,358,'700 24px Inter','#FF6B2C');
 T('1 mm de caliza (k ≈ 1 W/m·K) agrega R ≈ 0,001 m²·K/W',432,390,'600 17px Inter');
 for(let i=0;i<3;i++){const el=document.getElementById('r'+i);if(el)el.className=(i==({0:0,1:1,2:2})[k])?'on':''}
};'''
ficha(20, "INTERCAMBIADORES",
 '1 mm de incrustación <span class="hl">te quita la mitad</span>',
 'Tubos y carcasa: el sucio es una capa aislante que el agua deja con el tiempo.',
 'EL SUCIO SE SUMA COMO UNA RESISTENCIA',
 'El calor pasa por el metal, por las películas de fluido y por cada capa de sucio. Con <b>U limpio = 1.000 W/m²·K</b>, una capa de 1 mm de caliza baja a <b style="background:#FFE14D;padding:0 6px">U ≈ 500</b>: mismo equipo, la mitad del calor.',
 ["Condición", "U (W/m²·K)", "Calor transferido*"],
 [["Limpio", "1.000", "100 %"], ["Ensuciamiento de diseño (agua de torre)", "741", "74 %"], ["1 mm de incrustación (caliza)", "500", "50 %"]],
 '*Con la misma diferencia de temperatura media (LMTD). Supuestos: U limpio 1.000 W/m²·K; R de diseño 0,00035 m²·K/W (valor típico TEMA para agua de torre); k de la caliza ≈ 1 W/m·K.',
 'registra las temperaturas de entrada y salida de ambos lados y la caída de presión: si el approach sube y la ΔP aumenta mes a mes, los tubos se están tapando. Programa la limpieza por tendencia, no cuando el proceso ya no da.',
 'Mi intercambiador tiene un área de [m²], el lado caliente entra a [°C] y sale a [°C], y el frío entra a [°C] y sale a [°C] con [m³/h]. Calcula el U actual y compáralo con el de diseño [W/m²·K].',
 JS)
