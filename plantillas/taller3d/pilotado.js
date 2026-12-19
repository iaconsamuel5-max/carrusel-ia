export async function init(c){
const {THREE,scene,camera}=c;
c.header('TALLER 3D · GAS','#6','El <span>piloto</span> que manda a la reguladora','Un regulador pequeño le dice al grande cuánto abrir.');
const clip=[new THREE.Plane(new THREE.Vector3(0,0,-1),0)];
const M=(col,met,rou,cl=true)=>new THREE.MeshStandardMaterial({color:col,metalness:met,roughness:rou,side:THREE.DoubleSide,clippingPlanes:cl?clip:[]});
const steel=M(0x9AA3AE,0.85,0.33),cap=M(0xB9C0C8,0.8,0.3),dark=M(0x3A3F47,0.6,0.5);
const black=M(0x1B1D21,0.4,0.45,false),tube=M(0xD5D9DE,1,0.2,false);
const add=(g,m,x=0,y=0,z=0,rx=0,ry=0,rz=0)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.rotation.set(rx,ry,rz);o.castShadow=true;o.receiveShadow=true;scene.add(o);return o};
// ---- ESTILO "GAS FLUYENDO EN 3D" (marca, 2026-12-19): tubería de vidrio + gas que brilla ----
const GLASS=new THREE.MeshStandardMaterial({color:0xBFE6FF,metalness:0.05,roughness:0.06,transparent:true,opacity:0.17,side:THREE.DoubleSide,depthWrite:false});
const glowMats=[];
const glassPipe=(x,y,z,len,r,rx=0,ry=0,rz=Math.PI/2)=>{const g=new THREE.Mesh(new THREE.CylinderGeometry(r,r,len,48,1,true),GLASS);g.position.set(x,y,z);g.rotation.set(rx,ry,rz);g.renderOrder=2;scene.add(g);
 const gm=new THREE.MeshBasicMaterial({color:0x00C8FF,transparent:true,opacity:0.07,blending:THREE.AdditiveBlending,depthWrite:false});glowMats.push(gm);
 const core=new THREE.Mesh(new THREE.CylinderGeometry(r*0.92,r*0.92,len,40,1,true),gm);core.position.copy(g.position);core.rotation.copy(g.rotation);core.renderOrder=1;scene.add(core);return g};
