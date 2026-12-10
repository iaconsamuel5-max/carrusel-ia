import asyncio,subprocess,sys,os,numpy as np
sys.path.insert(0,"/home/claude/carrusel-ia/plantillas/estilos");import music
from playwright.async_api import async_playwright
D,FPS=24.0,30
async def main(st):
    srv=subprocess.Popen(["python3","-m","http.server","8811","--bind","127.0.0.1"],cwd="/home/claude/dash",stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);await asyncio.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=await b.new_page(viewport={"width":1080,"height":1440})
            pg.on("pageerror",lambda e:print("pageerror:",e))
            await pg.goto("http://127.0.0.1:8811/dash.html");await pg.wait_for_function("window.READY===true",timeout=60000)
            if st:
                for t in st:await pg.evaluate(f"draw({t})");await pg.screenshot(path=f"d_{t}.jpg",type="jpeg",quality=75)
                await b.close();return
            ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","v.mp4"],stdin=subprocess.PIPE)
            for f in range(int(D*FPS)):await pg.evaluate(f"draw({f/FPS})");ff.stdin.write(await pg.screenshot(type="jpeg",quality=90))
            await pg.evaluate("draw(12.5)");await pg.screenshot(path="portada.jpg",type="jpeg",quality=92)
            await b.close();ff.stdin.close();ff.wait()
    finally:srv.terminate()
    N=int(D*music.SR);s=np.zeros(N)
    def click():
        n=int(.05*music.SR);tt=np.arange(n)/music.SR;return .8*np.sin(2*np.pi*2200*tt)*np.exp(-tt/.008)
    for k in (10.3,15.3,19.6):music.add(s,click(),int(k*music.SR))
    music.write("a.wav",music.mix(D,"corporate",sfx=s,music_vol=.5))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","v.mp4","-i","a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart","dashboard_mantenimiento.mp4"],check=True)
asyncio.run(main([float(x) for x in sys.argv[1:]]))
