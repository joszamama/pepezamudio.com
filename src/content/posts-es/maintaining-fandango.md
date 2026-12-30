---
title: "¿Qué pasa cuando te toca mantener el código de tu tesis?"
description: "El programa que sustituí en 2024 escribía «Hello, World!» y se paraba. Un año después, un compañero añadió a Fandango la opción de no pararse nunca."
date: "2026-12-30"
group: "blog"
---

El 30 de septiembre de 2024 [borré seis líneas de Python](https://github.com/fandango-fuzzer/fandango/commit/7df806a653f9d4a840edd864290edc0b02d0c76a). El programa que sustituí hacía dos cosas. Escribía `Hello, World!` en la pantalla y se paraba. Quién me iba a decir que lo complicado iba a ser lo segundo.

Estaba escribiendo el código que te permitía usar [Fandango](/es/projects/#fandango) desde la terminal. Tú le dabas unas reglas que describían qué datos aceptaba un programa. Fandango generaba una tanda de ejemplos, comprobaba cuántas reglas cumplía cada uno y combinaba partes de los más prometedores para generar la siguiente tanda. A cada tanda la llamamos generación.

Una de las cosas que tuve que decidir aquella tarde fue cuánto tiempo iba a dejar que Fandango lo intentase. Si tú no me decías nada, yo le daba cien generaciones.

## ¿Y si lo quiero dejar funcionando?

En junio de 2025, el mismo mes en que Marius Smytzek, Andreas Zeller y yo publicamos [el primer artículo de Fandango](/es/research/#fandango), incorporé [un cambio de Valentin Huber](https://github.com/fandango-fuzzer/fandango/pull/459). A partir de entonces podías pedirle a Fandango que siguiera generando pruebas hasta que tú lo parases.

Imagínate que quiero probar un programa que lee listas. Me viene bien empezar por listas cortas, que se generan enseguida y que puedo leer de un vistazo. Pero en algún momento también me gustaría probar con una larga. Por eso, a medida que avanzaba la búsqueda, nuestro algoritmo iba aumentando el número de veces que podía repetir un elemento.

Si dejo Fandango funcionando el fin de semana entero, ¿cómo de larga estoy dispuesto a que sea una lista?

A mí me parece estupendo que se pase el fin de semana generando millones de listas cortas. Que se pase el fin de semana intentando meter una sola lista en memoria ya me hace menos gracia. En agosto [abrí una incidencia](https://github.com/fandango-fuzzer/fandango/issues/649) porque, si esos límites seguían creciendo, Fandango podía quedarse sin memoria.

En febrero había [dividido el algoritmo de búsqueda en varias partes](https://github.com/fandango-fuzzer/fandango/commit/1f8dd556d08ed8b6f916eb4cb28cca83f73024f2). Una llevaba la cuenta de los candidatos, otra los puntuaba y una tercera iba ajustando los parámetros durante la búsqueda. Fue en esa última donde [puse un tope](https://github.com/fandango-fuzzer/fandango/pull/650). Así podía decidir por separado cuánto tiempo quería seguir buscando y hasta qué tamaño de lista quería llegar.

## ¿Y eso también va por nosotros?

He pasado bastantes horas [comunicando fallos a quienes mantienen otros proyectos de código abierto](/es/impact/#fixes). De vez en cuando, al ver cómo se organizan, me entran ganas de copiarles alguna idea para Fandango.

Por ejemplo, ahora, cuando nos mandas un cambio para que lo revisemos en GitHub, abres lo que se llama una *pull request*. Ahí te pedimos que nos cuentes por qué merece la pena hacer ese cambio y cómo lo has probado. También hay [una casilla](https://github.com/fandango-fuzzer/fandango/blob/v1.3.2/.github/PULL_REQUEST_TEMPLATE.md) que tienes que marcar para confirmar que tu cambio hace una sola cosa.

Cuando propuse estas pautas, [Valentin me hizo una pregunta](https://github.com/fandango-fuzzer/fandango/pull/978#discussion_r3708040250) que, traducida al castellano, venía a ser la siguiente.

> ¿Y esto nos lo vamos a exigir también a nosotros? :D

Teníamos la costumbre de mandarnos una funcionalidad entera para que el otro la revisase de una sentada. Es bastante fácil convencerse de que un cambio hace una sola cosa cuando llevas meses escribiéndolo tú.

Mientras escribo esto, tengo abierta [una *pull request* más bien grande](https://github.com/fandango-fuzzer/fandango/pull/1089).

## ¿Y si dejo el comando tal y como está?

Estoy trabajando para incorporar [Tablao](/es/projects/#tablao) a Fandango. Con las mismas reglas que ya tenías escritas, Tablao averigua qué tipos de entradas son posibles y le da un turno a cada uno. Si solo te da tiempo a hacer unas cuantas pruebas, importa mucho por cuáles empiezas.

Probé Tablao con las 159 especificaciones que había en [Fanbase](/es/projects/#fanbase). Con todas conseguí generar archivos válidos. Hay otra prueba que me parece igual de interesante.

Coge un script que escribiste el año pasado, instala la versión de Fandango que he propuesto y ejecuta el script sin tocar una sola línea. ¿Qué algoritmo debería usar Fandango?

Para mí, el que usabas el año pasado. En la versión que he propuesto, si quieres usar Tablao, tienes que pedirlo.

En septiembre de 2024 yo podía sentarme a decidir qué iba a pasar si omitías una opción al escribir un comando. Dos años después, es muy posible que el experimento de alguien dependa de lo que decidí aquella tarde.
