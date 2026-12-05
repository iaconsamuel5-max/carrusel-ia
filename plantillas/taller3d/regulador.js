export async function init(c){
const {THREE,scene,camera}=c;
c.header('TALLER 3D · GAS','#1','Por dentro de una <span>reguladora</span>','Resorte contra presión: así mantiene la salida constante.');
const clip=[new THREE.Plane(new THREE.Vector3(0,0,-1),0)];
const M=(col,met,rou,cl=true,extra={})=>new THREE.MeshStandardMaterial({color:col,metalness:met,roughness:rou,side:THREE.DoubleSide,clippingPlanes:cl?clip:[],...extra});
const steel=M(0x8C96A3,0.85,0.33),paint=M(0xB3392F,0.25,0.45),dark=M(0x3A3F47,0.6,0.5);
const add=(g,m,x=0,y=0,z=0,rx=0,ry=0,rz=0)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.rotation.set(rx,ry,rz);o.castShadow=true;o.receiveShadow=true;scene.add(o);return o};
const root=new THREE.Group();scene.add(root);
// cuerpo
add(new THREE.SphereGeometry(0.95,64,48),steel,0,0.9,0);
add(new THREE.CylinderGeometry(0.42,0.42,1.7,48,1,true),steel,-1.65,0.9,0,0,0,Math.PI/2);
add(new THREE.CylinderGeometry(0.42,0.42,1.7,48,1,true),steel,1.65,0.9,0,0,0,Math.PI/2);
for(const x of[-2.5,2.5])add(new THREE.CylinderGeometry(0.62,0.62,0.16,48),steel,x,0.9,0,0,0,Math.PI/2);
// tabique con asiento
add(new THREE.BoxGeometry(0.08,0.95,1.6),dark,0,0.62,0);
const seat=add(new THREE.TorusGeometry(0.26,0.06,24,64),M(0xC9A24A,1,0.28,false),0,1.12,0,Math.PI/2);
// obturador
const plug=add(new THREE.CylinderGeometry(0.22,0.32,0.22,48),M(0xC9A24A,1,0.3,false),0,1.0,0);
const stem=add(new THREE.CylinderGeometry(0.05,0.05,1.6,24),M(0xDADDE2,1,0.2,false),0,1.8,0);
// bonete y diafragma
add(new THREE.CylinderGeometry(1.0,1.0,0.3,64,1,true),paint,0,2.05,0);
const capB=add(new THREE.CylinderGeometry(0.75,1.0,1.3,64,1,true),paint,0,2.85,0);
add(new THREE.SphereGeometry(0.75,48,24,0,Math.PI*2,0,Math.PI/2),paint,0,3.5,0);
const dia=add(new THREE.CylinderGeometry(0.96,0.96,0.05,64),M(0x1E1F22,0,0.85,false),0,2.1,0);
const plate=add(new THREE.CylinderGeometry(0.55,0.55,0.06,48),M(0xC3C8CF,1,0.3,false),0,2.15,0);
// resorte
let spring=null;const springMat=M(0xE6E8EB,1,0.22,false);
function makeSpring(h){if(spring){scene.remove(spring);spring.geometry.dispose()}
 const pts=[];const turns=7;for(let i=0;i<=400;i++){const a=i/400*turns*Math.PI*2;pts.push(new THREE.Vector3(Math.cos(a)*0.42,2.18+h*i/400,Math.sin(a)*0.42))}
 spring=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),400,0.045,12),springMat);spring.castShadow=true;scene.add(spring)}
// particulas de gas
const N=160,pg=new THREE.SphereGeometry(0.045,10,8);
const pin=new THREE.InstancedMesh(pg,new THREE.MeshStandardMaterial({color:0xFF8A4C,emissive:0xFF6B2C,emissiveIntensity:0.6,roughness:0.4}),N);
const pout=new THREE.InstancedMesh(pg,new THREE.MeshStandardMaterial({color:0x6EC1FF,emissive:0x2F8DFF,emissiveIntensity:0.6,roughness:0.4}),N);
scene.add(pin);scene.add(pout);
const rnd=[];for(let i=0;i<N;i++)rnd.push([Math.random(),Math.random()*2-1,Math.random()*2-1]);
const dm=new THREE.Object3D();
function pathIn(u,r){ // entrada -> bajo el asiento
 if(u<0.75){return new THREE.Vector3(-2.6+u/0.75*2.45,0.9+r[1]*0.28,r[2]*0.28)}const v=(u-0.75)/0.25;return new THREE.Vector3(-0.15+v*0.1,0.75+v*0.3+r[1]*0.1,r[2]*0.2)}
