import asyncio,subprocess,sys,os,numpy as np
sys.path.insert(0,"/home/claude/carrusel-ia/plantillas/estilos");import music
from playwright.async_api import async_playwright
D,FPS=24.0,30;OUT="/home/claude/carrusel-ia/linkedin/muestras/2026-12-19_estilos_aplicados/analitica1_Marca";os.makedirs(OUT,exist_ok=True)
async def main(st):
    srv=subprocess.Popen(["python3","-m","http.server","8812","--bind","127.0.0.1"],cwd="/home/claude/dash2",stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);await asyncio.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=await b.new_page(viewport={"width":1080,"height":1440})
            pg.on("pageerror",lambda e:print("pageerror:",e))
            await pg.goto("http://127.0.0.1:8812/dash.html");await pg.wait_for_function("window.READY===true",timeout=60000)
            if st:
                for t in st:await pg.evaluate(f"draw({t})");await pg.screenshot(path=f"/tmp/d_{t}.jpg",type="jpeg",quality=80)
                await b.close();return
            ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","v.mp4"],stdin=subprocess.PIPE)
            for f in range(int(D*FPS)):await pg.evaluate(f"draw({f/FPS})");ff.stdin.write(await pg.screenshot(type="jpeg",quality=90))
            await pg.evaluate("draw(12.5)");await pg.screenshot(path=OUT+"/imagen_linkedin.jpg",type="jpeg",quality=92)
            await b.close();ff.stdin.close();ff.wait()
    finally:srv.terminate()
    SR=music.SR;s=np.zeros(int(D*SR))
    def click():
        n=int(.05*SR);tt=np.arange(n)/SR;return .8*np.sin(2*np.pi*2200*tt)*np.exp(-tt/.008)
    for k in (10.3,15.3,19.6):music.add(s,click(),int(k*SR))
    for n,dt in [(76,0),(81,.16),(88,.32)]:
        q=music.pluck(music.nf(n),1.0);i=int((22.4+dt)*SR);q=q[:len(s)-i];s[i:i+len(q)]+=.5*q
    h=music._sub(55,.9);k=music.kick();h[:len(k)]+=.6*k;i=int(22.88*SR);h=h[:len(s)-i];s[i:i+len(h)]+=h
    music.write("a.wav",music.mix(D,"corporate",sfx=s,music_vol=.5))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","v.mp4","-i","a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",OUT+"/video_linkedin.mp4"],check=True)
asyncio.run(main([float(x) for x in sys.argv[1:]]))
