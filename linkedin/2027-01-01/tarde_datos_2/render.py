import asyncio,subprocess,os,sys
from playwright.async_api import async_playwright
sys.path.insert(0,"/home/claude/carrusel-ia/plantillas/estilos");import music
FPS=30;DUR=16.5
def state(s):
    if s<1: return 0,0
    if s<14: return 21*((s-1)/13),0
    return 21,min(1,(s-14)/.6)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350})
        await pg.goto('file://'+os.path.abspath('pieza.html'));await pg.wait_for_timeout(1200)
        only=sys.argv[1:]
        if only:
            for x in only:
                t,e=state(float(x))
                for _ in range(25): await pg.evaluate(f'window.FX_T={x};window.draw({t},{e})');await pg.screenshot(path=f'chk_{x}.jpg',type='jpeg',quality=80)
            await b.close();return
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","v.mp4"],stdin=subprocess.PIPE)
        for i in range(int(DUR*FPS)):
            s=i/FPS;t,e=state(s);await pg.evaluate(f'window.FX_T={s};window.draw({t},{e})');ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
        t,e=state(16);await pg.evaluate(f'window.FX_T=16;window.draw({t},{e})');await pg.screenshot(path='imagen_linkedin.jpg',type='jpeg',quality=92)
        await b.close();ff.stdin.close();ff.wait()
    music.write("a.wav",music.mix(DUR,"tech"))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","v.mp4","-i","a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart","video_linkedin.mp4"],check=True)
    os.remove('v.mp4');os.remove('a.wav')
asyncio.run(main())
