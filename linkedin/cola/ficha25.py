from fichalib import ficha
JS = r"""
const TE=3,PS=3.26,TCs=[35,40,50,40],PD={35:8.87,40:10.17,50:13.18};
const S=['1. Condensa a 35 °C: techo alto','2. A 40 °C: el techo baja','3. A 50 °C (condensador sucio): baja más','4. Un chiller real llega al ≈ 64 % del techo'];
const cop=tc=>(TE+273.15)/(tc-TE),pd=tc=>tc<=40?8.87+(tc-35)*(10.17-8.87)/5:10.17+(tc-40)*(13.18-10.17)/10;
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 const a=k?TCs[k-1]:TCs[0],tc=a+(TCs[k]-a)*ez(u*2),c=cop(tc);
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 21px Kalam',k==2?'#E63946':'#2E9E5B');
 manometro(110,165,62,PS,6,'bar','SUCCIÓN (abs)',2);T('evapora a '+TE+' °C',110,262,'700 15px Inter','#2F6DB5');
 manometro(280,165,62,pd(tc),16,'bar','DESCARGA (abs)',2);T('condensa a '+fmt(tc,0)+' °C',280,262,'700 15px Inter','#E63946');
 T('R-134a',195,282,'600 12px Inter','#666');
 rr(380,70,470,210,14,'#2B2B2B',1);T('COP MÁXIMO (CARNOT)',615,96,'700 15px Inter','#FFE14D');
 T('COPmáx = Tfría ÷ (Tcaliente − Tfría)',615,128,'700 19px Inter','#FF8A80');
 T('= '+fmt(TE+273.15,2)+' K ÷ '+fmt(tc-TE,0)+' K',615,160,'600 17px Inter','#ddd');
 lcd(400,172,430,56,fmt(c,2),'',c<6.5?'#B00020':'#1E6B3A');
 T(k==3?'Real: 350 ÷ 73,9 = 4,74 → 64 % de Carnot':'por cada kW, mueve como máximo '+fmt(c,1)+' kW de frío',615,260,'700 16px Inter','#fff');
 const pts=[];for(let L=20;L<=60;L+=1)pts.push([L,(TE+273.15)/L]);
 const g=chart({X:14,Y:292,W:836,H:124,title:'COP máximo vs. diferencia de temperaturas (Tcond − Tevap)',xmin:20,xmax:60,ymin:0,ymax:14,yt:[0,4,8,12],xt:[20,30,40,50,60],xu:' K',ylabel:'COP',series:[{pts,col:'#2F6DB5',w:3,lab:'Carnot',lx:-60,ly:-10}]});
 x.fillStyle='#E63946';x.beginPath();x.arc(g.sx(tc-TE),g.sy(c),7,0,7);x.fill();
 if(k==3){x.fillStyle='#F28C28';x.beginPath();x.arc(g.sx(37),g.sy(4.74),7,0,7);x.fill();T('chiller real 4,74',g.sx(37)+10,g.sy(4.74)+5,'700 13px Inter','#F28C28','left')}
 for(let q=0;q<3;q++){const el=document.getElementById('r'+q);if(el)el.className=(q==({0:0,1:1,2:2,3:1})[k])?'on':''}
};"""
ficha(25, "FÓRMULAS",
 'La fórmula que <span class="hl">pone techo al chiller</span>',
 'Segunda ley de la termodinámica, con números de planta.',
 'CÓMO SE USA EN CAMPO',
 'Lee las presiones de succión y descarga, conviértelas a temperatura de saturación y aplica <b>COPmáx = Tfría ÷ (Tcaliente − Tfría)</b>, siempre en <b>kelvin</b>. Más separación = <b style="background:#FFE14D;padding:0 6px">techo más bajo</b>.',
 ["Evapora / condensa", "Diferencia", "COP máximo (Carnot)"],
 [["3 °C / 35 °C", "32 K", "8,63"], ["3 °C / 40 °C", "37 K", "7,46"], ["3 °C / 50 °C", "47 K", "5,88"]],
 'Presiones de saturación del R-134a calculadas con CoolProp. El COP real 4,74 es el del chiller de la Ficha #19 (350 kW de frío con 73,9 kW). Carnot es un límite teórico, no lo que entrega un equipo comercial.',
 'con dos manómetros y esta fórmula sabes si un equipo está cerca o lejos de su techo. Un condensador sucio sube la temperatura de condensación, separa las temperaturas y baja el COP posible: limpiarlo es subir el techo.',
 'Mi equipo con [refrigerante] tiene succión de [bar] y descarga de [bar], entrega [kW] de frío y consume [kW]. Calcula el COP real, el COP de Carnot y qué tan lejos está del límite.',
 JS)
