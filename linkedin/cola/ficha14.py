from fichalib import ficha
# Ficha #14 rehecha 2026-12-07 con el formato obligatorio (instrumentos + gráfica + repaso 13,2-18 s).
# Cálculo CoolProp (metano): 70 bar 20 °C -> 20 bar -2,74 °C; 26,6 °C -> 5,05 °C; 20.000 Sm3/h (15 °C) -> 68,6 kW.
JS = r"""
const N=['1. Abre la reguladora: 70 → 20 bar','2. Sin precalentar: sale a −2,7 °C','3. Enciende el precalentador: 68 kW','4. Salida estable a 5,0 °C ✔'];
function st(tq){const t=Math.min(tq,13.19);const H=ez((t-6.8)/1.6);const P2=70-50*ez(t/1.8);
 const drop=(70-P2)/50*22.7;const Tin=20+6.6*H;const Tout=Tin-drop-(0)+0*H;return {t,H,P2,Tin,Tout:Tin-drop+(H>0?(-0.0):0)}}
function termo(X,Y,val,lab){x.strokeStyle='#1E1E1E';x.lineWidth=5;x.beginPath();x.moveTo(X+48,Y+70);x.lineTo(X+48,160);x.stroke();
 rr(X,Y,96,72,10,'#2F6DB5',1);lcd(X+7,Y+8,82,36,fmt(val,1),'°C',val<0?'#1F4E9A':'#1E1E1E');
 T('TERMÓMETRO',X+48,Y+62,'700 11px Inter','#FFE14D')}
window.draw=function(tt){const s=st(tt),{t,H,P2,Tin}=s;const Tout=Tin-(70-P2)/50*(22.7-1.1*H);const k=Math.min(3,Math.floor(t/3.3));
 x.clearRect(0,0,866,420);
 rr(14,12,470,42,10,(k==1)?'#FBE3E1':'#FFFDF7',1);T(N[k],249,41,'700 21px Kalam',k==1?'#E63946':(k==3?'#2E9E5B':'#1E1E1E'));
 // tuberia y flujo
 x.lineWidth=40;x.strokeStyle='#1E1E1E';x.beginPath();x.moveTo(10,180);x.lineTo(856,180);x.stroke();
 x.lineWidth=30;x.strokeStyle='#D6DBE1';x.beginPath();x.moveTo(10,180);x.lineTo(856,180);x.stroke();
 for(let i=0;i<40;i++){const px=((i*37+t*(i%2?110:170))%846)+10;const hi=px<470;x.fillStyle=hi?(H>0.3?'#E67E22':'#B07A4F'):(Tout<0?'#2F6DB5':'#5DADE2');x.beginPath();x.arc(px,172+((i*13)%18),hi?5:3.5,0,7);x.fill()}
 // precalentador
 rr(40,150,130,60,10,H>0.05?'#FF6B2C':'#C3CBD3',1);T(H>0.05?'68 kW':'apagado',105,187,'700 19px Inter',H>0.05?'#fff':'#555');T('precalentador',105,228,'700 16px Kalam');
 if(H>0.05)for(let q=0;q<3;q++){x.strokeStyle='#E63946';x.lineWidth=3;const yy=146-((t*30+q*10)%24);x.beginPath();x.moveTo(75+q*30,yy);x.quadraticCurveTo(83+q*30,yy-8,75+q*30,yy-16);x.stroke()}
 // manometros (presion) y termometros (temperatura)
 x.strokeStyle='#1E1E1E';x.lineWidth=5;[[240],[600]].forEach(([X])=>{x.beginPath();x.moveTo(X,150);x.lineTo(X,160);x.stroke()});
 manometro(240,110,34,70,100,'bar','entrada',0);manometro(600,110,34,P2,100,'bar','salida',0);
 termo(290,70,Tin,'T entrada');termo(650,70,Tout,'T salida');
 // reguladora
 const VX=470;x.fillStyle='#FFFDF7';x.strokeStyle='#1E1E1E';x.lineWidth=4;x.beginPath();x.moveTo(VX-28,155);x.lineTo(VX+28,205);x.lineTo(VX+28,155);x.lineTo(VX-28,205);x.closePath();x.fill();x.stroke();
 x.beginPath();x.moveTo(VX,180);x.lineTo(VX,118);x.stroke();rr(VX-36,84,72,36,16,'#7FA7D9',1);T('reguladora',VX,76,'700 15px Kalam');
 // hielo
 const ice=Math.max(0,Math.min(1,-Tout/2.7))*(Tout<0.5?1:0);
 if(ice>0.02){x.globalAlpha=ice;for(let i=0;i<55;i++){const px=VX-10+((i*41)%300),py=160+((i*29)%42);x.fillStyle=i%3?'#EAF6FF':'#FFFFFF';x.beginPath();x.arc(px,py,3+(i%4),0,7);x.fill()}x.globalAlpha=1;
  if(Math.floor(tt*2.5)%2==0)T('¡HIELO! riesgo de hidratos',VX+170,226,'700 20px Marker','#2F6DB5')}
 if(k==3)T('✔ salida a 5,0 °C',VX+170,226,'700 20px Kalam','#2E9E5B');
 T('70 bar',360,226,'700 17px Inter');T('20 bar',790,226,'700 17px Inter');
 // grafica temperatura de salida
 const pts=[],pin=[];for(let q=0;q<=t;q+=0.05){const r=st(q);const to=r.Tin-(70-r.P2)/50*(22.7-1.1*r.H);pts.push([q,to]);pin.push([q,r.Tin])}
 const g=chart({X:14,Y:240,W:836,H:176,title:'Temperatura en el tiempo (termómetros de entrada y salida)',xmin:0,xmax:13.2,ymin:-6,ymax:30,yt:[-5,0,10,20,30],xt:[],
  xlabel:'abre reguladora · sin precalentar · precalentador ON · estable',ylabel:'°C',bands:[{y1:-6,y2:0,col:'rgba(47,109,181,.12)'}],
  hl:[{y:0,col:'#E63946',lab:'0 °C: hielo'}],
  series:[{pts:pin,col:'#FF6B2C',w:3,dot:true,lab:'entra',lx:-46,ly:-10},{pts,col:'#2F6DB5',w:4,dot:true,lab:'sale '+fmt(Tout,1)+' °C',lx:-120,ly:22}]});
 rowsOn(k,tt,{0:0,1:0,2:1,3:2});
};"""
ficha(14, "GAS Y PETRÓLEO",
 'La reguladora que <span class="hl">se congela</span>',
 'Efecto Joule-Thomson: el gas se enfría cuando le bajas la presión.',
 'JOULE-THOMSON · EXPANSIÓN A ENTALPÍA CONSTANTE',
 '<b>ΔT ≈ μ<sub>JT</sub> × ΔP</b> · gas natural ≈ 0,5 °C por bar.<br>70 → 20 bar: sin precalentar <b style="background:#FFE14D;padding:0 6px;white-space:nowrap">sale a −2,7 °C</b> · con precalentador <b style="background:#FFE14D;padding:0 6px;white-space:nowrap">sale a 5,0 °C</b>',
 ["Caso", "Entra → Sale", "Resultado"],
 [["Sin precalentar", "70 bar · 20,0 °C → 20 bar · −2,7 °C", "hielo e hidratos"],
  ["Con precalentador", "70 bar · 26,6 °C → 20 bar · 5,0 °C", "controlado"],
  ["20.000 Sm³/h (ejemplo)", "calentar el gas +6,6 °C", "≈ 68 kW"]],
 'Cálculo con propiedades reales del metano (CoolProp). El gas real, con etano y propano, suele enfriarse un poco más. Regla de campo: 7 °F por cada 100 psi.',
 'el hielo por fuera de la reguladora es el aviso. Si el gas trae agua, los hidratos (sólidos de agua y gas) se forman incluso por encima de 0 °C y tapan pilotos, sensores y líneas. Mantén la salida por encima del punto de hidratos y de rocío, con margen.',
 'Mi estación reduce de [bar] a [bar], el gas entra a [°C], caudal [Sm³/h], composición [%]. Estima la temperatura de salida por Joule-Thomson, el riesgo de hidratos y los kW de precalentamiento.',
 JS, still=11.5)
