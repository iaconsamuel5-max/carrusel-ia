from fichalib import ficha
JS = r"""
const DAT=__DAT__;
const S=['1. Modo SUB, de día: el sol alimenta la casa','2. Modo SUB, de noche: paga la red','3. Modo SBU, de día: el sol carga la batería','4. Modo SBU, de noche: la batería alimenta'];
function sun(X,Y,on){x.fillStyle=on?'#F2C230':'#888';x.beginPath();x.arc(X,Y,20,0,7);x.fill();if(on){x.strokeStyle='#F2C230';x.lineWidth=3;for(let i=0;i<8;i++){const a=i*Math.PI/4;x.beginPath();x.moveTo(X+Math.cos(a)*26,Y+Math.sin(a)*26);x.lineTo(X+Math.cos(a)*34,Y+Math.sin(a)*34);x.stroke()}}}
function flow(x1,y1,x2,y2,on,col,t){x.strokeStyle=on?col:'#bbb';x.lineWidth=on?5:3;x.beginPath();x.moveTo(x1,y1);x.lineTo(x2,y2);x.stroke();if(on){for(let i=0;i<4;i++){const f=((t*0.8+i/4)%1);x.fillStyle=col;x.beginPath();x.arc(x1+(x2-x1)*f,y1+(y2-y1)*f,5,0,7);x.fill()}}}
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 const mode=k<2?'SUB':'SBU',day=k%2==0,hr=day?(7+u*10):(18.5+u*5),i=Math.min(95,Math.floor(hr*4)),d=DAT[mode];
 const pv=DAT.pv[i],ld=DAT.load[i],g=d.g[i],soc=d.soc[i],bat=Math.max(0,ld-pv-g);
 rr(14,14,560,44,10,'#FFFDF7',1);T(S[k],294,44,'700 21px Kalam',day?'#2E9E5B':'#2F6DB5');
 T('Prioridad '+mode+': '+(mode=='SUB'?'Sol → Red → Batería':'Sol → Batería → Red'),720,42,'700 15px Inter','#2F6DB5');
 // paneles
 sun(50,100,day);rr(80,110,90,50,6,day?'#2F6DB5':'#555',1);T('PV',125,142,'700 16px Inter','#fff');
 // inversor
 rr(220,90,140,120,12,'#EEE',1);T('INVERSOR',290,110,'700 13px Inter');lcd(232,120,116,40,fmt(pv,2),'kW',day?'#1E6B3A':'#555');T('FV ahora',290,178,'600 12px Inter');T(fmt(hr|0,0)+':00 h',290,200,'700 14px Inter');
 // red
 x.strokeStyle='#555';x.lineWidth=3;x.beginPath();x.moveTo(430,180);x.lineTo(450,100);x.lineTo(470,180);x.moveTo(436,120);x.lineTo(464,120);x.stroke();T('RED',450,200,'700 14px Inter');
 // bateria
 rr(80,215,90,60,8,'#FFFDF7',1);x.fillStyle=soc>30?'#2E9E5B':'#E63946';x.fillRect(86,221,78*soc/100,48);T(fmt(soc,0)+' %',125,252,'700 18px Inter');T('batería 16 kWh',125,292,'600 12px Inter');
 // casa
 x.fillStyle='#F4A261';x.beginPath();x.moveTo(390,250);x.lineTo(430,215);x.lineTo(470,250);x.fill();rr(398,250,64,40,4,'#FFFDF7',1);T(fmt(ld,2)+' kW',430,276,'700 13px Inter');
 flow(170,135,220,135,pv>0.05,'#F2C230',t);flow(450,180,360,170,g>0.05,'#E63946',t);const chg=pv>ld+0.05&&soc<99.5;if(chg)flow(220,190,170,245,true,'#2E9E5B',t);else flow(170,245,220,190,bat>0.05,'#2E9E5B',t);flow(360,190,400,255,true,'#2F6DB5',t);
 // medidor de red
 rr(500,70,350,205,14,'#2B2B2B',1);T('MEDIDOR DE LA RED',675,96,'700 15px Inter','#FFE14D');
 lcd(520,110,310,60,fmt(g,2),'kW',g>0.05?'#B00020':'#1E6B3A');T(g>0.05?'compras energía a la red':'la red no aporta',675,192,'700 15px Inter',g>0.05?'#FF8A80':'#7CFC9A');
 T('compra a la red por día: '+fmt(d.grid,1)+' kWh',675,230,'700 17px Inter','#fff');T('(simulación de ejemplo)',675,256,'600 12px Inter','#ddd');
 const p1=DAT.SUB.soc.map((v,j)=>[j/4,v]),p2=DAT.SBU.soc.map((v,j)=>[j/4,v]);
 const gch=chart({X:14,Y:300,W:836,H:116,title:'Carga de la batería en 24 h',xmin:0,xmax:24,ymin:0,ymax:100,yt:[0,50,100],xt:[0,6,12,18,24],xu:' h',ylabel:'%',
  series:[{pts:p1,col:'#2F6DB5',w:3,lab:'SUB',lx:-36,ly:-8},{pts:p2,col:'#2E9E5B',w:3,lab:'SBU',lx:-36,ly:14}]});
 x.fillStyle='#E63946';x.beginPath();x.arc(gch.sx(hr),gch.sy(soc),7,0,7);x.fill();
 for(let q=0;q<3;q++){const el=document.getElementById('r'+q);if(el)el.className=(q==(mode=='SUB'?0:1))?'on':''}
};"""
JS = JS.replace('__DAT__', '{"pv": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.04, 0.11, 0.19, 0.3, 0.41, 0.53, 0.66, 0.79, 0.93, 1.07, 1.2, 1.34, 1.46, 1.59, 1.7, 1.81, 1.91, 2.0, 2.07, 2.13, 2.18, 2.22, 2.24, 2.25, 2.24, 2.22, 2.18, 2.13, 2.07, 2.0, 1.91, 1.81, 1.7, 1.59, 1.46, 1.34, 1.2, 1.07, 0.93, 0.79, 0.66, 0.53, 0.41, 0.3, 0.19, 0.11, 0.04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], "load": [0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35], "SUB": {"grid": 8.4, "soc": [100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0], "g": [0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.56, 0.49, 0.41, 0.3, 0.19, 0.07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.05, 0.16, 0.24, 0.31, 0.35, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 1.25, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35]}, "SBU": {"grid": 0.0, "soc": [62.1, 61.6, 61.0, 60.4, 59.8, 59.3, 58.7, 58.1, 57.5, 57.0, 56.4, 55.8, 55.2, 54.7, 54.1, 53.5, 52.9, 52.4, 51.8, 51.2, 50.6, 50.1, 49.5, 48.9, 48.3, 47.4, 46.6, 45.9, 45.4, 45.1, 45.0, 45.1, 45.4, 45.9, 46.6, 47.5, 48.9, 50.6, 52.4, 54.4, 56.6, 58.9, 61.3, 63.9, 66.5, 68.8, 71.1, 73.5, 75.9, 78.2, 80.6, 82.8, 85.0, 87.1, 89.1, 91.0, 93.2, 95.2, 97.0, 98.7, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0, 99.9, 99.7, 99.3, 98.7, 98.2, 96.1, 94.1, 92.0, 89.9, 87.9, 85.8, 83.8, 81.7, 79.7, 77.6, 75.5, 73.5, 71.4, 69.4, 67.3, 66.7, 66.2, 65.6, 65.0, 64.4, 63.9, 63.3, 62.7], "g": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]}}')
ficha(23, "SOLAR",
 '¿SUB o SBU? <span class="hl">El modo decide quién paga la noche</span>',
 'Mismo inversor híbrido, mismos paneles: cambia el orden de prioridad.',
 'LO QUE SIGNIFICAN LAS LETRAS',
 '<b>SUB</b> = Solar → Utility (red) → Battery: la batería queda de <b>respaldo</b> para cortes. <b>SBU</b> = Solar → Battery → Utility: la batería se <b style="background:#FFE14D;padding:0 6px">usa todas las noches</b> y la red entra de último.',
 ["Modo", "La batería se usa…", "Compra a la red (ejemplo)"],
 [["SUB", "solo si se va la luz", "≈ 8,4 kWh/día"], ["SBU", "todas las noches", "≈ 0 kWh/día"], ["Elige según:", "¿ahorro o respaldo?", "y ciclos de la batería"]],
 'Simulación didáctica: 15 kWh/día de generación solar, 13,3 kWh/día de consumo, batería de 16 kWh con descarga mínima al 20 %. Los nombres de los modos cambian según la marca; revisa el manual.',
 'SBU ahorra más factura, pero cicla la batería todos los días; SUB la conserva llena para los cortes. Si en tu zona se va la luz seguido, quizá conviene SUB; si buscas bajar la factura, SBU. Revisa también el voltaje de "regreso a red".',
 'Mi sistema tiene [kWp] de paneles, batería de [kWh] y consumo de [kWh/día], con cortes de luz [frecuencia]. ¿Me conviene el modo SUB o SBU, y cuántos ciclos al año le daría a la batería?',
 JS)
