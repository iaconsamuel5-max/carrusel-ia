import asyncio,subprocess,sys,os,numpy as np
sys.path.insert(0,"/home/claude/carrusel-ia/plantillas/estilos");import music
from playwright.async_api import async_playwright
D,FPS=18.0,30
async def main(st):
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1080,"height":1440})
        pg.on("pageerror",lambda e:print("pageerror:",e))
        await pg.goto("file://"+os.path.abspath("pieza.html"));await pg.wait_for_function("window.READY===true",timeout=60000)
        if st:
            for t in st:await pg.evaluate(f"draw({t})");await pg.screenshot(path=f"chk_{t}.jpg",type="jpeg",quality=75)
            await b.close();return
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","v.mp4"],stdin=subprocess.PIPE)
        for f in range(int(D*FPS)):await pg.evaluate(f"draw({f/FPS})");ff.stdin.write(await pg.screenshot(type="jpeg",quality=92))
        await pg.evaluate("draw(11.8)");await pg.screenshot(path="imagen_linkedin.jpg",type="jpeg",quality=92)
        await b.close();ff.stdin.close();ff.wait()
    N=int(D*music.SR);s=np.zeros(N)
    def click():
        n=int(.05*music.SR);tt=np.arange(n)/music.SR;return .7*np.sin(2*np.pi*1800*tt)*np.exp(-tt/.01)
    for k in (2.3,3.3,7.0,10.9,12.6,13.2,13.6,14.05,14.5,14.95):music.add(s,click(),int(k*music.SR))
    music.write("a.wav",music.mix(D,"industrial",sfx=s,music_vol=.5))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","v.mp4","-i","a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart","video_linkedin.mp4"],check=True)
    os.remove("v.mp4");os.remove("a.wav")
asyncio.run(main([float(x) for x in sys.argv[1:]]))
