from fichalib import ficha
JS = r'''
const FR=30,BPFO=3.585*FR,BPFI=5.415*FR;
const S=['1. Rodamiento sano: solo la velocidad de giro','2. Pista exterior dañada: picos en BPFO','3. Pista interior dañada: BPFI con bandas laterales','4. El espectro dice DÓNDE; la inspección dice POR QUÉ'];
function spec(k,f){let a=0.25*Math.exp(-Math.pow((f-FR)/1.2,2))*(k==3?1:1)*1.0;a+=0.08*Math.exp(-Math.pow((f-2*FR)/1.2,2));
 if(k==1||k==3){[1,2,3].forEach(h=>{a+=(0.9/h)*Math.exp(-Math.pow((f-h*BPFO)/1.6,2))})}
 if(k==2){[1,2].forEach(h=>{const c=h*BPFI;a+=(0.85/h)*Math.exp(-Math.pow((f-c)/1.6,2));a+=(0.35/h)*Math.exp(-Math.pow((f-c+FR)/1.6,2))+(0.35/h)*Math.exp(-Math.pow((f-c-FR)/1.6,2))})}
 return a}
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 21px Kalam',k==0?'#2E9E5B':k==3?'#2F6DB5':'#E63946');
 // rodamiento 2D
 const CX=130,CY=175;x.fillStyle='#B8C2CC';x.beginPath();x.arc(CX,CY,92,0,7);x.fill();x.fillStyle='#FFFDF7';x.beginPath();x.arc(CX,CY,72,0,7);x.fill();
 x.fillStyle='#9AA6B2';x.beginPath();x.arc(CX,CY,52,0,7);x.fill();x.fillStyle='#FFFDF7';x.beginPath();x.arc(CX,CY,30,0,7);x.fill();
 x.lineWidth=3;x.strokeStyle='#1E1E1E';[92,72,52,30].forEach(r=>{x.beginPath();x.arc(CX,CY,r,0,7);x.stroke()});
 const cage=t*FR*0.4*0.25;for(let i=0;i<9;i++){const a=cage+i*2*Math.PI/9;x.fillStyle='#D0D7DE';x.beginPath();x.arc(CX+Math.cos(a)*62,CY+Math.sin(a)*62,9,0,7);x.fill();x.lineWidth=2;x.stroke()}
 if(k==1||k==3){x.fillStyle='#7A3B3B';x.beginPath();x.arc(CX,CY+76,7,0,7);x.fill();T('descascarado (fatiga)',CX+150,CY+108,'700 13px Inter','#B00020')}
 if(k==2){const a=t*FR*0.25;x.fillStyle='#7A3B3B';x.beginPath();x.arc(CX+Math.cos(a)*49,CY+Math.sin(a)*49,6,0,7);x.fill();T('defecto que gira con el eje',CX+150,CY+108,'700 13px Inter','#B00020')}
 T('6205 · 9 bolas · 1.800 rpm',CX,72,'700 13px Inter');
 // sensor
 x.fillStyle='#555';x.fillRect(CX+88,CY-8,30,16);x.strokeStyle='#1E1E1E';x.lineWidth=3;x.beginPath();x.moveTo(CX+118,CY);x.quadraticCurveTo(300,CY,310,140);x.stroke();
 const rms=[1.4,4.6,5.2,4.6][k];multimetro(300,66,fmt(rms,1),'mm/s','VIBRACIONES',rms>4.5?'#B00020':'#1E1E1E',null);
 rr(430,70,420,205,14,'#2B2B2B',1);T('FRECUENCIAS DE FALLA (fórmula)',640,96,'700 15px Inter','#FFE14D');
 T('BPFO = (n/2)·fr·(1 − d/D·cos α)',640,128,'700 17px Inter','#FF8A80');
 T('n = 9 · d/D = 7,94/39,04 · fr = 30 Hz',640,156,'600 14px Inter','#ddd');
 T('BPFO = 3,585 × fr = 107,6 Hz',640,192,'700 21px Inter',(k==1||k==3)?'#FF8A80':'#fff');
 T('BPFI = 5,415 × fr = 162,5 Hz',640,226,'700 21px Inter',k==2?'#FF8A80':'#fff');
 T('no coinciden con 1×, 2×, 3× del giro',640,258,'600 13px Inter','#ddd');
 const pts=[];for(let f=0;f<=400;f+=1)pts.push([f,spec(k,f)*(k==0?1:ez(u*2.5))+spec(0,f)*(k==0?0:1-ez(u*2.5))]);
 const g=chart({X:14,Y:292,W:836,H:124,title:'Espectro de envolvente (amplitud vs. frecuencia)',xmin:0,xmax:400,ymin:0,ymax:1.1,yt:[0,0.5,1],xt:[0,30,107,162,215,323],xu:'',ylabel:'gE',series:[{pts,col:'#2F6DB5',w:2.5}]});
 [['fr',FR,'#2E9E5B'],['BPFO',BPFO,'#E63946'],['BPFI',BPFI,'#F28C28']].forEach(([l,f,c])=>{x.setLineDash([4,4]);x.strokeStyle=c;x.lineWidth=1.5;x.beginPath();x.moveTo(g.sx(f),g.sy(0));x.lineTo(g.sx(f),g.sy(1.1));x.stroke();x.setLineDash([]);T(l,g.sx(f)+4,g.sy(0.85),'700 12px Inter',c,'left')});
 for(let q=0;q<3;q++){const el=document.getElementById('r'+q);if(el)el.className=(k==3&&q==Math.min(2,Math.floor(u*3)))?'on':''}
};'''
ficha(27, "RODAMIENTOS",
 '¿Dónde falla <span class="hl">el rodamiento?</span>',
 'El analizador de vibraciones lo dice con una fórmula de su geometría.',
 'ISO 15243: 6 MODOS DE FALLA',
 'El espectro dice <b>dónde</b> está el daño; el aspecto al desmontar dice el <b>modo de falla</b>; el análisis de causa raíz dice <b style="background:#FFE14D;padding:0 6px">por qué</b>.',
 ["Modo (ISO 15243)", "Cómo se ve", "Causa típica"],
 [["Fatiga · Desgaste", "descascarado · opaco", "sobrecarga · suciedad"], ["Corrosión · Erosión eléc.", "óxido · estrías", "agua · corriente por el eje"], ["Deformación · Fractura", "hendiduras · grieta", "golpes · ajuste excesivo"]],
 'Rodamiento 6205 a 1.800 rpm (fr = 30 Hz), factores de la geometría del fabricante. Valores de vibración y espectros de la animación: ejemplo.',
 'conserva y fotografía el rodamiento dañado. Cambiarlo una y otra vez no es mantenimiento: eliminar la causa sí lo es.',
 'Tengo un rodamiento [referencia] a [rpm]. Calcula BPFO, BPFI, BSF y FTF y qué patrón del espectro indica daño en cada parte.',
 JS)
