---
title: "¿Cómo decidimos con qué frecuencia aparece un caso en las pruebas?"
description: "Aunque el generador pueda crear listas de cualquier tamaño, en cien intentos hay un 82 % de probabilidades de que ninguna llegue a diez productos. ¿Y si pudiéramos elegir cómo se reparten los tamaños?"
date: "2026-11-04"
story: "UniFuzz"
order: 6
paper: "unifuzz"
example: "lengths"
---

Te paso 90 listas de la compra con una media de diez productos por lista. Acabas de cambiar lo que hace el programa al añadir el décimo producto. ¿Cuántas veces se va a ejecutar el código que has cambiado?

Si todas las listas tienen diez productos, se ejecutará 90 veces. Si la mitad tiene un solo producto y la otra mitad tiene 19, se ejecutará 45 veces. La media es la misma y en ninguno de los dos casos me sale una lista de once. Me interesa saber qué ocurre si, tras añadir el décimo producto, **añado uno más**, guardo la lista y la vuelvo a abrir.

Imagina que los nueve primeros productos caben en un bloque pequeño de memoria y que al añadir el décimo el programa los copia a un bloque mayor. Quiero comprobar el contenido de la lista justo antes de la copia, justo después y al añadir el siguiente producto. ¿Cómo consigo suficientes ejemplos de cada caso?

## Cómo he hecho las listas

Empiezo con un producto y lanzo una moneda al aire. Si sale cara, añado otro y vuelvo a tirar. Si sale cruz, termino la lista. Así me puede salir una lista de cualquier longitud.

Para llegar al décimo producto necesito nueve caras seguidas. Si la moneda está equilibrada, eso ocurre, de media, una vez de cada 512. Lo que salga en la tirada siguiente me da igual. Para llegar a once también he tenido que pasar por diez.

La probabilidad de quedarme corto con una lista es de 511/512. Para cien listas independientes, elevo esa fracción a cien. Tengo aproximadamente un **82 % de probabilidades de quedarme sin probar la copia**.

---

Prueba a poner el mínimo en ocho y después en doce. Por cada producto de más necesito otra cara. Es dieciséis veces más probable que una lista llegue a ocho productos que a doce.

## ¿Y si truco la moneda?

Supongamos que voy a hacer noventa pruebas. Me gustaría tener treinta listas con nueve productos, treinta con diez y treinta con once. Así puedo ver qué pasa justo antes de la copia, durante la copia y justo después.

Puedo hacer que salga cara más a menudo. Pero mientras la probabilidad sea la misma en cada tirada, seguirá siendo más probable que me salga una lista de exactamente nueve productos que una de diez. Y me seguirán saliendo listas de tamaños que no me interesan.

Para esas tres longitudes me bastaría con escribir tres bucles. A mí me interesaba averiguar cómo pedirle algo al generador sobre **el conjunto de las pruebas** cuando quiero controlar varias propiedades a la vez.

## Cómo pedirle al generador un reparto concreto

En el simposio doctoral de ISSTA 2024 presenté [UniFuzz](/es/research/#unifuzz), un prototipo con el que podía imponer condiciones sobre el conjunto de las pruebas. Usé una aplicación web que recibía un nombre, una edad y un presupuesto. La aplicación admitía presupuestos de 0 a 10 000. Para el experimento quería que la mayoría rondase los 5000 y que fuesen cada vez menos frecuentes al acercarnos a 2000 y a 8000. En cambio, quería que las edades se repartiesen por igual entre los 18 y los 80 años.

El generador preparaba mil registros con huecos para los valores. Un algoritmo de búsqueda rellenaba los huecos y probaba a cambiar los valores. Para decidir si cada cambio merecía la pena, tenía en cuenta dos cosas. Cada registro debía cumplir las reglas de la aplicación y el conjunto debía acercarse al reparto que yo había pedido.

Si ya tengo demasiadas personas de 25 años y apenas tengo de 60, me viene bien cambiar una edad de 25 a 60. Los dos registros son igual de válidos. Para decidir con cuál me quedo tengo que mirar los otros 999.

En las [figuras 5 y 6](/papers/shaping-test-inputs-grammar-based-fuzzing.pdf#page=4) se ve cómo la distribución de los presupuestos va tomando forma de campana a lo largo de mil iteraciones y cómo quedaron repartidas las edades. Las reglas las aporté yo. Con el [prototipo](https://github.com/joszamama/unifuzz) pude comprobar que era posible ajustar las dos distribuciones. Quedaba por averiguar si con ello encontraríamos más fallos.

## ¿Qué se nos escapa al mirar las dos gráficas?

Aquí hay dos formas de repartir los mismos cuatro presupuestos entre las mismas cuatro personas.

| Edad | Primer reparto | Segundo reparto |
| --- | ---: | ---: |
| 20 | 2500 | 7500 |
| 35 | 4500 | 4500 |
| 50 | 5500 | 5500 |
| 70 | 7500 | 2500 |

Si represento las edades por un lado y los presupuestos por otro, las gráficas salen idénticas. Imagina que la aplicación pide información adicional a los menores de 25 años cuando su presupuesto supera los 7000. Solo con el segundo reparto llegaría a ver esa parte del formulario.

Puedo conseguir justo las dos distribuciones que quería y dejar sin probar una parte del programa. La pregunta de [qué combinaciones conviene probar](/es/blog/the-empty-square/) volvió a aparecer durante mi tesis, en el trabajo de Tablao.