function pathOut(u,r){if(u<0.2){const v=u/0.2;return new THREE.Vector3(0.05+v*0.25,1.2-v*0.1+r[1]*0.08,r[2]*0.2)}const v=(u-0.2)/0.8;return new THREE.Vector3(0.3+v*2.3,0.9+r[1]*0.28,r[2]*0.28)}
let s1=0,s2=0,lt=0;
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
function state(t){ // abertura 0..1 y P2
 const k=[[0,0.3,2.0],[3,0.3,2.0],[4.2,0.3,1.82],[5.2,0.72,1.86],[6.6,0.72,2.0],[9,0.72,2.0],[9.8,0.72,2.14],[10.8,0.12,2.03],[12,0.12,2.0]];
 for(let i=0;i<k.length-1;i++){if(t<=k[i+1][0]){const f=ez((t-k[i][0])/(k[i+1][0]-k[i][0]));return[k[i][1]+(k[i+1][1]-k[i][1])*f,k[i][2]+(k[i+1][2]-k[i][2])*f]}}return[k[k.length-1][1],k[k.length-1][2]]}
return function(t){
 const [op,p2]=state(t);const dt=t-lt;lt=t;
 const lift=op*0.32;plug.position.y=1.0-lift;stem.position.y=1.8-lift;dia.position.y=2.1-lift*0.9;plate.position.y=2.15-lift*0.9;
 makeSpring(1.15+lift*0.9);
 s1+=dt*(0.12+op*0.5);s2+=dt*(0.15+op*0.75);
 for(let i=0;i<N;i++){const r=rnd[i];let u=(r[0]+s1)%1;dm.position.copy(pathIn(u,r));dm.scale.setScalar(1);dm.updateMatrix();pin.setMatrixAt(i,dm.matrix);
  const vis=i<N*(0.25+op);u=(r[0]+s2)%1;dm.position.copy(pathOut(u,r));dm.scale.setScalar(vis?1:0.001);dm.updateMatrix();pout.setMatrixAt(i,dm.matrix)}
 pin.instanceMatrix.needsUpdate=true;pout.instanceMatrix.needsUpdate=true;
 const a=-0.5+t*0.055,R=14.6-t*0.12;camera.position.set(Math.sin(a)*R,4.2,Math.cos(a)*R);camera.lookAt(0,1.75,0);camera.updateMatrixWorld();
 const sh=t>0.6?1:0;
 c.label('res',new THREE.Vector3(0.42,2.9,0),'Resorte (consigna)',sh,-250,-90);
 c.label('dia',new THREE.Vector3(-0.9,2.1-lift*0.9,0),'Diafragma',sh,-170,-40);
 c.label('obt',new THREE.Vector3(0.2,1.0-lift,0),'Obturador',sh,160,-130);
 c.label('ent',new THREE.Vector3(-2.2,0.9,0),'Entra a 20 bar',sh,40,-170);
 c.label('sal',new THREE.Vector3(2.2,0.9,0),'Sale a la consigna',sh,-120,-230);
 const col=p2<1.9?'#FF6B6B':p2>2.08?'#FFD34D':'#4CD38A';
 const G=c.G,p1=20-0.25*op+0.05*Math.sin(t*3);
 G.gauge(930,500,70,p1,0,30,'bar','entrada',1,'#1E1E1E');
 G.gauge(930,700,70,p2,0,4,'bar','salida',2,p2<1.9?'#B00020':p2>2.08?'#8A5A00':'#1E6B3A');
 const pts=[],po=[];for(let q=0;q<=Math.min(t,13.2);q+=0.1){const s=state(q);pts.push([q,s[1]]);po.push([q,1.6+s[0]*0.6])}
 G.chart({X:60,Y:905,W:960,H:200,title:'Presión de salida (verde) y abertura del obturador (azul)',xmin:0,xmax:13.2,ymin:1.6,ymax:2.3,yt:[1.7,1.9,2.1],xt:[],ylab:'bar',
  bands:[{y1:1.95,y2:2.05,col:'rgba(76,211,138,.15)'}],hl:[{y:2.0,col:'#4CD38A',lab:'consigna 2,0 bar'}],series:[{pts:po,col:'#5CA9FF',w:3},{pts,col:'#4CD38A',w:4}]});
 G.recap(t,['El resorte es la consigna; el diafragma siente la presión de salida.','Sube el consumo: la salida baja, el obturador abre y recupera los 2,0 bar.','Para revisarla en campo: manómetro a la salida y observa si se sostiene al cambiar el consumo.']);
 if(t<3)c.panel('1 · EQUILIBRIO','Resorte y presión se empatan','El resorte empuja el diafragma hacia abajo; la presión de salida lo empuja hacia arriba. Quedan en equilibrio a 2,0 bar.');
 else if(t<6.6)c.panel('2 · SUBE EL CONSUMO','La salida baja… y la válvula abre','Cae la presión bajo el diafragma, el resorte gana, el obturador baja y entra más gas hasta recuperar los 2,0 bar.');
 else if(t<9)c.panel('3 · CORRIGE SOLA','Sin electricidad y sin controlador','Todo el lazo de control está dentro: el sensor es el diafragma y la referencia es el resorte.');
 else c.panel('4 · BAJA EL CONSUMO','Sube la salida… y la válvula cierra','La presión levanta el diafragma, el obturador sube hacia el asiento y el flujo baja.');
}}
