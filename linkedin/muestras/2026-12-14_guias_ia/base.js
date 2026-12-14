// Utilidades comunes para las muestras animadas (canvas 1080x1440)
const C=document.getElementById('c'),x=C.getContext('2d');const W=1080,H=1440;
const NAVY='#0F1B2D',BLUE='#00A8E8',WHITE='#F4F7FA',AMB='#F2A900',RED='#E63946',GRN='#2EC27E';
const cl=(v,a,b)=>Math.max(a,Math.min(b,v));
const ease=t=>{t=cl(t,0,1);return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2};
const prog=(t,a,b)=>ease((t-a)/(b-a));
function T(s,X,Y,font,col,al,alpha){x.save();x.globalAlpha*=alpha===undefined?1:cl(alpha,0,1);x.font=font;x.fillStyle=col||WHITE;x.textAlign=al||'center';x.fillText(s,X,Y);x.restore()}
function rr(X,Y,w,h,r,fill,stroke,lw){x.beginPath();x.roundRect(X,Y,w,h,r);if(fill){x.fillStyle=fill;x.fill()}if(stroke){x.lineWidth=lw||3;x.strokeStyle=stroke;x.stroke()}}
function bg(){const g=x.createRadialGradient(850,120,50,540,720,1100);g.addColorStop(0,'#17406A');g.addColorStop(1,NAVY);x.fillStyle=g;x.fillRect(0,0,W,H);
 x.strokeStyle='rgba(0,168,232,.06)';x.lineWidth=1;for(let i=0;i<W;i+=60){x.beginPath();x.moveTo(i,0);x.lineTo(i,H);x.stroke()}for(let j=0;j<H;j+=60){x.beginPath();x.moveTo(0,j);x.lineTo(W,j);x.stroke()}}
function header(tag,t){T(tag,70,90,'800 26px Inter',BLUE,'left');rr(860,58,150,46,23,'rgba(0,168,232,.15)',BLUE,2);T('IA con Samuel',935,89,'700 20px Inter',WHITE)}
function footer(s){T(s,540,1400,'600 21px Inter','#8FA6BF')}
function wrap(s,X,Y,maxw,lh,font,col,al,alpha){x.font=font;const w=s.split(' ');let line='',yy=Y;for(const word of w){const t=line?line+' '+word:word;if(x.measureText(t).width>maxw&&line){T(line,X,yy,font,col,al,alpha);line=word;yy+=lh}else line=t}T(line,X,yy,font,col,al,alpha);return yy}
window.READY=true;
