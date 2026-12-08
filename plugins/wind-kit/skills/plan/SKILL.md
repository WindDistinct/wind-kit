---
disable-model-invocation: true
description: Analiza un requerimiento y propone un plan sin escribir código
---
Requerimiento: $ARGUMENTS (si viene vacío y hay un ticket para la rama actual, usa su Requerimiento, Alcance y Criterios).

No escribas ni modifiques código. Aplica `.claude/reglas/principios.md`.

1. **Valida el alcance.** Resume con tus palabras qué se pide, qué incluye y qué no. Lista toda ambigüedad. **Detente y espera mi confirmación** antes de seguir.
2. **Entiende lo actual.** Parte de `docs/contexto/INDICE.md`, abre el contexto relevante y solo el código necesario. Resume en 3-5 líneas cómo funciona hoy.
3. **Busca qué reutilizar.** Funciones, componentes, validadores o patrones existentes que resuelvan parte del problema (con archivo:línea).
4. **Evalúa el impacto.** Para cada pieza que se modificará: quién más la usa (referencias) y qué podría romperse.
5. **Propón el plan:**
   - Pasos pequeños y reversibles, cada uno con los tests en verde al terminar.
   - Por paso: tests que se escriben **primero** (y qué criterio de aceptación cubren), archivos a modificar, qué se reutiliza.
   - Riesgos de seguridad y performance.
   - Cambios de esquema (tablas, colecciones, formato de datos persistidos), si los hay: aplica `.claude/reglas/migraciones.md` y la sección "Migraciones" del anexo de cada BD afectada, clasifícalos como seguros o destructivos y dales un paso propio.
   - 1-2 alternativas descartadas, indicando cuál tenía menos código y por qué no se eligió (según el orden de prioridad).
6. Espera mi aprobación. Si hay un ticket activo, al aprobarse escribe el plan en "Plan aprobado" y las alternativas en "Decisiones".
