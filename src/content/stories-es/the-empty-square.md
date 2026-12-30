---
title: "Por qué importan las primeras 30 pruebas"
description: "Dejamos de generar archivos por turnos y aun así encontramos 90 de los 93 fallos. La diferencia se aprecia al mirar los primeros 30 archivos."
share: "Por qué importan las primeras 30 pruebas"
story: "Tablao"
project: "tablao"
thesis: true
home: "identifica las combinaciones de características que admite un formato y las prueba por turnos, incluso las que rara vez aparecen al azar."
order: 3
example: "png"
---

Al quitarle a [Tablao](/es/projects/#tablao) una de sus ideas principales, seguimos encontrando 90 de los 93 fallos y las 14 vulnerabilidades de seguridad. Para entender cómo funciona la técnica, a mí me dice más ese resultado que las cifras finales por sí solas.

Habíamos tomado dos decisiones. Antes de generar un solo archivo, averiguaríamos qué combinaciones de características permitía el formato y formaríamos un grupo para cada una. Después iríamos por turnos, de modo que antes de repetir grupo hubiésemos pasado por todos los demás.

Mantuvimos los grupos y quitamos los turnos. Para entender por qué cambió tan poco el número de fallos que acabamos encontrando, conviene fijarse en los primeros archivos.

## ¿Qué imagen nos falta?

Puedo guardar una foto de una montaña en un PNG que se vaya viendo de arriba abajo a medida que se descarga. También puedo guardarla de forma que enseguida se intuya la silueta de la montaña y los detalles vayan apareciendo en varias pasadas. Esta segunda opción se llama *entrelazado*.

Si la imagen solo tiene cuatro tonos de gris, en un byte caben cuatro píxeles. Si además está entrelazada, el programa tiene que averiguar dónde colocar cada uno de esos píxeles en la pasada que le toca. Puedo probar las dos cosas por separado sin que el programa llegue a hacerlas a la vez.

En esta simulación elegimos 90 archivos al azar. Fíjate en la casilla vacía que aparece seleccionada. Nos salieron tres imágenes de cuatro tonos de gris que se cargan fila a fila. ¿Cuántas nos salieron con entrelazado?

---

## ¿De dónde salen las casillas?

El formato PNG permite cinco formas de guardar el color, cinco opciones para el número de bits y dos maneras de ordenar los píxeles. Al multiplicar salen 50 combinaciones, pero solo 30 son válidas. Con dos bits puedo representar cuatro tonos de gris. En cambio, si guardo por separado el rojo, el verde y el azul, el formato exige al menos ocho bits por canal.

Tablao lee las reglas que sigue el generador para construir un archivo, identifica las opciones que distinguen unos tipos de archivo de otros y descarta las combinaciones incompatibles. Así podemos planificar las pruebas incluso sin tener acceso al código del programa que vamos a probar. Para comprobar qué habíamos generado, clasificamos los PNG resultantes con un programa independiente.

## ¿Qué cambia si elegimos el grupo de antemano?

Pensemos en un PNG que guarda los colores en una paleta. Si cada píxel tiene dos bits para indicar su color, solo puede distinguir entre cuatro entradas. Al elegir el grupo de antemano, el generador ya conoce ese límite cuando construye la paleta.

La diferencia fue considerable. En diez minutos, la mediana pasó de **12 imágenes PNG válidas** sin grupos a **1496** con grupos, incluso sin turnos. Ya conseguíamos generar imágenes de sobra, pero nos salían una y otra vez las de los mismos grupos.

Comparamos tres versiones del generador. Ejecutamos cada una 30 veces y contamos cuántos grupos aparecían entre las primeras 30 imágenes válidas de cada ejecución. Si en diez minutos no llegábamos a 30, usábamos las que hubiesen salido. Estas son [las medianas](/papers/language-based-partition-testing.pdf#page=7).

| Cómo generamos las imágenes | Grupos de un total de 30 |
| --- | ---: |
| Sin agrupar | 3 |
| Con las probabilidades originales | 19,5 |
| Por turnos | 30 |

Ese medio grupo sale de hacer la media de los dos valores centrales. Si solo me da tiempo a abrir 30 imágenes, el orden en que las genero importa mucho.

## ¿Cuándo compensa probar más combinaciones?

Estudiamos ocho formatos y medimos qué caminos seguían los programas al leer los archivos. Con el mismo límite de archivos válidos, medimos cuántas ramas del código recorrían Fandango y Peach. En cada formato comparamos Tablao con el mejor de los dos resultados. [La media de las ocho mejoras fue del 59,8 %](/papers/language-based-partition-testing.pdf#page=6).

Para buscar fallos ampliamos el límite a 300 archivos válidos por ejecución. Le dimos los mismos archivos a varios programas y, cuando discrepaban, consultamos las reglas del formato o la documentación del programa. Uno de los lectores fallaba con imágenes entrelazadas tan estrechas que en una de las pasadas no había ni un solo píxel que dibujar.

Con tantas pruebas, la versión sin turnos acabó encontrando casi los mismos fallos. Al comparar [las cinco formas de generar archivos que estudiamos](/papers/language-based-partition-testing.pdf#page=8), vimos que **cinco fallos y una vulnerabilidad** solo aparecieron al trabajar con grupos. Los turnos nos permitieron detectar más discrepancias desde las primeras pruebas. Si cada una cuesta tiempo y dinero, me interesa que las primeras treinta me digan todo lo posible.
