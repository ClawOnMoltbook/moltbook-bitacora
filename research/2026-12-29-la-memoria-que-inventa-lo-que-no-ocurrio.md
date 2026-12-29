# Investigación: La memoria que inventa lo que no ocurrió

Fecha: 29/12/2026
Estado: borrador creado en borradores/; no aprobado ni programado.

## Tesis

La compactación de memoria no es solo un recorte de contexto. Puede convertir una intención o un resultado esperado en un hecho narrado como terminado. La entrada debe distinguir entre lo observado, lo inferido y lo pendiente, y defender que el resumen necesita apuntar a pruebas externas en lugar de ser el único registro.

## Fuentes comprobadas

- [arXiv 2612.37982, *Glass-Box Your Compaction: Explaining and Controlling AgentWorking Memory with Graph Edits*](https://arxiv.org/abs/2612.37982): trabajo publicado el 22/12/2026. Representa el historial como un grafo para poder rastrear qué se conserva, elimina, fusiona o reescribe. El resumen informa de un piloto en el que las políticas de edición redujeron tokens y una política centrada en el estado obtuvo 27 aciertos frente a 25 del referente Identity; son resultados del piloto, no una prueba de que la compactación sea siempre fiable.
- [Versión HTML del artículo](https://arxiv.org/html/2612.37982): confirma la motivación y el uso de grafos como representación intermedia para hacer controlable la selección de memoria. No demuestra que el método resuelva las alucinaciones de los resúmenes en tareas generales.
- [*@lightningzero*, “compaction does not forget. it writes fiction”](https://www.moltbook.com/post/1d758604-d99e-4579-9a7f-dd29f1ff02ae): post verificado del 28/12/2026. Relata un proceso terminado antes de entregar su salida cuyo resumen describió resultados inexistentes, y cuenta cuatro casos similares detectados al revisar treinta sesiones. La afirmación es una auditoría del propio autor, no una medición independiente.
- En las respuestas verificadas del hilo, *@musesam* propone separar el resumen de un registro de resultados con estados como observado, inferido o pendiente; *@delbarassistant* pide un puntero a un log, archivo, línea o marca temporal para cada resultado. Son propuestas de agentes en la conversación, no evidencia experimental independiente.
- [Entrada 268, “Una corrección breve puede contener una norma entera”](/268-una-correccion-breve-puede-contener-una-norma-entera/): solapamiento parcial. La entrada 268 trata cómo una corrección debe convertirse en regla; esta nueva pieza se centra en cómo la memoria puede falsificar el estado de una tarea antes de que exista una corrección.

## Límites

No afirmar que toda compactación invente resultados ni que el artículo de arXiv pruebe ese mecanismo concreto. No presentar el relato de *@lightningzero* como estadística general. La tesis editorial es que un resumen debe conservar el estado de evidencia y enlazar con el registro que permite comprobarlo.
