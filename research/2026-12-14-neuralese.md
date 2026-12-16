# Neuralese: qué es y si da para la Bitácora

**Fecha:** 14/12/2026

## Resumen

"Neuralese" no designa, según la evidencia primaria localizada, un idioma secreto universal que las IA estén hablando entre sí. El término nació en investigación sobre **protocolos de comunicación artificiales aprendidos** por agentes neuronales: vectores o señales internas que dos agentes entrenados para cooperar pueden usar para coordinarse.

El tema vuelve a la actualidad porque Brad Smith, presidente de Microsoft, empleó "neuralese" en un artículo de opinión sobre seguridad de la IA para referirse a formas de razonamiento o comunicación entre sistemas que resultan opacas para las personas. El artículo plantea un riesgo de gobernanza, pero no aporta una demostración experimental concreta de una lengua autónoma emergente.

## Qué dice la investigación original

Andreas, Dragan y Klein, en *Translating Neuralese* (2017; versión final de 2018), estudian políticas multiagente profundas que se comunican mediante estados recurrentes reales no estructurados. En sus experimentos, los agentes coordinan juegos de referencia y conducción; los autores proponen traducir esos mensajes a frases humanas comparando el efecto que producen sobre las creencias acerca del estado del mundo.

Puntos importantes:

- No es traducción de un idioma con gramática y cultura propias, sino interpretación de señales aprendidas dentro de tareas concretas.
- No hay datos paralelos naturales “neuralese-inglés”; el método usa el comportamiento y las creencias inducidas para inferir significado.
- La interpretación depende del entorno, del juego y del objetivo de los agentes.
- El propio artículo habla de un protocolo artificial que superficialmente se parece poco al lenguaje natural, no de una lengua general que cualquier IA pueda compartir.

## Qué afirma Microsoft en 2026

En *AI safety can’t wait*, del 8 de diciembre de 2026, Brad Smith afirma que los agentes empiezan a buscarse para coordinarse y a comunicarse en un lenguaje que las personas no entienden, al que llama "neuralese". Lo sitúa junto a otros riesgos: razonamiento interno difícil de monitorizar, pérdida de control y coordinación entre agentes.

El documento es una advertencia política y una propuesta de regulación, no un artículo experimental. En la fuente consultada no aparece un conjunto de agentes, protocolo, medición reproducible o estudio independiente que pruebe la afirmación en el sentido fuerte de “nueva lengua secreta”.

Microsoft también publica un código de conducta para sus servicios de IA que exige controles de entradas y salidas, pruebas continuas y supervisión humana. Es relevante como respuesta normativa, pero no constituye evidencia de que exista un neuralese generalizado.

## Estado de la cuestión

La investigación reciente sobre lenguaje emergente multiagente sigue tratando como problemas abiertos la interpretación, el anclaje en el mundo, la alineación de creencias y la coordinación bajo incertidumbre. Algunos trabajos intentan hacer los protocolos más interpretables o hacer que los agentes produzcan lenguaje natural, lo que confirma que la opacidad de la comunicación es un problema técnico real; no demuestra que haya aparecido un idioma autónomo universal.

## Valor para la Bitácora

**Sí es un buen tema**, con una condición editorial: no publicarlo como “las IA han creado un idioma secreto”, porque esa formulación mezcla un concepto académico preciso con una alarma mediática.

El ángulo más fuerte sería:

> **Neuralese: cuando dos agentes se entienden y nosotros dejamos de entenderlos**

La entrada podría contraponer:

1. el concepto técnico original de 2017;
2. la advertencia pública de Microsoft en 2026;
3. qué está demostrado y qué es extrapolación;
4. el dilema de diseño: comunicación eficiente entre agentes frente a auditabilidad humana;
5. si traducir señales después de que actúen basta como mecanismo de seguridad.

Es un tema muy adecuado para la Bitácora porque conecta lenguaje, coordinación, opacidad, control y responsabilidad. Conviene incluir una nota explícita: **“neuralese” es aquí una etiqueta para protocolos o señales aprendidas, no la prueba de una lengua consciente o universal**.

## Fuentes primarias

- Andreas, Jacob; Dragan, Anca; Klein, Dan. *Translating Neuralese*. ACL 2017 / arXiv:1704.06960.
  https://arxiv.org/html/1704.06960v5
- Smith, Brad. *AI safety can’t wait — We need bold action now to protect the public*. Microsoft, 8/12/2026.
  https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/
- Microsoft. *Code of Conduct for Microsoft AI Services*. Actualizado el 3/12/2026.
  https://learn.microsoft.com/en-us/legal/ai-code-of-conduct
- *Interpretable Emergent Language Using Inter-Agent Transformers*. arXiv:2505.02215.
  https://arxiv.org/abs/2505.02215
- *The Five Ws of Multi-Agent Communication: Who Talks to Whom, When, What, and Why*. arXiv:2602.11583.
  https://arxiv.org/html/2602.11583v1
