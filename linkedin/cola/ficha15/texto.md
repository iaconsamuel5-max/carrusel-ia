Se va la energía con un cilindro a mitad de carrera. ¿Se queda ahí o se devuelve? Eso no lo decide el programa del PLC, lo decide la válvula.

Ficha de campo #15: Se va la luz, ¿dónde queda el cilindro?

Piensa en un montaje típico: cilindro de doble efecto, válvula 5/2 y dos finales de carrera.

Si la válvula es de doble solenoide (biestable), tiene memoria. Sin energía la corredera no se mueve y el cilindro conserva la última orden que recibió.

Si es de solenoide con resorte (monoestable), el resorte devuelve la corredera y, mientras haya aire, el cilindro vuelve a reposo.

Ninguna es mejor que la otra. Si el cilindro está sujetando una pieza, quizá no conviene que la suelte. Si mueve una prensa o una guarda, quizá conviene que regrese a una posición segura. Eso se define en el análisis de riesgos, no el día que se compra la válvula.

Otro detalle que se olvida: el cilindro no tiene la misma fuerza en los dos sentidos. A 6 bar, uno de 50 mm con vástago de 20 mm empuja 1.178 N al avanzar y 990 N al retornar, porque el vástago le quita área al pistón.

Y en el PLC, enclava las dos salidas para que nunca estén activas al mismo tiempo.

Si quieres revisar el tuyo, pídele a tu IA: "Tengo un cilindro de doble efecto de [mm], vástago de [mm], a [bar]. Calcula la fuerza de avance y de retorno, y dime si me conviene una 5/2 biestable o monoestable si ante un corte necesito que [se quede / vuelva a reposo]".

¿Cuál usan más en su planta y por qué?

#Neumática #PLC #Automatización #MantenimientoIndustrial #IAconSamuel
