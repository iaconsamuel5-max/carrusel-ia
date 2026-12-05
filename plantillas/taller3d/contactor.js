export async function init(c){
const {THREE,scene,camera}=c;
c.header('TALLER 3D · ELÉCTRICA','#3','Un <span>contactor</span> por dentro','Bobina, resorte… y el arco que gasta los contactos.');
const clip=[new THREE.Plane(new THREE.Vector3(0,0,-1),0.05)];
const M=(col,met,rou,cl=false,extra={})=>new THREE.MeshStandardMaterial({color:col,metalness:met,roughness:rou,side:THREE.DoubleSide,clippingPlanes:cl?clip:[],...extra});
const add=(g,m,x=0,y=0,z=0,par=scene)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=true;o.receiveShadow=true;par.add(o);return o};
// carcasa cortada
const plast=new THREE.MeshPhysicalMaterial({color:0x5C6670,roughness:0.55,metalness:0,clearcoat:0.4,side:THREE.DoubleSide,clippingPlanes:clip});
add(new THREE.BoxGeometry(2.6,0.12,1.7),plast,0,0.06,0);
add(new THREE.BoxGeometry(0.12,3.4,1.7),plast,-1.3,1.7,0);add(new THREE.BoxGeometry(0.12,3.4,1.7),plast,1.3,1.7,0);
add(new THREE.BoxGeometry(2.6,3.4,0.1),plast,0,1.7,-0.85);
add(new THREE.BoxGeometry(2.6,0.12,1.7),plast,0,3.4,0);
// nucleo fijo (E) laminado
const iron=M(0x6E737A,0.9,0.45);
for(let i=0;i<9;i++){add(new THREE.BoxGeometry(1.7,0.42,0.06),iron,0,0.42,-0.27+i*0.068)}
add(new THREE.BoxGeometry(0.3,0.55,0.6),iron,-0.7,0.88,0);add(new THREE.BoxGeometry(0.3,0.55,0.6),iron,0.7,0.88,0);add(new THREE.BoxGeometry(0.34,0.55,0.6),iron,0,0.88,0);
// bobina
const copper=M(0xC56B2C,1,0.35,false,{emissive:0xFF7A30,emissiveIntensity:0});
const coil=new THREE.Group();scene.add(coil);
for(let i=0;i<14;i++){const tr=add(new THREE.TorusGeometry(0.33,0.032,10,40),copper,0,0.66+i*0.036,0,coil);tr.rotation.x=Math.PI/2}
add(new THREE.CylinderGeometry(0.38,0.38,0.06,40),M(0x2B2F35,0.1,0.7),0,0.64,0,coil);add(new THREE.CylinderGeometry(0.38,0.38,0.06,40),M(0x2B2F35,0.1,0.7),0,1.17,0,coil);
// lineas de campo
const field=new THREE.Group();scene.add(field);const fmat=new THREE.MeshBasicMaterial({color:0x5CE1E6,transparent:true,opacity:0});
for(let i=0;i<3;i++){const tr=new THREE.Mesh(new THREE.TorusGeometry(0.22+i*0.07,0.012,8,60),fmat);tr.scale.set(1,1.6,1);tr.position.set(-0.35,0.95,0.36);field.add(tr);const t2=tr.clone();t2.position.x=0.35;field.add(t2)}
// parte movil: armadura + porta contactos + puentes
const mov=new THREE.Group();scene.add(mov);
for(let i=0;i<9;i++){add(new THREE.BoxGeometry(1.7,0.28,0.06),iron,0,1.38,-0.27+i*0.068,mov)}
add(new THREE.BoxGeometry(1.9,0.9,0.5),M(0xE8E2D2,0,0.6),0,1.98,0,mov);
const silver=M(0xE6E8EB,1,0.18);
const bridges=[];for(const x of[-0.62,0,0.62]){const b=add(new THREE.BoxGeometry(0.46,0.07,0.22),M(0xC56B2C,1,0.3),x,2.5,0.12,mov);bridges.push(b);
 add(new THREE.CylinderGeometry(0.05,0.05,0.03,20),silver,x-0.18,2.46,0.12,mov);add(new THREE.CylinderGeometry(0.05,0.05,0.03,20),silver,x+0.18,2.46,0.12,mov)}
