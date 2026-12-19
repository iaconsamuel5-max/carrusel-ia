"""Ficha de campo #28 - Paneles solares vs red: version larga (33 s) con pestanas Dia / 1 mes / 2 meses / Semestre.
Usa fichalib pero con tiempos escalados (4 fases de 6 s + repaso hasta 33 s)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fichalib as F

D = 33.0
# --- Modelo (supuestos declarados en la nota) ---
TAR = 790          # $/kWh EPM estrato 3, cierre 2025 (El Colombiano, feb-2026)
CONS = 300         # kWh/mes de la casa (supuesto)
KWP, HSP, PR = 2, 4.5, 0.80
FAC = [1.10, 1.08, 1.00, 0.88, 0.86, 0.95]   # perfil de ejemplo: enero-febrero secos, abril-mayo lluviosos
MES = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun']
PROD = [KWP * HSP * PR * 30 * f for f in FAC]
RED = [CONS * TAR] * 6
CON = [max(0, CONS - p) * TAR for p in PROD]
def m(v): return '$' + f'{round(v/1000):,}'.replace(',', '.') + ' mil'
def cum(a, n): return sum(a[:n])
ROWS = [[lab, m(cum(RED, n)), m(cum(CON, n)), '<b>' + m(cum(RED, n) - cum(CON, n)) + '</b>'] for lab, n in (('1 mes', 1), ('2 meses', 2), ('Semestre', 6))]
AH6 = cum(RED, 6) - cum(CON, 6)

# --- Escalar los tiempos del repaso de fichalib (18 s -> 33 s) ---
JSC = F.COMMON_JS
for a, b in [("['tcard',13.3,14.6],['ttab',14.6,16.0],['tlec',16.0,17.0],['tprm',17.0,18.1]", "['tcard',24.3,26.3],['ttab',26.3,28.8],['tlec',28.8,30.8],['tprm',30.8,33.2]"),
             ("const on=tt>13.2", "const on=tt>24.2"), ("tt>=14.6&&tt<16.0", "tt>=26.3&&tt<28.8"), ("(tt-14.6)/0.47", "(tt-26.3)/0.84"),
             ("tt>=17.0?1+0.08*Math.abs(Math.sin((tt-17)*6))", "tt>=30.8?1+0.08*Math.abs(Math.sin((tt-30.8)*6))"), ("tt>=17?'#FF6B2C'", "tt>=30.8?'#FF6B2C'"),
             ("[[13.2,'Repaso: lo que debes recordar ↓'],[14.6,'Los números clave ↓'],[16.0,'La lección ↓'],[17.0,'Pruébalo con tu IA ↓']]",
              "[[24.2,'Repaso: lo que debes recordar ↓'],[26.3,'Los números clave ↓'],[28.8,'La lección ↓'],[30.8,'Pruébalo con tu IA ↓']]"),
             ("const t=Math.min(tt,13.19);const k=Math.min(3,Math.floor(t/3.3));return [k,(t-k*3.3)/3.3,t]",
              "const t=Math.min(tt,24.19);const k=Math.min(3,Math.floor(t/6));return [k,(t-k*6)/6,t]")]:
    assert a in JSC, a
    JSC = JSC.replace(a, b)
F.COMMON_JS = JSC

JS = r'''
const PROD=%s,RED=%s,CON=%s,MES=%s,TAR=%d,CONS=%d;
const TABS=['Un día','1 mes','2 meses','Semestre'];
const k$=v=>'$'+Math.round(v/1000).toLocaleString('es-CO')+' mil';
function tabs(k,u){TABS.forEach((s,i)=>{const X=14+i*150;rr(X,10,140,38,10,i==k?'#2F6DB5':'#FFFDF7',1);T(s,X+70,36,'700 18px Inter',i==k?'#fff':'#1E1E1E')});
 // cursor que "toca" la pestana
 const tx=14+k*150+100,ty=40,px=k==0?tx:14+(k-1)*150+100,e=ez(u*4),cx=px+(tx-px)*e,cy=ty+ (1-e)*30;
 if(u<0.35){x.save();x.translate(cx,cy);x.fillStyle='#fff';x.strokeStyle='#1E1E1E';x.lineWidth=2.5;x.beginPath();x.moveTo(0,0);x.lineTo(0,26);x.lineTo(7,20);x.lineTo(12,31);x.lineTo(17,29);x.lineTo(12,18);x.lineTo(21,18);x.closePath();x.fill();x.stroke();x.restore();
  if(u>0.18){x.strokeStyle='rgba(47,109,181,'+(1-(u-0.18)/0.17)+')';x.lineWidth=3;x.beginPath();x.arc(tx,ty,8+(u-0.18)*120,0,7);x.stroke()}}}
function side(lines){rr(632,62,220,346,14,'#2B2B2B',1);let Y=84;lines.forEach(([lab,val,unit,col])=>{T(lab,742,Y,'700 13px Inter','#FFE14D');lcd(646,Y+8,192,46,val,unit,col);Y+=84})}
function sunY(h){return h<6||h>18?0:Math.sin((h-6)/12*Math.PI)}
function load(h){return 0.21+0.55*Math.exp(-Math.pow((h-7)/1.2,2))+0.35*Math.exp(-Math.pow((h-13)/1.5,2))+0.9*Math.exp(-Math.pow((h-19.5)/1.8,2))}
window.draw=function(tt){const [k,u,t]=phase(tt);x.clearRect(0,0,866,420);tabs(k,u);
 const g0={X:14,Y:62,W:606,H:346};
 if(k==0){// UN DIA: curva solar vs consumo
  const pk=7.2*Math.PI/24; // kW pico: el area bajo la curva da 7,2 kWh
  const hEnd=24*ez(u*1.6),S=[],L=[];for(let h=0;h<=hEnd;h+=0.25){S.push([h,pk*sunY(h)]);L.push([h,load(h)])}
  const g=chart(Object.assign({},g0,{title:'Un día en una casa con 2 kWp (kW)',xmin:0,xmax:24,ymin:0,ymax:1.4,yt:[0,0.5,1],xt:[0,6,12,18,24],xu:' h',ylabel:'kW',xlabel:'hora del día',
   series:[{pts:S,col:'#F2A900',w:5,dot:1,lab:''},{pts:L,col:'#E63946',w:4,dot:1,lab:''}]}));
  if(S.length>50)T('Sol (paneles)',g.sx(12),g.sy(pk)-10,'700 14px Inter','#C98B00');if(L.length>82)T('Casa',g.sx(19.5)+34,g.sy(load(19.5))+4,'700 14px Inter','#E63946');
  // area de excedente (sol > casa)
  if(u>0.6){x.fillStyle='rgba(46,158,91,'+0.35*ez((u-0.6)*4)+')';x.beginPath();let st=0;for(let h=6;h<=18;h+=0.25){const a=pk*sunY(h),b=load(h);if(a>b){x.lineTo(g.sx(h),g.sy(a))}}for(let h=18;h>=6;h-=0.25){const a=pk*sunY(h),b=load(h);if(a>b){x.lineTo(g.sx(h),g.sy(b))}}x.fill();
   T('excedente → a la red',g.sx(12),g.sy(1.12),'700 15px Inter','#2E9E5B');T('noche: compras a la red',g.sx(20.5),g.sy(1.3),'700 13px Inter','#E63946')}
  side([['SOL HOY',fmt(7.2*ez(u*1.6),1),'kWh','#1E1E1E'],['CASA HOY',fmt(10*ez(u*1.6),1),'kWh','#1E1E1E'],['TARIFA RED',''+TAR,'$/kWh','#1E1E1E'],['AHORRO HOY',k$(7.2*TAR*ez(u*1.6)).replace(' mil','.000').replace('$0.000','$0'),'','#2E9E5B']]);
 }
 if(k==1){// 1 MES: barras diarias + factura acumulada
  const g=chart(Object.assign({},g0,{title:'Enero: kWh solares por día (días de ejemplo)',xmin:0,xmax:31,ymin:0,ymax:12,yt:[0,4,8,12],xt:[1,10,20,31],ylabel:'kWh/día',xlabel:'día del mes',series:[]}));
  const nd=Math.floor(31*ez(u*1.4));let s=0;for(let d=1;d<=nd;d++){const v=7.9*(1+0.28*Math.sin(d*2.3)*Math.cos(d*0.7));s+=v;x.fillStyle=v<6?'#9AA6B2':'#F2A900';x.fillRect(g.sx(d)-6,g.sy(v),12,g.sy(0)-g.sy(v))}
  x.setLineDash([6,5]);x.strokeStyle='#E63946';x.lineWidth=2.5;x.beginPath();x.moveTo(g.sx(0),g.sy(10));x.lineTo(g.sx(31),g.sy(10));x.stroke();x.setLineDash([]);T('consumo de la casa ≈ 10 kWh/día',g.sx(16),g.sy(10)-7,'700 13px Inter','#E63946');
  if(nd>3)T('días nublados = barras grises',g.sx(16),g.sy(11.3),'600 12px Inter','#555');
  const fr=nd/31;side([['SOL ENERO',fmt(PROD[0]*fr,0),'kWh','#1E1E1E'],['FACTURA SOLO RED',k$(RED[0]*fr),'','#E63946'],['FACTURA CON PANELES',k$(CON[0]*fr+0),'','#2F6DB5'],['AHORRO DEL MES',k$((RED[0]-CON[0])*fr),'','#2E9E5B']]);
 }
 if(k==2){// 2 MESES: barras comparativas
  const g=chart(Object.assign({},g0,{title:'Factura mensual: solo red vs. con paneles (miles $)',xmin:0,xmax:3,ymin:0,ymax:260,yt:[0,100,200],ylabel:'miles de $',series:[]}));
  [0,1].forEach(i=>{const e=ez(u*2-i*0.4);const xc=g.sx(i+1);
   const a=RED[i]/1000*e,b=CON[i]/1000*e;x.fillStyle='#E63946';x.fillRect(xc-70,g.sy(a),60,g.sy(0)-g.sy(a));x.fillStyle='#2F6DB5';x.fillRect(xc+10,g.sy(b),60,g.sy(0)-g.sy(b));
   T(MES[i],xc,g.sy(0)+18,'700 15px Inter');if(e>0.95){T(Math.round(a)+'',xc-40,g.sy(a)-6,'700 14px Inter','#E63946');T(Math.round(b)+'',xc+40,g.sy(b)-6,'700 14px Inter','#2F6DB5')}});
  rr(60,90,250,30,8,'#FFFDF7',0);x.fillStyle='#E63946';x.fillRect(66,98,14,14);T('solo red',86,110,'600 13px Inter','#1E1E1E','left');x.fillStyle='#2F6DB5';x.fillRect(160,98,14,14);T('con paneles',180,110,'600 13px Inter','#1E1E1E','left');
  const e=ez(u*1.5);side([['2 MESES SOLO RED',k$((RED[0]+RED[1])*e),'','#E63946'],['2 MESES CON PANELES',k$((CON[0]+CON[1])*e),'','#2F6DB5'],['AHORRO',k$((RED[0]+RED[1]-CON[0]-CON[1])*e),'','#2E9E5B'],['%% DE LA FACTURA',fmt(100*(1-(CON[0]+CON[1])/(RED[0]+RED[1]))*e,0),'%%','#2E9E5B']]);
 }
 if(k==3){// SEMESTRE: acumulados
  const n=6*ez(u*1.3),A=[[0,0]],B=[[0,0]];let ca=0,cb=0;for(let i=0;i<6;i++){if(i+1>n){const f=n-i;if(f>0){A.push([i+f,(ca+RED[i]*f)/1e6]);B.push([i+f,(cb+CON[i]*f)/1e6])}break}ca+=RED[i];cb+=CON[i];A.push([i+1,ca/1e6]);B.push([i+1,cb/1e6])}
  const g=chart(Object.assign({},g0,{title:'Lo que pagas acumulado en el semestre (millones $)',xmin:0,xmax:6,ymin:0,ymax:1.6,yt:[0,0.4,0.8,1.2,1.6],xt:[],ylabel:'millones $',
   series:[{pts:A,col:'#E63946',w:5,dot:1,lab:'solo red',lx:-70,ly:-16},{pts:B,col:'#2F6DB5',w:5,dot:1,lab:'con paneles',lx:-100,ly:-14}]}));
  MES.forEach((s,i)=>T(s,g.sx(i+1),g.sy(0)+16,'600 12px Inter','#555'));
  if(A.length>1){x.fillStyle='rgba(46,158,91,0.18)';x.beginPath();A.forEach((q,i)=>i?x.lineTo(g.sx(q[0]),g.sy(q[1])):x.moveTo(g.sx(q[0]),g.sy(q[1])));for(let i=B.length-1;i>=0;i--)x.lineTo(g.sx(B[i][0]),g.sy(B[i][1]));x.fill()}
  if(u>0.8){const l=A[A.length-1],m=B[B.length-1];T('ahorro',g.sx(4.2),g.sy((l[1]+m[1])/2*0.7+0.1),'700 18px Kalam','#2E9E5B')}
  const last=A[A.length-1],lb=B[B.length-1];side([['SEMESTRE SOLO RED',k$(last[1]*1e6),'','#E63946'],['SEMESTRE CON PANELES',k$(lb[1]*1e6),'','#2F6DB5'],['AHORRO SEMESTRE',k$((last[1]-lb[1])*1e6),'','#2E9E5B'],['RECUPERAS $8 M EN',u>0.75?'≈ 4':'…','años','#1E1E1E']]);
 }
};''' % (str([round(p, 1) for p in PROD]), str(RED), str([round(c) for c in CON]), str(MES), TAR, CONS)

_orig=F._render
F._render=lambda *a,**k: _orig(*a,D=D,**k)
F.ficha(28, "ENERGÍA SOLAR",
 '¿Paneles o red? <span class="hl">Los datos deciden</span>',
 'Un día, un mes, dos meses y un semestre: así cambia la factura.',
 'LA CUENTA QUE NADIE TE HACE',
 'Lo que ahorra el panel = <b>kWh que produce</b> × <b>tarifa</b>. Con 2 kWp y 4,5 h de sol útil se van unos <b style="background:#FFE14D;padding:0 6px">' + m(AH6).replace(' mil', '.000') + ' en 6 meses</b>.',
 ["Periodo", "Solo red", "Con paneles", "Ahorro"], ROWS,
 'Supuestos: casa de 300 kWh/mes, tarifa $790/kWh (EPM estrato 3, cierre 2025), 2 kWp, 4,5 HSP (promedio Colombia), rendimiento 80 %, excedentes compensados (CREG 174/2021). Perfil mensual y días: ejemplo.',
 'el panel no ahorra por estar en el techo: ahorra por los kWh que produce a la hora que los usas. Mide tu consumo antes de cotizar.',
 'Mi casa consume [kWh/mes] y pago [$/kWh]. Con [ciudad] y [kWp], calcula producción mensual, ahorro a 6 meses y años de retorno. Muestra los supuestos.',
 JS, still=23.5)
