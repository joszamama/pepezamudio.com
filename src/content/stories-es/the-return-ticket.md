---
title: "Sé comprobar si un archivo es válido. ¿Cómo genero uno?"
description: "Una función de Python puede decirme qué falla en un archivo. Con Fandango puedo aprovechar esa respuesta para decidir qué probar a continuación."
share: "De comprobar un archivo a generar uno válido"
story: "Fandango"
project: "fandango"
thesis: true
home: "usa reglas escritas en Python para generar desde un archivo hasta una conversación completa entre programas."
order: 1
example: "ticket"
---

Quiero probar la parte de un editor de imágenes que se encarga de dibujar una foto en pantalla. Puedo darle un archivo lleno de datos al azar, pero si el editor me dice que el archivo está dañado, lo único que habré probado es cómo lo rechaza. ¿Cómo consigo pasar todas las comprobaciones que hace antes de dibujar el primer píxel?

Una posibilidad es escribir un programa que construya imágenes desde cero. Tengo que averiguar qué partes dependen de otras, en qué orden conviene generarlas y qué hacer si a mitad de camino descubro que una decisión del principio me deja sin opciones. Si mañana quiero probar un programa que descomprime archivos, me toca repetir buena parte del trabajo.

Cada vez que el programa acepta o rechaza un archivo, aprendo algo sobre los datos que le he dado. Al crear [Fandango](/es/projects/#fandango) quise ir un paso más allá. **Si puedo comprobar cada requisito con una función de Python, ¿puedo aprovechar el resultado de esas comprobaciones para generar archivos que los cumplan todos?**

## ¿Qué pista nos da una condición que no se cumple?

De una reserva de tren me interesan tres fechas, la de nacimiento del pasajero y las de ida y vuelta. Imagina que los menores de doce años pagan la mitad y que en cada trayecto cuenta la edad que tengan ese día. Quiero generar reservas de pasajeros que tengan once años a la ida y cumplan los doce justo el día que vuelven.

Con una *gramática* le indico a Fandango cómo escribir cada fecha y dónde poner las comas. Para expresar qué relación debe haber entre las fechas puedo usar funciones de Python. Estas son dos de las condiciones, o *restricciones*, que usé en el ejemplo que viene a continuación.

`where age(<born>, <outbound>) == 11`

`where turns_twelve(<born>) == day(<inbound>)`

Supongamos que se cumple la primera condición y falla la segunda. Como sabemos qué fechas intervienen en el cálculo que ha fallado, ya tenemos por dónde empezar. Quizá baste con cambiar la vuelta. También podríamos cambiar la fecha de nacimiento, aunque entonces puede que el pasajero deje de tener once años a la ida.

Fandango trabaja con un conjunto de posibles reservas y comprueba qué condiciones cumple cada una. Cuantas más cumpla, más probable es que parte de sus datos pase a la siguiente generación. Podemos probar otros valores, combinar datos de varias reservas y volver a comprobar el resultado. Es lo que llamamos *búsqueda evolutiva*.

Así puedo aprovechar una función de una biblioteca de Python sin tener que explicarle al generador cómo invertir el cálculo. A cambio, si se agota el tiempo de búsqueda, me quedo sin saber si había alguna solución.

## ¿Quién pone las condiciones?

La compañía de trenes exige que las fechas estén en orden. Lo del cumpleaños es cosa mía. Sospecho que al calcular el precio de los dos billetes podrían estar usando la edad del pasajero a la ida. Si nadie cumple doce años durante el viaje, ese fallo se me puede escapar incluso con un millón de reservas válidas.

Generé mil reservas en las que el cumpleaños coincidía con la vuelta. Cambié una sola condición y generé otras mil en las que el pasajero cumplía años al día siguiente de volver. Al cruzar las dos muestras encontré 75 parejas de reservas en las que coincidían la fecha de nacimiento y la de ida. Aquí puedes compararlas.

---

En cada pareja solo cambia la fecha de vuelta. Volver la víspera del cumpleaños debería costar la mitad que volver el día del cumpleaños. Si la web me ofreciese las dos vueltas al mismo precio, ya tendría dos ejemplos concretos con los que explicar el fallo.

## ¿Qué pasa con los formatos de archivo reales?

En un GIF, el tamaño de la paleta tiene que cuadrar con un valor de la cabecera. En un archivo TAR, la propia cabecera contiene un número que se calcula a partir de sus datos y sirve para detectar errores. Podemos expresar ambas relaciones en Python y usar el mismo método de búsqueda. Después puedo añadir una condición que me interese a mí, como pedir que al menos un píxel use el último color de la paleta.

En [el artículo comparamos Fandango con ISLa](/papers/fandango-evolving-language-based-testing.pdf#page=15), una herramienta que resuelve las restricciones de forma simbólica. Contamos cuántos archivos aceptaban los programas por segundo. En los cinco formatos que estudiamos, **con Fandango la cifra fue entre 29 y 1355 veces la de ISLa**. También medimos la variedad de estructuras que aparecían en esos archivos. En TAR, por ejemplo, con Fandango conseguimos que el programa aceptara 48 veces más archivos por segundo y, aun así, solo cubrimos el 74 % de las combinaciones de reglas que estudiamos, frente al 87,42 % con ISLa.

De ahí surge una pregunta muy práctica. Si puedo generar miles de archivos y aun así se me escapa justo la característica que quiero probar, [¿cómo le pido al generador que la incluya en todos los archivos?](/es/blog/testing-one-feature/)
