from fichalib import ficha
JS = r'''
const W={5:79.4,7:73.9,9:68.6},PS={5:3.26,7:3.50,9:3.75};const SEQ=[7,5,9,7];
const S=['1. Agua helada a 7 °C: referencia','2. "Por si acaso" a 5 °C: +7,4 % de kW','3. A 9 °C (si el proceso lo permite): −7,2 %','4. Cada °C ≈ 3,6 % de energía'];
const kwAt=c=>79.4+(c-5)*(68.6-79.4)/4,psAt=c=>3.26+(c-5)*(3.75-3.26)/4;
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 const a=SEQ[Math.max(0,k-1)],b=SEQ[k],e=ez(u*2),chw=a+(b-a)*e,kw=kwAt(chw),ps=psAt(chw);
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 22px Kalam',k==1?'#E63946':'#2E9E5B');
 // chiller compacto
 rr(14,70,330,210,14,'#D6DBE1',1);T('CHILLER 350 kW (≈ 100 TR)',179,94,'700 15px Inter');
 rr(30,110,130,46,23,'#7FB8E0',1);T('evaporador',95,139,'700 13px Inter');
 rr(190,110,140,46,23,'#F4A261',1);T('cond. 40 °C',260,139,'700 13px Inter');
 x.save();x.translate(110,222);x.rotate(t*6);x.strokeStyle='#1E1E1E';x.lineWidth=4;for(let i=0;i<6;i++){x.rotate(Math.PI/3);x.beginPath();x.moveTo(0,0);x.lineTo(22,0);x.stroke()}x.restore();
 x.beginPath();x.arc(110,222,26,0,7);x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke();T('compresor',110,268,'700 12px Inter');
 // cable del compresor + pinza
 x.strokeStyle='#1E1E1E';x.lineWidth=8;x.beginPath();x.moveTo(136,222);x.lineTo(175,222);x.lineTo(175,180);x.stroke();
 const amps=kw*1000/(1.732*460*0.88);pinza(175,190,fmt(amps,1),'A',null,0.48);
 // manometro de succion
 manometro(280,225,42,ps,6,'bar','succión (abs)',2);
 // termometro agua helada
 rr(14,290,330,0,0,'#fff',0);
 multimetro(352,66,fmt(chw,1),'°C','AGUA HELADA',chw<6?'#2F6DB5':'#1E1E1E',null);
 // panel kW
 rr(476,70,374,205,14,'#2B2B2B',1);T('POTENCIA DEL COMPRESOR',663,98,'700 15px Inter','#FFE14D');
 T(fmt(kw,1)+' kW',663,150,'700 42px Inter',kw>74.5?'#FF8A80':kw<73.3?'#7CFC9A':'#fff');
 T(fmt(kw/99.5,2)+' kW/TR',663,185,'700 20px Inter','#ddd');
 const d=(kw/73.9-1)*100;T((d>=0?'+':'−')+fmt(Math.abs(d),1)+' % vs. 7 °C',663,220,'700 20px Inter',d>0.5?'#FF8A80':d<-0.5?'#7CFC9A':'#ddd');
 T('5 °C vs 7 °C, 4.000 h/año ≈ 22.000 kWh más',663,256,'600 14px Inter','#ddd');
 const pts=[];for(let c=4;c<=10.01;c+=0.25)pts.push([c,kwAt(c)]);
 const g=chart({X:14,Y:288,W:836,H:128,title:'Potencia del compresor vs. temperatura del agua helada',xmin:4,xmax:10,ymin:64,ymax:84,yt:[65,70,75,80],xt:[4,5,6,7,8,9,10],xu:' °C',ylabel:'kW',series:[{pts,col:'#2F6DB5',w:3}]});
 x.fillStyle='#E63946';x.beginPath();x.arc(g.sx(chw),g.sy(kw),7,0,7);x.fill();T(fmt(kw,1)+' kW',g.sx(chw)+10,g.sy(kw)-10,'700 14px Inter','#E63946','left');
 for(let i=0;i<3;i++){const el=document.getElementById('r'+i);if(el)el.className=(i==({1:0,2:2,3:1})[k])?'on':''}
};'''
ficha(19, "CHILLER",
 'Agua helada "por si acaso" <span class="hl">sale cara</span>',
 'Bajar el setpoint obliga al compresor a subir la presión... y los kW.',
 'MÁS FRÍO = EVAPORA MÁS BAJO = MÁS TRABAJO',
 'Cada °C que bajas el agua helada, el refrigerante evapora más frío y el compresor trabaja más: en este caso, <b style="background:#FFE14D;padding:0 6px">≈ 3,6 % más energía por °C</b>.',
 ["Agua helada (salida)", "Compresor", "kW/TR"],
 [["5 °C", "79,4 kW", "0,80"], ["7 °C", "73,9 kW", "0,74"], ["9 °C", "68,6 kW", "0,69"]],
 'Cálculo con propiedades reales del R-134a (CoolProp): carga 350 kW, approach del evaporador 2 °C, condensa a 40 °C, ηisentrópica 70 %. Corriente de la pinza estimada a 460 V y FP 0,88. Un chiller real varía con su diseño; usa los datos del fabricante.',
 'pon el agua helada tan alta como el proceso o el confort lo permitan, y vigila el approach (agua de salida vs. temperatura de evaporación): si sube con los meses, los tubos se están ensuciando y estás pagando más kW por la misma carga.',
 'Mi chiller de [TR] entrega agua helada a [°C] y consume [kW]. ¿Cuánto ahorraría al año subiendo el setpoint a [°C] con [h/año] de operación y una tarifa de [$/kWh]?',
 JS)
