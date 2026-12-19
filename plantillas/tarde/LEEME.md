# Pieza de la tarde (plantillas)
- datos_race.html: carrera de barras con banderas (flag-icons). En la carpeta de trabajo: `npm i flag-icons @fontsource/inter`. Los datos van en la constante D (lista de {c, f (código ISO2 en minúscula), n (nombre), v (valores por año)}); window.draw(t) dibuja el año 2005+t. Render: playwright, screenshot por cuadro (30 fps: 1 s quieto, 13 s de carrera, 2,5 s final), ffmpeg + music.mix(...,'corporate' o 'industrial').
  Datos de PIB del Banco Mundial: https://raw.githubusercontent.com/datasets/gdp/main/data/gdp.csv (GitHub sí es accesible). Para otros indicadores busca datasets en GitHub o pide los datos a las fuentes oficiales con WebFetch.
- ia_sector.html: una sola imagen 1080×1350, 6 áreas de un sector, con la IA sugerida, para qué sirve y un mini prompt.
- ejemplos/: lo que se le mostró a Samuel el 2026-12-19.
- datos_race_ia.html: carrera por fechas no anuales (etiquetas L) con puntos de color en vez de banderas (marcas de IA: sin logos). draw(t, e): t de 0 a N-1 entre mediciones; e = opacidad de los recuadros finales de crecimiento. Ejemplo: participación de tráfico web de chatbots (Similarweb), música 'tech'.
- datos_ranking_reveal.html: ranking que aparece fila por fila con banderas (un solo año), barras que crecen y nota final. draw(segundos). Ejemplo: difusión de IA por país (AI Index 2026), música 'cinematic'.
- Música de la tarde (Samuel 2026-12-19 pidió otro fondo para estos videos): 'tech' o 'cinematic' de music.py (NEW), alternadas. Las fichas de la mañana siguen con corporate/industrial.

## ESTILOS DE MARCA (aprobados por Samuel 2026-12-19) — ya aplicados en estas plantillas
- ia_sector.html, "IA en una imagen", "El futuro del trabajo" y guías PDF → estilo MARCA: fondo claro #EEF4FA con manchas suaves y red neuronal tenue, tarjetas de vidrio, azul #00A8E8 y navy #0F1B2D.
- datos_race.html, datos_race_ia.html, datos_ranking_reveal.html → estilo C (corporativo cinematográfico): fondo azul noche con foco, partículas y acercamiento lento. En datos_race*.html el parámetro t no son segundos: antes de cada draw() pon `window.FX_T = segundos` para que las partículas se muevan bien.
- Todos los videos de la tarde cierran con el SONIDO ANCLA: después de renderizar, `python plantillas/marca/sonido_ancla.py <video.mp4>`.
