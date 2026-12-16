"""Pone el sello de la marca (S) en el video y la imagen de una pieza de LinkedIn. Ultimo paso de toda pieza nueva.
Uso: python plantillas/marca/poner_logo.py <carpeta> [--pos X,Y,TAM]
Posicion por defecto segun formato: 1080x1440 = centro del pie; 1080x1920 = esquina superior izquierda.
No se repite: deja la marca 'con_logo.txt' en la carpeta."""
import os, subprocess, sys
from PIL import Image
d = sys.argv[1].rstrip("/"); flag = d + "/con_logo.txt"
if os.path.exists(flag): sys.exit("Ya tiene el logo: " + d)
pos = None
if "--pos" in sys.argv: pos = tuple(int(v) for v in sys.argv[sys.argv.index("--pos") + 1].split(","))
SELLO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sello.png")
def sitio(w, h): return pos or ((44, 36, 104) if h >= 1800 else (562, 1336, 88))
n = 0
for v in ("video_linkedin.mp4", "video_con_voz.mp4"):
    f = f"{d}/{v}"
    if not os.path.exists(f): continue
    w, h = map(int, subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0:s=x",f]).decode().strip().split("x"))
    x, y, t = sitio(w, h); tmp = f"{d}/_logo.mp4"
    subprocess.run(["ffmpeg","-y","-v","error","-i",f,"-i",SELLO,"-filter_complex",f"[1:v]scale={t}:{t}:flags=lanczos[s];[0:v][s]overlay={x}:{y},format=yuv420p[o]","-map","[o]","-map","0:a?","-c:v","libx264","-preset","medium","-crf","18","-c:a","copy","-movflags","+faststart",tmp], check=True)
    os.replace(tmp, f); n += 1
f = d + "/imagen_linkedin.jpg"
if os.path.exists(f):
    im = Image.open(f).convert("RGB"); x, y, t = sitio(*im.size)
    s = Image.open(SELLO).convert("RGBA").resize((t, t), Image.LANCZOS); im.paste(s, (x, y), s); im.save(f, quality=93); n += 1
assert n, "No hay video_linkedin.mp4 ni imagen_linkedin.jpg en " + d
open(flag, "w").write("Sello de marca puesto\n"); print("Logo puesto:", d, n, "archivos")
