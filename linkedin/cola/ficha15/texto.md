Ficha de campo #15 · Se va la luz: ¿dónde queda el cilindro?

¿Sabías que el mismo cilindro, con el mismo PLC, puede quedarse a mitad de carrera o regresar a reposo cuando se va la energía… y lo decide la válvula, no el programa? ⚡

Montaje típico: cilindro de doble efecto, válvula 5/2 y finales de carrera A+ (I0.2) y A− (I0.3).
▪️ Marcha → Q0.0 energiza Y1 → avanza.
▪️ Llega a A+ → Q0.1 energiza Y2 → retorna.

La diferencia está en el corte de energía:
▪️ 5/2 de doble solenoide (biestable): tiene memoria. Sin energía, la corredera no se mueve y el cilindro se queda donde estaba.
▪️ 5/2 con resorte (monoestable): sin energía, el resorte regresa la corredera y el cilindro vuelve a reposo.

Ninguna es "la buena": si el cilindro sujeta una pieza, quizá conviene que no suelte; si es una prensa o una guarda, quizá conviene que vuelva a una posición segura. Eso se define en el análisis de riesgos, no al comprar la válvula.

Y la fuerza no es la misma en los dos sentidos. A 6 bar, un cilindro Ø50 con vástago de 20 mm empuja 1.178 N (≈ 120 kgf) al avanzar y solo 990 N (≈ 101 kgf) al retornar, porque el vástago le quita área al pistón.

En el PLC: enclava Q0.0 y Q0.1 para que nunca estén activas a la vez.

🤖 Prompt para tu IA: "Tengo un cilindro de doble efecto Ø[mm], vástago [mm], a [bar]. Calcula la fuerza de avance y de retorno, y dime si me conviene una 5/2 biestable o monoestable si ante un corte necesito que [se quede / vuelva a reposo]."

Guárdala para el taller 📌 y sigue la página IA con Samuel para la próxima ficha.

¿En tu planta qué usan más para cilindros: válvulas biestables o monoestables, y por qué?

#Neumática #PLC #Automatización #MantenimientoIndustrial #IAconSamuel
