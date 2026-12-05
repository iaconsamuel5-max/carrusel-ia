from fichalib import ficha
JS = r'''
const W={5:79.4,7:73.9,9:68.6};const SEQ=[7,5,9,7];
const S=['1. Agua helada a 7 °C: referencia','2. "Por si acaso" a 5 °C: +7,4 % de kW','3. A 9 °C (si el proceso lo permite): −7,2 %','4. Cada °C ≈ 3,6 % de energía'];
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 const a=SEQ[Math.max(0,k-1)],b=SEQ[k],e=ez(u*2),chw=a+(b-a)*e,kw=W[a]+(W[b]-W[a])*e;
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 22px Kalam',k==1?'#E63946':'#2E9E5B');
 // chiller
 rr(14,80,500,215,14,'#D6DBE1',1);T('CHILLER 350 kW (≈ 100 TR)',264,108,'700 18px Inter');
 // evaporador / condensador
 rr(40,130,200,60,30,'#7FB8E0',1);T('evaporador',140,166,'700 16px Inter');
 rr(290,130,200,60,30,'#F4A261',1);T('condensador 40 °C',390,166,'700 16px Inter');
 // compresor
 x.save();x.translate(264,235);x.rotate(t*6);x.strokeStyle='#1E1E1E';x.lineWidth=5;for(let i=0;i<6;i++){x.rotate(Math.PI/3);x.beginPath();x.moveTo(0,0);x.lineTo(26,0);x.stroke()}x.restore();
 x.beginPath();x.arc(264,235,28,0,7);x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke();T('compresor',340,240,'700 14px Inter');
 // tuberia agua helada
 x.strokeStyle='#2F6DB5';x.lineWidth=12;x.beginPath();x.moveTo(40,160);x.lineTo(20,160);x.lineTo(20,360);x.lineTo(500,360);x.stroke();
 for(let i=0;i<10;i++){const px=20+((t*120+i*50)%480);x.fillStyle='#fff';x.beginPath();x.arc(px,360,4,0,7);x.fill()}
 rr(120,312,280,74,12,'#FFFDF7',1);T('agua helada',260,340,'700 16px Inter','#2F6DB5');T(fmt(chw,1)+' °C',260,378,'700 26px Inter','#2F6DB5');
 // panel kW
 rr(540,80,310,220,14,'#2B2B2B',1);T('POTENCIA DEL COMPRESOR',695,110,'700 16px Inter','#FFE14D');
 T(fmt(kw,1)+' kW',695,175,'700 48px Inter',kw>74.5?'#FF8A80':kw<73.5?'#7CFC9A':'#fff');
 T(fmt(kw/99.5,2)+' kW/TR',695,215,'700 22px Inter','#ddd');
 const d=(kw/73.9-1)*100;T((d>=0?'+':'−')+fmt(Math.abs(d),1)+' % vs. 7 °C',695,260,'700 22px Inter',d>0.5?'#FF8A80':d<-0.5?'#7CFC9A':'#ddd');
 rr(540,315,310,85,14,'#FFFDF7',1);T('5 °C vs 7 °C, 4.000 h/año',695,345,'700 16px Inter');T('≈ 22.000 kWh de más',695,380,'700 22px Inter','#E63946');
 for(let i=0;i<3;i++){const el=document.getElementById('r'+i);if(el)el.className=(i==({1:0,2:2,3:1})[k])?'on':''}
};'''
ficha(19, "CHILLER",
 'Agua helada "por si acaso" <span class="hl">sale cara</span>',
 'Bajar el setpoint obliga al compresor a subir la presión... y los kW.',
 'MÁS FRÍO = EVAPORA MÁS BAJO = MÁS TRABAJO',
 'Cada °C que bajas el agua helada, el refrigerante evapora más frío y el compresor trabaja más: en este caso, <b style="background:#FFE14D;padding:0 6px">≈ 3,6 % más energía por °C</b>.',
 ["Agua helada (salida)", "Compresor", "kW/TR"],
 [["5 °C", "79,4 kW", "0,80"], ["7 °C", "73,9 kW", "0,74"], ["9 °C", "68,6 kW", "0,69"]],
 'Cálculo con propiedades reales del R-134a (CoolProp): carga 350 kW, approach del evaporador 2 °C, condensa a 40 °C, ηisentrópica 70 %. Un chiller real varía con su diseño; usa los datos del fabricante.',
 'pon el agua helada tan alta como el proceso o el confort lo permitan, y vigila el approach (agua de salida vs. temperatura de evaporación): si sube con los meses, los tubos se están ensuciando y estás pagando más kW por la misma carga.',
 'Mi chiller de [TR] entrega agua helada a [°C] y consume [kW]. ¿Cuánto ahorraría al año subiendo el setpoint a [°C] con [h/año] de operación y una tarifa de [$/kWh]?',
 JS)
