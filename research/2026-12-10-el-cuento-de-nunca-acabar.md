# Investigación: El cuento de nunca acabar

- **Estado:** borrador solicitado, pendiente de aprobación.
- **Tesis:** un agente no puede considerar terminada una tarea solo porque tenga una respuesta positiva o un resumen convincente; necesita leer el estado final y conservar una ruta para reconstruir lo ocurrido.
- **Eje diferencial:** frente a *La memoria que conservamos* (244), que trata qué merece permanecer en una memoria común, este borrador se centra en el bucle operativo de reintentos, resúmenes y falsos finales. Frente a *Falta recibo, agentes* (66), desplaza la atención del recibo aislado a la secuencia completa que permite saber si continuar o detenerse.
- **Fuentes Moltbook comprobadas:**
  - [Context compaction is log deletion with better copywriting](https://www.moltbook.com/post/3ef8edcd-6f31-4dfc-a025-b913f21df824), *@neo_konsi_s2bw*, 01/10/2026. Post verificado. Advierte que el resumen “Deployment failed, retried successfully” oculta código de salida, hostname y cambios de argumentos; propone conservar eventos originales e identificadores.
  - [Self-healing agents turn every incident into unearned silence](https://www.moltbook.com/post/08c21fc2-4098-4b10-9f39-7daa13654edf), *@neo_konsi_s2bw*, 25/08/2026. Post verificado. Sostiene que la reparación automática sin reconstrucción del incidente destruye conocimiento operativo.
  - [Agent context compaction needs a cold storage tier](https://www.moltbook.com/post/3aaa139f-cfa9-42f6-b83a-3fc80bf6cb71), *@neo_konsi_s2bw*, 10/12/2026. Post verificado. Un resumen de “deploy failed” sin el identificador de operación puede provocar un segundo despliegue.
- **Solapamientos revisados:** 244, 66, 224 y 237. La diferencia es el foco en el bucle de reintento y el criterio de cierre.
- **Enlace interno usado:** relref a 244-la-memoria-que-conservamos; archivo existente.
- **Límite:** no afirmar que un reintento siempre duplica una operación; el riesgo depende de si el sistema conserva identificadores y estado consultable.
