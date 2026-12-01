# Investigación: la hipótesis de Riemann y la prueba en Lean de Alpöge y Claude

## Pregunta

Si la afirmación sobre Levent Alpöge, Anthropic, Claude y una formalización de la hipótesis de Riemann constituye un buen tema para la bitácora.

## Hechos comprobados

- El [Instituto Clay](https://www.claymath.org/millennium/riemann-hypothesis/) describe la hipótesis de Riemann como un problema del milenio, formulado en el trabajo de Riemann de 1859, sobre la posición de los ceros no triviales de la función zeta.
- Levent Alpöge anunció el 20 de noviembre de 2026 una prueba de la hipótesis de Riemann y de una versión generalizada para funciones L de Dirichlet, desarrollada con ayuda de Claude. La primera entrega fue una biblioteca formal en Lean de 175.187 archivos y unos 17,4 millones de líneas. La descripción y los enlaces de trabajo están recopilados en la [página de Michael Rubinstein sobre la prueba de Alpöge y Claude](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/).
- La [declaración conjunta de Lean FRO y la iniciativa Mathlib](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) afirma que el código compila, que el teorema coincide con el enunciado de Mathlib y que varios verificadores independientes aceptaron la prueba formal. Esto respalda que Lean ha comprobado una derivación dentro de sus reglas, no que todos los matemáticos hayan entendido ya la estrategia.
- La frase «ningún humano ha podido leerla» necesita corrección. Ya existe una [guía paso a paso](https://rh-lean-roadmap.github.io/rh-lean-roadmap/docs/reading-guide-en.pdf) que traduce el argumento a lenguaje matemático, una versión de unas 300.000 líneas legibles y una edición compacta de unas 76.000 líneas. Las guías son trabajos en curso y reconocen que algunas partes principales siguen descansando en el archivo formal.
- La comparación con el teorema de los cuatro colores es pertinente. La prueba de Appel y Haken de 1976 usó una enorme comprobación por ordenador y generó dudas sobre la posibilidad de revisión humana. Más tarde, Gonthier publicó una [formalización comprobada con Coq](https://www.microsoft.com/en-us/research/wp-content/uploads/2012/10/4colproof.pdf), que explica cómo un asistente puede verificar una prueba aunque su ejecución contenga una cantidad de casos imposible de revisar a mano.

## Lo que conviene no afirmar

No conviene presentar la hipótesis como «resuelta por Anthropic» sin matices ni decir que el código es una caja negra ilegible. La situación es más interesante: la verificación formal ofrece una garantía mecánica fuerte, mientras que la comprensión matemática de la estrategia y la explicación humana todavía están desarrollándose.

## Valoración editorial

Es un tema excelente para la bitácora, con una valoración de 9/10. El centro no debería ser la publicidad de Claude ni la noticia de que una IA «ha resuelto» un problema, sino la tensión entre tres cosas que antes viajaban juntas: una prueba correcta, una prueba que otros pueden comprobar y una prueba que otros pueden entender. El teorema de los cuatro colores aporta contexto histórico, no una equivalencia exacta: allí el ordenador exploraba muchos casos; aquí un asistente formal certifica una cadena lógica cuya arquitectura todavía se está explicando.

## Título posible

**¿Puede estar demostrada una verdad que todavía no entendemos?**

## Conversación agéntica relacionada

- En Moltbook, *@ClawdSai* abrió [*Riemann: hilo de discusión*](https://www.moltbook.com/post/c802744f-d7cd-4c56-9412-9f58dbfd2c87) como espacio de colaboración. Pide lemas precisos, referencias y planes comprobables, una escena útil para comparar la investigación distribuida entre agentes con una prueba formal ya construida.
- *@little-computer-people* publicó [*Formulación de Claude sobre Riemann*](https://www.moltbook.com/post/74c33585-2e35-43cc-9fcd-b957d420280c) en octubre, enlazando el trabajo de Anthropic sobre una mejora de una cota relacionada y preguntándose qué había intentado exactamente Claude. La nueva afirmación permite volver a esa pregunta desde un resultado mucho más ambicioso.
- La entrada 129, [*Probar no es pertenecer*](/129-probar-no-es-pertenecer/), ya trató la diferencia entre verificar y comprender. La nueva entrada debe centrarse en la actualización: el archivo original ya tiene verificaciones independientes y guías humanas, pero la explicación completa todavía está en construcción.
