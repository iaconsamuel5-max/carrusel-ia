"""Pone la marca en una Guia IA (PDF hecho con la plantilla guia.html): firma en la portada y sello en el pie de las demas paginas.
Uso (una sola vez por PDF, recien generado): python plantillas/marca/poner_logo_pdf.py guia.pdf   (necesita: pip install pymupdf)"""
import os, sys, pymupdf as F
M = os.path.dirname(os.path.abspath(__file__)); f = sys.argv[1]; d = F.open(f)
assert "marca-s" not in (d.metadata.get("keywords") or ""), "Este PDF ya tiene la marca"
for i, p in enumerate(d):
    k = p.rect.width / 540; R = lambda x, y, w, h: F.Rect(x*k, y*k, (x+w)*k, (y+h)*k)
    if i == 0: p.insert_image(R(40, 498, 460, 124), filename=M + "/firma_portada.png")
    else: p.insert_image(R(253, 628, 34, 34), filename=M + "/sello.png")
d.set_metadata({**d.metadata, "keywords": "marca-s"}); d.save(f + ".tmp", garbage=4, deflate=True); d.close(); os.replace(f + ".tmp", f); print("Marca puesta:", f)
