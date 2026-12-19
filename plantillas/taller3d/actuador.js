export async function init(c){
const {THREE,scene,camera}=c;
c.header('TALLER 3D · GASODUCTOS','#7','Se mueve con el <span>mismo gas</span> de la línea','Actuador gas sobre aceite: abre o cierra sin electricidad.');
const clip=[new THREE.Plane(new THREE.Vector3(0,0,-1),0)];
const topClip=[new THREE.Plane(new THREE.Vector3(0,-1,0),3.12)];
const M=(col,met,rou,cl=clip,extra={})=>new THREE.MeshStandardMaterial({color:col,metalness:met,roughness:rou,side:THREE.DoubleSide,clippingPlanes:cl,...extra});
const steel=M(0x9AA3AE,0.85,0.33),blue=M(0x2E6FD0,0.35,0.45,topClip),blueS=M(0x2E6FD0,0.35,0.45,[]),dark=M(0x30353D,0.6,0.5,[]);
const tube=M(0xD5D9DE,1,0.2,[]);
const add=(g,m,x=0,y=0,z=0,rx=0,ry=0,rz=0,par=scene)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.rotation.set(rx,ry,rz);o.castShadow=true;o.receiveShadow=true;par.add(o);return o};
// ---- ESTILO "GAS FLUYENDO EN 3D" (marca, 2026-12-19): tubería de vidrio + gas que brilla ----
const GLASS=new THREE.MeshStandardMaterial({color:0xBFE6FF,metalness:0.05,roughness:0.06,transparent:true,opacity:0.17,side:THREE.DoubleSide,depthWrite:false});
const glowMats=[];
const glassPipe=(x,y,z,len,r,rx=0,ry=0,rz=Math.PI/2)=>{const g=new THREE.Mesh(new THREE.CylinderGeometry(r,r,len,48,1,true),GLASS);g.position.set(x,y,z);g.rotation.set(rx,ry,rz);g.renderOrder=2;scene.add(g);
 const gm=new THREE.MeshBasicMaterial({color:0x00C8FF,transparent:true,opacity:0.07,blending:THREE.AdditiveBlending,depthWrite:false});glowMats.push(gm);
 const core=new THREE.Mesh(new THREE.CylinderGeometry(r*0.92,r*0.92,len,40,1,true),gm);core.position.copy(g.position);core.rotation.copy(g.rotation);core.renderOrder=1;scene.add(core);return g};
