"""Plantilla común para fichas animadas de 18 s (estilo Bitácora).
Uso: from fichalib import ficha; ficha(num, tag, h1, sub, card_who, card_html, head, rows, note, leccion, prompt, js)
js debe definir window.draw(t) y usar el canvas #c (866x420). Las filas de la tabla tienen id r0..r2.
"""
import asyncio, subprocess, sys, os
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/bitacora")
from playwright.async_api import async_playwright
from gen import BASE
import music, numpy as np

COMMON_JS = r'''
function manometro(X,Y,r,val,max,unit,label,dec){ // aguja analoga + display
 x.fillStyle='#555';x.fillRect(X-6,Y+r-2,12,18);
 x.beginPath();x.arc(X,Y,r+6,0,7);x.fillStyle='#B0B0B0';x.fill();x.lineWidth=3;x.strokeStyle='#1E1E1E';x.stroke();
 x.beginPath();x.arc(X,Y,r,0,7);x.fillStyle='#FFFDF7';x.fill();
 const a0=Math.PI*0.75,a1=Math.PI*2.25;
 for(let i=0;i<=10;i++){const a=a0+(a1-a0)*i/10;x.strokeStyle='#1E1E1E';x.lineWidth=i%5?1.5:3;x.beginPath();x.moveTo(X+Math.cos(a)*(r-3),Y+Math.sin(a)*(r-3));x.lineTo(X+Math.cos(a)*(r-(i%5?9:14)),Y+Math.sin(a)*(r-(i%5?9:14)));x.stroke()}
 if(r>=50){x.font='600 '+Math.round(r*0.2)+'px Inter';x.fillStyle='#555';[0,0.5,1].forEach(f=>{const a=a0+(a1-a0)*f;x.fillText(String(+(max*f).toFixed(1)).replace('.',','),X+Math.cos(a)*(r-24),Y+Math.sin(a)*(r-24)+4)})}
 const a=a0+(a1-a0)*Math.max(0,Math.min(1,val/max));x.strokeStyle='#E63946';x.lineWidth=3;x.beginPath();x.moveTo(X,Y);x.lineTo(X+Math.cos(a)*(r-12),Y+Math.sin(a)*(r-12));x.stroke();
 x.fillStyle='#1E1E1E';x.beginPath();x.arc(X,Y,5,0,7);x.fill();
 T(fmt(val,dec===undefined?1:dec)+' '+unit,X,Y+r*0.55,'700 '+Math.round(r*0.24)+'px Inter');
 if(label)T(label,X,Y-r-12,'700 13px Inter')}

// Grafica de tendencia
function chart(o){const {X,Y,W,H}=o,px=X+46,py=Y+26,pw=W-60,ph=H-50;
 rr(X,Y,W,H,12,'#FFFDF7',1);T(o.title,X+W/2,Y+19,'700 15px Inter','#2F6DB5');
 const sx=v=>px+(v-o.xmin)/(o.xmax-o.xmin)*pw,sy=v=>py+ph-(v-o.ymin)/(o.ymax-o.ymin)*ph;
 (o.bands||[]).forEach(b=>{x.fillStyle=b.col;x.fillRect(px,sy(b.y2),pw,sy(b.y1)-sy(b.y2))});
 x.strokeStyle='#ccc';x.lineWidth=1;x.font='600 11px Inter';x.fillStyle='#555';
 o.yt.forEach(v=>{x.beginPath();x.moveTo(px,sy(v));x.lineTo(px+pw,sy(v));x.stroke();x.textAlign='right';x.fillText(String(v).replace('.',','),px-4,sy(v)+4)});
 (o.xt||[]).forEach(v=>{x.textAlign='center';x.fillText(String(v).replace('.',',')+(o.xu||''),sx(v),py+ph+14)});x.textAlign='center';
 x.strokeStyle='#1E1E1E';x.lineWidth=2;x.beginPath();x.moveTo(px,py);x.lineTo(px,py+ph);x.lineTo(px+pw,py+ph);x.stroke();
 if(o.xlabel)T(o.xlabel,px+pw/2,Y+H-4,'600 11px Inter','#555');x.save();x.translate(X+12,py+ph/2);x.rotate(-Math.PI/2);T(o.ylabel,0,0,'600 11px Inter','#555');x.restore();
 (o.hl||[]).forEach(h=>{x.setLineDash([7,5]);x.strokeStyle=h.col;x.lineWidth=2.5;x.beginPath();x.moveTo(px,sy(h.y));x.lineTo(px+pw,sy(h.y));x.stroke();x.setLineDash([]);T(h.lab,px+6,sy(h.y)-5,'700 12px Inter',h.col,'left')});
 o.series.forEach(se=>{if(se.pts.length<2)return;x.strokeStyle=se.col;x.lineWidth=se.w||4;x.beginPath();se.pts.forEach((q,i)=>{const a=sx(q[0]),b=sy(q[1]);i?x.lineTo(a,b):x.moveTo(a,b)});x.stroke();
  const l=se.pts[se.pts.length-1];if(se.dot){x.fillStyle=se.col;x.beginPath();x.arc(sx(l[0]),sy(l[1]),6,0,7);x.fill()}if(se.lab)T(se.lab,sx(l[0])+(se.lx||8),sy(l[1])+(se.ly||4),'700 13px Inter',se.col,'left')});
 return {sx,sy}}

// Instrumentos de campo
function lcd(X,Y,W,H,val,unit,col){rr(X,Y,W,H,6,'#C9D6C3',0);x.lineWidth=3;x.strokeStyle='#1E1E1E';x.strokeRect(X,Y,W,H);
 let fs=Math.round(H*0.6);const uf=Math.round(H*0.3);x.font='700 '+uf+'px Inter';const uw=unit?x.measureText(unit).width+4:0;
 do{x.font='700 '+fs+'px Inter';fs--}while(x.measureText(val).width>W-12-uw&&fs>8);
 x.fillStyle=col||'#1E1E1E';x.textAlign='right';x.fillText(val,X+W-6-uw,Y+H*0.72);
 if(unit){x.font='700 '+uf+'px Inter';x.fillText(unit,X+W-5,Y+H*0.72)}x.textAlign='center'}
function multimetro(X,Y,val,unit,mode,col,leads){x.save();
 if(leads){x.lineWidth=4;x.strokeStyle='#E63946';x.beginPath();x.moveTo(X+80,Y+187);x.quadraticCurveTo(X+80,Y+235,leads[0][0],leads[0][1]);x.stroke();
  x.strokeStyle='#1E1E1E';x.beginPath();x.moveTo(X+30,Y+187);x.quadraticCurveTo(X+30,Y+240,leads[1][0],leads[1][1]);x.stroke()}
 rr(X,Y,110,205,16,'#F2C230',1);rr(X+8,Y+8,94,189,10,'#2B2B2B',0);
 lcd(X+14,Y+16,82,46,val,unit,col);
 x.font='700 12px Inter';x.fillStyle='#FFE14D';x.fillText(mode,X+55,Y+80);
 x.fillStyle='#555';x.beginPath();x.arc(X+55,Y+125,30,0,7);x.fill();x.strokeStyle='#ddd';x.lineWidth=3;x.stroke();
 x.save();x.translate(X+55,Y+125);x.rotate(-0.6);x.fillStyle='#ddd';x.fillRect(-3,-28,6,24);x.restore();
 [[X+30,'#1E1E1E'],[X+55,'#555'],[X+80,'#E63946']].forEach(([cx,c])=>{x.fillStyle=c;x.beginPath();x.arc(cx,Y+180,7,0,7);x.fill()});x.restore()}
function pinza(X0,Y0,val,unit,col,sc){ // X0,Y0 = centro de la mordaza
 sc=sc||1;x.save();x.translate(X0,Y0);x.scale(sc,sc);const X=0,Y=0;
 x.lineWidth=14;x.strokeStyle='#1E1E1E';x.beginPath();x.arc(X,Y,30,-1.25,4.4);x.stroke();
 x.lineWidth=9;x.strokeStyle='#F28C28';x.beginPath();x.arc(X,Y,30,-1.25,4.4);x.stroke();
 rr(X-48,Y+28,96,150,14,'#F28C28',1);rr(X-41,Y+36,82,134,9,'#2B2B2B',0);
 lcd(X-37,Y+44,74,40,val,unit,col);x.font='700 11px Inter';x.fillStyle='#FFE14D';x.fillText('A ∿ PINZA',X,Y+98);
 x.fillStyle='#555';x.beginPath();x.arc(X,Y+132,20,0,7);x.fill();x.strokeStyle='#ddd';x.lineWidth=2;x.stroke();x.restore()}

// Repaso guiado 13,2 a 18 s
const TOUR=[['tcard',13.3,14.6],['ttab',14.6,16.0],['tlec',16.0,17.0],['tprm',17.0,18.1]];
function tour(tt){
 const on=tt>13.2;
 TOUR.forEach(([id,a,b])=>{const e=document.getElementById(id);if(!e)return;const act=tt>=a&&tt<b;
  e.style.transition='none';e.style.transform=act?'scale(1.025)':'';e.style.boxShadow=act?'0 0 0 6px #FFE14D, 0 10px 30px rgba(0,0,0,.25)':'';
  e.style.opacity=(on&&!act)?'0.45':'1';e.style.position='relative';e.style.zIndex=act?'5':'';e.style.background=(id=='tlec'&&act)?'#FFF6C7':(id=='tlec'?'':e.style.background)});
 const cv=document.getElementById('c').parentElement;cv.style.opacity=on?'0.45':'1';
 if(tt>=14.6&&tt<16.0){const i=Math.min(2,Math.floor((tt-14.6)/0.47));for(let j=0;j<3;j++){const r=document.getElementById('r'+j);if(r)r.className=j==i?'on':''}}
 const sv=document.getElementById('tsave');if(sv){const b=tt>=17.0?1+0.08*Math.abs(Math.sin((tt-17)*6)):1;sv.style.transform='scale('+b+')';sv.style.color=tt>=17?'#FF6B2C':''}
 let bn=document.getElementById('tbanner');
 if(!bn){bn=document.createElement('div');bn.id='tbanner';bn.style.cssText='position:absolute;left:50%;top:330px;transform:translateX(-50%);background:#1E1E1E;color:#FFE14D;font-family:Marker;font-size:34px;padding:10px 28px;border-radius:14px;z-index:9;white-space:nowrap';document.body.appendChild(bn)}
 const lab=[[13.2,'Repaso: lo que debes recordar ↓'],[14.6,'Los números clave ↓'],[16.0,'La lección ↓'],[17.0,'Pruébalo con tu IA ↓']].filter(z=>tt>=z[0]).pop();
 bn.style.display=on?'block':'none';if(lab)bn.textContent=lab[1];
}

const c=document.getElementById('c'),x=c.getContext('2d');
const ez=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
const fmt=(v,d)=>v.toFixed(d).replace('.',',');
function rr(X,Y,W,H,r,f,s){x.beginPath();x.roundRect(X,Y,W,H,r);x.fillStyle=f;x.fill();if(s){x.lineWidth=4;x.strokeStyle='#1E1E1E';x.stroke()}}
function T(s,X,Y,f,col,al){x.font=f;x.fillStyle=col||'#1E1E1E';x.textAlign=al||'center';x.fillText(s,X,Y);x.textAlign='center'}
function phase(tt){const t=Math.min(tt,13.19);const k=Math.min(3,Math.floor(t/3.3));return [k,(t-k*3.3)/3.3,t]}
function rowsOn(k,tt,map){for(let i=0;i<3;i++){const e=document.getElementById('r'+i);if(e)e.className=(map[k]===i)?'on':''}}
'''

