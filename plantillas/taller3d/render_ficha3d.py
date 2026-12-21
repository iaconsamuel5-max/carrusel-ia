"""Render de una ficha 3D (HTML con window.draw(t)). Uso: python render.py ficha.html salida [t1 t2 ... = solo cuadros]"""
import sys,os,subprocess,http.server,threading,functools
from playwright.sync_api import sync_playwright
sys.path.insert(0,"/home/claude/carrusel-ia/plantillas/estilos");import music,numpy as np
src,out=sys.argv[1:3];st=[float(a) for a in sys.argv[3:]];D,FPS=18.0,30;STILL=float(os.environ.get("STILL","8.6"))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=os.path.dirname(os.path.abspath(src))));threading.Thread(target=srv.serve_forever,daemon=True).start()
os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);pg=b.new_page(viewport={"width":1080,"height":1440})
    pg.on("pageerror",lambda e:print("ERR",e));pg.on("console",lambda m:print(m.text) if m.type=="error" else None)
    pg.goto(f"http://127.0.0.1:{srv.server_port}/{os.path.basename(src)}");pg.wait_for_function("window.READY===true",timeout=60000)
    if st:
        for t in st:pg.evaluate(f"draw({t})");pg.screenshot(path=f"{out}/f_{t}.png")
        b.close();sys.exit()
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p",out+"/_v.mp4"],stdin=subprocess.PIPE)
    for f in range(int(D*FPS)):pg.evaluate(f"draw({f/FPS})");ff.stdin.write(pg.screenshot(type="jpeg",quality=93))
    pg.evaluate(f"draw({STILL})");pg.screenshot(path=out+"/imagen_linkedin.jpg",type="jpeg",quality=93);b.close();ff.stdin.close();ff.wait()
s=np.zeros(int(D*music.SR))
for k in [float(x) for x in os.environ.get("CLK","1.6,5.4,9.4,13.2").split(",")]:
    c=music.clank();i=int(k*music.SR);s[i:i+len(c)]+=c[:len(s)-i]
music.write(out+"/_a.wav",music.mix(D,os.environ.get("MUSIC","industrial"),sfx=s))
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",out+"/_v.mp4","-i",out+"/_a.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out+"/video_linkedin.mp4"],check=True)
os.remove(out+"/_v.mp4");os.remove(out+"/_a.wav")