const glowP=(col)=>new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:0.95,blending:THREE.AdditiveBlending,depthWrite:false});
const pulseGlow=t=>glowMats.forEach((m,i)=>m.opacity=0.06+0.035*(0.5+0.5*Math.sin(t*2.2+i)));
// válvula principal (cortada)
add(new THREE.SphereGeometry(0.95,64,48),steel,0,0.9,0);
glassPipe(-1.65,0.9,0,1.7,0.42);
glassPipe(1.65,0.9,0,1.7,0.42);
for(const x of[-2.5,2.5])add(new THREE.CylinderGeometry(0.62,0.62,0.16,48),steel,x,0.9,0,0,0,Math.PI/2);
add(new THREE.BoxGeometry(0.08,0.95,1.6),dark,0,0.62,0);
add(new THREE.TorusGeometry(0.26,0.06,24,64),M(0xC9A24A,1,0.28,false),0,1.12,0,Math.PI/2);
const plug=add(new THREE.CylinderGeometry(0.22,0.32,0.22,48),M(0xC9A24A,1,0.3,false),0,1.0,0);
const stem=add(new THREE.CylinderGeometry(0.05,0.05,1.3,24),M(0xDADDE2,1,0.2,false),0,1.7,0);
// tubería extendida
glassPipe(-3.8,0.9,0,2.4,0.42);
glassPipe(3.35,0.9,0,1.5,0.42);
for(const x of[-5.0,4.1])add(new THREE.CylinderGeometry(0.62,0.62,0.16,48),steel,x,0.9,0,0,0,Math.PI/2);
// válvulas de corte (bola) aguas arriba y aguas abajo
const red=M(0xC8262E,0.3,0.45,false);
for(const x of[-4.45,3.5]){add(new THREE.SphereGeometry(0.5,40,30),steel,x,0.9,0);add(new THREE.CylinderGeometry(0.07,0.07,0.55,16),M(0xDADDE2,1,0.2,false),x,1.55,0);add(new THREE.BoxGeometry(0.9,0.08,0.14),red,x+0.35,1.82,0)}
// válvula de bloqueo (slam-shut) aguas arriba
const SX=-3.15;
add(new THREE.SphereGeometry(0.58,48,36),M(0x7F8894,0.85,0.35),SX,0.9,0);
add(new THREE.CylinderGeometry(0.2,0.2,0.9,32),M(0x7F8894,0.85,0.35,false),SX,1.75,-0.1);
const ssBox=add(new THREE.BoxGeometry(0.62,0.55,0.55),M(0xE0B21E,0.3,0.45,false),SX,2.4,-0.1);
const gate=add(new THREE.CylinderGeometry(0.38,0.38,0.07,40),M(0xE0B21E,0.6,0.35,false),SX,1.62,0,0,0,Math.PI/2);
// cámara del actuador (plana y ancha, como las pilotadas)
add(new THREE.CylinderGeometry(0.5,0.5,0.5,48,1,true),steel,0,1.95,0);
add(new THREE.CylinderGeometry(1.25,1.25,0.22,64,1,true),cap,0,2.3,0);
add(new THREE.CylinderGeometry(1.25,1.25,0.22,64,1,true),cap,0,2.62,0);
for(let i=0;i<16;i++){const a=i/16*Math.PI*2;if(Math.sin(a)>0.05)continue;add(new THREE.CylinderGeometry(0.06,0.06,0.62,10),M(0x6E7681,1,0.3,false),Math.cos(a)*1.32,2.46,Math.sin(a)*1.32)}
const dia=add(new THREE.CylinderGeometry(1.2,1.2,0.04,64),M(0x1E1F22,0,0.85,false),0,2.46,0);
const chamber=add(new THREE.CylinderGeometry(1.18,1.18,0.2,64),new THREE.MeshStandardMaterial({color:0xFF8A4C,transparent:true,opacity:0.35,emissive:0xFF6B2C,emissiveIntensity:0.4,clippingPlanes:clip,side:THREE.DoubleSide}),0,2.6,0);
// piloto (bloque negro) a la derecha
const PX=2.1,PY=3.15;
add(new THREE.BoxGeometry(0.55,0.75,0.55),black,PX,PY,0.3);
add(new THREE.CylinderGeometry(0.16,0.16,0.5,24),black,PX,PY+0.6,0.3);
add(new THREE.CylinderGeometry(0.07,0.07,0.35,16),M(0xC9A24A,1,0.3,false),PX,PY-0.55,0.3);
// líneas de tubing
const line=(pts,r=0.045)=>{const cu=new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(...p)),false,'catmullrom',0.05);add(new THREE.TubeGeometry(cu,160,r,10),tube);return cu};
const feed=line([[-2.1,1.32,0.3],[-2.1,1.9,0.5],[-1.6,3.7,0.6],[0.6,3.85,0.6],[PX-0.3,3.4,0.4]]);   // alimentación desde la entrada
const motor=line([[PX-0.28,3.0,0.3],[1.3,2.95,0.4],[0.6,2.85,0.4],[0.35,2.72,0.3]]);              // presión de motorización
const sense=line([[2.1,1.32,0.3],[2.25,1.8,0.35],[PX,PY-0.75,0.3]]);                                 // toma de impulso aguas abajo
const ssl=line([[2.85,1.32,-0.2],[2.95,4.35,-0.3],[SX,4.35,-0.3],[SX,2.68,-0.1]],0.04);            // impulso del bloqueo
// partículas
const N=420,pg=new THREE.SphereGeometry(0.038,10,8);
const mk=(col,em)=>{const m=new THREE.InstancedMesh(pg,glowP(col),N);m.renderOrder=3;scene.add(m);return m};
const pin=mk(0xFFA04C,0xFF6B2C),pout=mk(0x22D3FF,0x2F8DFF);
const NT=24,ptm=new THREE.SphereGeometry(0.035,8,6);
const mkT=(col,em)=>{const m=new THREE.InstancedMesh(ptm,new THREE.MeshStandardMaterial({color:col,emissive:em,emissiveIntensity:0.9}),NT);scene.add(m);return m};
const tf=mkT(0xFF8A4C,0xFF6B2C),tm=mkT(0xFFD34D,0xFFB000),ts=mkT(0x6EC1FF,0x2F8DFF),tb=mkT(0x6EC1FF,0x2F8DFF);
const rnd=[];for(let i=0;i<N;i++)rnd.push([Math.random(),Math.random()*2-1,Math.random()*2-1]);
const dm=new THREE.Object3D();
const pathIn=(u,r)=>u<0.75?new THREE.Vector3(-5.0+u/0.75*4.85,0.9+r[1]*0.28,r[2]*0.28):new THREE.Vector3(-0.15+(u-0.75)/0.25*0.1,0.75+(u-0.75)/0.25*0.3+r[1]*0.1,r[2]*0.2);
const pathOut=(u,r)=>{if(u<0.2){const v=u/0.2;return new THREE.Vector3(0.05+v*0.25,1.2-v*0.1+r[1]*0.08,r[2]*0.2)}const v=(u-0.2)/0.8;return new THREE.Vector3(0.3+v*3.7,0.9+r[1]*0.28,r[2]*0.28)};
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
// [t, abertura, P salida pilotada, P salida acción directa (comparación), P motorización]
const K=[[0,0.3,2.0,2.0,2.6],[3,0.3,2.0,2.0,2.6],[4.0,0.3,1.95,1.82,2.6],[5.0,0.75,1.97,1.86,3.4],[6.6,0.75,2.0,1.9,3.4],[8.6,0.75,2.0,1.9,3.4],[9.2,0.75,2.05,2.12,3.4],[10.2,0.15,2.01,2.04,2.2],[11,0.15,2.0,2.02,2.2],[12.1,0.9,2.52,2.02,5.2],[13.2,0.9,2.5,2.02,5.2]];
const TRIP=12.0;
const st=t=>{for(let i=0;i<K.length-1;i++)if(t<=K[i+1][0]){const f=ez((t-K[i][0])/(K[i+1][0]-K[i][0]));return K[i].map((v,j)=>v+(K[i+1][j]-v)*f)}return K[K.length-1]};
let s1=0,s2=0,s3=0,lt=0;
return function(t){
 const [,op,p2,pd,pm]=st(Math.min(t,13.2));const dt=Math.max(0,t-lt);lt=t;pulseGlow(t);
 const lift=op*0.3;plug.position.y=1.0-lift;stem.position.y=1.7-lift;dia.position.y=2.46-lift*0.3;
 chamber.material.emissiveIntensity=0.2+(pm-2.2)*0.6;
 const tr=ez((t-TRIP)/0.35);gate.position.y=1.62-tr*0.72;const fl=1-tr;
 s1+=dt*(0.12+op*0.5)*fl;s2+=dt*(0.15+op*0.75)*fl;s3+=dt*0.35;
 for(let i=0;i<N;i++){const r=rnd[i];dm.position.copy(pathIn((r[0]+s1)%1,r));dm.scale.setScalar(dm.position.x>SX&&tr>0.5?0.001:1);dm.updateMatrix();pin.setMatrixAt(i,dm.matrix);
  dm.position.copy(pathOut((r[0]+s2)%1,r));dm.scale.setScalar(i<N*(0.25+op)*fl?1:0.001);dm.updateMatrix();pout.setMatrixAt(i,dm.matrix)}
 for(let i=0;i<NT;i++){const u=(i/NT+s3)%1;
  dm.position.copy(feed.getPoint(u));dm.scale.setScalar(1);dm.updateMatrix();tf.setMatrixAt(i,dm.matrix);
  dm.position.copy(motor.getPoint((i/NT+s3*(0.4+op))%1));dm.scale.setScalar(0.6+op*0.6);dm.updateMatrix();tm.setMatrixAt(i,dm.matrix);
  dm.position.copy(sense.getPoint((i/NT+s3*0.6)%1));dm.scale.setScalar(1);dm.updateMatrix();ts.setMatrixAt(i,dm.matrix);
  dm.position.copy(ssl.getPoint((i/NT+s3*0.5)%1));dm.scale.setScalar(1);dm.updateMatrix();tb.setMatrixAt(i,dm.matrix)}
 ssBox.material.emissive=new THREE.Color(tr>0.5?0xFF2020:0x000000);ssBox.material.emissiveIntensity=tr>0.5?0.5+0.4*Math.abs(Math.sin(t*8)):0;
 for(const m of[pin,pout,tf,tm,ts,tb])m.instanceMatrix.needsUpdate=true;
 const a=-0.3+t*0.03,R=30.5-t*0.08;camera.position.set(Math.sin(a)*R,7.0,Math.cos(a)*R);camera.lookAt(-0.35,1.55,0);camera.updateMatrixWorld();
 const on=t<13.2;const A=on&&t>0.6&&t<3?1:0,B=on&&t>=3&&t<11?1:0,C=on&&t>=11?1:0,sh=B;
 c.label('cu',new THREE.Vector3(-4.45,1.85,0),'Corte aguas arriba',A,90,-120);
 c.label('cd',new THREE.Vector3(3.85,1.85,0),'Corte aguas abajo',A,-40,-150);
 c.label('ss',new THREE.Vector3(SX,2.4,-0.1),C?'Bloqueo: ¡disparó y cortó!':'Válvula de bloqueo',A||C,-10,-170);
 c.label('ssi',new THREE.Vector3(0.2,4.35,-0.3),'Impulso del bloqueo (aguas abajo)',C,0,-70);
 c.label('pil',new THREE.Vector3(PX,PY+0.3,0.3),'Piloto (la consigna)',sh,-200,-30);
 c.label('mot',new THREE.Vector3(0.9,2.9,0.4),'Presión de motorización',sh,-340,10);
 c.label('sen',new THREE.Vector3(2.2,1.6,0.35),'Toma de impulso',sh,-60,110);
 c.label('obt',new THREE.Vector3(0.2,1.0-lift,0),'Válvula principal',sh,-230,40);
 const G=c.G;
 if(t<13.2){
  G.rr(8,630,140,70,14,tr>0.5?'#B00020':'#1E6B3A','#1E1E1E');G.T('BLOQUEO',78,656,'700 17px Inter','#fff');G.T(tr>0.5?'CERRADA':'ABIERTA',78,686,'900 22px Inter','#fff');
  G.gauge(78,500,50,20-0.25*op+0.05*Math.sin(t*3),0,30,'bar','entrada',1,'#1E1E1E');
  G.gauge(1002,530,50,pm,0,6,'bar','motorización',1,'#8A5A00');
  G.gauge(1002,730,50,p2,0,4,'bar','salida',2,p2<1.93||p2>2.3?'#B00020':p2>2.07?'#8A5A00':'#1E6B3A');
  const ps=[],pdd=[];for(let q=0;q<=Math.min(t,13.2);q+=0.1){const s=st(q);ps.push([q,s[2]]);if(q<11)pdd.push([q,s[3]])}
  G.chart({X:60,Y:905,W:960,H:200,title:'Salida: pilotada (verde) vs. acción directa (gris) · valores de ejemplo',xmin:0,xmax:13.2,ymin:1.75,ymax:2.65,yt:[1.8,2.0,2.2,2.4,2.6],xt:[],ylab:'bar',
   bands:[{y1:1.95,y2:2.05,col:'rgba(76,211,138,.15)'}],hl:[{y:2.0,col:'#4CD38A',lab:'consigna 2,0 bar'},{y:2.5,col:'#FF6B6B',lab:'disparo del bloqueo 2,5 bar'}],series:[{pts:pdd,col:'#8B95A3',w:3},{pts:ps,col:'#4CD38A',w:4}]});
 }
 G.recap(t,['El piloto es un regulador pequeño: él siente la salida y fija la consigna.','Le manda presión de motorización a la válvula grande para que abra o cierre.','Aguas arriba va el bloqueo: siente la salida y corta si se dispara. Las de corte aíslan para mantenimiento.']);
 if(t<3)c.panel('1 · LA LÍNEA COMPLETA','Corte, bloqueo y regulador','Corte aguas arriba → válvula de bloqueo → regulador pilotado → corte aguas abajo.');
 else if(t<6.6)c.panel('2 · SUBE EL CONSUMO','El piloto manda, la válvula grande obedece','La toma de impulso le avisa que la salida baja; el piloto sube la motorización y la válvula grande abre.');
 else if(t<8.6)c.panel('3 · MÁS PRECISA','La salida casi no se mueve','Comparada con una de acción directa (gris), la pilotada se cae menos cuando el caudal sube.');
 else if(t<11)c.panel('4 · BAJA EL CONSUMO','El piloto descarga y la válvula cierra','Sube la salida, el piloto baja la motorización y el obturador vuelve hacia el asiento.');
 else c.panel('5 · SI EL PILOTO FALLA','La válvula de bloqueo corta el gas','Si la salida pasa 2,5 bar (ejemplo), el bloqueo aguas arriba cierra solo. Se rearma a mano.');
}}
