---
disable-model-invocation: true
description: Explica los cambios actuales para que yo los entienda y pueda defenderlos
---
Revisa `git diff` (y `git diff --staged`) $ARGUMENTS y explícamelo como a un desarrollador que conoce el lenguaje pero no este código:

1. Resumen en 2-3 líneas de qué hace el cambio.
2. Recorrido archivo por archivo: qué cambió y por qué.
3. Flujo de una petición de punta a punta (frontend → API → base de datos), si aplica.
4. Las 3 decisiones más importantes tomadas y sus alternativas.
5. Lo que yo debería revisar con más atención.
6. Hazme 3 preguntas de comprensión sobre el cambio. No me des las respuestas hasta que responda.
