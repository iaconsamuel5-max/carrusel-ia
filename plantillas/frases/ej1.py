import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))), sys
from base import page
from render import video
D = 9.0
words = "Cansarte no es rendirte.".split()
l1 = " ".join(f'<span class="w" id="w{i}">{w}</span>' for i, w in enumerate(words))
body = f"""
<style>
.top{{position:absolute;top:190px;left:70px;right:70px;text-align:center;font:900 132px/1.02 Fr}}
.w{{display:inline-block}} #w3{{color:#E2574C}}
#cv{{position:absolute;left:190px;top:560px}}
#l2{{position:absolute;top:1380px;left:60px;right:60px;text-align:center;font:700 96px/1.0 Cav;color:#3B5B8C}}
#cta{{position:absolute;top:1700px;left:0;right:0;text-align:center;font:700 40px Nu}}
</style>
<div class="top">{l1}</div>
<canvas id="cv" width="700" height="790"></canvas>
<div id="l2">Hasta el celular se apaga<br>para cargar.</div>
<div id="cta">Envíaselo a quien hoy lo necesita 💛</div>"""
js = r"""<script>
const c=document.getElementById('cv'),x=c.getContext('2d');
const cl=(v)=>Math.max(0,Math.min(1,v)), ez=(v)=>{v=cl(v);return v*v*(3-2*v)};
function rr(X,Y,W,H,r,f,s,lw){x.beginPath();x.roundRect(X,Y,W,H,r);if(f){x.fillStyle=f;x.fill()}if(s){x.lineWidth=lw||8;x.strokeStyle=s;x.stroke()}}
function lvl(t){return t<2.8?3:3+97*ez((t-2.8)/3.2)}
function col(l){return l<20?'#E2574C':l<60?'#F2B33D':'#4CAF6E'}
window.draw=function(t){
 for(let i=0;i<4;i++){const e=ez((t-0.05-i*0.14)/0.25),el=document.getElementById('w'+i);el.style.opacity=e;el.style.transform=`translateY(${(1-e)*40}px)`}
 const r=ez((t-3.0)/1.6);document.getElementById('l2').style.clipPath=`inset(0 ${100-r*100}% 0 0)`;
 const cta=ez((t-6.6)/.5);document.getElementById('cta').style.opacity=cta;document.getElementById('cta').style.transform=`scale(${.9+.1*cta})`;
 x.clearRect(0,0,700,790);
 const ph=ez(t/0.5), bob=Math.sin(t*2.2)*6, cx=350;
 x.save();x.globalAlpha=ph;x.translate(0,bob+(1-ph)*60);
 // sombra
 x.fillStyle='rgba(42,31,26,.12)';x.beginPath();x.ellipse(cx,700,200,26,0,0,7);x.fill();
 // telefono
 rr(cx-160,40,320,600,48,'#2A1F1A');rr(cx-142,62,284,556,34,'#1D2A3A');
 rr(cx-40,74,80,14,7,'#2A1F1A');
 const L=lvl(t), k=col(L);
 // pila
 const bx=cx-80,by=250,bw=160,bh=250;
 rr(cx-30,by-26,60,26,8,'#EDE3D6');rr(bx,by,bw,bh,22,null,'#EDE3D6',10);
 const blink=(t<2.8&&Math.floor(t*3)%2==0)?0.35:1;
 const fh=(bh-24)*L/100;x.globalAlpha=ph*blink;rr(bx+12,by+bh-12-fh,bw-24,Math.max(fh,8),12,k);x.globalAlpha=ph;
 x.fillStyle='#EDE3D6';x.font='900 60px Fr';x.textAlign='center';x.fillText(Math.round(L)+'%',cx,180);
 // rayo
 if(t>2.8){const s=ez((t-2.8)/.3);x.save();x.translate(cx,by+bh/2);x.scale(s,s);x.fillStyle='#FFE14D';x.strokeStyle='#2A1F1A';x.lineWidth=5;
  x.beginPath();x.moveTo(10,-70);x.lineTo(-38,8);x.lineTo(-4,8);x.lineTo(-14,70);x.lineTo(38,-10);x.lineTo(4,-10);x.closePath();x.fill();x.stroke();x.restore()}
 // cable
 const cy=790-ez((t-1.9)/0.8)*150;
 x.strokeStyle='#F4EDE4';x.lineWidth=16;x.lineCap='round';x.beginPath();x.moveTo(cx,cy+40);x.bezierCurveTo(cx,cy+120,cx+260,cy+60,cx+300,800);x.stroke();
 rr(cx-26,cy-4,52,48,10,'#F4EDE4','#2A1F1A',5);
 x.restore();
 // corazones al final
 if(t>6.0){for(let i=0;i<7;i++){const u=t-6.0-i*0.12;if(u<0)continue;const a=cl(1-u/1.6),yy=600-u*260,xx=cx+Math.sin(i*2.1)*230+Math.sin(u*4+i)*14;
  x.globalAlpha=a;x.fillStyle=i%2?'#E2574C':'#F2B33D';x.font='60px "Noto Color Emoji"';x.fillText(i%2?'💛':'✨',xx,yy);}x.globalAlpha=1}
};</script>"""
html = page(1080, 1920, "linear-gradient(170deg,#FFF6EA 0%,#FFE3D1 100%)", body, js)
st = [float(a) for a in sys.argv[1:]]
asyncio.run(video(html, "ejemplo1_frase_animada.mp4", D, "romantic", pops=(3.0,), stills=st))
