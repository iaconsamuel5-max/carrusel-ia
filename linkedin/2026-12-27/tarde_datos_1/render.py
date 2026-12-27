import asyncio,subprocess,os,sys
from playwright.async_api import async_playwright
sys.path.insert(0,"/home/claude/carrusel-ia/plantillas/estilos");import music
FPS=30;DUR=16.0;os.makedirs('_f',exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350})
        await pg.goto('file://'+os.path.abspath('pieza.html'));await pg.wait_for_timeout(800)
        only=sys.argv[1:] 
        frames=[int(float(x)*FPS) for x in only] if only else range(int(DUR*FPS))
        for i in frames:
            await pg.evaluate(f'window.draw({i/FPS})');await pg.screenshot(path=f'_f/{i:04d}.png')
        await b.close()
asyncio.run(main())
