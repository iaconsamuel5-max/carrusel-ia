F = "file:///home/claude/frases/node_modules/@fontsource"
B = "file:///home/claude/bitacora/node_modules/@fontsource"
BRAND = "Así nos pasa"
HANDLE = "@asinospasa"
CSS = f"""
@font-face{{font-family:Fr;src:url({F}/fraunces/files/fraunces-latin-900-normal.woff2);font-weight:900}}
@font-face{{font-family:Fr;src:url({F}/fraunces/files/fraunces-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Fr;src:url({F}/fraunces/files/fraunces-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Cav;src:url({F}/caveat/files/caveat-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Nu;src:url({F}/nunito/files/nunito-latin-900-normal.woff2);font-weight:900}}
@font-face{{font-family:Nu;src:url({F}/nunito/files/nunito-latin-700-normal.woff2);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:W;height:H;overflow:hidden;font-family:Nu,'Noto Color Emoji';color:#2A1F1A;position:relative}}
.brand{{position:absolute;left:0;right:0;bottom:46px;text-align:center;font:700 34px Nu;letter-spacing:1px;opacity:.75}}
.brand b{{font-family:Fr;font-weight:900;color:#E2574C}}
"""
def page(w, h, bg, body, js=""):
    css = CSS.replace("W", f"{w}px").replace("H", f"{h}px")
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{css} body{{background:{bg}}}</style></head>
<body>{body}<div class="brand"><b>{BRAND}</b> · {HANDLE}</div>{js}</body></html>"""
