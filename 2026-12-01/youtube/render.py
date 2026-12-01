"""Render del Short 2026-12-01. Uso: python3 render.py [t1 t2 ...] para cuadros fijos."""
import subprocess, sys, os, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,"..","..","plantillas","estilos"))
from playwright.sync_api import sync_playwright
import music
D=28.0; FPS=30
only=[float(a) for a in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.goto("file://"+HERE+"/short.html");pg.wait_for_function("window.isReady()");pg.wait_for_timeout(300)
    if only:
        for t in only:
            pg.evaluate(f"draw({t})");pg.screenshot(path=f"/tmp/claude-0/-home-claude-carrusel-ia/8b41d927-762b-5430-bed5-112d3841c52d/scratchpad/prev_{t}.jpg",type="jpeg",quality=80)
        b.close();sys.exit()
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","/tmp/claude-0/-home-claude-carrusel-ia/8b41d927-762b-5430-bed5-112d3841c52d/scratchpad/v.mp4"],stdin=subprocess.PIPE)
    for i in range(int(D*FPS)):
        pg.evaluate(f"draw({i/FPS})");ff.stdin.write(pg.screenshot(type="jpeg",quality=92))
    b.close();ff.stdin.close();ff.wait()
def pops(times,freq=880):
    o=np.zeros(int(D*music.SR))
    for t0 in times:
        n=int(.12*music.SR);tt=np.arange(n)/music.SR
        music.add(o,np.sin(2*np.pi*(freq+600*np.exp(-tt*40))*tt)*np.exp(-tt/.035),int(t0*music.SR))
    return o
sfx=pops([.2,3.9,8.6,11.2,13.4,15.2,15.5,16.8,19.4,19.9,20.4,20.9,23.5,24.6])
music.write("/tmp/claude-0/-home-claude-carrusel-ia/8b41d927-762b-5430-bed5-112d3841c52d/scratchpad/a.wav",music.mix(D,"synthwave",sfx=sfx,music_vol=.5,sfx_vol=.5))
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/claude-0/-home-claude-carrusel-ia/8b41d927-762b-5430-bed5-112d3841c52d/scratchpad/v.mp4","-i","/tmp/claude-0/-home-claude-carrusel-ia/8b41d927-762b-5430-bed5-112d3841c52d/scratchpad/a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",os.path.join(HERE,"short.mp4")],check=True)
print("ok")
