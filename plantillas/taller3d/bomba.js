export async function init(c){
const {THREE,scene,camera}=c;
c.header('TALLER 3D · BOMBAS','#2','Así <span>cavita</span> una bomba','Burbujas que se comen el impulsor cuando falta NPSH.');
c.floor.position.y=-2.6;
const M=(col,met,rou,extra={})=>new THREE.MeshStandardMaterial({color:col,metalness:met,roughness:rou,...extra});
const add=(g,m,par=scene)=>{const o=new THREE.Mesh(g,m);o.castShadow=true;o.receiveShadow=true;par.add(o);return o};
// carcasa (sin tapa frontal)
const cast=M(0x4A5A6A,0.55,0.55,{side:THREE.DoubleSide});
const back=add(new THREE.CylinderGeometry(2.05,2.05,0.12,96),cast);back.rotation.x=Math.PI/2;back.position.z=-0.42;
const wall=add(new THREE.CylinderGeometry(2.05,2.05,0.95,96,1,true),cast);wall.rotation.x=Math.PI/2;wall.position.z=0.05;
const lip=add(new THREE.TorusGeometry(2.05,0.07,16,96),M(0x6B7B8C,0.7,0.4));lip.position.z=0.53;
const dis=add(new THREE.CylinderGeometry(0.42,0.42,0.9,48,1,true),cast);dis.position.set(1.55,2.05,0.05);
const fl=add(new THREE.CylinderGeometry(0.62,0.62,0.14,48),M(0x6B7B8C,0.7,0.4));fl.position.set(1.55,2.5,0.05);
// impulsor
const imp=new THREE.Group();scene.add(imp);
const bronze=M(0xB8783E,1,0.32);
const shroud=add(new THREE.CylinderGeometry(1.55,1.55,0.1,96),bronze,imp);shroud.rotation.x=Math.PI/2;shroud.position.z=-0.3;
const hub=add(new THREE.CylinderGeometry(0.34,0.4,0.6,48),bronze,imp);hub.rotation.x=Math.PI/2;
const nut=add(new THREE.CylinderGeometry(0.16,0.16,0.2,6),M(0xD0D4DA,1,0.25),imp);nut.rotation.x=Math.PI/2;nut.position.z=0.38;
const NB=6,r0=0.42,r1=1.5,th=0.07;const bladeAng=r=>-1.25*(r-r0);
for(let b=0;b<NB;b++){const sh=new THREE.Shape();const a0=b*2*Math.PI/NB;const ptsA=[],ptsB=[];
 for(let i=0;i<=30;i++){const r=r0+(r1-r0)*i/30,a=a0+bladeAng(r);const w=th*(0.6+0.4*Math.sin(Math.PI*i/30));
  ptsA.push(new THREE.Vector2(Math.cos(a)*r-Math.sin(a)*w/2,Math.sin(a)*r+Math.cos(a)*w/2));ptsB.push(new THREE.Vector2(Math.cos(a)*r+Math.sin(a)*w/2,Math.sin(a)*r-Math.cos(a)*w/2))}
 sh.moveTo(ptsA[0].x,ptsA[0].y);ptsA.forEach(p=>sh.lineTo(p.x,p.y));ptsB.reverse().forEach(p=>sh.lineTo(p.x,p.y));sh.closePath();
 const g=new THREE.ExtrudeGeometry(sh,{depth:0.52,bevelEnabled:true,bevelSize:0.01,bevelThickness:0.01,curveSegments:4});const m=add(g,bronze,imp);m.position.z=-0.26}
// picaduras (crecen con el dano)
const PN=90,pits=new THREE.InstancedMesh(new THREE.SphereGeometry(0.03,10,8),M(0x2A1E16,0.2,0.95),PN);imp.add(pits);
const pitData=[];for(let i=0;i<PN;i++){const b=i%NB,r=0.75+Math.random()*0.5,a=b*2*Math.PI/NB+bladeAng(r);const side=-1;
 pitData.push([Math.cos(a)*r+Math.sin(a)*th*0.5*side,Math.sin(a)*r-Math.cos(a)*th*0.5*side,-0.15+Math.random()*0.4,Math.random()])}
// burbujas (giran con el impulsor)
const BN=150,bub=new THREE.InstancedMesh(new THREE.SphereGeometry(1,14,10),new THREE.MeshPhysicalMaterial({color:0xffffff,transmission:0.6,roughness:0.05,metalness:0,transparent:true,opacity:0.85,emissive:0x99ccff,emissiveIntensity:0.25}),BN);imp.add(bub);
const fl2=new THREE.InstancedMesh(new THREE.SphereGeometry(1,10,8),new THREE.MeshBasicMaterial({color:0xFFF2B0,transparent:true,opacity:0.9}),BN);imp.add(fl2);
const bd=[];for(let i=0;i<BN;i++)bd.push([i%NB,Math.random(),Math.random()*0.5-0.1,0.6+Math.random()*0.6]);
// agua (particulas que salen)
const WN=120,wat=new THREE.InstancedMesh(new THREE.SphereGeometry(0.03,8,6),M(0x5DADE2,0,0.3,{emissive:0x2F8DFF,emissiveIntensity:0.5}),WN);scene.add(wat);
const wd=[];for(let i=0;i<WN;i++)wd.push([Math.random(),Math.random()*6.283,Math.random()*0.6-0.25]);
const dm=new THREE.Object3D();const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
let ang=0,lt=0;
return function(t){
 const dt=t-lt;lt=t;ang-=dt*7.5;imp.rotation.z=ang;
 const cav=ez((t-3.2)/1.0)*(1-ez((t-10.2)/0.8)),dmg=ez((t-4.5)/5.0);
 const npa=6.0-2.8*ez((t-3)/1.2)+2.8*ez((t-10)/1);
 for(let i=0;i<PN;i++){const p=pitData[i];dm.position.set(p[0],p[1],p[2]);dm.scale.setScalar(p[3]<dmg?0.6+p[3]*0.9:0.001);dm.updateMatrix();pits.setMatrixAt(i,dm.matrix)}pits.instanceMatrix.needsUpdate=true;
 for(let i=0;i<BN;i++){const d=bd[i];const life=((t*d[3]+d[1])%1);const r=0.5+life*0.6;const a=d[0]*2*Math.PI/NB+bladeAng(r)+0.16+d[2]*0.05;
  const col=life>0.88;const s=(cav>0.05&&(i/BN)<cav)?(col?0.0:0.018+life*0.05):0.0001;
  dm.position.set(Math.cos(a)*r,Math.sin(a)*r,-0.15+d[2]*0.8);dm.scale.setScalar(Math.max(s,0.0001));dm.updateMatrix();bub.setMatrixAt(i,dm.matrix);
  const fs=(cav>0.05&&(i/BN)<cav&&col)?0.04+(life-0.88)*0.6:0.0001;dm.scale.setScalar(fs);dm.updateMatrix();fl2.setMatrixAt(i,dm.matrix)}
 bub.instanceMatrix.needsUpdate=true;fl2.instanceMatrix.needsUpdate=true;
 for(let i=0;i<WN;i++){const w=wd[i];const u=(w[0]+t*0.5)%1;const r=0.4+u*1.55;const a=w[1]+ang*0.6-u*2.2;dm.position.set(Math.cos(a)*r,Math.sin(a)*r,w[2]);dm.scale.setScalar(1);dm.updateMatrix();wat.setMatrixAt(i,dm.matrix)}wat.instanceMatrix.needsUpdate=true;
 const zoom=ez((t-6.6)/1.4)*(1-ez((t-10)/1.2));
 const cx=0.9*zoom,cy=0.2*zoom;const R=14.6-2.8*zoom;const az=0.38-0.1*zoom+t*0.01;
 camera.position.set(cx+Math.sin(az)*R,0.35+cy+1.6+R*0.12,Math.cos(az)*R);camera.lookAt(cx,cy+0.05,0);camera.updateMatrixWorld();
 const sh=t>0.6&&zoom<0.5?1:0;
 c.label('imp',new THREE.Vector3(-1.0,-0.6,0.27),'Impulsor',sh,-170,40);
 c.label('vol',new THREE.Vector3(1.6,-1.0,0.45),'Carcasa (voluta)',sh,40,130);
 c.label('ojo',new THREE.Vector3(0,0,0.3),'Ojo: aquí la presión es mínima',sh&&t<3.2?1:0,-60,-300);
 c.label('bur',new THREE.Vector3(0.5,0.6,0.2),'Burbujas de vapor',cav>0.4&&zoom<0.5?1:0,200,-240);
 c.label('pic',new THREE.Vector3(0.9,0.5,0.2),'Picaduras: metal arrancado',zoom>0.6?1:0,0,-260);
 const ok=npa>3.5+0.5;
 const G=c.G,Pv=2.34,Patm=85,ps=npa*9.79+Pv-Patm,vib=2.0+5.5*cav+0.6*cav*Math.sin(t*23);
 G.gauge(930,560,78,ps,-80,20,'kPa','succión',0,ok?'#1E6B3A':'#B00020');
 G.meterBox(840,690,180,180,'VIBRACIÓN',vib.toFixed(1).replace('.',','),'mm/s',vib>4.5?'#B00020':'#1E6B3A','velocidad RMS');
 const pts=[];for(let q=0;q<=Math.min(t,13.2);q+=0.1){const n=6.0-2.8*ez((q-3)/1.2)+2.8*ez((q-10)/1);pts.push([q,n])}
 G.chart({X:60,Y:905,W:960,H:200,title:'NPSH disponible vs. requerido',xmin:0,xmax:13.2,ymin:0,ymax:7,yt:[0,2,4,6],xt:[],ylab:'m',
  bands:[{y1:0,y2:4.0,col:'rgba(255,107,107,.18)'}],hl:[{y:3.5,col:'#FF6B6B',lab:'NPSH requerido 3,5 m'}],series:[{pts,col:'#4CD38A',w:4}]});
G.recap(t,['Cavita cuando el NPSH disponible cae por debajo del requerido más un margen.','Síntomas: ruido a piedras, vibración alta y presión de succión muy negativa.','Solución: más nivel, succión corta y amplia, filtro limpio.']);
 if(t<3.2)c.panel('1 · OPERACIÓN NORMAL','Sobra presión en la succión','NPSH disponible 6,0 m > requerido 3,5 m: el agua entra al ojo del impulsor sin hervir.');
 else if(t<6.6)c.panel('2 · CAE EL NPSH DISPONIBLE','El agua hierve… a temperatura ambiente','Baja el nivel del tanque o se tapa el filtro: en el ojo la presión cae bajo la presión de vapor y nacen burbujas.');
 else if(t<10)c.panel('3 · IMPLOSIÓN','Las burbujas revientan contra el álabe','Al llegar a zona de más presión colapsan en microchorros: suena a "piedras", vibra y arranca metal.');
 else c.panel('4 · SOLUCIÓN','Dale presión a la succión','Sube el nivel, acorta y agranda la succión, limpia el filtro y deja margen: NPSH disponible bien por encima del requerido.');
}}
