from fichalib import ficha
JS = r"""
const F=[{n:'Agua de pozo',c:500,ok:true,r:'125,4 m³/h',m:'medidor electromagnético'},{n:'Agua desmineralizada',c:1,ok:false,r:'ERR · baja conductividad',m:'electromagnético NO'},{n:'Diésel',c:0.0001,ok:false,r:'ERR · tubo vacío',m:'→ mejor Coriolis'},{n:'Vapor',c:0,ok:false,r:'no mide gases',m:'→ mejor vórtex'}];
const S=['1. Agua de pozo: el magnético mide bien','2. Agua desmineralizada: casi no conduce','3. Diésel: aislante, el magnético no sirve','4. Vapor: es gas, el magnético no sirve'];
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);const f=F[k];
 rr(14,14,620,44,10,'#FFFDF7',1);T(S[k],324,44,'700 21px Kalam',f.ok?'#2E9E5B':'#E63946');
 // tuberia y medidor
 const col=['#4FA3E0','#BFE3F7','#C9A227','#DDD'][k];
 x.fillStyle='#1E1E1E';x.fillRect(14,170,420,56);x.fillStyle=col;x.fillRect(14,178,420,40);
 for(let i=0;i<10;i++){const px=14+((t*120+i*45)%420);x.fillStyle=k==3?'rgba(255,255,255,.9)':'rgba(255,255,255,.7)';x.beginPath();x.arc(px,198,k==3?8:4,0,7);x.fill()}
 rr(170,150,100,96,10,'#2F6DB5',1);T('MAG',220,203,'700 16px Inter','#fff');
 x.strokeStyle='#1E1E1E';x.lineWidth=4;x.beginPath();x.moveTo(220,150);x.lineTo(220,120);x.stroke();
 rr(150,70,140,52,8,'#2B2B2B',1);lcd(160,78,120,36,f.ok?'125,4':'Err','',f.ok?'#1E6B3A':'#B00020');
 T(f.n,220,270,'700 17px Inter');T('conductividad: '+(f.c>=1?f.c+' µS/cm':(k==3?'— (gas)':'≈ 0')),220,292,'600 14px Inter','#555');
 // conductimetro
 multimetro(320,66,k==3?'- - -':(f.c>=1?String(f.c):'0,000'),'µS','µS/cm',f.c>=5?'#1E1E1E':'#B00020',null);
 rr(450,70,400,205,14,f.ok?'#E3F4E8':'#FBE3E1',1);T('TRANSMISOR DE CAUDAL',650,98,'700 15px Inter');
 T(f.r,650,150,'700 26px Inter',f.ok?'#2E9E5B':'#B00020');T(f.m,650,195,'700 20px Inter',f.ok?'#2E9E5B':'#2F6DB5');
 T('el magnético necesita ≥ 5 µS/cm y líquido',650,240,'600 15px Inter','#555');
 // grafica log
 const L=[['Agua de pozo',500],['Agua de grifo',150],['Agua desmin.',1],['Diésel',1e-4]];
 const g=chart({X:14,Y:300,W:836,H:116,title:'Conductividad típica (escala logarítmica) vs. mínimo del magnético',xmin:0,xmax:4,ymin:-5,ymax:4.5,yt:[-4,-2,0,2],xt:[],xlabel:' ',ylabel:'log µS/cm',
  hl:[{y:Math.log10(5),col:'#B00020',lab:''}],series:[]});
 T('mínimo 5 µS/cm',g.sx(3.98),g.sy(Math.log10(5))-6,'700 12px Inter','#B00020','right');
 L.forEach((q,i)=>{const lv=Math.log10(q[1]),X=g.sx(i+0.5);x.fillStyle=lv>=Math.log10(5)?'#2E9E5B':'#E63946';const y0=g.sy(-5),y1=g.sy(lv);x.fillRect(X-40,y1,80,y0-y1);T(q[0]+' · '+(q[1]>=1?q[1]:'≈0')+' µS/cm',X,y0+14,'700 12px Inter')});
 for(let q=0;q<3;q++){const el=document.getElementById('r'+q);if(el)el.className=(q==({0:0,1:0,2:1,3:2})[k])?'on':''}
};"""
ficha(26, "INSTRUMENTOS",
 '¿Magnético para diésel? <span class="hl">No va a medir</span>',
 'El caudalímetro se elige por el fluido, no por el precio.',
 '3 PREGUNTAS ANTES DE COMPRAR UN CAUDALÍMETRO',
 '<b>1.</b> ¿Es líquido, gas o vapor? <b>2.</b> ¿Conduce electricidad? <b>3.</b> ¿Necesito masa o volumen, y con qué exactitud? El magnético: <b style="background:#FFE14D;padding:0 6px">solo líquidos conductores</b>.',
 ["Tecnología", "Va bien en…", "No sirve para…"],
 [["Magnético", "agua, lodos (≥ 5 µS/cm)", "hidrocarburos, gases"], ["Coriolis", "masa, alta exactitud", "diámetros grandes (costo)"], ["Vórtex", "vapor y gases", "caudales muy bajos"]],
 'Mínimo de 5 µS/cm típico según fabricantes; algunos modelos piden más (p. ej. 20 µS/cm para agua desmineralizada). Conductividades de la gráfica: valores típicos de ejemplo.',
 'antes de pedir un instrumento, llena la hoja de datos del proceso: fluido, fase, temperatura, presión, conductividad, rango y exactitud. Así no compras un equipo que nunca va a medir.',
 'Necesito medir el caudal de [fluido] a [°C] y [bar], entre [mín] y [máx] [unidad], con [exactitud]. ¿Qué tecnología de caudalímetro me recomiendas, cuál descartarías y por qué?',
 JS)