def ficha(num, tag, h1, sub, card_who, card_html, head, rows, note, leccion, prompt, js, still=9.0, h1size=44):
    out = os.path.dirname(os.path.abspath(__file__)) + f"/ficha{num}"
    os.makedirs(out, exist_ok=True)
    trs = "".join(f'<tr id="r{i}">' + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for i, r in enumerate(rows))
    ths = "".join(f"<td>{h}</td>" for h in head)
    body = f'''<div class="num" style="font-size:40px">Ficha #{num}</div><span class="tag">FICHA DE CAMPO · {tag}</span>
<h1 style="font-size:{h1size}px;margin-top:16px">{h1}</h1>
<div style="font-family:Kalam;font-size:26px;margin-top:4px">{sub}</div>
<div style="position:relative;margin-top:10px;border:5px solid #FF6B2C;border-radius:14px;background:#FFFDF7;padding:6px">
<canvas id="c" width="866" height="420" style="display:block"></canvas></div>
<div id="tcard" class="card" style="margin-top:12px;padding:12px 22px"><div class="who">{card_who}</div>
<p style="font-size:24px;line-height:1.3">{card_html}</p></div>
<table id="ttab" style="width:100%;border-collapse:collapse;margin-top:12px;font-family:Kalam;font-size:23px;text-align:center;background:#FFFDF7">
<tr style="background:#1E1E1E;color:#FFE14D;font-family:Marker;font-size:19px">{ths}</tr>{trs}</table>
<style>table td{{border:3px solid #FF6B2C;padding:0}} tr.on td{{background:#FFE14D;font-weight:700}}</style>
<div style="font-family:Kalam;font-size:16px;margin-top:4px;color:#666">{note}</div>
<div id="tlec" style="font-family:Kalam;font-size:24px;margin-top:8px;line-height:1.25;border-radius:12px;padding:0 6px"><b style="color:#FF6B2C">Lección:</b> {leccion}</div>
<div id="tprm" class="card" style="margin-top:8px;padding:8px 22px;border-color:#2F6DB5"><div class="who">PROMPT IA (ChatGPT · Copilot · Gemini)</div>
<p style="font-size:22px;line-height:1.25">"{prompt}"</p></div>
<div style="position:absolute;left:0;right:0;bottom:-36px;display:flex;justify-content:space-between;font-family:Kalam;font-weight:700;font-size:27px"><span><svg width="36" height="36" style="vertical-align:-8px;margin-right:8px" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" fill="none"><rect width="100" height="100" rx="20" fill="#1B2127"/><path d="M70 25H42A12.5 12.5 0 0 0 42 50H58A12.5 12.5 0 0 1 58 75H36" stroke="#FF7A2F" stroke-width="12"/><path d="M73 15V35" stroke="#FFFFFF" stroke-width="6"/><circle cx="26" cy="75" r="7" fill="#FFFFFF"/></svg>Samuel Sánchez · <span style="color:#FF6B2C">IA con Samuel</span></span><span id="tsave" style="display:inline-block">Guárdala para el taller 📌</span></div>'''
    JS = "<script>" + COMMON_JS + js + "\nconst _d=window.draw;window.draw=function(t){_d(t);tour(t)};</script>"
    static = [float(a) for a in sys.argv[1:]] or None
    asyncio.run(_render(num, out, body, JS, static, still))

