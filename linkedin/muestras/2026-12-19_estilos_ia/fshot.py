import asyncio,sys
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await b.new_page(viewport={"width":1080,"height":1350});errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("file:///home/claude/estilos_ia/ficha_combos.html")
        await pg.evaluate("Promise.all(['900 50px Orb','700 20px Raj','500 20px Raj','500 20px Mono','700 20px Mono','500 20px Mont','700 20px Mont','800 20px Mont'].map(f=>document.fonts.load(f)))");await pg.wait_for_timeout(400)
        for k in ('blue','hud','cine'):
            for t in (1.5,11.9,13):
                await pg.evaluate(f"draw({t},'{k}')");await pg.screenshot(path=f"/tmp/f_{k}_{t}.jpg",type="jpeg",quality=85)
        print(errs);await b.close()
asyncio.run(m())
