export async function init(c){
const {THREE,scene,camera}=c;const G=c.G;
c.header('TALLER 3D · HIDRÁULICA','#4','Rosca <span>NPT, BSPT o BSPP</span>: no son iguales','Mismo tamaño, mismos hilos… y aun así fugan si las mezclas.');
c.floor.position.y=-2.2;
const M=(col,met,rou,extra={})=>new THREE.MeshStandardMaterial({color:col,metalness:met,roughness:rou,...extra});
const steel=M(0xC9CED6,1,0.28),dark=M(0x8A939E,1,0.35);
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
// niple macho: grupo con anillos (hilos) que cambian de radio segun el tipo
const male=new THREE.Group();scene.add(male);
const hex=new THREE.Mesh(new THREE.CylinderGeometry(1.15,1.15,0.8,6),steel);hex.position.y=0;male.add(hex);hex.castShadow=true;
const coreT=new THREE.Mesh(new THREE.CylinderGeometry(0.74,0.5,2.3,48),dark);coreT.position.y=-1.65;male.add(coreT);const coreP=new THREE.Mesh(new THREE.CylinderGeometry(0.74,0.74,2.3,48),dark);coreP.position.y=-1.65;male.add(coreP);
const NR=22,rings=[];for(let i=0;i<NR;i++){const r=new THREE.Mesh(new THREE.TorusGeometry(0.8,0.06,10,64),steel);r.rotation.x=Math.PI/2;r.position.y=-0.6-i*0.1;r.castShadow=true;male.add(r);rings.push(r)}
const top=new THREE.Mesh(new THREE.CylinderGeometry(0.85,0.85,1.0,48),dark);top.position.y=0.9;male.add(top);
// junta (torica / arandela) para BSPP
const oring=new THREE.Mesh(new THREE.TorusGeometry(0.95,0.11,16,64),M(0x111111,0,0.6));oring.rotation.x=Math.PI/2;oring.position.y=-0.48;male.add(oring);
// hembra transparente (puerto)
const fem=new THREE.Mesh(new THREE.CylinderGeometry(1.6,1.6,2.6,48,1,true),new THREE.MeshPhysicalMaterial({color:0x88aaff,transmission:0.5,transparent:true,opacity:0.28,roughness:0.1,side:THREE.DoubleSide}));fem.position.y=-1.9;scene.add(fem);
// fuga: particulas en espiral
const LN=70,leak=new THREE.InstancedMesh(new THREE.SphereGeometry(0.05,8,6),M(0xF2C230,0,0.3,{emissive:0xF2A500,emissiveIntensity:0.7}),LN);scene.add(leak);const dm=new THREE.Object3D();
const prof={BSPT:{taper:1,ang:55,seal:'interferencia de rosca'},NPT:{taper:1,ang:60,seal:'interferencia de rosca'},BSPP:{taper:0,ang:55,seal:'junta tórica o arandela'}};
return function(t){
 const k=t<3.3?0:t<6.6?1:t<9.9?2:3;const type=['BSPT','NPT','BSPP','NPT'][k];const P=prof[type];
 const ins=k==3?ez((t-9.9)/1.2):k==2?ez((t-7.4)/1.2):0;
 rings.forEach((r,i)=>{const tap=P.taper?(1-i*0.014):1;r.scale.set(tap,tap,1)});coreT.visible=!!P.taper;coreP.visible=!P.taper;
 oring.visible=k==2;fem.visible=k>=2;fem.position.y=-1.9;
 male.position.y=0.6-ins*1.1;male.scale.setScalar(0.8);male.rotation.y=t*0.6+ins*6;
 const lk=k==3&&ins>0.9?ez((t-11.2)/0.6):0;
 for(let i=0;i<LN;i++){const u=((i/LN)+t*0.35)%1;const a=u*14+i;const y=-3.1+u*2.2;dm.position.set(Math.cos(a)*1.0,y,Math.sin(a)*1.0);dm.scale.setScalar(lk>0.01?lk:0.001);dm.updateMatrix();leak.setMatrixAt(i,dm.matrix)}leak.instanceMatrix.needsUpdate=true;
 const az=0.5+t*0.04;camera.position.set(Math.sin(az)*15,2.6,Math.cos(az)*15);camera.lookAt(0,-0.2,0);camera.updateMatrixWorld();
 c.label('hil',new THREE.Vector3(0.7,-0.9,0),k==2?'Rosca paralela (cilíndrica)':'Rosca cónica 1:16',t<12.5?1:0,170,-40);
 c.label('jun',new THREE.Vector3(0.95,-0.48,0),'Junta: aquí sella',k==2?1:0,-210,-120);
 c.label('fug',new THREE.Vector3(-1.0,-1.6,0),'Fuga en espiral entre los hilos',lk>0.5?1:0,-120,-160);
 // instrumentos
 const tpi=14,ang=P.ang;
 G.rr(800,440,220,170,16,'#F2C230','#1E1E1E');G.rr(808,448,204,154,10,'#2B2B2B');
 G.T('GALGA DE ROSCAS',910,478,'700 16px Inter','#FFE14D');G.lcd(822,490,176,46,tpi+' hilos/"','',null);
 // perfil del hilo
 const x=G.x;x.save();x.translate(830,550);x.strokeStyle='#fff';x.lineWidth=3;x.beginPath();const h=34,w=h*Math.tan(ang/2*Math.PI/180);
 for(let j=0;j<3;j++){const X=j*2*w;if(ang==60){x.moveTo(X,h);x.lineTo(X+w*0.85,4);x.lineTo(X+w*1.15,4);x.lineTo(X+2*w,h)}else{x.moveTo(X,h);x.quadraticCurveTo(X+w,-6,X+2*w,h)}}x.stroke();x.restore();
 G.T(ang+'°',990,585,'900 22px Inter',ang==60?'#5CA9FF':'#FF8A4C');
 const dia=type=='NPT'?21.34:20.96;G.meterBox(800,630,220,170,'PIE DE REY',dia.toFixed(2).replace('.',','),'mm','#1E1E1E','diámetro mayor 1/2"');
 // grafica: prueba de presion
 const curves=[];['ok','mix'].forEach(m=>{const pts=[];for(let q=0;q<=Math.min(t,13.2);q+=0.1){let p=200;if(m=='mix'&&q>11.2)p=200-60*(1-Math.exp(-(q-11.2)/0.9));pts.push([q,(q<9.9&&m=='mix')?null:p])}curves.push(pts.filter(p=>p[1]!==null))});
 G.chart({X:60,Y:905,W:960,H:200,title:'Prueba de presión de la unión (manómetro)',xmin:0,xmax:13.2,ymin:100,ymax:220,yt:[120,160,200],xt:[],ylab:'bar',
  series:[{pts:curves[0],col:'#4CD38A',w:3},{pts:curves[1],col:'#FF6B6B',w:4}]});
 if(t>11.6)G.T('NPT en puerto BSP: la presión cae',700,1010,'700 17px Inter','#FF6B6B','left');
 G.recap(t,['BSPT y NPT son cónicas y sellan por la rosca; BSPP es paralela y sella con junta.','En 1/2" y 3/4" NPT y BSP tienen 14 hilos por pulgada: enroscan, pero 55° ≠ 60° y fugan.','Antes de montar: galga de roscas (hilos y ángulo) y pie de rey (diámetro).']);
 if(k==0)c.panel('1 · BSPT (R)','Cónica 1:16, perfil de 55°','El cono (aquí exagerado para que se vea) aprieta hilo contra hilo: sella por interferencia, con cinta o sellador.');
 else if(k==1)c.panel('2 · NPT','Cónica 1:16, perfil de 60°','Misma conicidad que BSPT, pero otro ángulo y crestas planas: es el estándar americano (ASME B1.20.1).');
 else if(k==2)c.panel('3 · BSPP (G)','Paralela: la rosca no sella','La rosca solo sujeta; el sello lo hace una junta tórica o una arandela contra la cara del puerto.');
 else c.panel('4 · EL ERROR CLÁSICO','NPT macho en puerto BSP','En 1/2" ambas tienen 14 hilos: entra y aprieta… pero los flancos no asientan y queda un camino en espiral para la fuga.');
}}
