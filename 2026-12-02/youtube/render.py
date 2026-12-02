"""Render del Short 2026-12-02. Uso: python3 render.py [t1 t2 ...] para cuadros fijos."""
import subprocess, sys, os, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,"..","..","plantillas","estilos"))
from playwright.sync_api import sync_playwright
import music
D=30.0; FPS=30
only=[float(a) for a in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.goto("file://"+HERE+"/short.html");pg.wait_for_function("window.isReady()");pg.wait_for_timeout(300)
    if only:
        for t in only:
            pg.evaluate(f"draw({t})");pg.screenshot(path=f"/tmp/claude-0/-home-claude-carrusel-ia/6e23c0ec-c955-50ff-8b6d-cc2502127289/scratchpad/prev_{t}.jpg",type="jpeg",quality=80)
        b.close();sys.exit()
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","/tmp/claude-0/-home-claude-carrusel-ia/6e23c0ec-c955-50ff-8b6d-cc2502127289/scratchpad/v.mp4"],stdin=subprocess.PIPE)
    for i in range(int(D*FPS)):
        pg.evaluate(f"draw({i/FPS})");ff.stdin.write(pg.screenshot(type="jpeg",quality=92))
    b.close();ff.stdin.close();ff.wait()
def pops(times,freq=880):
    o=np.zeros(int(D*music.SR))
    for t0 in times:
        n=int(.12*music.SR);tt=np.arange(n)/music.SR
        music.add(o,np.sin(2*np.pi*(freq+600*np.exp(-tt*40))*tt)*np.exp(-tt/.035),int(t0*music.SR))
    return o
sfx=pops([.2,1.6,4.0,5.0,8.4,11.4,12.6,14.3,15.8,16.1,16.7,17.3,19.6,20.2,20.8,24.0,25.2])
music.write("/tmp/claude-0/-home-claude-carrusel-ia/6e23c0ec-c955-50ff-8b6d-cc2502127289/scratchpad/a.wav",music.mix(D,"funky",sfx=sfx,music_vol=.5,sfx_vol=.5))
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/claude-0/-home-claude-carrusel-ia/6e23c0ec-c955-50ff-8b6d-cc2502127289/scratchpad/v.mp4","-i","/tmp/claude-0/-home-claude-carrusel-ia/6e23c0ec-c955-50ff-8b6d-cc2502127289/scratchpad/a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",os.path.join(HERE,"short.mp4")],check=True)
print("ok")
