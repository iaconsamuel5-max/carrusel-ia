import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))), sys
from base import page
from render import video
D = 11.0
body = """
<style>
.top{position:absolute;top:150px;left:60px;right:60px;text-align:center;font:900 90px/1.08 Fr}
.top span{background:linear-gradient(transparent 58%,#FFD84D 58%);padding:0 10px}
#bub{position:absolute;top:420px;left:90px;right:90px;min-height:360px;background:#fff;border:7px solid #2A1F1A;border-radius:44px;padding:40px 46px;font:700 78px/1.12 Cav;box-shadow:10px 12px 0 #2A1F1A}
#bub:after{content:'';position:absolute;left:150px;bottom:-62px;border:30px solid transparent;border-top:34px solid #2A1F1A;border-left:30px solid #2A1F1A}
#cv{position:absolute;left:0;top:820px}
#gm{position:absolute;top:1450px;left:520px;width:500px;background:#fff;border:7px solid #2A1F1A;border-radius:34px;padding:28px 30px;box-shadow:10px 12px 0 #2A1F1A;font:900 44px/1.2 Nu}
#gm small{display:block;font:700 34px Nu;color:#7A6A60;margin-bottom:6px}
#cta{position:absolute;top:1740px;left:0;right:0;text-align:center;font:700 42px Nu}
</style>
<div class="top">Mi abuela<br><span>dando direcciones:</span></div>
<div id="bub"><span id="txt"></span></div>
<canvas id="cv" width="1080" height="880"></canvas>
<div id="gm"><small>📍 Google Maps</small>Ubicación no encontrada 🫠</div>
<div id="cta">Etiqueta a quien da direcciones así 👵</div>"""
js = r"""<script>
const c=document.getElementById('cv'),x=c.getContext('2d');
const cl=v=>Math.max(0,Math.min(1,v)),ez=v=>{v=cl(v);return v*v*(3-2*v)};
const S=[[0.5,2.6,"Mijo, siga derecho hasta donde era la tienda de don Chucho…"],[3.0,4.6,"…la que ya tumbaron…"],[5.0,6.8,"…y ahí voltea donde está el perro bravo."]];
function ell(X,Y,a,b,f,s){x.beginPath();x.ellipse(X,Y,a,b,0,0,7);if(f){x.fillStyle=f;x.fill()}if(s){x.lineWidth=7;x.strokeStyle='#2A1F1A';x.stroke()}}
function abuela(t){
 const bx=300,by=340,talk=t<7?Math.abs(Math.sin(t*14))*14:2,blink=(t%3.1)<0.12;
 // cuerpo / ruana
 x.fillStyle='#8E5BA8';x.strokeStyle='#2A1F1A';x.lineWidth=7;x.beginPath();x.moveTo(bx-190,880);x.quadraticCurveTo(bx-170,by+170,bx,by+150);x.quadraticCurveTo(bx+170,by+170,bx+190,880);x.fill();x.stroke();
 for(let i=0;i<5;i++){x.strokeStyle='#F2B33D';x.lineWidth=8;x.beginPath();x.moveTo(bx-140+i*70,by+260);x.lineTo(bx-150+i*72,880);x.stroke()}
 // brazo señalando (se mueve)
 const wag=Math.sin(t*5)*0.12-0.1;x.save();x.translate(bx+120,by+250);x.rotate(wag);
 x.fillStyle='#8E5BA8';x.strokeStyle='#2A1F1A';x.lineWidth=7;x.beginPath();x.roundRect(0,-30,230,60,30);x.fill();x.stroke();
 ell(255,0,36,30,'#F2C9A0',1);x.fillStyle='#F2C9A0';x.beginPath();x.roundRect(270,-12,70,24,12);x.fill();x.stroke();x.restore();
 // cabeza
 ell(bx-115,by-140,60,60,'#C9C4C0',1); // moño
 ell(bx,by,150,160,'#F2C9A0',1);
 x.fillStyle='#C9C4C0';x.beginPath();x.ellipse(bx,by-95,150,80,0,Math.PI,0);x.fill();x.lineWidth=7;x.strokeStyle='#2A1F1A';x.stroke();
 // gafas
 ell(bx-55,by+5,42,38,'rgba(255,255,255,.5)',1);ell(bx+55,by+5,42,38,'rgba(255,255,255,.5)',1);x.beginPath();x.moveTo(bx-13,by+3);x.lineTo(bx+13,by+3);x.stroke();
 if(blink){x.beginPath();x.moveTo(bx-72,by+8);x.lineTo(bx-38,by+8);x.moveTo(bx+38,by+8);x.lineTo(bx+72,by+8);x.stroke()}
 else{ell(bx-55,by+8,9,11,'#2A1F1A');ell(bx+55,by+8,9,11,'#2A1F1A')}
 ell(bx-95,by+60,22,13,'rgba(226,87,76,.35)');ell(bx+95,by+60,22,13,'rgba(226,87,76,.35)');
 // boca
 x.fillStyle='#7A2E2A';x.beginPath();x.ellipse(bx,by+85,34,6+talk,0,0,7);x.fill();x.stroke();
}
window.draw=function(t){
 const k=S.findLastIndex(s=>t>=s[0]);let s='';
 if(k>=0){const [a,b,txt]=S[k];s=txt.slice(0,Math.round(txt.length*cl((t-a)/(b-a))));}
 document.getElementById('txt').textContent=s;
 const bub=document.getElementById('bub');const bo=ez(t/0.35);bub.style.opacity=bo;
 const g=ez((t-7.3)/0.45),gm=document.getElementById('gm');gm.style.opacity=g;gm.style.transform=`translateY(${(1-g)*-120}px) rotate(${(1-g)*-8+2}deg)`;
 const cta=ez((t-8.6)/0.5);document.getElementById('cta').style.opacity=cta;
 x.clearRect(0,0,1080,880);abuela(t);
 if(t>7.3){const q=ez((t-7.3)/.4);x.save();x.globalAlpha=q;x.fillStyle='#E2574C';x.font='900 120px Fr';x.textAlign='center';
  for(let i=0;i<3;i++){x.fillText('?',560+i*150+Math.sin(t*6+i)*10,170+Math.cos(t*5+i)*10-i*20)}x.restore()}
};</script>"""
html = page(1080, 1920, "#BFE3E0", body, js)
st = [float(a) for a in sys.argv[1:]]
asyncio.run(video(html, "ejemplo2_humor_abuela.mp4", D, "funky", pops=(0.5, 3.0, 5.0, 7.3), stills=st))