const glowP=(col)=>new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:0.95,blending:THREE.AdditiveBlending,depthWrite:false});
const pulseGlow=t=>glowMats.forEach((m,i)=>m.opacity=0.06+0.035*(0.5+0.5*Math.sin(t*2.2+i)));
// válvula de bola (cortada al frente)
add(new THREE.SphereGeometry(1.05,64,48),steel,0,0.9,0);
glassPipe(-2.4,0.9,0,2.4,0.45);glassPipe(2.4,0.9,0,2.4,0.45);add(new THREE.CylinderGeometry(0.45,0.45,2.4,48,1,true),steel,0,0.9,0,0,0,Math.PI/2);
for(const x of[-1.5,1.5,-3.6,3.6])add(new THREE.CylinderGeometry(0.68,0.68,0.16,48),steel,x,0.9,0,0,0,Math.PI/2);
const ballG=new THREE.Group();ballG.position.set(0,0.9,0);scene.add(ballG);
add(new THREE.SphereGeometry(0.78,48,36),M(0xCFD5DC,1,0.18),0,0,0,0,0,0,ballG);
add(new THREE.CylinderGeometry(0.4,0.4,1.62,40,1,true),M(0x1A1D22,0.4,0.6),0,0,0,0,0,Math.PI/2,ballG);
// cuello y actuador de paletas (tapa abierta para ver adentro)
add(new THREE.CylinderGeometry(0.22,0.22,1.0,24),M(0xDADDE2,1,0.2,[]),0,2.0,0);
add(new THREE.CylinderGeometry(1.05,1.05,0.8,64,1,true),blue,0,2.75,0);
add(new THREE.CylinderGeometry(1.05,1.05,0.05,64),blueS,0,2.37,0);
add(new THREE.TorusGeometry(1.08,0.05,12,64),blueS,0,3.12,0,Math.PI/2);
for(let i=0;i<12;i++){const a=i/12*Math.PI*2;add(new THREE.CylinderGeometry(0.06,0.06,0.12,10),M(0x8C96A3,1,0.3,[]),Math.cos(a)*1.12,3.16,Math.sin(a)*1.12)}
const rotor=new THREE.Group();rotor.position.set(0,2.75,0);scene.add(rotor);
add(new THREE.CylinderGeometry(0.3,0.3,0.7,32),M(0xDADDE2,1,0.2,[]),0,0,0,0,0,0,rotor);
for(const s of[1,-1])add(new THREE.BoxGeometry(0.68,0.62,0.08),M(0xF2F4F7,0.8,0.25,[]),s*0.64,0,0,0,0,0,rotor);
for(const z of[0.68,-0.68])add(new THREE.BoxGeometry(0.42,0.62,0.66),M(0xB7BEC7,0.8,0.3,[]),0,2.75,z);
let sect=[];const oilHi=new THREE.MeshStandardMaterial({color:0xE53935,emissive:0xB71C1C,emissiveIntensity:0.5,roughness:0.5}),oilLo=new THREE.MeshStandardMaterial({color:0x6D1B1B,roughness:0.6});
function sectors(th,hiOpen){sect.forEach(o=>{scene.remove(o);o.geometry.dispose()});sect=[];
 const hw=0.3;for(const k of[0,Math.PI]){
  const a0=k+hw,a1=k+th-0.06,b0=k+th+0.06,b1=k+Math.PI-hw;
  if(a1>a0)sect.push(add(new THREE.CylinderGeometry(0.98,0.98,0.6,40,1,false,a0,a1-a0),hiOpen?oilHi:oilLo,0,2.75,0));
  if(b1>b0)sect.push(add(new THREE.CylinderGeometry(0.98,0.98,0.6,40,1,false,b0,b1-b0),hiOpen?oilLo:oilHi,0,2.75,0))}}
// tanques gas sobre aceite
const tanks=[];
for(const [x,name] of[[-2.35,'A'],[2.35,'B']]){
 const g=new THREE.Group();g.position.set(x,3.3,-0.9);scene.add(g);
 add(new THREE.CylinderGeometry(0.42,0.42,2.0,40,1,true),new THREE.MeshStandardMaterial({color:0xCFE3FF,transparent:true,opacity:0.22,roughness:0.1,side:THREE.DoubleSide}),0,0,0,0,0,0,g);
 for(const y of[1.0,-1.0])add(new THREE.SphereGeometry(0.42,32,16,0,Math.PI*2,y>0?0:Math.PI/2,Math.PI/2),blueS,0,y,0,0,0,0,g);
 const oil=add(new THREE.CylinderGeometry(0.39,0.39,1,32),new THREE.MeshStandardMaterial({color:0xC62828,emissive:0x7F0000,emissiveIntensity:0.3}),0,0,0,0,0,0,g);
 const gas=add(new THREE.CylinderGeometry(0.39,0.39,1,32),new THREE.MeshStandardMaterial({color:0x6EC1FF,emissive:0x2F8DFF,emissiveIntensity:0.2,transparent:true,opacity:0.75}),0,0,0,0,0,0,g);
 tanks.push({g,oil,gas})}