async def _render(num, out, body, JS, static, still, D=18.0, FPS=30):
    html = f"/home/claude/bitacora/ficha{num}.html"
    open(html, "w").write(BASE.replace("BODY", body).replace("height:1350px", "height:1440px").replace("</body>", JS + "</body>"))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1440})
        await pg.goto("file://" + html); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
        if static is not None:
            for s in static:
                await pg.evaluate(f"draw({s})"); await pg.screenshot(path=f"{out}/frame_{s}.jpg", type="jpeg", quality=90)
            await b.close(); return
        tmp = out + "/v_tmp.mp4"
        ff = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",tmp], stdin=subprocess.PIPE)
        for f in range(int(D*FPS)):
            await pg.evaluate(f"draw({f/FPS})"); ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
        await pg.evaluate(f"draw({still})"); await pg.screenshot(path=out+"/imagen_linkedin.jpg", type="jpeg", quality=92)
        await b.close(); ff.stdin.close(); ff.wait()
    SR = music.SR; s = np.zeros(int(D*SR))
    for k in (3.3, 6.6, 9.9):
        cl = music.clank(); i = int(k*SR); s[i:i+len(cl)] += cl[:len(s)-i]
    music.write(out+"/m.wav", music.mix(D, os.environ.get("MUSIC") or music.style_for(int(num)), sfx=s))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",tmp,"-i",out+"/m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out+"/video_linkedin.mp4"], check=True)
    for f in (tmp, out+"/m.wav"): os.remove(f)
