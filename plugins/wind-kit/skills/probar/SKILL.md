---
disable-model-invocation: true
description: Prueba el desarrollo: corre tests con cobertura y escribe los que falten (subagente probador)
---
Usa el subagente `wind-kit:probador` sobre los cambios de esta rama $ARGUMENTS.

Pásale en el prompt el objetivo del cambio y los criterios de aceptación, tomados del ticket de la rama actual (`.claude/tickets/<N>-*.md`). Si no hay ticket, pídemelos antes de lanzarlo.

Al terminar:
1. Muéstrame su informe completo.
2. Muéstrame el diff de los tests que agregó para que los revise.
3. Si encontró fallos en el código de producción, **no los corrijas**: espera mi decisión.
