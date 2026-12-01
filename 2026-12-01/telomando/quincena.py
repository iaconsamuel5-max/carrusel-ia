"""Reel 2026-12-01 · humor · La quincena (Te lo mando así). Patrón de ej2.py + personaje ÉL de personajes.py."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "plantillas", "frases"))
from base import page
from render import video
from personajes import persona, JS_BASE, HEADCSS
D = 10.5
P1 = "La *quincena* llega en la mañana, me saluda…".split()
P2 = "…y a las 3 p. m. ya se despidió.".split()
def spans(ws, off):
    out = []
    for i, w in enumerate(ws):
        cls = ' class="k"' if w.startswith("*") else ""
        out.append(f'<span id="w{off+i}"{cls} style="display:inline-block;opacity:0">{w.strip("*")}</span>')
    return " ".join(out)
el = dict(skin="#8D5A3B", hair="#1E1E1E", shirt="#2F5D8A", kind="hombre", s=0.95)
body = f"""<style>{HEADCSS}
.top{{position:absolute;top:130px;left:60px;right:60px;text-align:center;font:900 84px/1.1 Fr}}
.top .k{{color:#E2574C;background:linear-gradient(transparent 60%,#FFD84D 60%);padding:0 8px}}
.p2{{position:absolute;top:430px;left:40px;right:40px;text-align:center;font:700 78px/1.1 Cav;color:#2A1F1A}}
#cv{{position:absolute;left:0;top:560px}}
#svg{{position:absolute;left:0;top:0}}
#cta{{position:absolute;top:1712px;left:0;right:0;text-align:center;font:900 44px Nu}}
</style>
<div class="top">{spans(P1,0)}</div>
<div class="p2">{spans(P2,len(P1))}</div>
<canvas id="cv" width="1080" height="1130"></canvas>
<svg id="svg" width="1080" height="1920">
 <g id="sm">{persona("a", 190, 1200, mouth="smile", **el)}</g>
 <g id="fl" style="opacity:0">{persona("b", 190, 1200, mouth="flat", **el)}</g>
</svg>
<div id="cta">Envíaselo al compañero de quincena 💸</div>"""
js = "<script>" + JS_BASE + r"""
const N1=%d,N2=%d;
const c=$('cv'),x=c.getContext('2d');
const K='#2A1F1A';
function rr(X,Y,w,h,r,f){x.beginPath();x.roundRect(X,Y,w,h,r);x.fillStyle=f;x.fill();x.lineWidth=7;x.strokeStyle=K;x.stroke()}
function ell(X,Y,a,b,f,s){x.beginPath();x.ellipse(X,Y,a,b,0,0,7);if(f){x.fillStyle=f;x.fill()}if(s){x.lineWidth=6;x.strokeStyle=K;x.stroke()}}
function face(X,Y,s,t,mood){ // ojitos y sonrisa
 const bl=((t+X/100)%%2.7)<0.12;
 if(bl){x.lineWidth=5;x.strokeStyle=K;x.beginPath();x.moveTo(X-22*s,Y);x.lineTo(X-10*s,Y);x.moveTo(X+10*s,Y);x.lineTo(X+22*s,Y);x.stroke()}
 else{ell(X-16*s,Y,5*s,7*s,K);ell(X+16*s,Y,5*s,7*s,K)}
 x.lineWidth=5;x.strokeStyle=K;x.beginPath();x.arc(X,Y+10*s,14*s,0.15*Math.PI,0.85*Math.PI);x.stroke();
}
function bill(X,Y,s,rot,t,wave){
 x.save();x.translate(X,Y);x.rotate(rot);x.scale(s,s);
 // mano que saluda
 if(wave){x.save();x.translate(105,-30);x.rotate(Math.sin(t*12)*0.6-0.3);x.lineWidth=6;x.strokeStyle=K;x.beginPath();x.moveTo(0,0);x.lineTo(0,-45);x.stroke();ell(0,-55,16,16,'#6BBF59',1);x.restore()}
 rr(-110,-58,220,116,14,'#6BBF59');rr(-92,-42,184,84,10,'#8ED37E');
 x.fillStyle=K;x.font='900 34px Nu';x.textAlign='center';x.fillText('$',-62,12);x.fillText('$',62,12);
 face(0,-6,1,t);x.restore();
}
const DEST=[[190,'🏠','Arriendo'],[540,'💡','Servicios'],[890,'🛒','La tienda']];
const WX=650,WY=700;
function wallet(open,t){rr(WX-230,WY-120,460,290,34,'#7A4E33');}
function walletFront(){rr(WX-230,WY-30,460,200,34,'#A86E47');x.setLineDash([14,12]);x.lineWidth=4;x.strokeStyle='#F3D9B8';x.beginPath();x.roundRect(WX-208,WY-10,416,160,24);x.stroke();x.setLineDash([]);ell(WX+170,WY+70,20,20,'#E0B13A',1)}
function clock(t){
 const X=190,Y=330,r=72;
 const tt=ez((t-3.0)/1.6);const hrs=8+7*tt;
 ell(X,Y,r,r,'#fff',1);x.lineWidth=6;x.strokeStyle=K;
 const ah=(hrs%%12)/12*Math.PI*2-Math.PI/2,am=(hrs%%1)*Math.PI*2-Math.PI/2+tt*7*Math.PI*2;
 x.beginPath();x.moveTo(X,Y);x.lineTo(X+Math.cos(ah)*38,Y+Math.sin(ah)*38);x.stroke();
 x.lineWidth=4;x.beginPath();x.moveTo(X,Y);x.lineTo(X+Math.cos(am)*56,Y+Math.sin(am)*56);x.stroke();ell(X,Y,7,7,K);
 x.fillStyle=K;x.font='900 38px Nu';x.textAlign='center';x.fillText(t<4.6?'8:00 a. m.':'3:00 p. m.',X,Y+r+50);
}
function coin(t){
 const a=ez((t-6.9)/0.5);if(a<=0)return;
 const Y=WY-60-a*200+Math.sin(t*4)*6;
 ell(WX,Y,62,62,'#F2C744',1);ell(WX,Y,44,44,'#F7D96A',0);face(WX,Y-6,0.9,t);
 const b=ez((t-7.4)/0.4);if(b<=0)return;
 x.save();x.globalAlpha=b;x.translate(WX+90,Y-150);x.rotate(-0.04);
 rr(0,0,330,110,30,'#fff');x.fillStyle='#fff';x.beginPath();x.moveTo(30,105);x.lineTo(10,150);x.lineTo(80,105);x.fill();x.lineWidth=7;x.strokeStyle=K;x.beginPath();x.moveTo(30,110);x.lineTo(10,150);x.lineTo(80,110);x.stroke();
 x.fillStyle=K;x.font='700 64px Cav';x.textAlign='center';x.fillText('yo me quedo',165,74);x.restore();
}
window.draw=function(t){
 // palabras
 for(let i=0;i<N1;i++){const e=ez((t-0.1-i*0.14)/0.3),w=$('w'+i);w.style.opacity=e;w.style.transform=`translateY(${(1-e)*30}px)`}
 for(let i=0;i<N2;i++){const e=ez((t-2.9-i*0.16)/0.3),w=$('w'+(N1+i));w.style.opacity=e;w.style.transform=`translateY(${(1-e)*30}px)`}
 blink('a',t,0);blink('b',t,0);
 const sad=ez((t-5.2)/0.4);O('sm',1-sad);O('fl',sad);
 T('a_head',`rotate(${Math.sin(t*2)*3}deg)`);T('b_head',`rotate(${-6+Math.sin(t*1.5)*2}deg)`);
 x.clearRect(0,0,1080,1130);
 // destinos
 DEST.forEach(([X,e,l],i)=>{const a=ez((t-3.2-i*0.12)/0.35);if(a<=0)return;x.save();x.globalAlpha=a;x.translate(X,110);x.scale(0.6+0.4*a,0.6+0.4*a);
  rr(-150,-62,300,124,24,'#fff');x.font='54px Noto Color Emoji';x.textAlign='center';x.fillText(e,-100,18);
  x.fillStyle=K;x.font='900 40px Nu';x.textAlign='left';x.fillText(l,-62,14);
  // rebote al recibir
  x.restore();});
 clock(t);
 const op=ez((t-0.05)/0.6);
 wallet(op,t);
 // billetes
 for(let i=0;i<3;i++){
  const t0=3.7+i*1.0,f=ez((t-t0)/0.85);
  const hx=WX-100+i*100,hy=WY-120-op*40-i*10;
  if(f<=0){bill(hx,hy+Math.sin(t*5+i)*6,0.95,(i-1)*0.18,t,t>0.9)}
  else if(f<1){const [dx]=DEST[i];const X=hx+(dx-hx)*f,Y=hy+(110-hy)*f-Math.sin(f*Math.PI)*180;bill(X,Y,0.95*(1-0.75*f),(i-1)*0.18+f*6.3,t,true)}
 }
 walletFront();
 coin(t);
 // brillo en el destino cuando llega
 for(let i=0;i<3;i++){const g=(t-(3.7+i+0.85));if(g>0&&g<0.5){x.save();x.globalAlpha=1-g/0.5;x.strokeStyle='#E2574C';x.lineWidth=8;x.beginPath();x.arc(DEST[i][0],110,90+g*50,0,7);x.stroke();x.restore()}}
 const sw=ez((t-5.6)/0.4);if(sw>0){x.save();x.globalAlpha=sw;const yy=1110-560+((t*60)%%40);x.fillStyle='#7EC8F2';x.strokeStyle=K;x.lineWidth=4;x.beginPath();x.moveTo(290,yy-30);x.quadraticCurveTo(310,yy,290,yy+8);x.quadraticCurveTo(270,yy,290,yy-30);x.fill();x.stroke();x.restore()}
 O('cta',ez((t-8.4)/0.5));
};</script>""" % (len(P1), len(P2))
html = page(1080, 1920, "#BFE3E0", body, js)
st = [float(a) for a in sys.argv[1:]]
os.chdir(HERE)
asyncio.run(video(html, "reel.mp4", D, "funky", pops=(0.1, 4.55, 5.55, 6.55, 6.9), stills=st))
