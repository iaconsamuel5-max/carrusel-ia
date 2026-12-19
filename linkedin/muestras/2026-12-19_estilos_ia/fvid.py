import asyncio,sys,subprocess,os
sys.path.insert(0,"/home/claude/carrusel-ia/plantillas/estilos")
import music,numpy as np
from playwright.async_api import async_playwright
D,FPS=13.5,30
JOBS=[('blue','Ficha_A_Plano_a_Realidad_Industrial.mp4','industrial'),('hud','Ficha_B_HUD_Metrologia.mp4','industrial'),('cine','Ficha_C_Corporativo_Cinematografico.mp4','corporate')]
def anchor():
    SR=music.SR;s=np.zeros(int(D*SR))
    for k,(n,dt) in enumerate([(76,0),(81,.16),(88,.32)]):  # 3 notas = sonido ancla
        p=music.pluck(music.nf(n),1.2);i=int((12.2+dt)*SR);s[i:i+len(p)]+=.5*p[:len(s)-i]
    h=music._sub(55,1.2);k=music.kick();h[:len(k)]+=.6*k;i=int(12.68*SR);h=h[:len(s)-i];s[i:i+len(h)]+=h
    return s
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        await pg.goto("file:///home/claude/estilos_ia/ficha_combos.html")
        await pg.evaluate("Promise.all(['900 50px Orb','700 20px Orb','700 20px Raj','500 20px Raj','500 20px Mono','700 20px Mono','500 20px Mont','700 20px Mont','800 20px Mont'].map(f=>document.fonts.load(f)))");await pg.wait_for_timeout(500)
        for key,out,sty in JOBS:
            ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","v.mp4"],stdin=subprocess.PIPE)
            for f in range(int(D*FPS)):
                await pg.evaluate(f"draw({f/FPS},'{key}')");ff.stdin.write(await pg.screenshot(type="jpeg",quality=90))
            ff.stdin.close();ff.wait()
            music.write("a.wav",music.mix(D,sty,sfx=anchor()))
            subprocess.run(["ffmpeg","-y","-loglevel","error","-i","v.mp4","-i","a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],check=True)
            print(out)
        await b.close()
    for f in ("v.mp4","a.wav"): os.remove(f)
asyncio.run(m())
