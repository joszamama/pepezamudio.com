---
title: "Ocho minutos o tres horas para alcanzar la misma cobertura"
description: "Probamos dos formas de elegir el siguiente mensaje en una conversación por FTP. La más rápida tenía en cuenta lo que ya se habían dicho el cliente y el servidor."
date: "2026-11-04"
share: "Ocho minutos o tres horas para alcanzar la misma cobertura"
story: "Protocolos"
order: 5
paper: "protocols"
---

Te paso una prueba para un programa que muestra los archivos de una carpeta. En la carpeta hay diez archivos y quiero comprobar que aparezcan los diez nombres. En mi ordenador falla. La repites en el tuyo y también falla.

Mi programa recibió los diez nombres del servidor, pero al leer la lista se saltó el último. El tuyo ni siquiera llegó a recibir la lista. ¿Cómo hemos acabado investigando dos problemas distintos si le hemos enviado al servidor exactamente los mismos mensajes?

## ¿Adónde ha enviado el servidor la lista?

FTP es un protocolo de transferencia de archivos. En uno de sus modos de funcionamiento, el programa que hace la petición, el *cliente*, usa una conexión para pedir la lista y otra para recogerla. El servidor le indica por qué *puerto* tiene que establecer la segunda conexión. El puerto forma parte de la dirección a la que debe conectarse.

Supongamos que a mí el servidor me ofrece el puerto 4102. Al repetir tú la prueba, te ofrece el 5137. Al repetir los pasos que guardé, tu programa intenta conectarse al 4102.

| Puerto | Mi prueba | Tu prueba |
| --- | ---: | ---: |
| El que ofrece el servidor | 4102 | 5137 |
| El que usa el cliente | 4102 | 4102 |

De la primera prueba me quedé con una dirección que me sirvió aquella vez. Para repetirla necesito una regla que me sirva siempre. **Usa el puerto que el servidor te acaba de indicar.**

## ¿Cómo describimos una conversación que aún no ha tenido lugar?

Con [Fandango](/es/projects/#fandango) ya podíamos describir cómo construir un mensaje. En [Language-Based Protocol Testing](/es/research/#protocols) ampliamos esa idea a una conversación entre varias partes. Alexander Liggesmeyer dirigió el trabajo y Andreas Zeller y yo firmamos con él el preprint.

A esa descripción la llamamos *gramática de interacción*. En ella indicamos a quién le toca hablar, qué puede decir y cómo condiciona un mensaje el contenido de los siguientes. Hay decisiones que podemos tomar al generar la petición. Para otras tenemos que esperar a que conteste el servidor.

Podría cambiar de servidor y elegir uno que me indicase un puerto distinto cada vez. El cliente debería seguir recibiendo la lista. La gramática también permite indicar qué hacer si el servidor rechaza la petición. En ese caso daría por probado cómo reacciona el cliente ante una negativa y seguiría buscando una conversación que me permitiese comprobar si aparecen los diez nombres.

## ¿Qué le interesa recordar al generador?

La última respuesta nos dice qué podemos hacer en este momento. El historial de todas las conversaciones nos ayuda a decidir cuál de esas opciones nos llevaría a probar algo nuevo.

En FTP, uno de los casos que más nos costó probar fue pedir la lista de archivos en modo pasivo después de elegir la transferencia en modo binario. Podíamos haber hecho cada una de esas cosas por separado. Para saber qué nos quedaba por probar, fuimos anotando recorridos cortos por la gramática. Así, al contar las peticiones, también teníamos en cuenta en qué contexto se habían hecho.

Cuando dimos prioridad a los recorridos pendientes, tardamos **unos ocho minutos** en cubrir todas las interacciones que medimos en FTP. Al elegir al azar entre los mensajes permitidos tardamos [unas tres horas](/papers/language-based-protocol-testing.pdf#page=22) en llegar al mismo punto.

## ¿Qué se queda fuera del 100 %?

Ese porcentaje nos dice qué parte de nuestra descripción de FTP hemos llegado a probar. Para saber si el programa muestra el décimo nombre seguimos teniendo que comprobar el resultado.

Con DNS, el protocolo que permite averiguar qué dirección corresponde al nombre de una web, nos pasó algo más. Agotamos las opciones del cliente y, aun así, [la cobertura de las interacciones se quedó en el 81,92 %](/papers/language-based-protocol-testing.pdf#page=21). En la gramática habíamos previsto respuestas que el servidor que probamos nunca llegó a enviar.

Si lo que me interesa es averiguar cómo reacciona el cliente ante una de esas respuestas, cambiaría el experimento. Le daría al generador el papel del servidor y conectaría a él el cliente real. En la [guía de protocolos](https://fandango-fuzzer.github.io/Protocols.html) explicamos cómo describir el papel de cada uno.