function level(tk,lv,hot){const H=1.96,ho=H*lv;tk.oil.scale.y=ho;tk.oil.position.y=-H/2+ho/2;tk.gas.scale.y=H-ho;tk.gas.position.y=-H/2+ho+(H-ho)/2;tk.gas.material.emissiveIntensity=hot?0.9:0.15;tk.oil.material.emissiveIntensity=hot?0.7:0.2}
// bloque de control y bomba manual
add(new THREE.BoxGeometry(0.9,0.5,0.5),dark,0,4.55,-0.9);
const pump=add(new THREE.BoxGeometry(0.4,0.3,0.3),dark,1.35,2.2,0.9);
const lever=new THREE.Group();lever.position.set(1.35,2.38,0.9);scene.add(lever);
add(new THREE.CylinderGeometry(0.04,0.04,0.8,10),M(0xC8262E,0.3,0.45,[]),0.35,0,0,0,0,Math.PI/2.6,lever);
// líneas
const line=(pts,r=0.045,m=tube)=>{const cu=new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(...p)),false,'catmullrom',0.05);add(new THREE.TubeGeometry(cu,160,r,10),m);return cu};
const pw=line([[-3.0,1.35,-0.3],[-3.05,4.55,-0.9],[-0.45,4.55,-0.9]]);
const toA=line([[-0.3,4.55,-0.9],[-1.2,4.75,-0.9],[-2.35,4.65,-0.9],[-2.35,4.35,-0.9]]);
const toB=line([[0.3,4.55,-0.9],[1.2,4.75,-0.9],[2.35,4.65,-0.9],[2.35,4.35,-0.9]]);
const redT=M(0xB33A3A,0.6,0.35,[]);
const oA=line([[-2.35,2.25,-0.9],[-2.0,2.0,-0.6],[-1.0,2.6,-0.5],[-0.95,2.75,-0.3]],0.05,redT);
const oB=line([[2.35,2.25,-0.9],[2.0,2.0,-0.6],[1.0,2.6,-0.5],[0.95,2.75,-0.3]],0.05,redT);
line([[1.35,2.05,0.9],[1.1,2.4,0.6],[0.95,2.7,0.35]],0.035,redT);
// partículas
const NT=22,pg=new THREE.SphereGeometry(0.04,8,6);
const mk=(col,em,n=NT,g=pg)=>{const m=new THREE.InstancedMesh(g,new THREE.MeshStandardMaterial({color:col,emissive:em,emissiveIntensity:0.9}),n);scene.add(m);return m};
const tP=mk(0x6EC1FF,0x2F8DFF),tA=mk(0x6EC1FF,0x2F8DFF),tB=mk(0x6EC1FF,0x2F8DFF),tOA=mk(0xFF6B6B,0xE53935),tOB=mk(0xFF6B6B,0xE53935);
const NF=380,flow=new THREE.InstancedMesh(new THREE.SphereGeometry(0.04,10,8),glowP(0x22D3FF),NF);flow.renderOrder=3;scene.add(flow);
const rnd=[];for(let i=0;i<NF;i++)rnd.push([Math.random(),Math.random()*2-1,Math.random()*2-1]);
const dm=new THREE.Object3D();
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
// posición 0..1 (0 cerrada, 1 abierta)
const pos=t=>t<3?0:t<6.0?ez((t-3.4)/2.4):t<9.4?1:t<11.6?1-ez((t-9.6)/1.8):0;
let sF=0,sL=0,lt=0;
return function(t){
 const T=Math.min(t,13.2),p=pos(T),dt=Math.max(0,t-lt);lt=t;pulseGlow(t);glowMats.forEach(m=>m.opacity*=0.3+0.7*p);
 const opening=T>=3&&T<6.6,closing=T>=9.4&&T<11.8,pumpPh=T>=11.8;
 const rot=-Math.PI/4+p*Math.PI/2;rotor.rotation.y=rot;ballG.rotation.y=rot-Math.PI/4;
 sectors(rot+Math.PI/2,!closing);
 const lvA=0.8-0.5*p,lvB=0.3+0.5*p;level(tanks[0],lvA,opening);level(tanks[1],lvB,closing);
 sF+=dt*0.55*p;sL+=dt*0.5;
 for(let i=0;i<NF;i++){const r=rnd[i];const u=(r[0]+sF)%1;dm.position.set(-3.6+u*7.2,0.9+r[1]*0.3,r[2]*0.3);dm.scale.setScalar(p>0.15?1:0.001);dm.updateMatrix();flow.setMatrixAt(i,dm.matrix)}
 const run=(m,cu,on)=>{for(let i=0;i<NT;i++){dm.position.copy(cu.getPoint((i/NT+sL)%1));dm.scale.setScalar(on?1:0.001);dm.updateMatrix();m.setMatrixAt(i,dm.matrix)}m.instanceMatrix.needsUpdate=true};
 run(tP,pw,opening||closing);run(tA,toA,opening);run(tB,toB,closing);run(tOA,oA,opening);run(tOB,oB,closing);flow.instanceMatrix.needsUpdate=true;
 lever.rotation.z=pumpPh?0.35*Math.sin((T-11.8)*9):0;
 const a=-0.3+t*0.03,R=27-t*0.08;camera.position.set(Math.sin(a)*R,11.5,Math.cos(a)*R);camera.lookAt(0,1.2,0);camera.updateMatrixWorld();
 const on=t<13.2;
 c.label('pw',new THREE.Vector3(-3.05,3.2,-0.6),'Gas de la línea = energía',on&&T>0.6&&T<3.4?1:0,60,-60);
 c.label('tk',new THREE.Vector3(-2.35,3.3,-0.9),'Tanque: el gas empuja el aceite',on&&T>3.4&&T<9.4?1:0,60,-150);
 c.label('vn',new THREE.Vector3(0.6,3.0,0),'Paletas: el aceite las gira',on&&T>3.6&&T<11.8?1:0,120,-120);
 c.label('bl',new THREE.Vector3(0,0.9,0.6),p<0.5?'Bola cerrada':'Bola girada 90°: abierta',on&&T>0.6&&T<11.8?1:0,-200,110);
 c.label('pm',new THREE.Vector3(1.35,2.2,0.9),'Bomba manual de respaldo',on&&pumpPh?1:0,170,90);
 const G=c.G;
 if(on){
  G.meterBox(30,470,170,150,'POSICIÓN',String(Math.round(p*100)),'%',p>0.98?'#1E6B3A':p<0.02?'#B00020':'#8A5A00',p>0.98?'abierta':p<0.02?'cerrada':'moviéndose');
  G.gauge(1002,560,52,closing?6+2*ez((T-9.4)*3)-2*ez((T-10.8)*2):opening?8-2*ez((T-5.5)*2):0.3,0,10,'bar','aceite (ejemplo)',1,'#8A1F1F');
  const pts=[];for(let q=0;q<=T;q+=0.1)pts.push([q,pos(q)*100]);
  G.chart({X:60,Y:905,W:960,H:200,title:'Posición de la válvula (%) · tiempos de ejemplo',xmin:0,xmax:13.2,ymin:0,ymax:100,yt:[0,50,100],xt:[],ylab:'%',series:[{pts,col:'#5CA9FF',w:4}]});
 }
 G.recap(t,['La energía es el gas de la línea: entra a un tanque y empuja el aceite.','El aceite empuja las paletas del actuador y gira la bola 90°.','Si no hay gas, la bomba manual mueve el aceite. En mantenimiento: nivel de aceite, fugas y filtros del gas.']);
 if(T<3)c.panel('1 · VÁLVULA CERRADA','No tiene motor ni cable','Para moverse usa el mismo gas que transporta la tubería.');
 else if(T<6.6)c.panel('2 · ORDEN DE ABRIR','El gas empuja, el aceite gira','El bloque de control manda gas al tanque A; el aceite presurizado empuja las paletas.');
 else if(T<9.4)c.panel('3 · ABIERTA','Movimiento suave y con mucha fuerza','El aceite no se comprime: por eso el giro es firme y controlado.');
 else if(T<11.8)c.panel('4 · ORDEN DE CERRAR','Ahora trabaja el tanque B','El gas entra al otro tanque, el aceite empuja las paletas al revés y la bola vuelve a cerrar.');
 else c.panel('5 · SIN GAS','Bomba hidráulica manual','Si falta la presión de gas, el operador mueve el aceite con la palanca.');
}}
