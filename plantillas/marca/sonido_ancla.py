"""Agrega el SONIDO ANCLA de la marca (3 notas ascendentes + golpe grave) al final de un video que ya tiene audio.
Uso: python sonido_ancla.py video.mp4   (lo reemplaza; marca hecho en <carpeta>/con_ancla.txt para no repetirlo)"""
import sys,os,subprocess,numpy as np
sys.path.insert(0,"/home/claude/carrusel-ia/plantillas/estilos");import music
def senal(n,SR,fin):
    s=np.zeros(n)
    for m,dt in [(76,0),(81,.16),(88,.32)]:
        q=music.pluck(music.nf(m),1.0);i=int((fin-1.5+dt)*SR);q=q[:n-i];s[i:i+len(q)]+=.5*q
    h=music._sub(55,.9);k=music.kick();h[:len(k)]+=.6*k;i=int((fin-1.02)*SR);h=h[:n-i];s[i:i+len(h)]+=h
    return s
if __name__=="__main__":
    V=os.path.abspath(sys.argv[1]);d=os.path.dirname(V);flag=d+"/con_ancla.txt"
    if os.path.exists(flag):print("ya tiene ancla:",V);sys.exit()
    SR=music.SR;subprocess.run(["ffmpeg","-y","-loglevel","error","-i",V,"-vn","-ac","1","-ar",str(SR),d+"/_o.wav"],check=True)
    a=music.read(d+"/_o.wav");m=a+.85*senal(len(a),SR,len(a)/SR);m=m/max(1,np.abs(m).max()/.95);music.write(d+"/_m.wav",m)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",V,"-i",d+"/_m.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",d+"/_v.mp4"],check=True)
    os.replace(d+"/_v.mp4",V);[os.remove(d+f) for f in ("/_o.wav","/_m.wav")];open(flag,"w").write("sonido ancla agregado\n");print("ok",V)
