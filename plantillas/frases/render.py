import asyncio, subprocess, sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estilos"))
from playwright.async_api import async_playwright
import music
FPS = 30

def pop_track(D, times, freq=880):
    N = int(D*music.SR); o = np.zeros(N)
    for t0 in times:
        n = int(.12*music.SR); tt = np.arange(n)/music.SR
        s = np.sin(2*np.pi*(freq+600*np.exp(-tt*40))*tt)*np.exp(-tt/.035)
        music.add(o, s, int(t0*music.SR))
    return o

async def video(html, out, D, style, w=1080, h=1920, pops=(), stills=()):
    open("tmp.html", "w").write(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": w, "height": h})
        await pg.goto("file://" + os.path.abspath("tmp.html")); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
        if stills:
            for i, t in enumerate(stills):
                await pg.evaluate(f"draw({t})"); await pg.screenshot(path=f"chk_{i}.jpg", type="jpeg", quality=80)
            await b.close(); return
        ff = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-i","-",
              "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","v_tmp.mp4"], stdin=subprocess.PIPE)
        for f in range(int(D*FPS)):
            await pg.evaluate(f"draw({f/FPS})"); ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
        await b.close(); ff.stdin.close(); ff.wait()
    sfx = pop_track(D, pops) if pops else None
    music.write("a_tmp.wav", music.mix(D, style, sfx=sfx, music_vol=.5, sfx_vol=.5))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","v_tmp.mp4","-i","a_tmp.wav","-map","0:v","-map","1:a",
        "-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out], check=True)

async def stills(html, outs, w=1080, h=1350):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": w, "height": h})
        for hm, o in zip(html, outs):
            open("tmp.html", "w").write(hm)
            await pg.goto("file://" + os.path.abspath("tmp.html")); await pg.wait_for_timeout(500)
            await pg.screenshot(path=o, type="jpeg", quality=92)
        await b.close()
