from fichalib import ficha
JS = r"""
const N=['1. Marcha: Q0.0 → Y1 → avanza','2. A+ (I0.2) → Q0.1 → Y2 → retorna','3. Corte a mitad: biestable → se queda','4. Corte a mitad: monoestable → regresa'];
function st(tq){const t=Math.min(tq,13.19),k=Math.min(3,Math.floor(t/3.3)),u=(t-k*3.3)/3.3;let pos,y1=0,y2=0,cut=false,spool;
 if(k==0){y1=u<0.7;pos=ez(u/0.7);spool=1}else if(k==1){y2=u<0.7;pos=1-ez(u/0.7);spool=0}
 else{if(u<0.35){y1=1;pos=ez(u/0.35)*0.5;spool=1}else{cut=true;spool=k==3?0:1;pos=k==3?0.5*(1-ez((u-0.35)/0.4)):0.5}}
 return {k,u,pos,y1,y2,cut,spool,mono:k==3}}
function led(X,Y,on,lab,col){x.fillStyle=on?(col||'#2E9E5B'):'#555';x.beginPath();x.arc(X,Y,8,0,7);x.fill();T(lab,X+15,Y+5,'600 14px Inter','#eee','left')}
window.draw=function(tt){const s=st(tt),{k,u,pos,y1,y2,cut,spool,mono}=s;const A1=pos>0.97,A0=pos<0.03,on=!cut;
 x.clearRect(0,0,866,420);
 rr(14,14,560,44,10,cut?'#FBE3E1':'#FFFDF7',1);T(N[k],294,44,'700 21px Kalam',cut?'#E63946':'#2E9E5B');
 T(mono?'Válvula 5/2 con resorte':'Válvula 5/2 doble solenoide',720,42,'700 17px Inter','#2F6DB5');
 // PLC
 rr(14,70,220,210,12,'#2B2B2B',1);T('PLC',124,94,'700 17px Inter','#FFE14D');
 led(36,120,on&&k==0&&s.u<0.1,'I0.0 Marcha');led(36,146,on&&A1,'I0.2 A+');led(36,172,on&&A0,'I0.3 A−');
 led(36,206,on&&y1,'Q0.0 → Y1','#FF6B2C');led(36,232,on&&y2,mono?'Q0.1 (sin uso)':'Q0.1 → Y2','#FF6B2C');
 T(cut?'SIN ENERGÍA':'24 VCC OK',124,266,'700 14px Inter',cut?'#FF8A80':'#7CFC9A');
 // cables a bobinas
 x.strokeStyle='#FF6B2C';x.lineWidth=3;x.setLineDash([6,5]);x.beginPath();x.moveTo(234,206);x.lineTo(282,206);x.lineTo(282,190);if(!mono){x.moveTo(234,232);x.lineTo(468,232);x.lineTo(468,190)}x.stroke();x.setLineDash([]);
 // valvula
 const vx=300,vy=150,vw=150,vh=56;
 rr(vx-32,vy,32,vh,6,(y1&&on)?'#FF6B2C':'#ccc',1);T('Y1',vx-16,vy+34,'700 14px Inter');
 if(mono){x.strokeStyle='#1E1E1E';x.lineWidth=3;x.beginPath();for(let i=0;i<8;i++){x.lineTo(vx+vw+4+i*4,vy+(i%2?10:46))}x.stroke()}
 else{rr(vx+vw,vy,32,vh,6,(y2&&on)?'#FF6B2C':'#ccc',1);T('Y2',vx+vw+16,vy+34,'700 14px Inter')}
 rr(vx,vy,vw,vh,6,'#FFFDF7',1);rr(vx+10+spool*70,vy+10,60,36,6,'#7FA7D9',1);
 // aire + manometro
 x.strokeStyle='#4FA3E0';x.lineWidth=6;x.beginPath();x.moveTo(330,vy+vh);x.lineTo(330,244);x.stroke();
 manometro(330,262,22,6,10,'bar',null,0);T('aire FRL',392,262,'700 13px Inter','#2F6DB5');
 // cilindro
 const cx=520,cy=150,cw=230,ch=80,ppx=cx+18+pos*(cw-56);
 rr(cx,cy,cw,ch,10,'#D6DBE1',1);
 x.fillStyle='rgba(79,163,224,.35)';if(spool==1)x.fillRect(cx+4,cy+4,ppx-cx-4,ch-8);else x.fillRect(ppx+18,cy+4,cx+cw-ppx-22,ch-8);
 rr(ppx,cy+6,18,ch-12,4,'#555',1);
 const rw=cx+cw-ppx-18+70*pos+12;x.fillStyle='#999';x.fillRect(ppx+18,cy+ch/2-7,rw,14);x.strokeStyle='#1E1E1E';x.lineWidth=3;x.strokeRect(ppx+18,cy+ch/2-7,rw,14);
 x.strokeStyle='#4FA3E0';x.lineWidth=6;x.beginPath();x.moveTo(vx+40,vy);x.lineTo(vx+40,118);x.lineTo(cx+26,118);x.lineTo(cx+26,cy);x.moveTo(vx+110,vy);x.lineTo(vx+110,132);x.lineTo(cx+cw-26,132);x.lineTo(cx+cw-26,cy);x.stroke();
 function ls(X,act,l){rr(X-20,cy+ch+10,40,24,6,act?'#2E9E5B':'#FFFDF7',1);T(l,X,cy+ch+27,'700 13px Inter',act?'#fff':'#1E1E1E')}
 ls(cx+26,A0&&on,'A−');ls(cx+cw-26,A1&&on,'A+');
 if(cut){rr(560,64,290,40,10,mono?'#2E9E5B':'#E63946',1);T(mono?'Vuelve a A− (reposo)':'Se queda a la mitad',705,90,'700 18px Inter','#fff')}
 // grafica posicion
 const pts=[],tm=Math.min(tt,13.19);for(let q=0;q<=tm;q+=0.05)pts.push([q,st(q).pos*100]);
 const g=chart({X:14,Y:290,W:836,H:126,title:'Posición del vástago en el tiempo (0 % = A−, 100 % = A+)',xmin:0,xmax:13.2,ymin:0,ymax:100,yt:[0,50,100],xt:[],xlabel:'avance · retorno · corte biestable · corte monoestable',ylabel:'%',
  bands:[{y1:0,y2:100,col:'rgba(0,0,0,0)'}],series:[{pts,col:'#2F6DB5',w:4,dot:true}]});
 [[6.6+3.3*0.35,9.9],[9.9+3.3*0.35,13.2]].forEach(([a,b])=>{if(tm>a){x.fillStyle='rgba(230,57,70,.15)';x.fillRect(g.sx(a),g.sy(100),g.sx(Math.min(b,tm))-g.sx(a),g.sy(0)-g.sy(100))}});
 for(let i=0;i<3;i++){const el=document.getElementById('r'+i);if(el)el.className=(tt>13.2&&i==1)?'on':''}
};"""
ficha(15, "NEUMÁTICA + PLC",
 'Se va la luz: <span class="hl">¿dónde queda el cilindro?</span>',
 'Cilindro de doble efecto, válvula 5/2 y finales de carrera A+ / A−.',
 'LA VÁLVULA DECIDE, NO EL PLC',
 '<b>5/2 doble solenoide (biestable):</b> tiene memoria; sin energía <b style="background:#FFE14D;padding:0 6px">se queda donde estaba</b>.<br><b>5/2 con resorte (monoestable):</b> sin energía <b style="background:#FFE14D;padding:0 6px">vuelve a reposo</b>.',
 ["Cilindro a 6 bar", "Avance F = P × A", "Retorno (A − vástago)"],
 [["Ø32 · vástago 12", "483 N (≈ 49 kgf)", "415 N (≈ 42 kgf)"], ["Ø50 · vástago 20", "1.178 N (≈ 120 kgf)", "990 N (≈ 101 kgf)"], ["Ø63 · vástago 20", "1.870 N (≈ 191 kgf)", "1.682 N (≈ 171 kgf)"]],
 'Fuerza teórica, sin fricción ni contrapresión; en la práctica se dimensiona con margen. 1 kgf = 9,81 N. Franjas rojas de la gráfica: sin energía.',
 'elige la válvula por lo que debe pasar en un corte: sujetar la pieza (biestable) o volver a una posición segura (monoestable). En el PLC, enclava Q0.0 y Q0.1 para que nunca estén activas a la vez.',
 'Tengo un cilindro de doble efecto Ø[mm], vástago [mm], a [bar]. Calcula la fuerza de avance y de retorno, y dime si me conviene una 5/2 biestable o monoestable si ante un corte necesito que [se quede / vuelva a reposo].',
 JS)
