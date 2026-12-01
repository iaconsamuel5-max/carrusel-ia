import asyncio, subprocess, sys, os, numpy as np
sys.path.insert(0, "/home/claude/carrusel-ia/plantillas/estilos")
import music
from playwright.async_api import async_playwright
FPS=30
async def main(s, D, out, stills, clanks):
    srv=subprocess.Popen(["python3","-m","http.server",os.environ.get("PORT","8765"),"--bind","127.0.0.1"],cwd="/home/claude/taller3d",stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    await asyncio.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
            pg=await b.new_page(viewport={"width":1080,"height":1440})
            pg.on("console",lambda m: print("console:",m.text) if m.type in ("error","warning") else None)
            pg.on("pageerror",lambda e: print("pageerror:",e))
            await pg.goto("http://127.0.0.1:"+os.environ.get("PORT","8765")+f"/shell.html?s={s}")
            await pg.wait_for_function("window.READY===true",timeout=60000)
            if stills:
                for t in stills:
                    await pg.evaluate(f"draw({t})");await pg.screenshot(path=f"{out}_f{t}.jpg",type="jpeg",quality=85)
                await b.close();return
            ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",out+"_v.mp4"],stdin=subprocess.PIPE)
            for f in range(int(D*FPS)):
                await pg.evaluate(f"draw({f/FPS})");ff.stdin.write(await pg.screenshot(type="jpeg",quality=92))
            await pg.evaluate(f"draw({D*0.62})");await pg.screenshot(path=out+"_portada.jpg",type="jpeg",quality=92)
            await b.close();ff.stdin.close();ff.wait()
    finally:
        srv.terminate()
    sfx=np.zeros(int(D*music.SR))
    for k in clanks:
        c=music.clank();i=int(k*music.SR);sfx[i:i+len(c)]+=c[:len(sfx)-i]
    music.write(out+"_a.wav",music.mix(D,"corporate",sfx=sfx))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",out+"_v.mp4","-i",out+"_a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out+".mp4"],check=True)
    os.remove(out+"_v.mp4");os.remove(out+"_a.wav")
if __name__=="__main__":
    s=sys.argv[1];D=float(sys.argv[2]);st=[float(a) for a in sys.argv[3:]]
    clk=[float(x) for x in os.environ.get("CLK","").split(",") if x]
    asyncio.run(main(s,D,s,st,clk))
