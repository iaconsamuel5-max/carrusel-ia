import asyncio,subprocess,sys,numpy as np
sys.path.insert(0,"/home/claude/carrusel-ia/plantillas/estilos");import music
from playwright.async_api import async_playwright
D,FPS=15.5,30
async def m():
    srv=subprocess.Popen(["python3","-m","http.server","8813","--bind","127.0.0.1"],cwd="/home/claude/tarde2",stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);await asyncio.sleep(1)
    try:
      async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=await b.new_page(viewport={"width":1080,"height":1350});pg.on("pageerror",lambda e:print("ERR",e))
        await pg.goto("http://127.0.0.1:8813/sector_marca.html");await pg.wait_for_timeout(1500);await pg.screenshot(path="Tarde_IA_por_sector_estilo_Marca.jpg",type="jpeg",quality=92)
        await pg.goto("http://127.0.0.1:8813/ranking_C.html");await pg.wait_for_timeout(1500)
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","v.mp4"],stdin=subprocess.PIPE)
        for f in range(int(D*FPS)):
            await pg.evaluate(f"draw({f/FPS})");ff.stdin.write(await pg.screenshot(type="jpeg",quality=90))
        await pg.evaluate("draw(13)");await pg.screenshot(path="Tarde_Datos_que_cuentan_estilo_C.jpg",type="jpeg",quality=90)
        await b.close();ff.stdin.close();ff.wait()
    finally: srv.terminate()
    SR=music.SR;s=np.zeros(int(D*SR))
    for n,dt in [(76,0),(81,.16),(88,.32)]:
        q=music.pluck(music.nf(n),1.0);i=int((14.0+dt)*SR);q=q[:len(s)-i];s[i:i+len(q)]+=.5*q
    h=music._sub(55,.9);k=music.kick();h[:len(k)]+=.6*k;i=int(14.48*SR);h=h[:len(s)-i];s[i:i+len(h)]+=h
    music.write("a.wav",music.mix(D,"cinematic",sfx=s))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","v.mp4","-i","a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","Tarde_Datos_que_cuentan_estilo_C.mp4"],check=True)
asyncio.run(m())
