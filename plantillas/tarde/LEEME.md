# Pieza de la tarde (plantillas)
- datos_race.html: carrera de barras con banderas (flag-icons). En la carpeta de trabajo: `npm i flag-icons @fontsource/inter`. Los datos van en la constante D (lista de {c, f (código ISO2 en minúscula), n (nombre), v (valores por año)}); window.draw(t) dibuja el año 2005+t. Render: playwright, screenshot por cuadro (30 fps: 1 s quieto, 13 s de carrera, 2,5 s final), ffmpeg + music.mix(...,'corporate' o 'industrial').
  Datos de PIB del Banco Mundial: https://raw.githubusercontent.com/datasets/gdp/main/data/gdp.csv (GitHub sí es accesible). Para otros indicadores busca datasets en GitHub o pide los datos a las fuentes oficiales con WebFetch.
- ia_sector.html: una sola imagen 1080×1350, 6 áreas de un sector, con la IA sugerida, para qué sirve y un mini prompt.
- ejemplos/: lo que se le mostró a Samuel el 2026-12-19.