// contactos fijos y bornes
const fixedY=2.34;for(const x of[-0.62,0,0.62]){for(const s of[-1,1]){add(new THREE.BoxGeometry(0.18,0.06,0.22),M(0xC56B2C,1,0.3),x+s*0.2,fixedY,0.12);
 add(new THREE.CylinderGeometry(0.05,0.05,0.03,20),silver,x+s*0.18,fixedY+0.04,0.12);
 add(new THREE.BoxGeometry(0.06,0.9,0.2),M(0xC56B2C,1,0.3),x+s*0.28,fixedY+0.45,0.12);
 add(new THREE.CylinderGeometry(0.09,0.09,0.12,6),M(0xD0D4DA,1,0.25),x+s*0.28,3.5,0.12)}}
// resorte de retorno
let spring=null;const smat=M(0xE6E8EB,1,0.22);
function mkSpring(y0,y1){if(spring){scene.remove(spring);spring.geometry.dispose()}const p=[];for(let i=0;i<=200;i++){const a=i/200*6*Math.PI*2;p.push(new THREE.Vector3(1.0+Math.cos(a)*0.12,y0+(y1-y0)*i/200,Math.sin(a)*0.12))}
 spring=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p),200,0.022,8),smat);scene.add(spring)}
// arco
const arcMat=new THREE.MeshBasicMaterial({color:0xCFE8FF,transparent:true,opacity:0});const arcs=[];
for(const x of[-0.62,0,0.62])for(const s of[-1,1]){const a=new THREE.Mesh(new THREE.CylinderGeometry(0.06,0.1,0.22,12),arcMat);a.position.set(x+s*0.18,2.4,0.12);scene.add(a);arcs.push(a)}
const arcLight=new THREE.PointLight(0x9FD0FF,0,4);arcLight.position.set(0,2.45,0.6);scene.add(arcLight);
// corriente
const CN=60,cur=new THREE.InstancedMesh(new THREE.SphereGeometry(0.038,8,6),new THREE.MeshBasicMaterial({color:0xFFD34D}),CN);scene.add(cur);const dm=new THREE.Object3D();
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
return function(t){
 const on=t>=2.6&&t<8.2;const close=ez((t-2.6)/0.25)*(1-ez((t-8.2)/0.3));const gap=0.24*(1-close);
 mov.position.y=-0.2*close+0.0;  // baja al cerrar
 const yb=2.5-0.2*close;mkSpring(1.55-0.2*close,3.34);
 copper.emissiveIntensity=on?0.35+0.1*Math.sin(t*20):0;fmat.opacity=on?0.55*ez((t-2.6)/0.4):0;field.children.forEach((f,i)=>f.scale.set(1+0.04*Math.sin(t*6+i),1.6,1));
 const arc=t>8.2&&t<8.75?(0.6+0.4*Math.sin(t*90)):0;arcMat.opacity=arc;arcLight.intensity=arc*9;
 arcs.forEach(a=>{a.scale.y=0.4+(1-close)*2.2;a.position.y=2.37+(yb-2.5)*0.5+0.06});
 const flow=close>0.95&&t<8.2;let k=0;
 for(let p=0;p<3;p++){const x=[-0.62,0,0.62][p];for(let j=0;j<CN/3;j++){const u=((j/(CN/3))+t*0.7)%1;let pos;
  if(u<0.35){pos=new THREE.Vector3(x-0.28,3.3-u/0.35*0.9,0.12)}else if(u<0.65){pos=new THREE.Vector3(x-0.28+(u-0.35)/0.3*0.56,yb+0.04,0.12)}else{pos=new THREE.Vector3(x+0.28,2.4+(u-0.65)/0.35*0.9,0.12)}
  dm.position.copy(pos);dm.scale.setScalar(flow?1:0.001);dm.updateMatrix();cur.setMatrixAt(k++,dm.matrix)}}cur.instanceMatrix.needsUpdate=true;
 const zoom=ez((t-7.4)/0.8)*(1-ez((t-10.2)/1));const R=14.2-3.4*zoom,az=0.42+t*0.022;
 camera.position.set(Math.sin(az)*R,3.6+0.2*zoom,Math.cos(az)*R);camera.lookAt(0,1.45+0.75*zoom,0);camera.updateMatrixWorld();
 const sh=zoom<0.4?1:0;
 c.label('bob',new THREE.Vector3(-0.33,0.9,0.36),'Bobina (A1-A2)',sh,-200,60);
 c.label('nuc',new THREE.Vector3(0.8,0.42,0.3),'Núcleo de hierro',sh,230,-60);
 c.label('res',new THREE.Vector3(1.1,2.6,0.1),'Resorte de retorno',sh,150,-40);
 c.label('con',new THREE.Vector3(0.18,yb,0.2),'Contactos de plata',sh,120,-200);
 c.label('arc',new THREE.Vector3(0.18,2.42,0.2),'Arco eléctrico',t>8.15&&t<10?1:0,150,-150);
 const G=c.G,amp=t0=>{if(t0<2.6||t0>=8.25)return 0;const e=t0-2.6;return 11+55*Math.exp(-e/0.35)};const I=amp(t)+(amp(t)>0?0.2*Math.sin(t*40):0);
 G.meterBox(60,440,180,170,'MULTÍMETRO',on?'24,0':'0,0','V',on?'#1E6B3A':'#555','bobina A1-A2');
 G.meterBox(60,630,180,170,'PINZA · L1',I.toFixed(1).replace('.',','),'A',I>20?'#B00020':'#1E1E1E','motor 5,5 kW');
 const pi=[],pv=[];for(let q=0;q<=Math.min(t,13.2);q+=0.05){pi.push([q,amp(q)]);pv.push([q,(q>=2.6&&q<8.2)?24:0])}
 G.chart({X:60,Y:905,W:960,H:200,title:'Corriente del motor (rojo) y tensión de bobina (azul)',xmin:0,xmax:13.2,ymin:0,ymax:70,yt:[0,20,40,60],xt:[],ylab:'A / V',
  series:[{pts:pv,col:'#5CA9FF',w:3},{pts:pi,col:'#FF6B6B',w:4}]});
 if(t>2.7)G.T('arranque ≈ 6 × In',300,960,'700 15px Inter','#FF6B6B','left');
 G.recap(t,['24 V en la bobina A1-A2: el núcleo atrae la armadura y cierran los tres polos.','Al arrancar, el motor pide unas 6 veces su corriente nominal por un instante.','Cada apertura con carga hace arco y gasta la plata: AC-3 para motores de jaula.']);
 if(t<2.6)c.panel('1 · SIN ENERGÍA','El resorte lo mantiene abierto','Sin corriente en la bobina, el resorte levanta la parte móvil y los contactos quedan separados: el motor no recibe energía.');
 else if(t<5.2)c.panel('2 · SE ENERGIZA LA BOBINA','El imán gana: ¡clac!','La bobina vuelve imán al núcleo, atrae la armadura y los puentes cierran los tres polos al mismo tiempo.');
 else if(t<8.2)c.panel('3 · CERRADO','La corriente pasa por la plata','Por cada polo, la corriente entra por un borne, cruza el puente de contactos y sale hacia el motor.');
 else if(t<10.2)c.panel('4 · SE ABRE CON CARGA','Nace el arco eléctrico','Al separarse los contactos con corriente, el aire se ioniza y salta un arco. Cada apertura quema un poco de plata.');
 else c.panel('5 · LECCIÓN','Contactos picados = contactor al límite','Revísalos en cada mantenimiento y elige el contactor por su categoría de uso: AC-3 para motores de jaula.');
}}
