---
title: "Dos conjuntos de pruebas, la misma cobertura y resultados distintos"
description: "Dos conjuntos de pruebas ejecutaron el 39,9 % del código. Solo uno llegaba de forma sistemática a la característica que quería probar."
share: "La misma cobertura. ¿Qué pruebas repetirías?"
story: "Compás"
project: "compas"
thesis: true
home: "me permite probar una característica a fondo. Puedo generar mil archivos que la incluyan y dejar que varíen las demás características."
order: 2
---

Probamos dos veces un programa que lee imágenes GIF. Con la primera tanda de imágenes ejecutamos **el 39,9 % de las líneas de código** del programa. Cambiamos la forma de generar los archivos, repetimos el experimento y nos salió exactamente el mismo 39,9 %.

Imagina que acabas de corregir un fallo al reproducir animaciones y que me ofrezco a pasarle al programa una de las dos tandas. ¿Cuál elegirías?

Para calcular ese porcentaje da igual que el programa pase una vez por una línea o que pase mil. Y si el fallo solo aparece cuando los colores cambian a mitad de una animación, puede que tengas que probar con unas cuantas hasta dar con él.

## ¿Qué puede fallar en el segundo fotograma?

Piensa en un círculo rojo que se mueve sobre un fondo de rayas. En un GIF, cada píxel puede llevar un número que indica qué color le corresponde en una paleta. También puedes reservar uno de esos números para indicar que se vea lo que hay detrás de la imagen.

Imagina que en el primer fotograma el tres indica transparencia. Para el segundo cambio de paleta. Ahora el tres corresponde al rojo y el siete indica transparencia. Si el programa se queda con el número del fotograma anterior, puede desaparecer parte del círculo.

Podría dibujar a mano esos dos fotogramas. Para probar el cambio con cientos de animaciones, me gustaría decirle al generador qué quiero mantener y que él se encargue de averiguar qué implica mi elección. Si todos los fotogramas comparten una única paleta, por ejemplo, ya no puedo cambiarla de uno a otro.

## ¿Qué opciones me quedan?

En Sevilla estudiaba cómo adaptar un programa a las opciones que elige quien lo usa. Si al crear una web desactivas los comentarios, también desaparece la opción de responder a un comentario. En Bochum nos dimos cuenta de que un generador de archivos se enfrenta a un problema muy parecido. Cada vez que crea un archivo tiene que elegir entre opciones que sean compatibles entre sí.

[Compás](/es/projects/#compas) identifica esas opciones en las reglas que sigue el generador. Cuando elijo una, descarta las alternativas incompatibles con ella, aunque aparezcan en otro lugar de las reglas. Puedo darle esa versión reducida de las reglas al [mismo generador](/es/projects/#fandango).

Por ejemplo, en cuanto pido un JPEG en escala de grises, [se descartan dos formas de guardar la información de color a menor resolución](/papers/feature-focused-test-generation.pdf#page=5). Puedo probar el modo que me interesa aunque ni siquiera sepa que existen esas dos opciones.

## ¿Llegamos a ejecutar el código que nos interesaba?

Por mucho que un archivo incluya cierta información, el programa que lo abre puede ignorarla. Antes de generar los archivos, localizamos en el código de los programas la parte que esperábamos ejecutar con cada una de las 41 opciones que elegimos. Después contamos con qué porcentaje de los archivos llegábamos hasta ahí.

| Archivos que llegaron al código elegido | Reglas originales | Compás |
| --- | ---: | ---: |
| GIF | 50 % | 100 % |
| PDF | 20 % | 100 % |
| TIFF | 11 % | 100 % |
| Media de los diez formatos | 26 % | 100 % |

Ahí se entiende lo que ocultaban [aquellos dos porcentajes idénticos](/papers/feature-focused-test-generation.pdf#page=7). Para las tres opciones que estudiamos en GIF, con las reglas originales llegábamos al código que nos interesaba la mitad de las veces, de media. Al elegir cada opción con Compás, llegábamos con todos los archivos del grupo correspondiente. Ahora sí puedo decirte qué grupo probaría después de tu cambio.

## ¿Con cuántos grupos me quedaría?

Generamos 18 grupos de imágenes GIF. Con las transparentes ejecutamos 26 líneas por las que no pasó ninguna de las opacas. Con las opacas ejecutamos ocho por las que no pasó ninguna de las transparentes. Y aun así, para [cubrir las mismas líneas que con los 18 grupos](/papers/feature-focused-test-generation.pdf#page=8), nos bastaba con quedarnos con las animaciones.

¿Cómo encajan los dos resultados? Una animación puede tener el fondo transparente u opaco. Al pedir que tenga al menos dos fotogramas, dejo en manos del generador la decisión de qué hacer con el fondo.

Para hacer una comprobación rápida después de un cambio, empezaría por las animaciones. Para dar por resuelto el fallo de la transparencia, pondría dos versiones del círculo sobre las rayas. En una tendrían que verse las rayas a través del fondo y en la otra tendrían que quedar tapadas. Si al corregir el fallo he vuelto transparentes todos los fondos, la primera prueba me va a salir de maravilla.

En [¿Qué margen tienes para equivocarte?](/es/blog/compas-and-room-to-take-risks/) cuento cómo se formó el equipo. La siguiente pregunta que nos hicimos fue [cómo repartir las pruebas entre distintas combinaciones cuando tenemos el tiempo justo](/es/blog/the-empty-square/).
