---
title: "¿Qué necesitas para repetir mis pruebas?"
description: "Cambié un archivo y pasé de ejecutar el 11 % del código de un lector de PNG al 27 %. Seguí usando el mismo generador, con la misma configuración y el mismo lector."
story: "Fanbase"
project: "fanbase"
order: 4
---

Imagina que lees un artículo en el que una herramienta nueva consigue ejecutar el 27 % del código de un programa y la anterior se queda en el 11 %. Antes de leer a qué atribuyen la mejora, me gustaría saber quién escribió las instrucciones que siguió cada herramienta para generar las pruebas.

A mí me salieron **el 11 % y el 27 % con la misma herramienta**. Le di seis descripciones distintas de cómo construir una imagen PNG. En cada prueba mantuve el mismo número de imágenes y el mismo punto de partida para las decisiones aleatorias del generador. Esos dos porcentajes fueron el mínimo y el máximo de líneas que llegué a ejecutar en libpng, la biblioteca con la que abrí las imágenes.

Una descripción de ese tipo suele caber en un archivo de texto. A lo mejor lo encuentras en una carpeta de ejemplos, te haces una copia y te pasas los seis meses siguientes mejorándola. ¿Qué pasa si alguien intenta repetir tu experimento con el archivo del que partiste?

## Lo que no se ve en un ejemplo que falla

Quiero importar una lista de invitados en una hoja de cálculo. Cada fila tiene dos campos, el nombre y la ciudad. Una forma rápida de leerla es abrir una columna nueva cada vez que aparezca una coma. Probé a escribir mi nombre de tres maneras.

| Fila | Columnas previstas | Al separar por cada coma |
| --- | ---: | ---: |
| `José Zamudio,Madrid` | 2 | 2 |
| `"José Zamudio",Madrid` | 2 | 2 |
| `"Zamudio, José",Madrid` | 2 | 3 |

Si te paso la última fila, puedes reproducir el fallo. Lo que cuesta saber con esa fila delante es cuánto mérito tiene el generador por haber dado con él.

Puedes repetir este pequeño experimento con Fandango 1.3.2. En la primera versión de las reglas, el nombre puede ser Ana o José y la ciudad, Sevilla o Madrid. La segunda admite también las dos formas de escribir mi nombre entre comillas que aparecen en la tabla. En cada ejecución se generan cuatro filas. Las dos versiones usan los mismos 20 valores de partida, o *semillas*, del 1 al 20.

## ¿Qué significa que todas las filas hayan salido bien?

Con la primera versión, **en ninguna de las 20 ejecuciones** salió una fila que se separase en tres columnas. Con la segunda, **en 16 de las 20** apareció al menos una. El lector de CSV de Python identificó dos campos en todas las filas.

Me interesan especialmente las cuatro veces que, aun con las reglas nuevas, todas las filas salieron bien. Si solo conservamos las filas, cuesta explicar por qué se nos escapó el fallo. Al mirar las reglas, la diferencia salta a la vista. Con la primera versión era imposible que saliese una coma dentro del nombre. Con la segunda podía salir y en esas cuatro ejecuciones no salió.

Según la versión que tenga entre manos, haría algo distinto. Con las reglas nuevas probaría a generar más filas. Con las antiguas podría pasarme la vida generándolas.

## Cómo compararía dos generadores

Probaría las dos herramientas con las reglas originales y repetiría la comparación con las revisadas. Si al intercambiar los archivos la ventaja pasara de una herramienta a otra, ya sabría por dónde empezar a investigar. Los porcentajes de libpng por sí solos no me dicen qué generador elegir.

Creé [Fanbase](/es/projects/#fanbase) para que cada versión de las reglas tenga su propia referencia. En el artículo puedo citar la versión exacta que usé y tú puedes [instalarla y comprobar que tienes el mismo archivo](https://github.com/fandango-fuzzer/fanbase-cli) aunque desde entonces haya corregido algún descuido. Puede que ese descuido sea justo lo que explique el resultado.
